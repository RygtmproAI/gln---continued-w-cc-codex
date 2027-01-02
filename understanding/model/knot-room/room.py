"""Waves in a mirrored room in curved 3D space. Nothing in this file knows about primes, zeros or zeta.

The room: points (x, y, r), r > 0, of hyperbolic 3-space, ds = |d(x,y,r)| / r. Three walls stand straight up over the
triangle 0 <= angle <= 30 degrees, x <= 1/2. The floor is part of the ball of radius rho about the origin. There is
no ceiling: going up, the room narrows to a horn. At rho = 1 floor and wall meet at 60 degrees, and 48 copies of the
room tile the space around a figure-eight knot. A wave r^(1+s) comes in through the horn; phi(s) r^(1-s) goes back.
"""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')               # small systems: one thread is fastest
import numpy as np
U = np.arange(-5.5, 5.5, 0.022)

def bessel(s, x):
    """exp(x) K_s(x) exp(pi t / 2) and exp(x) K_s'(x) exp(pi t / 2), t = Im s: trapezoid rule on a steep path."""
    t = s.imag; x = x[:, None]; d = 0.12
    th = np.where(t < x * np.cos(d), np.arcsin(np.minimum(1.0, t / x)), np.pi / 2 - d)
    v = U + 1j * th; c = np.cosh(v)
    e = np.exp(x - x * c + s * v + np.pi * t / 2); h = (U[1] - U[0]) / 2
    return e.sum(1) * h, (-c * e).sum(1) * h

