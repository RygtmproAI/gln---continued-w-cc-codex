"""Waves on one curved triangle with a horn.

The triangle has a right angle, a corner of `theta` degrees, and a third corner
that runs off to infinity as a narrowing horn. It lives in the curved half plane
(x, y), y > 0, where a step has length sqrt(dx^2 + dy^2) / y:

    0 <= x <= cos(theta),   x^2 + y^2 >= 1.

Its edges are free, like the edge of a drum left unclamped. At theta = 60 it is
half of the basic tile of the modular group.

This file solves the wave equation  u_tt = (Laplacian) u + u/4  on that shape and
nothing else. No prime, no zeta function and no table of zeros is used here. The
comparison with number theory happens in check.py.

A note that sounds like exp(sigma t) has pitch Im(sigma) and fades at the rate
-Re(sigma). Waves that go up the horn never come back. High in the horn a wave
that depends only on height has the form sqrt(y) f(t - ln y), which gives an exact
condition at the cut y = Y.
"""
import numpy as np
from scipy.linalg import eigh, eig


def gll(p):
    """Gauss-Lobatto-Legendre points, weights and derivative matrix on [-1, 1]."""
    L = np.polynomial.legendre.Legendre.basis(p)
    x = np.concatenate(([-1.0], np.sort(L.deriv().roots().real), [1.0]))
    w = 2.0 / (p * (p + 1) * L(x) ** 2)
    D = np.zeros((p + 1, p + 1))
    for i in range(p + 1):
        for j in range(p + 1):
            if i != j:
                D[i, j] = L(x[i]) / (L(x[j]) * (x[i] - x[j]))
    D[0, 0] = -p * (p + 1) / 4
    D[p, p] = p * (p + 1) / 4
    return x, w, D


def line(elements, p):
    """Assembled 1-D grid on [0, 1]: nodes and, per element, (indices, weights, D)."""
    x, w, D = gll(p)
    h = 1.0 / elements
    nodes = np.zeros(elements * p + 1)
    parts = []
    for e in range(elements):
        idx = np.arange(e * p, (e + 1) * p + 1)
        nodes[idx] = h * (e + (x + 1) / 2)
        parts.append((idx, w * h / 2, D * 2 / h))
    return nodes, parts


def matrices(theta, top, ex=2, ez=7, p=9):
    """Stiffness K, lumped mass m and the horn vector q for the triangle cut at y = top."""
    b = np.cos(np.radians(theta))
    X, px = line(ex, p)
    Z, pz = line(ez, p)
    nx, nz = len(X), len(Z)
    n = nx * nz
    K = np.zeros((n, n))
    m = np.zeros(n)
    x = b * X
    y0 = np.sqrt(1 - x ** 2)
    dy0 = -x / y0                                   # d y0 / dx
    ly, lt = np.log(y0), np.log(top)
    for ix, wx, Dx in px:
        for iz, wz, Dz in pz:
            k = len(ix)
            idx = (ix[:, None] * nz + iz[None, :]).ravel()
            zz = Z[iz][None, :]
            y = np.exp((1 - zz) * ly[ix][:, None] + zz * lt)
            yX = y * (1 - zz) * (dy0[ix] / y0[ix])[:, None] * b   # dy/dX
            yZ = y * (lt - ly[ix])[:, None]                        # dy/dZ
            J = b * yZ
            W = (wx[:, None] * wz[None, :] * J).ravel()
            GX = np.kron(Dx, np.eye(k))
            GZ = np.kron(np.eye(k), Dz)
            # du/dx = (u_X - u_Z yX / yZ) / b ,  du/dy = u_Z / yZ
            A = (GX - (yX / yZ).ravel()[:, None] * GZ) / b
            B = (1 / yZ).ravel()[:, None] * GZ
            K[np.ix_(idx, idx)] += A.T @ (W[:, None] * A) + B.T @ (W[:, None] * B)
            m[idx] += W / (y ** 2).ravel()
    q = np.zeros(n)
    for ix, wx, _ in px:
        q[ix * nz + nz - 1] += wx * b
    return K, m, q, b


