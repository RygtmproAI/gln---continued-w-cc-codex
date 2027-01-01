"""The proof's argument in miniature, on a curve over the field of three elements.

Run from the repository root:

    python3 understanding/toy/curve.py

It needs only Python 3 and numpy. It counts points by brute force over the
fields with 3, 9, ..., 3**10 elements, prints a report, and writes
understanding/toy/toy-data.json for the interactive page.

Nothing here reads or depends on the gln proof. It computes the classical
function-field case so that each step of the whole-number argument has a
concrete counterpart that can be checked by hand or by machine.
"""

import cmath
import itertools
import json
import math
import os
from fractions import Fraction

import numpy as np

P = 3            # the field of constants
NMAX = 10        # largest extension degree counted by brute force
F = [1, 2, 0, 0, 0, 1]   # coefficients of f(x) = 1 + 2x + x^5, lowest degree first
GENUS = (len(F) - 1 - 1) // 2   # y^2 = f(x) with deg f = 5 has genus 2


# --- polynomials over F_P, lowest degree first ------------------------------

def trim(a):
    a = list(a)
    while a and a[-1] % P == 0:
        a.pop()
    return [c % P for c in a]


def pmod(a, m):
    a = trim(a)
    m = trim(m)
    inv = pow(m[-1], P - 2, P)
    while len(a) >= len(m):
        c = a[-1] * inv % P
        s = len(a) - len(m)
        for i, mi in enumerate(m):
            a[s + i] = (a[s + i] - c * mi) % P
        a = trim(a)
    return a


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1) if a and b else []
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    return trim(out)


def pgcd(a, b):
    a, b = trim(a), trim(b)
    while b:
        a, b = b, pmod(a, b)
    return a


def deriv(a):
    return trim([i * c for i, c in enumerate(a)][1:])


def ppow_mod(base, e, m):
    result, b = [1], pmod(base, m)
    while e:
        if e & 1:
            result = pmod(pmul(result, b), m)
        b = pmod(pmul(b, b), m)
        e >>= 1
    return result


