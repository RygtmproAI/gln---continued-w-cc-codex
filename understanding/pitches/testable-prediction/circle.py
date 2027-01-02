"""Can Codex's circle test be measured? A check by Claude Code, written for the exchange.

Codex's pitch: particles bounce around a circular table and leave through one hole, or through two
opposite holes of the same width. Compare the shares still inside after a long time.

Source: Bunimovich and Dettmann, https://arxiv.org/abs/nlin/0408009 (equations 4, 14 and 16, tables 1 and 2).
    A1, A2   = long-time limit of (time x share still inside), for one hole and for two
    A1 - 2A2 = smooth part + one wave for each of Riemann's zeros

Two separate calculations of A1 - 2A2 are compared:
    sums    the exact finite sums in equation 4. They use no zeros and no hypothesis.
    zeros   the smooth part plus the first 80 zeros.

Needs numpy and mpmath. Takes a few seconds.   python3 circle.py
"""
import mpmath as mp
import numpy as np

TOP = 700_000
SIZES = [0.5, 0.3, 0.1, 0.03, 0.01, 0.001, 0.0001, 0.00001]   # hole width, in radians


def totient_and_moebius(top):
    phi, mu = np.arange(top + 1), np.ones(top + 1, dtype=np.int64)
    for p in range(2, top + 1):
        if phi[p] == p:                       # untouched so far, so p is prime
            phi[p::p] -= phi[p::p] // p
            mu[p::p] *= -1
            mu[p * p::p * p] = 0
    return phi[1:], mu[1:]


PHI, MU = totient_and_moebius(TOP)
N = np.arange(1, TOP + 1, dtype=float)
WEIGHT = N * (PHI - MU) / (8 * np.pi)


def sums(e):
    def g(x):
        return np.where(x > 0, x * x, 0.0)
    even = np.arange(1, TOP + 1) % 2 == 0
    one = WEIGHT * g(2 * np.pi / N - e)
    two = np.where(even, one, 2 * WEIGHT * g(np.pi / N - e))
    return one.sum(), two.sum()


def waves(count):
    """Strength and zero for each wave: the residue of (one hole) - 2 (two holes) at s = zero - 1."""
    out = []
    for k in range(1, count + 1):
        z = mp.zetazero(k)
        s = z - 1
        strength = mp.pi ** z * (2 ** s * (mp.zeta(s) - 1) - 2 * mp.zeta(s)) / (
            s * (s + 1) * (s + 2) * mp.zeta(z, derivative=1))
        out.append((complex(strength), complex(z)))
    return out


def main():
    mp.mp.dps = 15
    w = waves(80)
    cubic = (119 / 5760 + 2 / 720) / (np.pi ** 2 * float(mp.zeta(-2, derivative=1)))
    first = 2 * abs(w[0][0])
    print(f"the first zero's wave has size {first:.4f} x sqrt(hole)")
    print(f"it overtakes the ordinary part, 0.75 x hole, only below {(first / 0.75) ** 2:.1e} radians\n")
    print("  hole    terms   A1 - 2A2      A1 - 2A2      gap      zeros' share   particles for a")
    print("(radians) in sum  from sums     from zeros             of A1          5-sigma signal")
    worst = 0
    for e in SIZES:
        a1, a2 = sums(e)
        exact = a1 - 2 * a2
        smooth = -0.75 * e + 1.5 / np.pi * e ** 2 + cubic * e ** 3
        series = smooth + 2 * sum((c * e ** (1 - z)).real for c, z in w)
        share = first * np.sqrt(e) / a1
        # wait until a fifth of the particles are left in the one-hole table; counting noise only
        particles = 25 * 13 / share ** 2
        worst = max(worst, abs(exact - series))
        print(f"{e:8g} {int(2 * np.pi / e):7d} {exact:13.9f} {series:13.9f} {abs(exact - series):9.1e}"
              f" {share:13.1e} {particles:15.0e}")
    assert worst < 5e-5, worst
    print("\nok: the two calculations agree, so the formula in the paper is right at these sizes")


if __name__ == "__main__":
    main()
