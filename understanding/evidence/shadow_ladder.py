# The shadow ladder, tried on the smallest pair of different groups that have the same character table:
# D4, the 8 symmetries of a square, and Q8, the 8 quaternion units +-1, +-i, +-j, +-k.
# Part 1 works with the groups. Part 2 uses two real number fields with these groups:
#   the splitting field of x^4 - 2 (group D4), and Q(sqrt((2+sqrt 2)(3+sqrt 3))) (group Q8).
# Each field has one 2-dimensional shadow (Artin representation). At an unramified prime p its numbers
# are the trace and the determinant of Frobenius. Part 2 reads them off with quadratic-residue shortcuts,
# then checks the shortcuts against the factorization of each field's polynomial mod p.
# Standard library only. Runs in a few seconds.
import math
from fractions import Fraction
from itertools import permutations

# ---------- Part 1: the groups, as 2x2 matrices over the Gaussian integers ----------
def cm(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])
def ca(a, b): return (a[0] + b[0], a[1] + b[1])
def mm(A, B): return tuple(tuple(ca(cm(A[i][0], B[0][j]), cm(A[i][1], B[1][j])) for j in (0, 1)) for i in (0, 1))
def tr(A): return ca(A[0][0], A[1][1])
Z0, P1, N1, PI, NI = (0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)
ONE = ((P1, Z0), (Z0, P1))

def closure(gens):
    G, todo = {ONE}, [ONE]
    while todo:
        x = todo.pop()
        for g in gens:
            y = mm(x, g)
            if y not in G:
                G.add(y); todo.append(y)
    return sorted(G)

