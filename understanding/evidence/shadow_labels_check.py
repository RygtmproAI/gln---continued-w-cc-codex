"""Check the square/quaternion field example with labeled primes. Requires SymPy.

The fields are specified by the two polynomials in shadow_ladder.py. We do not
import the original shortcut or factoring code. For the quaternion field a
split pair of quadratic subfields reduces the last test to a square root.
"""
from collections import Counter
from sympy import primerange, legendre_symbol, sqrt_mod
from sympy.polys.domains import ZZ
from sympy.polys.galoistools import gf_factor


def degrees(coeffs, p):
    _, factors = gf_factor(list(map(ZZ, coeffs)), p, ZZ)
    assert all(multiplicity == 1 for _, multiplicity in factors)
    return tuple(sorted(len(f) - 1 for f, _ in factors))


def readings(p):
    # Split x^4-2 into linear factors when all four roots exist.
    d = (0 if p % 8 != 1 else (2 if sqrt_mod(int(sqrt_mod(2, p)), p)
                              is not None else -2))
    q = 0
    if p % 24 in (1, 23):
        z = (2 + int(sqrt_mod(2, p))) * (3 + int(sqrt_mod(3, p)))
        q = 2 * int(legendre_symbol(z, p))
    return d, q


def main():
    pairs = Counter()
    checked = 0
    for p in primerange(5, 200000):
        d, q = readings(p)
        pairs[d, q] += 1
        if p < 4000:
            a = degrees([1, 0, 0, 0, -2], p)
            b = degrees([1, 0, -24, 0, 144, 0, -288, 0, 144], p)
            expected_d = 2 if a == (1,)*4 else (-2 if a == (2, 2) and p % 4 == 1 else 0)
            expected_q = {(1,)*8: 2, (2,)*4: -2, (4, 4): 0}[b]
            assert (d, q) == (expected_d, expected_q), (p, a, b)
            checked += 1
            if p in (7, 17):
                print("prime, D trace, Q trace, D factor degrees, Q factor degrees", p, d, q, a, b)
    print("checked by factoring", checked)
    total = sum(pairs.values())
    different = sum(k for (d, q), k in pairs.items() if d != q)
    print("primes", total, "different traces", different)
    for i in (0, 1):
        print("counts (+2, -2, 0)", [sum(k for t, k in pairs.items() if t[i] == v)
                                        for v in (2, -2, 0)])
    assert (total, checked, different) == (17982, 548, 5598)
    assert readings(7) == (0, 0) and readings(17) == (-2, 0)


if __name__ == "__main__":
    main()
