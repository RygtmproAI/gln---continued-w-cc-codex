"""Follow every note as the corner angle changes, and save the result for the page.

    python3 sweep.py          about a minute on four cores; writes notes.json

Each strand is one note followed from angle to angle in steps of a tenth of a degree.
The file keeps every second step. Near 38.8 degrees two notes almost collide and both lines
bend sharply; a finer grid and a longer horn give the same numbers to six decimals. Notes of pitch 14 and above are left out, and so are
notes that fade faster than 0.9 (see waves.py for why).
"""
import json
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from multiprocessing import Pool
import numpy as np
from scipy.optimize import linear_sum_assignment
from waves import board

ANGLES = np.round(np.arange(300, 751) / 10, 1)
EVERY = 2                                     # keep every second angle in the file
STEP = EVERY / 10


def notes(angle):
    return board(float(angle), kmax=14.0).notes(kmax=14.0)


if __name__ == '__main__':
    with Pool(4) as pool:
        found = pool.map(notes, ANGLES, chunksize=4)
    strands, live = [], []
    for n, z in enumerate(found):
        used = set()
        if live and len(z):
            guess = np.array([s[-1][1] if len(s) < 2 else 2 * s[-1][1] - s[-2][1] for s in live])
            gap = np.abs(guess[:, None] - z[None, :])
            keep = []
            for i, j in zip(*linear_sum_assignment(np.minimum(gap, 9))):
                if gap[i, j] < 0.12:
                    live[i].append((n, z[j]))
                    used.add(j)
                    keep.append(live[i])
            live = keep
        for j in range(len(z)):
            if j not in used:
                live.append([(n, z[j])])
                strands.append(live[-1])
    out = []
    for s in strands:
        kept = [(n, v) for n, v in s if n % EVERY == 0]
        if len(kept) > 1:
            out.append({'from': float(ANGLES[kept[0][0]]),
                        'pitch': [round(float(v.imag), 4) for _, v in kept],
                        'fade': [round(abs(float(v.real)), 4) for _, v in kept]})
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'notes.json'), 'w') as f:
        json.dump({'step': STEP, 'strands': out}, f, separators=(',', ':'))
    print(len(out), 'strands, longest', max(len(s['pitch']) for s in out))
    for a in (30, 36, 45, 60):
        now = []
        for s in out:
            i = round((a - s['from']) / STEP)
            if 0 <= i < len(s['pitch']):
                now.append((s['pitch'][i], s['fade'][i]))
        print(a, '  '.join('%.3f/%.3f' % v for v in sorted(now)))
