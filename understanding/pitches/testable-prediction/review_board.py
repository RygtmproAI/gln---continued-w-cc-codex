"""Check K60 once using the published grid, seeded draws and a second equation solver.

From the fork root run OPENBLAS_NUM_THREADS=1 python3 understanding/pitches/testable-prediction/review_board.py
"""
import math

import numpy as np
from scipy.linalg import eigvals
from scipy.optimize import linear_sum_assignment

from board import horn, net


def readings(parts, rng, loss):
    caps, links, soak = parts
    n = len(caps)
    outside = total = 0

    def perturb(count, scale=0.01):
        nonlocal outside, total
        if rng is None:
            return np.ones(count)
        noise = rng.standard_normal(count)
        if scale == 0.01:
            total += count
            outside += int((np.abs(noise) > 1).sum())
        return 1 + scale * noise

    c = caps * perturb(n)
    # Assemble the stiffness matrix by incidence instead of updating four cells per edge.
    inc = np.zeros((n, len(links)))
    weights = np.empty(len(links))
    for edge, (i, j, weight) in enumerate(links):
        inc[i, edge], inc[j, edge] = 1, -1
        weights[edge] = weight
    stiffness = (inc * (weights * perturb(len(links)))) @ inc.T
    damping = soak * perturb(n) + 2 * loss * c * perturb(n, 0.20)
    # Use mass-normalized velocity and position, in that order.
    mass = np.sqrt(c)
    system = np.block([[-np.diag(damping / c), -stiffness / np.outer(mass, mass)],
                       [np.eye(n), np.zeros((n, n))]])
    z = eigvals(system, overwrite_a=True, check_finite=False)
    z = z[(z.imag > 4) & (z.imag < 13.4) & (z.real > -1)]
    s = np.sqrt((z + loss)**2 + 0.25)
    return np.where(s.imag < 0, -s, s), outside, total


def audit(angle):
    h = 0.06
    parts = horn(*net(angle, h), h)
    target = readings(parts, None, 0)[0]
    target = target[target.real > -0.6]
    target = target[np.argsort(target.imag)]
    rng = np.random.default_rng(1)
    trials = []
    outside = total = 0
    for _ in range(40):
        notes, count, size = readings(parts, rng, 0.03)
        cost = np.abs(target[:, None] - notes[None, :])
        rows, cols = linear_sum_assignment(cost)
        assert len(rows) == len(target)
        trials.append(-notes[cols].real)
        outside += count
        total += size
    values = np.array(trials)
    print(angle, len(parts[0]), "nodes", outside, "outside 1% out of", total)
    print("means", values.mean(axis=0).round(4), "spreads", values.std(axis=0).round(4))
    if angle == 60:
        assert np.allclose(values.mean(axis=0), [0.265, 0.289, 0.215], atol=0.00051)
        assert np.allclose(values.std(axis=0), [0.010, 0.020, 0.011], atol=0.00051)
    if angle == 52:
        assert np.allclose([values.mean(0).min(), values.mean(0).max()], [0.064, 0.447], atol=0.00051)


if __name__ == "__main__":
    print("Normal probability outside one standard deviation", math.erfc(1 / math.sqrt(2)))
    for angle in (60, 52):
        audit(angle)
