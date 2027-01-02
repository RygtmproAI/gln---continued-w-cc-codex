"""Could a real circuit board show the effect? A rehearsal with imperfect parts.

The curved triangle becomes a net of nodes. Each node has a capacitor to ground and
inductors to its neighbours. At the mouth of the horn the net narrows to a single line
of nodes, and resistors that grow along that line soak up whatever leaves. Tap such a
board and it rings with a few notes, each fading at its own rate. This file computes
pitch and fade rate for every note, the same two numbers a lab would read off.

Two kinds of trouble are added. Each part is off by a random amount, and the coils
lose some energy of their own, by an amount that also varies from part to part. The
average loss can be measured on the closed board, so it is subtracted.

    python3 board.py 60        one corner angle in degrees (under a minute)

Needs numpy and scipy. This is a calculation, not a measurement.
"""
import sys
import numpy as np
from scipy.linalg import eig
from scipy.spatial import Delaunay


def even(x, y, h):
    """Points along a curve, about h apart in the curved sense, ends included."""
    d = np.hypot(np.diff(x), np.diff(y)) / ((y[1:] + y[:-1]) / 2)
    L = np.concatenate(([0], np.cumsum(d)))
    u = np.linspace(0, L[-1], max(2, round(L[-1] / h)) + 1)
    return np.c_[np.interp(u, L, x), np.interp(u, L, y)]


def layout(theta, h, mouth):
    """Node positions: three even edges, and inner nodes pushed apart until they settle."""
    b, s = np.cos(np.radians(theta)), np.sin(np.radians(theta))
    f = np.linspace(np.radians(theta), np.pi / 2, 2000)
    t = np.linspace(0, 1, 2000)
    arc = even(np.cos(f), np.sin(f), h)
    right = even(np.full(2000, b), s * (mouth / s) ** t, h)
    left = even(np.zeros(2000), mouth ** t, h)
    n = max(2, round(b / (h * mouth)))
    lid = np.c_[np.linspace(0, b, n + 1), np.full(n + 1, mouth)]
    edge = np.vstack([arc, right[1:-1], left[1:-1], lid])
    inner, y, k = [], s, 0
    while y < mouth * np.exp(-0.5 * h):
        y *= np.exp(0.87 * h); k += 1
        x = np.arange(0.5 * (k % 2), b / (h * y), 1) * h * y
        inner += [(v, y) for v in x]
    inner = np.array(inner)
    def keep(q):
        gap = np.hypot(q[:, None, 0] - edge[None, :, 0], q[:, None, 1] - edge[None, :, 1]).min(1) / q[:, 1]
        return q[(gap > 0.55 * h) & (q[:, 0] > 0) & (q[:, 0] < b) & (np.hypot(q[:, 0], q[:, 1]) > 1) & (q[:, 1] < mouth)]
    inner = keep(inner)
    for _ in range(60):
        P = np.vstack([edge, inner])
        T = Delaunay(P).simplices
        E = np.unique(np.sort(np.vstack([T[:, [0, 1]], T[:, [1, 2]], T[:, [0, 2]]]), axis=1), axis=0)
        d = P[E[:, 0]] - P[E[:, 1]]
        ym = (P[E[:, 0], 1] + P[E[:, 1], 1]) / 2
        L = np.hypot(d[:, 0], d[:, 1]) / ym
        push = (np.maximum(1.15 * h - L, 0) / L)[:, None] * d
        F = np.zeros_like(P)
        np.add.at(F, E[:, 0], push); np.add.at(F, E[:, 1], -push)
        inner = keep(inner + 0.2 * F[len(edge):])
    return np.vstack([edge, inner]), b