def study(gens):
    G = closure(gens); n = len(G)
    inv = {g: next(h for h in G if mm(g, h) == ONE) for g in G}
    classes = []
    for g in G:
        if not any(g in c for c in classes):
            classes.append(frozenset(mm(mm(h, g), inv[h]) for h in G))
    classes.sort(key=lambda c: (len(c), sorted(c)))
    rep = [min(c) for c in classes]
    idx = {g: i for i, c in enumerate(classes) for g in c}
    size = [len(c) for c in classes]
    assert all(tr(r)[1] == 0 for r in rep)                 # every trace here is a whole number
    two = tuple(tr(r)[0] for r in rep)                      # the 2-dimensional shadow
    lin = []                                                # the 1-dimensional shadows: maps to {+1, -1}
    for bits in range(2 ** n):
        f = {g: (-1 if bits >> k & 1 else 1) for k, g in enumerate(G)}
        if all(f[mm(a, b)] == f[a] * f[b] for a in G for b in G):
            lin.append(tuple(f[r] for r in rep))
    irr = sorted(lin, reverse=True) + [two]
    ip = lambda x, y: Fraction(sum(s * a * b for s, a, b in zip(size, x, y)), n)
    assert all(ip(x, y) == (x == y) for x in irr for y in irr)   # orthonormal, so these are all of them
    dec = lambda x: tuple(ip(x, y) for y in irr)
    fusion = [[dec(tuple(a * b for a, b in zip(x, y))) for y in irr] for x in irr]
    sq = tuple(idx[mm(r, r)] for r in rep)                  # the squaring map on classes
    sym2 = tuple((two[i] ** 2 + two[sq[i]]) // 2 for i in range(len(rep)))
    alt2 = tuple((two[i] ** 2 - two[sq[i]]) // 2 for i in range(len(rep)))
    return dict(size=size, irr=irr, fusion=fusion, sq=sq, fs=Fraction(sum(s * two[sq[i]] for i, s in enumerate(size)), n),
                sym2=dec(sym2)[0], alt2=dec(alt2)[0], order2=sum(1 for g in G if g != ONE and mm(g, g) == ONE), n=n)

D4 = study([((Z0, N1), (P1, Z0)), ((P1, Z0), (Z0, N1))])    # a quarter turn and a flip
Q8 = study([((PI, Z0), (Z0, NI)), ((Z0, P1), (N1, Z0))])    # i and j
match = None
for s in permutations(range(5)):
    if any(D4['size'][k] != Q8['size'][s[k]] for k in range(5)): continue
    for t in permutations(range(5)):
        if all(D4['irr'][a][k] == Q8['irr'][t[a]][s[k]] for a in range(5) for k in range(5)):
            match = (s, t); break
    if match: break
same_table = match is not None
same_fusion = same_table and all(D4['fusion'][a][b][c] == Q8['fusion'][match[1][a]][match[1][b]][match[1][c]]
                                 for a in range(5) for b in range(5) for c in range(5))
same_squares = same_table and all(match[0][D4['sq'][k]] == Q8['sq'][match[0][k]] for k in range(5))
print("Part 1. The two groups, exactly")
for name, g in (("D4", D4), ("Q8", Q8)):
    print(f"  {name}: {g['n']} elements, classes of sizes {g['size']}, elements of order 2: {g['order2']}")
print(f"  Rung 1. Same character table:                          {same_table}")
print(f"  Rung 2. Same rules for adding and multiplying shadows: {same_fusion}")
print(f"  Rung 3. Same squaring map on classes:                  {same_squares}")
print(f"          2-dim shadow, copies of the trivial shadow in Sym2 and Alt2:  D4 {D4['sym2']} and {D4['alt2']},  Q8 {Q8['sym2']} and {Q8['alt2']}")
print(f"          Frobenius-Schur indicator:  D4 {int(D4['fs']):+d} (orthogonal),  Q8 {int(Q8['fs']):+d} (symplectic)")

# ---------- Part 2: two real number fields ----------
def primes_upto(N):
    s = bytearray([1]) * (N + 1); s[0] = s[1] = 0
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(N + 1) if s[i]]

def leg(a, p):
    t = pow(a % p, (p - 1) // 2, p)
    return 1 if t == 1 else (-1 if t == p - 1 else 0)

def sqrt_mod(a, p):                                          # Tonelli-Shanks; a is a nonzero square mod p
    a %= p
    if p % 4 == 3: return pow(a, (p + 1) // 4, p)
    q, s = p - 1, 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while leg(z, p) != -1: z += 1
    m, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1: t2 = t2 * t2 % p; i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, b * b % p, t * b * b % p, r * b % p
    return r

def shadow_d4(p):         # (trace, determinant) of Frobenius at p on the 2-dim shadow of the x^4 - 2 field
    det = 1 if p % 4 == 1 else -1                            # the determinant is the character of Q(i)
    if p % 8 != 1: return 0, det
    return (2 if pow(2, (p - 1) // 4, p) == 1 else -2), det  # +2 exactly when 2 is a fourth power mod p

def shadow_q8(p):         # the same for the quaternion field; p >= 5
    if leg(2, p) == 1 and leg(3, p) == 1:                    # Frobenius is +1 or -1
        c = (2 + sqrt_mod(2, p)) * (3 + sqrt_mod(3, p)) % p
        return (2 if leg(c, p) == 1 else -2), 1
    return 0, 1

N = 200000
ps = [p for p in primes_upto(N) if p >= 5]
quad = {"D4": lambda p: leg(-1, p) + leg(2, p) + leg(-2, p),   # the fields' three quadratic subfields
        "Q8": lambda p: leg(2, p) + leg(3, p) + leg(6, p)}
rows = {}
for name, fn in (("D4", shadow_d4), ("Q8", shadow_q8)):
    data = [fn(p) for p in ps]
    k = len(data)
    rows[name] = dict(
        split=tuple(sum(1 for t, _ in data if t == v) / k for v in (2, -2, 0)),
        m2=sum(t * t for t, _ in data) / k, m4=sum(t ** 4 for t, _ in data) / k,
        fusion=all(t * t == 1 + quad[name](p) for (t, _), p in zip(data, ps)),
        det=sum(d for _, d in data) / k, fs=sum(t * t - 2 * d for t, d in data) / k)
a, b = rows["D4"], rows["Q8"]
print(f"\nPart 2. Two real fields, at the {len(ps)} primes 5 <= p < {N}")
print(f"                                                 x^4 - 2 field (D4)   quaternion field (Q8)")
print(f"  Share of primes with trace +2, -2, 0          {a['split'][0]:.3f} {a['split'][1]:.3f} {a['split'][2]:.3f}        {b['split'][0]:.3f} {b['split'][1]:.3f} {b['split'][2]:.3f}")
print(f"  Average trace^2 and trace^4                   {a['m2']:.3f}  {a['m4']:.3f}          {b['m2']:.3f}  {b['m4']:.3f}")
print(f"  Shadow x shadow = the four 1-dim shadows, at every prime:  {a['fusion']}                 {b['fusion']}")
print(f"  Average determinant (the Alt2 shadow)         {a['det']:+.3f}                 {b['det']:+.3f}")
print(f"  Average of trace^2 - 2 det (Frobenius-Schur)  {a['fs']:+.3f}                 {b['fs']:+.3f}")
leib = sum((-1) ** k / (2 * k + 1) for k in range(10 ** 6))
harm = sum(1 / k for k in range(1, 10 ** 6 + 1))
print(f"  L-series of the Alt2 shadow at s = 1:  D4, 1 - 1/3 + 1/5 - ... = {leib:.6f} (pi/4 = {math.pi / 4:.6f});"
      f"  Q8, 1 + 1/2 + 1/3 + ... has no finite sum ({harm:.2f} after a million terms)")

# ---------- The check: factor each field's polynomial mod p ----------
def trim(a):
    while a and a[-1] == 0: a.pop()
    return a
def psub(a, b, p):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)])
def pdivmod(a, b, p):
    a = a[:]
    if len(a) < len(b): return [], trim(a)
    q, inv = [0] * (len(a) - len(b) + 1), pow(b[-1], p - 2, p)
    for k in range(len(a) - len(b), -1, -1):
        c = a[k + len(b) - 1] * inv % p
        q[k] = c
        if c:
            for j, bj in enumerate(b): a[k + j] = (a[k + j] - c * bj) % p
    return trim(q), trim(a[:len(b) - 1])
def pmulmod(a, b, f, p):
    if not a or not b: return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
    return pdivmod(trim(r), f, p)[1]
def ppowmod(a, e, f, p):
    r, a = [1], pdivmod(a, f, p)[1]
    while e:
        if e & 1: r = pmulmod(r, a, f, p)
        a = pmulmod(a, a, f, p); e >>= 1
    return r
def pgcd(a, b, p):
    while b: a, b = b, pdivmod(a, b, p)[1]
    return [x * pow(a[-1], p - 2, p) % p for x in a] if a else a
def factor_degrees(f, p):                                    # degrees of the irreducible factors mod p
    f = trim([c % p for c in f])
    if len(pgcd(f, trim([i * f[i] % p for i in range(1, len(f))]), p)) > 1: return None   # repeated factor
    degs, g, xpk, k = [], f, [0, 1], 0
    while len(g) - 1 >= 2 * (k + 1):
        k += 1
        xpk = ppowmod(xpk, p, f, p)                          # x^(p^k) mod f
        d = pgcd(g, psub(xpk, [0, 1], p), p)
        if len(d) > 1:
            degs += [k] * ((len(d) - 1) // k); g = pdivmod(g, d, p)[0]
    if len(g) > 1: degs.append(len(g) - 1)
    return sorted(degs)

F_D4 = [-2, 0, 0, 0, 1]                                      # x^4 - 2
F_Q8 = [144, 0, -288, 0, 144, 0, -24, 0, 1]                  # x^8 - 24x^6 + 144x^4 - 288x^2 + 144
al = math.sqrt((2 + math.sqrt(2)) * (3 + math.sqrt(3)))
assert abs(sum(c * al ** i for i, c in enumerate(F_Q8))) < 1e-6   # sqrt((2+sqrt2)(3+sqrt3)) is a root
B, bad, skipped, pattern, det_bad = 4000, {"D4": 0, "Q8": 0}, 0, {}, 0
checked = [p for p in ps if p < B]
for p in checked:
    d1, d2 = factor_degrees(F_D4, p), factor_degrees(F_Q8, p)
    if d1 is None or d2 is None: skipped += 1; continue
    det_bad += (d1 == [4] and p % 4 != 1) or (d1 == [1, 1, 2] and p % 4 != 3)   # turns have det +1, flips -1
    t1 = 2 if d1 == [1, 1, 1, 1] else (-2 if d1 == [2, 2] and p % 4 == 1 else 0)
    t2 = {(1,) * 8: 2, (2,) * 4: -2, (4, 4): 0}.get(tuple(d2))
    pattern[tuple(d2)] = pattern.get(tuple(d2), 0) + 1
    bad["D4"] += t1 != shadow_d4(p)[0]
    bad["Q8"] += t2 != shadow_q8(p)[0]
tot = sum(pattern.values())
print(f"\nCheck by factoring each field's polynomial mod p, at the {len(checked)} primes 5 <= p < {B}:")
print(f"  shortcut disagrees with the factorization: D4 field {bad['D4']} times, Q8 field {bad['Q8']} times; primes skipped: {skipped}")
print(f"  x^4 - 2 field, factor patterns that contradict its determinant rule: {det_bad}")
lab = lambda k: f"{k[0]}^{len(k)}" if len(set(k)) == 1 else "+".join(map(str, k))
print("  quaternion field, factor patterns: " + ", ".join(f"{lab(k)} {v / tot:.3f}" for k, v in sorted(pattern.items()))
      + "   (Q8 predicts 1/8, 1/8, 3/4 for 1^8, 2^4, 4^2; D4 would give 1/8, 5/8, 1/4)")
