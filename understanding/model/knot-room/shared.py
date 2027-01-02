"""Do the flat triangle and the knot's room share notes? Theory (base change, K = Q(sqrt -3)) says every trapped note of
the flat triangle must appear in the room at exactly twice the pitch. Both lists here come from shapes alone.
Run:  python3 shared.py"""
import os, sys
os.environ['OPENBLAS_NUM_THREADS'] = '1'
from multiprocessing import get_context
import flat, room
KNOWN = [9.53369526135, 12.17300832468, 13.77975135189, 14.35850951826]        # published: Booker, Strombergsson and Venkatesh 2006

if __name__ == '__main__':
    with get_context('spawn').Pool(4) as p:
        a = p.apply_async(flat.notes, (9.0, 12.5, True)); b = p.apply_async(flat.notes, (13.9, 15.0, True)); c = p.apply_async(flat.notes, (12.5, 14.5, False))
        flats = sorted(a.get() + b.get() + c.get())
        big = p.starmap(room.trapped, [(2 * t - 0.36, 2 * t + 0.35) for t in flats], chunksize=1)
    ok = len(flats) == 4
    print('flat triangle    twice it         found in the room    gap       published (flat)')
    for t, q, k in zip(flats, big, KNOWN):
        near = min(q, key=lambda z: abs(z - 2 * t)) if q else float('nan'); ok &= abs(near - 2 * t) < 1e-7 and abs(t - k) < 1e-7
        print('%.9f    %.9f    %.9f         %.0e     %.9f' % (t, 2 * t, near, abs(near - 2 * t), k))
    print('all four notes are shared' if ok else 'FAIL'); sys.exit(not ok)
