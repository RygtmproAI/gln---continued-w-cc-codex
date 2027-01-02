"""Compare the triangle's waves with number theory. Run:  python3 check.py

waves.py knows nothing about primes or zeros. Everything number-theoretic is here,
computed separately with mpmath, so a match is a real match. About ten seconds.
"""
import sys
from math import gcd, log, pi
import numpy as np
import mpmath as mp
from waves import board, reflection

bad = 0
def report(ok, text):
    global bad
    bad += not ok
    print(('ok    ' if ok else 'FAIL  ') + text)

# 1. At 60 degrees: every leaking note is half a Riemann zero and fades at 1/4.
T = board(60, kmax=22.0)
n = T.notes(kmax=22.0)
leak, trapped = n[n.real < -1e-6], n[n.real >= -1e-6]
half = []
while True:
    g = float(mp.zetazero(len(half) + 1).imag) / 2
    if g >= 22.0:
        break
    half.append(g)
report(len(leak) == len(half), '60 degrees: %d leaking notes below pitch 22, and %d Riemann zeros below 44' % (len(leak), len(half)))
report(np.max(np.abs(leak.imag - half)) < 1e-4, '60 degrees: pitch is half a zero, worst gap %.1e' % np.max(np.abs(leak.imag - half)))
report(np.max(np.abs(leak.real + 0.25)) < 1e-4, '60 degrees: every fade rate is 1/4, worst gap %.1e' % np.max(np.abs(leak.real + 0.25)))
# trapped notes: even Maass forms of level 1, spectral parameters as listed by Hejhal and Then
known = [13.7797513518907, 17.7385633810576, 19.4234814708283, 21.3157959402]
report(len(trapped) == 4 and np.max(np.abs(trapped.imag - known)) < 1e-4, '60 degrees: 4 trapped notes, at the published values')

# 2. At 45 and 30 degrees: two fade rates, 1/4 and 1/2, from the published formulas.
for angle, p in ((45, 2), (30, 3)):
    n = board(angle, kmax=14.0, fine=1.3).notes(kmax=14.0)
    n = n[n.real < -1e-4]
    want = [(g, 0.25) for g in half if g < 14] + [((2 * m + 1) * pi / log(p), 0.5) for m in range(9) if (2 * m + 1) * pi / log(p) < 14]
    want = np.array([-f + 1j * k for k, f in sorted(want)])
    gap = np.max(np.abs(n - want)) if len(n) == len(want) else 9
    report(gap < 2e-3, '%d degrees: %d leaking notes, fading at 1/4 or 1/2 as the formula says, worst gap %.1e' % (angle, len(n), gap))

# 3. At other angles the order is gone.
for angle in (52, 36):
    n = board(angle, kmax=13.0).notes(kmax=13.0)
    f = np.sort(-n.real)
    report(f[-1] - f[0] > 0.3, '%d degrees: fade rates spread from %.3f to %.3f' % (angle, f[0], f[-1]))

# 4. The reflection from the horn is the zeta formula.
T = board(60, kmax=34.0, fine=0.9)
k = np.arange(0.5, 30, 0.5)
exact = [complex(mp.sqrt(mp.pi) * mp.gamma(1j * q) * mp.zeta(2j * q) / (mp.gamma(0.5 + 1j * q) * mp.zeta(1 + 2j * q))) for q in k]
gap = np.abs(reflection(T, k) - np.array(exact))
report(gap[k < 20].max() < 1e-7, 'reflection: matches the zeta formula to %.1e below pitch 20, %.1e below 30' % (gap[k < 20].max(), gap.max()))

# 5. Echo number c comes back after 2 ln c. Its loudness is the share of 1..c with no factor in common with c.
k = np.arange(0.05, 34, 0.05)
shape = np.array([complex(mp.sqrt(mp.pi) * mp.gamma(1j * q) / mp.gamma(0.5 + 1j * q)) for q in k])
W = (k / 11.0) ** 2 * np.exp(-(k / 11.0) ** 2)
t = np.arange(-0.2, 3.4, 0.002)
out = (reflection(T, k) / shape * W * np.exp(1j * np.outer(t, k))).real.sum(1)
out /= out[np.argmin(np.abs(t))]
for c in (2, 3, 5):
    i = np.argmin(np.abs(t - 2 * log(c)))
    w = slice(i - 40, i + 41)
    m = w.start + np.argmax(out[w])
    share = sum(gcd(a, c) == 1 for a in range(1, c + 1)) / c
    report(abs(t[m] - 2 * log(c)) < 0.02 and abs(out[m] - share) < 0.07, 'echo %d: expected at %.3f with loudness %.3f, found at %.3f with %.3f' % (c, 2 * log(c), share, t[m], out[m]))

print('all checks passed' if not bad else '%d checks failed' % bad)
sys.exit(bad > 0)
