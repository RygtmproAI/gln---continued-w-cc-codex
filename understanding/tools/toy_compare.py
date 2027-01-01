"""Independent toy counts. Run with Python 3 and numpy. No imported gln or T21 code.

The two examples are deliberately small. We tally every y square, then look
up each right hand side. The clock can also be checked by integer recurrence.
"""
import argparse
import itertools
import json
from collections import Counter
from pathlib import Path

import numpy as np


def monics(p, n):
    for a in itertools.product(range(p), repeat=n):
        yield (*a, 1)


def divides(f, g, p):
    a = list(f)
    for j in range(len(f) - len(g), -1, -1):
        lead = a[j + len(g) - 1]
        for i, c in enumerate(g):
            a[j+i] = (a[j+i] - lead*c) % p
    return not any(a)


def small_field(p, n):
    # Trial division suffices here. Any reducible polynomial has a factor
    # of at most half its degree. We never need a multiplicative generator.
    tests = [g for d in range(1, n//2 + 1) for g in monics(p, d)]
    f = next(f for f in monics(p, n) if not any(divides(f, g, p) for g in tests))
    base = p ** np.arange(n, dtype=np.int64)
    x = np.arange(p**n, dtype=np.int64)[:, None] // base % p

    def mul(a, b):
        coeff = np.zeros((len(x), 2*n-1), dtype=np.int64)
        for i in range(n):
            coeff[:, i:i+n] += a[:, i:i+1] * b
        for j in range(n-2, -1, -1):
            coeff[:, j:j+n] -= (coeff[:, j+n:j+n+1] % p) * f[:-1]
        return coeff[:, :n] % p

    return x, mul, base


def count(p, n):
    x, mul, base = small_field(p, n)
    square = mul(x, x)
    frequency = np.bincount(square @ base, minlength=p**n)
    assert Counter(frequency.tolist()) == {1: 1, 2: (p**n-1)//2, 0: (p**n-1)//2}
    if p == 5:
        rhs = mul(square, x) + x
    elif p == 3:
        rhs = mul(mul(square, square), x) + 2*x
        rhs[:, 0] += 1
    else:
        raise ValueError('The two examples use 5 and 3.')

    def total(s):
        return 1 + int(frequency[(s*rhs % p) @ base].sum())  # one point at infinity

    return total(1), total(2)


def predict(p, coeff, last):
    # Integer Newton identities. coeff lists c1,...,cd in 1+c1*u+...+cd*u^d.
    power_sum = {}
    out = {}
    for n in range(1, last+1):
        s = -sum(c*power_sum[n-j] for j, c in enumerate(coeff, 1) if n > j)
        if n <= len(coeff):
            s -= n*coeff[n-1]
        power_sum[n] = s
        out[n] = p**n + 1 - s
    return out


def experiment(p, last):
    points, twins, loops = {}, {}, {}
    for n in range(1, last+1):
        size = p**n
        points[n], twins[n] = count(p, n)
        if n % 2:
            assert points[n] + twins[n] == 2*(size+1)
        else:
            assert points[n] == twins[n]
        remainder = points[n] - sum(d*l for d,l in loops.items() if n%d == 0)
        assert remainder >= 0 and remainder % n == 0
        loops[n] = remainder//n
        factor = 2 if p == 5 else 4
        assert (points[n] - size - 1)**2 <= factor**2 * size
    c1 = points[1] - (p+1)
    if p == 5:
        coeff = [c1, p]
    else:
        twice = c1*c1 + points[2] - (p*p+1)
        assert twice%2 == 0
        coeff = [c1, twice//2, p*c1, p*p]
    assert predict(p, coeff, last) == points
    print(f'Base {p}: counts {list(points.values())}, loops {list(loops.values())}')
    print('L coefficients', [1]+coeff, 'companion counts', list(twins.values()))
    return points, loops, twins, [1]+coeff


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', type=Path, help='Optional T21 JSON to compare after counting.')
    args = parser.parse_args()
    five = experiment(5, 5)
    assert five[3] == [1, -2, 5]
    pts, loops, twins, polynomial = experiment(3, 10)
    assert polynomial == [1, 3, 7, 9, 9]
    if args.compare:
        saved = json.loads(args.compare.read_text(encoding='utf-8'))
        for field, result in [('counts', pts), ('loops_by_length', loops),
                              ('predicted_from_two_counts', pts),
                              ('twin_counts', {i:t for i,t in twins.items() if i%2})]:
            assert {int(i):v for i,v in saved[field].items()} == result, field
        assert saved['L'] == polynomial
        print('All corresponding T21 integer results match.')


if __name__ == '__main__':
    main()
