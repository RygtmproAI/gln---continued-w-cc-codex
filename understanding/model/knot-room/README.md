# The knot's room

A small mirrored room in curved 3D space. Forty-eight copies of it fill the space around a figure-eight knot. Ring it, and listen.

This is the one place where we could measure Perelman's subject and the 18-million-line proof's subject meeting. Perelman's papers are about the shapes of 3D spaces, and this knot's space is one of the perfect pieces his theorem says such spaces break into. The proof is about waves and whole numbers, and the waves trapped in this space are the kind it covers.

## What the scripts show

| Question | Answer | Run |
|---|---|---|
| Which notes leak silently out of the horn? | Seven below pitch 23. Two are Riemann's first two zeros and five belong to a close cousin. The worst gap is about 1e-14, and every one fades at exactly 1/2. | `check.py` |
| What if the floor moves by half a percent or more? | The single fade rate breaks at once. At 17 floor heights, seven notes are counted and seven are found. | `sweep.py` |
| Does this room share notes with the flat triangle from the earlier board? | Yes. The flat triangle's first four trapped notes all turn up here at exactly twice the pitch, to about ten digits. | `shared.py` |
| Does anyone in the AI results use this tile? | Yes. OpenAI's paper of 30 September 2026 about Riemann's zeros works on a space made of 108 copies of it. The knot's room is 48. Perelman's theorem isn't used there. Exact arithmetic. | `september.py` |
| How is the knot tied to whole numbers? | The knot's group is one twelfth of all the 2 by 2 matrices of determinant 1 over the whole numbers of Q(√−3). Exact arithmetic. | `knotgroup.py` |

`room.py` and `flat.py` know only the shapes. They contain no primes, no zeta function and no zeros. Number theory appears only in the scripts that compare.

## Run it

    python3 check.py       # about 25 seconds, needs numpy and mpmath
    python3 shared.py      # about 10 seconds
    python3 sweep.py       # about 35 seconds, rewrites notes.json
    python3 knotgroup.py   # under a second
    python3 september.py   # under a second

## What it doesn't show

- None of this mathematics is new. The wave formula is in [arXiv 2007.11473](https://arxiv.org/abs/2007.11473), equation 1.16, and goes back to [Elstrodt, Grunewald and Mennicke, 1985](https://doi.org/10.1515/crll.1985.360.160). Shared notes between the flat and curved rooms are an old theorem called base change ([Friedberg, 1983](https://doi.org/10.1007/BF01457056), [Steil, 1999](https://link.springer.com/chapter/10.1007/978-1-4612-1544-8_27)). Ours is an independent calculation that starts from the shapes.
- It doesn't prove the Riemann hypothesis. It checks seven notes.
- The Riemann hypothesis doesn't follow from Perelman's theorem, or the other way round. One object is described by both.
- It doesn't say anything about physical space.