def net(theta, h):
    """Nodes and links. Returns (capacitances, links, width of the mouth). The last node is the mouth.

    The mouth sits just above the height where only the plainest wave can still get through.
    """
    mouth = 5.1 * np.cos(np.radians(theta))
    P, b = layout(theta, h, mouth)
    tri = Delaunay(P).simplices
    mid = P[tri].mean(axis=1)
    tri = tri[np.hypot(mid[:, 0], mid[:, 1]) > 1]    # drop slivers under the curved edge
    top = np.abs(P[:, 1] - mouth) < 1e-9
    name = np.cumsum(~top) - 1
    m = int((~top).sum())
    name[top] = m                                    # the mouth of the horn is one node
    cap, link = np.zeros(m + 1), {}
    for T in tri:
        p = P[T]
        area = abs((p[1, 0]-p[0, 0])*(p[2, 1]-p[0, 1]) - (p[1, 1]-p[0, 1])*(p[2, 0]-p[0, 0])) / 2
        if area < 1e-12:
            continue
        cap[name[T]] += area / 3 / p[:, 1].mean() ** 2
        for i in range(3):
            u, v, w = p[i], p[(i+1) % 3], p[(i+2) % 3]
            A, B = name[T[i]], name[T[(i+1) % 3]]
            if A != B:
                e = (min(A, B), max(A, B))
                link[e] = link.get(e, 0) + (u - w) @ (v - w) / (4 * area)
    links = [(i, j, w) for (i, j), w in link.items() if w > 0.01]   # weaker parts can be left out
    return cap, links, b / mouth


def horn(cap, links, width, h, length=2.0, strength=20.0):
    """Add the line beyond the mouth. Returns (capacitances, links, conductances to ground)."""
    n = len(cap)
    m = max(2, round(length / h))
    y = np.exp(np.arange(m + 1) * length / m)        # height above the mouth, as a ratio
    cap, links = np.concatenate([cap, np.zeros(m)]), list(links)
    last = n - 1
    for i in range(m):
        links.append((last, n + i, width / (y[i + 1] - y[i])))
        half = width * (1 / y[i] - 1 / y[i + 1]) / 2
        cap[last] += half
        cap[n + i] += half
        last = n + i
    soak = np.zeros(n + m)
    soak[n:] = strength * (np.arange(1, m + 1) / m) ** 2 * cap[n:]
    return cap, links, soak


def ring(cap, links, soak, error=0.0, loss=0.0, rng=None, kmax=13.4):
    """Every note of the board as s, with pitch Im(s) and fade rate -Re(s)."""
    n = len(cap)
    off = lambda m, e: 1 + e * rng.standard_normal(m) if e else np.ones(m)
    C, K = cap * off(n, error), np.zeros((n, n))
    for (i, j, w), e in zip(links, off(len(links), error)):
        w = w * e
        K[i, i] += w; K[j, j] += w; K[i, j] -= w; K[j, i] -= w
    G = soak * off(n, error) + 2 * loss * C * off(n, 0.2 if loss else 0)
    A = np.block([[np.zeros((n, n)), np.eye(n)], [-K / C[:, None], -np.diag(G / C)]])
    z = eig(A, right=False)
    z = z[(z.imag > 4) & (z.imag < kmax) & (z.real > -1)]
    # a board obeys u_tt = (Laplacian) u; this step turns its notes into s, a change under 1%
    s = np.sqrt((z + loss) ** 2 + 0.25)
    s = np.where(s.imag < 0, -s, s)
    return s[np.argsort(s.imag)]


if __name__ == '__main__':
    theta = float(sys.argv[1]) if len(sys.argv) > 1 else 60.0
    rng = np.random.default_rng(1)
    for h in (0.085, 0.06, 0.04):
        cap, links, width = net(theta, h)
        board = horn(cap, links, width, h)
        want = ring(*board)
        want = want[want.real > -0.6]                # the soaked line has notes of its own, all faster
        print('corner %g, %3d nodes, %3d links   pitch/fade: %s' % (
            theta, len(board[0]), len(board[1]), '  '.join('%.2f/%.3f' % (v.imag, -v.real) for v in want)), flush=True)
        if h != 0.06:
            continue
        for error in (0.01, 0.05):
            runs = [ring(*board, error=error, loss=0.03, rng=rng) for _ in range(40)]
            got = np.array([[g[np.argmin(np.abs(g - v))] for v in want] for g in runs])
            print('     40 boards, parts off by a standard deviation of %d%%:     ' % (100 * error), '  '.join('%.2f/%.3f±%.3f' % (
                got[:, i].imag.mean(), -got[:, i].real.mean(), got[:, i].real.std()) for i in range(len(want))), flush=True)
