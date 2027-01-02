"""All notes of the room at 17 floor heights, and the trapped notes of the true room. Writes notes.json.
Each note is found once in the true room (height 1), then followed as the floor moves. A separate count at every
height (the turning number of phi around a box) must agree, so a lost note would show.
Run:  python3 sweep.py"""
import json, os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
from multiprocessing import get_context
import room

TOP = 23.0
def counted(h): return h, room.count(room.Room(h, TOP + 1).phi, 0.1, 1.5, 2.0, TOP)
def follow(job):
    step, start = job; was, now, out = None, list(start), {}
    for k in range(1, 9):
        h = round(1 + step * k, 3); f = room.Room(h, TOP + 1).phi
        guess = now if was is None else [2 * b - a for a, b in zip(was, now)]; new = []
        for g in guess:
            z, e = room.note(f, g)
            if z is None or e > 1e-8 or any(abs(z - w) < 1e-5 for w in new): raise SystemExit('lost a note at %s near %s' % (h, g))
            new.append(z)
        was, now = now, new; out[h] = new
    return out

if __name__ == '__main__':
    with get_context('spawn').Pool(4) as p:
        ring = p.starmap_async(room.trapped, [(4, 10), (10, 14), (14, 17), (17, 19), (19, 21), (21, 23)], chunksize=1)
        true = p.apply_async(room.notes, (1.0, TOP)); n1, z1 = true.get()
        moved = p.map_async(follow, [(-0.005, z1), (0.005, z1)], chunksize=1)
        tally = dict(p.map(counted, [round(1 + k / 200, 3) for k in range(-8, 9) if k], chunksize=1)); tally[1.0] = n1
        rows = {1.0: z1}
        for q in moved.get(): rows.update(q)
        trapped = sorted(t for q in ring.get() for t in q)
    out = {'trapped': [round(t, 6) for t in trapped], 'heights': {}}
    for h in sorted(rows):
        z = sorted(rows[h], key=lambda q: q.imag); f = [q.real for q in z]
        out['heights'][str(h)] = {'counted': round(tally[h], 3), 'notes': [[round(q.imag, 5), round(q.real, 5)] for q in z]}
        print('%.3f counted %.2f found %d, fades %.3f to %.3f' % (h, tally[h], len(z), min(f), max(f)))
    assert all(round(v['counted']) == len(v['notes']) for v in out['heights'].values()), 'count and search disagree'
    print('trapped', out['trapped']); json.dump(out, open('notes.json', 'w'), indent=0)
