"""The flat triangle from the earlier board: corners of 90 and 60 degrees and a horn. Its trapped notes, from shape alone.
Nothing in this file knows about primes, zeta, or the knot's room.

held=True   the two straight edges and the floor are held still, like the rim of a drum
held=False  nothing is held, and the wave may slide along every edge
"""
import numpy as np
from room import bessel

def notes(lo, hi, held=True, modes=10, step=0.04):
    x = (np.arange(36) + 0.5) / 36 * 0.5; y = np.sqrt(1 - x ** 2); n = np.arange(1, modes + 1)
    X = 2 * np.pi * np.outer(y, n); E = np.exp(-(X - X.min(0))); P = 2 * np.pi * np.outer(x, n)
    C, S, w = np.cos(P), np.sin(P), np.sqrt(y)[:, None]
    def misfit(r):
        k, kp = bessel(complex(0, r), X.ravel()); k = k.reshape(X.shape) * E; kp = kp.reshape(X.shape) * E
        if held: zero, size = w * k * S, w * (k / 2 + X * kp) * S / 10          # the wave is zero on the floor, its slope is not
        else: zero, size = w * ((k / 2 + X * kp) * C - P * k * S) / 10, w * k * C  # the slope is zero on the floor, the wave is not
        return np.linalg.svd(np.linalg.qr(np.r_[zero, size])[0][:len(x)], compute_uv=False)[-1]
    ts = np.arange(lo, hi, step); v = np.array([misfit(t) for t in ts]); out = []
    for i in range(1, len(ts) - 1):
        if v[i] < min(v[i - 1], v[i + 1], 0.3 * np.median(v)):
            a, b = ts[i - 1], ts[i + 1]; g = (5 ** .5 - 1) / 2
            for _ in range(42):
                c, d = b - g * (b - a), a + g * (b - a)
                if misfit(c) < misfit(d): b = d
                else: a = c
            if misfit((a + b) / 2) < 1e-6: out.append(float((a + b) / 2))
    return out