def irreducible(m):
    """Rabin-style test: m of degree n is irreducible iff gcd(m, x^(P^k) - x) = 1 for k <= n/2."""
    n = len(trim(m)) - 1
    x = [0, 1]
    for k in range(1, n // 2 + 1):
        xp = ppow_mod(x, P ** k, m)
        diff = trim([(xp[i] if i < len(xp) else 0) - (x[i] if i < len(x) else 0) for i in range(max(len(xp), 2))])
        if len(pgcd(m, diff)) > 1:
            return False
    return True


# --- the field with P^n elements, as exponents of a generator a --------------

class Field:
    """Elements are integers 0..Q-1 read as base-P digit vectors (coefficients in a)."""

    def __init__(self, n):
        self.n, self.Q = n, P ** n
        self.mod = self._primitive_modulus(n)
        Q = self.Q
        self.digits = np.array([[(v // P ** i) % P for i in range(n)] for v in range(Q)], dtype=np.int64)
        self.weights = np.array([P ** i for i in range(n)], dtype=np.int64)
        self.antilog = np.zeros(Q - 1, dtype=np.int64)   # antilog[k] = a^k
        self.log = np.full(Q, -1, dtype=np.int64)         # log[a^k] = k; log[0] = -1
        cur = [1] + [0] * (n - 1)
        for k in range(Q - 1):
            v = sum(c * P ** i for i, c in enumerate(cur))
            self.antilog[k] = v
            self.log[v] = k
            cur = self._times_a(cur)

    def _times_a(self, cur):
        n, m = self.n, self.mod
        top = cur[-1]
        nxt = [0] + cur[:-1]
        return [(nxt[i] - top * m[i]) % P for i in range(n)]

    def _primitive_modulus(self, n):
        if n == 1:
            return None
        for tail in itertools.product(range(P), repeat=n):
            m = list(tail) + [1]
            if m[0] == 0 or not irreducible(m):
                continue
            # a is a generator when its powers reach 1 only after Q-1 steps
            self.mod, self.n = m, n
            cur, steps = [1] + [0] * (n - 1), 0
            while True:
                cur = self._times_a(cur)
                steps += 1
                if cur == [1] + [0] * (n - 1):
                    break
            if steps == P ** n - 1:
                return m
        raise ValueError("no primitive modulus")

    def add(self, u, v):
        return ((self.digits[u] + self.digits[v]) % P) @ self.weights

    def scale(self, c, u):
        return ((c * self.digits[u]) % P) @ self.weights


class PrimeField(Field):
    """The field F_P itself, with a fixed generator."""

    def __init__(self):
        self.n, self.Q, self.mod = 1, P, None
        g = next(g for g in range(2, P) if len({pow(g, k, P) for k in range(P - 1)}) == P - 1) if P > 2 else 1
        self.digits = np.array([[v] for v in range(P)], dtype=np.int64)
        self.weights = np.array([1], dtype=np.int64)
        self.antilog = np.array([pow(g, k, P) for k in range(P - 1)], dtype=np.int64)
        self.log = np.full(P, -1, dtype=np.int64)
        for k, v in enumerate(self.antilog):
            self.log[v] = k


def field(n):
    return PrimeField() if n == 1 else Field(n)


def f_values(K):
    """f(x) for every x in K, as field elements."""
    Q = K.Q
    x = np.arange(Q)
    lx = K.log[x]
    total = np.zeros((Q, K.n), dtype=np.int64)
    for i, c in enumerate(F):
        if c % P == 0:
            continue
        if i == 0:
            term = np.full(Q, c % P, dtype=np.int64)
        else:
            term = np.where(lx >= 0, K.antilog[(lx * i) % (Q - 1)], 0)
            term = K.scale(c % P, term)
        total = (total + K.digits[term]) % P
    return total @ K.weights


def chi(K, v):
    """Quadratic character: 0 at 0, +1 on squares, -1 on non-squares."""
    lv = K.log[v]
    return np.where(lv < 0, 0, np.where(lv % 2 == 0, 1, -1))


# --- counting points: the exact count over every field up to 3^NMAX ----------

def count_points(K):
    vals = f_values(K)
    return K.Q + 1 + int(chi(K, vals).sum())   # one point at infinity since deg f is odd


def count_twist(K, c):
    """Points on the twin curve y^2 = c f(x), for c a non-square in K."""
    vals = K.scale(c, f_values(K))
    return K.Q + 1 + int(chi(K, vals).sum())


def mobius(n):
    result, k, m = 1, 2, n
    while k * k <= m:
        if m % k == 0:
            m //= k
            if m % k == 0:
                return 0
            result = -result
        k += 1
    return -result if m > 1 else result


def loop_of(K, x):
    """One loop of the clock: the orbit of a point (x, y) under (x, y) -> (x^P, y^P).

    Elements are written as exponents of the generator a, with 0 written as None.
    """
    v = int(f_values(K)[x])
    lv = int(K.log[v])
    if lv < 0 or lv % 2:
        return None
    ly = lv // 2
    lx = int(K.log[x])
    pts, seen = [], set()
    while (lx, ly) not in seen:
        seen.add((lx, ly))
        pts.append([lx, ly])
        lx, ly = (lx * P) % (K.Q - 1), (ly * P) % (K.Q - 1)
    return pts


def main():
    fields = {n: field(n) for n in range(1, NMAX + 1)}
    N = {n: count_points(fields[n]) for n in range(1, NMAX + 1)}
    S = {n: P ** n + 1 - N[n] for n in N}       # S_n = sum of alpha_i^n

    # the polynomial L(u) = prod (1 - alpha_i u), from the first two counts only
    a1 = -S[1]
    a2 = Fraction(S[1] ** 2 - S[2], 2)
    assert a2.denominator == 1
    a2 = int(a2)
    L = [1, a1, a2, P * a1, P * P]
    # the numbers alpha that drive the count are the roots of the reversed polynomial
    # x^4 + a1 x^3 + a2 x^2 + P a1 x + P^2. The zeros of L itself are 1/alpha.
    alphas = list(np.roots([1, a1, a2, P * a1, P * P]))

    # rationality check: the two counts predict all the others
    predicted = {n: P ** n + 1 - round(sum(al ** n for al in alphas).real) for n in N}
    rational = all(predicted[n] == N[n] for n in N)

    # RH, exactly: with t = alpha + P/alpha, t^2 + a1 t + (a2 - 2P) = 0 must have
    # two real roots in [-2 sqrt P, 2 sqrt P]
    disc = a1 * a1 - 4 * (a2 - 2 * P)
    def g(t):
        return t * t + a1 * t + (a2 - 2 * P)
    # g(+-2 sqrt P) = (2P + a2) +- 2 a1 sqrt P ; both must be >= 0, and the vertex inside
    lhs, rhs = 2 * P + a2, 2 * abs(a1)
    both_ends_nonneg = lhs >= 0 and lhs * lhs >= rhs * rhs * P
    vertex_inside = a1 * a1 <= 16 * P
    rh_exact = disc >= 0 and both_ends_nonneg and vertex_inside

    # loops: closed points of degree d, by Moebius inversion of the counts
    loops = {d: Fraction(sum(mobius(d // e) * N[e] for e in range(1, d + 1) if d % e == 0), d) for d in N}
    integral = all(v.denominator == 1 for v in loops.values())
    loops = {d: int(v) for d, v in loops.items()}

    # one explicit loop of each length, for the picture
    examples = {}
    for d in range(1, 7):
        K = fields[d]
        for x in range(1, K.Q):
            pts = loop_of(K, x)
            if pts and len(pts) == d:
                examples[d] = {"q": K.Q, "points": pts}
                break

    # the square-root law, normalised: (N_n - q^n - 1) / q^(n/2) stays in [-2g, 2g]
    norm_err = {n: (N[n] - P ** n - 1) / P ** (n / 2) for n in N}

    # a made-up list with a real alpha beyond the circle: alpha = 2.5 and its partner 1.2,
    # plus two on the circle. It satisfies the upper bound for every n but not RH.
    theta = 2.0
    fake = [2.5, P / 2.5, math.sqrt(P) * cmath.exp(1j * theta), math.sqrt(P) * cmath.exp(-1j * theta)]
    fake_norm = {n: -sum(al ** n for al in fake).real / P ** (n / 2) for n in range(1, 21)}
    fake_upper_ok = all(v <= 2 * GENUS for v in fake_norm.values())

    # the slack series of the real curve has nonnegative coefficients
    slack = {n: S[n] + 2 * GENUS * P ** (n / 2) for n in N}
    slack_nonneg = all(v >= -1e-9 for v in slack.values())

    # the twin curve y^2 = 2 f(x): 2 is a non-square in the field with 3^n elements
    # exactly when n is odd, and then N + N_twin = 2 q^n + 2, so an upper bound on
    # the twin is a lower bound on the curve
    twin = {n: count_twist(fields[n], 2) for n in N if n % 2 == 1}
    twin_identity = all(N[n] + twin[n] == 2 * P ** n + 2 for n in twin)

    # warm-up: primes of F_3[T] (monic irreducibles of degree n) against 3^n / n
    prime_polys = {n: sum(mobius(n // d) * P ** d for d in range(1, n + 1) if n % d == 0) // n for n in range(1, 13)}

    report = {
        "curve": "y^2 = x^5 + 2x + 1 over F_3",
        "q": P, "genus": GENUS, "f": F,
        "counts": N, "predicted_from_two_counts": predicted, "rationality_holds": rational,
        "L": L, "alphas": [[al.real, al.imag] for al in alphas],
        "alpha_abs_over_sqrt_q": [abs(al) / math.sqrt(P) for al in alphas],
        "alpha_angles_deg": sorted(math.degrees(cmath.phase(al)) for al in alphas),
        "rh_exact_check": rh_exact,
        "loops_by_length": loops, "loop_counts_are_whole_numbers": integral,
        "example_loops": examples,
        "normalised_error": norm_err, "bound": 2 * GENUS,
        "fake_normalised_error": fake_norm, "fake_satisfies_upper_bound": fake_upper_ok,
        "fake_abs_over_sqrt_q": [abs(al) / math.sqrt(P) for al in fake],
        "slack_coefficients": slack, "slack_nonnegative": slack_nonneg,
        "prime_polynomials": prime_polys,
        "twin_counts": twin, "twin_identity_holds": twin_identity,
    }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "toy-data.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=1)

    print("Curve:", report["curve"], "   genus", GENUS)
    print("Points over the field with 3^n elements, counted by brute force:")
    for n in N:
        print(f"  n={n:2d}  q^n={P**n:6d}  N_n={N[n]:6d}  predicted from N_1,N_2: {predicted[n]:6d}"
              f"   (N_n - q^n - 1)/q^(n/2) = {norm_err[n]:+.3f}")
    print("Two counts predict all the others:", rational)
    print("L(u) =", " + ".join(f"{c}u^{i}" for i, c in enumerate(L)))
    print("|alpha|/sqrt(q):", [round(v, 12) for v in report["alpha_abs_over_sqrt_q"]])
    print("RH for this curve, exact check:", rh_exact)
    print("Loops of each length d (closed points of degree d):", loops, " whole numbers:", integral)
    for d, ex in examples.items():
        print(f"  a loop of length {d} in the field with {ex['q']} elements, as exponents of a: {ex['points']}")
    print("Made-up list obeys the one-sided bound for n<=20:", fake_upper_ok,
          "  but |alpha|/sqrt(q) =", [round(v, 3) for v in report["fake_abs_over_sqrt_q"]])
    print("Slack coefficients all nonnegative:", slack_nonneg)
    print("Twin curve y^2 = 2f(x) for odd n:", twin, "  N + N_twin = 2q^n + 2:", twin_identity)
    print("Primes of F_3[T] by degree:", prime_polys)


if __name__ == "__main__":
    main()
