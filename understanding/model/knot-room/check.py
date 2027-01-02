"""Compare the room with number theory. Run:  python3 check.py      (numpy and mpmath; about 20 seconds)

room.py knows nothing about primes or zeros. Everything number-theoretic is here, worked out separately with mpmath.
"""
import os, sys
os.environ['OPENBLAS_NUM_THREADS'] = '1'
from multiprocessing import get_context
import numpy as np
import mpmath as mp
from room import Room, notes

bad = 0
def report(ok, text):
    global bad
    bad += not ok
    print(('ok    ' if ok else 'FAIL  ') + text, flush=True)

def cousin(s): return (mp.zeta(s, mp.mpf(1) / 3) - mp.zeta(s, mp.mpf(2) / 3)) / mp.mpf(3) ** s      # 1 - 1/2^s + 1/4^s - 1/5^s + ...
def pair(s): return mp.zeta(s) * cousin(s)                                                         # zeta of the field Q(sqrt -3)
def formula(s): return complex(2 * mp.pi / (mp.sqrt(3) * s) * pair(s) / pair(s + 1))               # published: arXiv 2007.11473, (1.16)

def cousin_zeros(top):
    turn = lambda t: mp.im(mp.loggamma(mp.mpc(0.75, t / 2))) + t / 2 * mp.log(3 / mp.pi)
    real = lambda t: mp.re(cousin(mp.mpc(0.5, t)) * mp.exp(1j * turn(t)))
    g = np.arange(1.0, top + 0.25, 0.25); v = [real(t) for t in g]
    return [float(mp.findroot(real, (a, b), solver='anderson')) for a, b, p, q in zip(g, g[1:], v, v[1:]) if p * q < 0 and a < top]

if __name__ == '__main__':
    R = Room(1.0, 24.0)
    at = [0.5 + 3j, 0.25 + 7.3j, 0.8 + 20j, 0.1 + 23j, 1.2 + 11j, 0.5 + 17j]
    report(max(abs(R.phi(s) - formula(s)) for s in at) < 1e-9, 'returning wave equals the zeta formula at six places, worst gap %.1e' % max(abs(R.phi(s) - formula(s)) for s in at))

    heights = [0.96, 0.98, 0.99, 1.0, 1.01, 1.02, 1.04]
    with get_context('spawn').Pool(4) as p: out = dict(zip(heights, p.map(notes, heights, chunksize=1)))

    n, z = out[1.0]
    riemann = [float(mp.zetazero(k).imag) for k in range(1, int(mp.nzeros(23)) + 1)]; other = [t for t in cousin_zeros(23.0) if 2 < t < 23]
    want = sorted([(t, 'Riemann') for t in riemann] + [(t, 'cousin') for t in other])
    report(abs(n - 7) < 1e-6 and len(z) == 7 == len(want), 'true room: %d silent notes counted, %d found; number theory lists %d + %d' % (round(n), len(z), len(riemann), len(other)))
    gap = max(abs(a.imag - b[0]) for a, b in zip(z, want)); off = max(abs(a.real - 0.5) for a in z)
    report(gap < 1e-7, 'true room: pitches are the zeros themselves, worst gap %.1e' % gap)
    report(off < 1e-7, 'true room: every note fades at exactly 1/2, worst gap %.1e' % off)
    for a, b in zip(z, want): print('        %.9f  %s' % (a.imag, b[1]))

    for h in heights:
        n, z = out[h]; f = sorted(a.real for a in z)
        if h != 1.0: report(len(z) == round(n) == 7 and f[-1] - f[0] > 0.15, 'floor at %.2f: %d counted, %d found, fade rates from %.3f to %.3f' % (h, round(n), len(z), f[0], f[-1]))
    a = Room(1.04, 24.0, more=1.0).phi(0.4 + 12j); b = Room(1.04, 24.0, more=2.0).phi(0.4 + 12j)
    report(abs(a - b) < 1e-3 * abs(b), 'moved floor: three times as many side waves change the answer by %.1e' % (abs(a - b) / abs(b)))

    print('all checks passed' if not bad else '%d checks failed' % bad)
    sys.exit(bad > 0)
