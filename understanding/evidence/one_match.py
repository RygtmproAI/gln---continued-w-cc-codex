"""One curve, one wave, and the matching rule as each project writes it.

The curve is y^2 = x^3 - x. The wave is q * prod (1 - q^(4n))^2 * (1 - q^(8n))^2.
That this pair matches has been known for decades. The point here is narrower:
it tests whether I read the two projects' matching rules correctly. This curve is
its own mirror image, so it can't tell a wave from that wave's mirror image.

    python3 -I understanding/evidence/one_match.py [LIMIT]
"""
import cmath
import math
import sys


def primes(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b"\0\0"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytes(len(range(i * i, limit + 1, i)))
    return [i for i in range(limit + 1) if sieve[i]]


def curve_number(p, c=-1):
    """p minus the number of solutions of y^2 = x^3 + c x on a clock with p hours."""
    roots = [0] * p
    for y in range(p):
        roots[y * y % p] += 1
    return p - sum(roots[(x * x * x + c * x) % p] for x in range(p))


def wave_numbers(limit):
    """Coefficients of the wave, from Euler's sparse formula for prod (1 - q^n)."""
    def sparse(step):
        out, k = [], 0
        while step * k * (3 * k - 1) // 2 <= limit:
            for j in {k, -k}:
                e = step * j * (3 * j - 1) // 2
                if e <= limit:
                    out.append((e, -1 if k % 2 else 1))
            k += 1
        return out

    series = [0] * (limit + 1)
    series[1] = 1
    for factor in (sparse(4), sparse(4), sparse(8), sparse(8)):
        fresh = [0] * (limit + 1)
        for e, sign in factor:
            for i in range(limit + 1 - e):
                if series[i]:
                    fresh[i + e] += sign * series[i]
        series = fresh
    return series


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
    wave = wave_numbers(limit)
    weight = 1                      # both projects: the curve's loudness
    tested = same = balanced = rules_agree = control = 0
    first = []
    for p in primes(limit):
        if p == 2:                  # the one special prime of this curve
            continue
        tested += 1
        a = curve_number(p)
        same += a == wave[p]
        control += curve_number(p, 1) == wave[p]
        # Roots of X^2 - a X + p: the pattern's two numbers at p.
        d = cmath.sqrt(a * a - 4 * p)
        pattern = [(a + d) / 2, (a - d) / 2]
        # OpenAI: scale by p^(-a/2) and compare with a balanced wave.
        # Its Hecke rule then multiplies the sum by sqrt(p)^(1*(2-1)).
        scaled = [p ** (-weight / 2) * z for z in pattern]
        balanced += all(abs(abs(z) - 1) < 1e-9 for z in scaled)
        openai = math.sqrt(p) * sum(scaled)
        # This proof: the wave keeps its loudness, a factor |det|^(-1/2). That
        # multiplies its Hecke number by sqrt(p), and the rule is sqrt(p) * sum.
        here = math.sqrt(p) * sum(pattern)
        rules_agree += (abs(openai - wave[p]) < 1e-6
                        and abs(here - math.sqrt(p) * wave[p]) < 1e-6)
        if len(first) < 8:
            first.append((p, a, wave[p]))
    print("prime   curve   wave")
    for p, a, b in first:
        print(f"{p:5d} {a:7d} {b:6d}")
    print(f"odd primes up to {limit}: {tested}")
    print(f"curve number = wave number:          {same} of {tested}")
    print(f"scaled numbers have size exactly 1:  {balanced} of {tested}")
    print(f"both written rules give the wave:    {rules_agree} of {tested}")
    print(f"control, a different curve (y^2 = x^3 + x) against the same wave: {control} of {tested}")
    # The labels and the mirror sign, from each project's formula.
    # A plane block with k = 1 has weights (+1, 0) and (-1, 0) before the twist by -a/2.
    block = [(1, 0), (-1, 0)]
    there = sorted((m - weight) // 2 for m, _ in block)          # m = a + 2 i
    here = sorted((weight - m) // 2 for m, _ in block)           # m = wt - 2 b
    print(f"labels: this proof {here}, OpenAI {there}; mirror sign 0 in both")
    sys.exit(0 if same == balanced == rules_agree == tested > control else 1)


if __name__ == "__main__":
    main()