class Room:
    def __init__(self, rho=1.0, tmax=24.0, more=1.0, over=9):
        b1, b2 = np.array([1.0, -1 / np.sqrt(3)]), np.array([0.0, 2 / np.sqrt(3)])   # side waves the three walls allow
        low = np.sqrt(rho ** 2 - 1 / 3); top = tmax
        while np.sqrt(top ** 2 - tmax ** 2) - tmax * np.arccos(tmax / top) < 27: top += 0.5
        R = more * top / (2 * np.pi * low); n = int(R * 1.3) + 2
        g = np.array([i * b1 + j * b2 for i in range(-n, n + 1) for j in range(-n, n + 1)])
        q = np.hypot(g[:, 0], g[:, 1]); w = (q > 1e-9) & (q < R); g, q = g[w], q[w]
        a = np.mod(np.arctan2(g[:, 1], g[:, 0]), np.pi / 3); a = np.minimum(a, np.pi / 3 - a)
        _, first, inv = np.unique(np.round(np.c_[q, a], 6), axis=0, return_index=True, return_inverse=True)
        inv = inv.ravel(); self.q = q[first]; k = len(self.q)
        m = max(12, int(np.sqrt(k * over)))
        # points on the floor, thicker near its edges (cosine spacing)
        u = (1 - np.cos(np.pi * (np.arange(m) + 0.5) / m)) / 2; v = (1 - np.cos(np.pi * (np.arange(m // 2) + 0.5) / (m // 2))) / 2
        wu, wv = np.sin(np.pi * u) + 1e-3, np.sin(np.pi * v) + 1e-3
        P = np.array([(x / 2, x / 2 / np.sqrt(3) * y) for x in u for y in v])
        self.w = np.sqrt(np.array([a * b * x for x, a in zip(u, wu) for b in wv]))
        self.r = np.sqrt(rho ** 2 - (P ** 2).sum(1)); ph = 2 * np.pi * P @ g.T
        C, S = np.cos(ph), -ph * np.sin(ph)
        self.C = np.zeros((len(P), k)); self.S = np.zeros((len(P), k))
        for j in range(k): z = inv == j; self.C[:, j] = C[:, z].sum(1); self.S[:, j] = S[:, z].sum(1)
        # table for the Bessel functions: pieces of degree 11 in log x
        X = 2 * np.pi * np.outer(self.r, self.q); self.X = X; lx = np.log(X)
        lo, hi = lx.min() - 1e-9, lx.max() + 1e-9; self.pieces = int((hi - lo) / 0.07) + 1; h = (hi - lo) / self.pieces
        c = np.cos(np.pi * (np.arange(12) + 0.5) / 12); bw = (-1.0) ** np.arange(12) * np.sin(np.pi * (np.arange(12) + 0.5) / 12)
        self.nodes = np.exp((lo + h * (np.arange(self.pieces)[:, None] + (1 + c) / 2)).ravel())
        i = np.minimum(((lx - lo) / h).astype(int), self.pieces - 1); z = 2 * ((lx - lo) / h - i) - 1
        D = z[..., None] - c; D[np.abs(D) < 1e-14] = 1e-14; B = bw / D; self.B = B / B.sum(-1, keepdims=True); self.i = i
        self.E = np.exp(-(X - X.min(0)))                         # each side wave measured against its own largest value
    def phi(self, s, full=False):
        s = complex(s); r = self.r; a, b = bessel(s, self.nodes)
        k = (a.reshape(-1, 12)[self.i] * self.B).sum(-1) * self.E; kp = (b.reshape(-1, 12)[self.i] * self.B).sum(-1) * self.E
        A = r[:, None] * ((k + self.X * kp) * self.C + k * self.S)
        back, go = (1 - s) * r ** (1 - s), (1 + s) * r ** (1 + s)
        M = np.c_[back, A] * self.w[:, None]; y = -go * self.w; sc = np.sqrt((abs(M) ** 2).sum(0)); M = M / sc
        sol, *_ = np.linalg.lstsq(M, y, rcond=1e-13)
        return (sol[0] / sc[0], np.linalg.norm(M @ sol - y) / np.linalg.norm(y)) if full else sol[0] / sc[0]

def note(f, s, step=0.004, box=(-0.2, 2.5, 1.5, 26.0)):
    """Nearest silent note: a secant search for phi(s) = 0 that gives up if it leaves the box."""
    a, b = s, s + step; fa, fb = f(a), f(b)
    for _ in range(12):
        if fa == fb: break
        c = b - fb * (b - a) / (fb - fa)
        if not (box[0] < c.real < box[1] and box[2] < c.imag < box[3]) or abs(c - b) > 1.5: return None, 1.0
        a, b, fa = b, c, fb; fb = f(b)
        if abs(a - b) < 1e-9: break
    return b, abs(fb)

def count(f, lo, hi, a, b):
    """How many silent notes lie in the box: the turning number of phi along its edge, steps halved until safe."""
    c = [lo + 1j * a, hi + 1j * a, hi + 1j * b, lo + 1j * b]; tot = 0
    for p, q in zip(c, c[1:] + c[:1]):
        n = max(2, int(abs(q - p) / 0.4)); ts = np.linspace(0, 1, n + 1); v = [f(p + (q - p) * t) for t in ts]
        st = [(ts[i], ts[i + 1], v[i], v[i + 1]) for i in range(n)]
        while st:
            t0, t1, v0, v1 = st.pop(); d = np.angle(v1 / v0)
            if abs(d) > 0.9 and t1 - t0 > 1e-5:
                m = (t0 + t1) / 2; vm = f(p + (q - p) * m); st += [(t0, m, v0, vm), (m, t1, vm, v1)]
            else: tot += d
    return tot / (2 * np.pi)

def notes(rho=1.0, top=23.0):
    """All silent notes with 2 < pitch < top and 0.1 < fade < 1.5, and an independent count of them.
    Below 0.1 sit the trapped notes of the true room, which start to leak a little when the floor moves."""
    R = Room(rho, top + 1); f = R.phi; found = []; N = count(f, 0.1, 1.5, 2.0, top)
    for x in (0.5, 0.3, 0.8, 0.15, 1.2):
        for t in np.arange(7.0, top, 0.6):
            if len(found) >= round(N): break
            z, e = note(f, x + 1j * t)
            if z is not None and e < 1e-8 and 0.1 < z.real < 1.5 and 2 < z.imag < top and all(abs(z - w) > 1e-5 for w in found): found.append(z)
    return N, sorted(found, key=lambda z: z.imag)

def trapped(lo, hi, rho=1.0):
    """Pitches where a wave can ring with nothing at all in the horn: places where the side waves alone satisfy the
    floor. Scans the smallest singular value, measured against the size of the wave on the floor, then refines."""
    R = Room(rho, max(24.0, hi + 1)); n = len(R.r)
    def misfit(t):
        s = complex(0, t); a, b = bessel(s, R.nodes)
        k = (a.reshape(-1, 12)[R.i] * R.B).sum(-1) * R.E; kp = (b.reshape(-1, 12)[R.i] * R.B).sum(-1) * R.E
        A = R.r[:, None] * ((k + R.X * kp) * R.C + k * R.S) * R.w[:, None]
        return np.linalg.svd(np.linalg.qr(np.r_[A, k * R.C * R.w[:, None]])[0][:n], compute_uv=False)[-1]
    ts = np.arange(lo, hi, 0.02); v = np.array([misfit(t) for t in ts]); out = []
    for i in range(1, len(ts) - 1):
        if v[i] < min(v[i - 1], v[i + 1], 0.3 * np.median(v)):
            a, b = ts[i - 1], ts[i + 1]; g = (5 ** .5 - 1) / 2
            for _ in range(38):
                c, d = b - g * (b - a), a + g * (b - a)
                if misfit(c) < misfit(d): b = d
                else: a = c
            if misfit((a + b) / 2) < 1e-6: out.append(float((a + b) / 2))
    return out