class Triangle:
    def __init__(self, theta, top=3.2, **grid):
        K, m, q, b = matrices(theta, top, **grid)
        s = 1 / np.sqrt(m)
        lam, V = eigh(s[:, None] * K * s[None, :])
        self.lam = np.maximum(lam, 0)
        self.c = (V.T @ (s * q)) / np.sqrt(top * b)
        self.theta, self.top, self.size = theta, top, len(m)

    def notes(self, kmax=16.0, fastest=0.9, modes=200):
        """All notes with pitch between 0.5 and kmax, as complex numbers sigma.

        Anything fading faster than `fastest` is dropped: a cut horn with a slightly
        imperfect end adds false, very short notes, and a finer grid pushes them away.

        First guess: keep the lowest modes and fold the rest into one constant r.
        With w standing for the signal at the mouth of the horn this is an ordinary
        matrix eigenvalue problem. Each guess is then polished on the full sum.
        """
        mu, c = self.lam[:modes] - 0.25, self.c[:modes]
        r = np.sum(self.c[modes:] ** 2 / (self.lam[modes:] - 0.25))
        n = modes
        A = np.zeros((2 * n + 1, 2 * n + 1))
        A[:n, n:2 * n] = np.eye(n)
        A[n:2 * n, :n] = -np.diag(mu) - np.outer(c, c) / r
        A[n:2 * n, 2 * n] = c / 2 + c * (1 - r / 2) / r
        A[2 * n, :n] = c / r
        A[2 * n, 2 * n] = -(1 - r / 2) / r
        guess = eig(A, right=False)
        guess = guess[(guess.imag > 0.4) & (guess.imag < kmax + 0.3) & (guess.real > -fastest - 0.1)]
        out, moved = [], 0.0
        for g in guess:
            gap = np.abs(g * g + mu)
            near = np.argmin(gap)
            if c[near] ** 2 < 1e-10:
                own = 1j * np.sqrt(mu[near])
                if abs(g - own) < 1e-4:
                    out.append(own)                  # never reaches the horn: a trapped note
                    continue
                near = np.argmin(np.where(c ** 2 < 1e-10, np.inf, gap))
            # Newton on f times (z^2 + mu_near), which removes the closest pole of f
            others = self.c ** 2
            others[near] = 0.0
            z = g
            for _ in range(40):
                d = z * z + self.lam - 0.25
                dn = d[near]
                d[near] = 1.0
                w = others / d
                f = 1 + (z - 0.5) * w.sum()
                df = w.sum() - 2 * z * (z - 0.5) * (w / d).sum()
                step = (dn * f + (z - 0.5) * c[near] ** 2) / (2 * z * f + dn * df + c[near] ** 2)
                z = z - step
                if abs(step) < 1e-12:
                    break
            moved = max(moved, abs(z - g))
            out.append(z)
        self.moved = moved                          # how far polishing shifted any guess
        out = np.array([z for z in out if 0.5 < z.imag < kmax and z.real > -fastest])
        return out[np.argsort(out.imag)]


def board(theta, kmax=16.0, fine=1.0):
    """A triangle with a grid fine enough, and a horn long enough, for pitches up to kmax."""
    b = np.cos(np.radians(theta))
    top = (kmax + 14) * b / np.pi
    p = 9
    ez = int(np.ceil(np.log(top / np.sin(np.radians(theta))) * kmax / (2 * np.pi) * 11 * fine / p)) + 1
    return Triangle(theta, top=top, ex=2, ez=max(ez, 4), p=p)


def reflection(T, k):
    """Strength and phase with which a steady wave of pitch k comes back up the horn.

    A wave sqrt(y) y^(ik) goes down and  R(k) sqrt(y) y^(-ik)  comes back.
    """
    z = 1j * np.asarray(k, float)[:, None]
    N = np.sum(T.c ** 2 / (T.lam - 0.25 + z ** 2), axis=1)
    z = z[:, 0]
    return -T.top ** (2 * z) * (1 - (0.5 + z) * N) / (1 - (0.5 - z) * N)
