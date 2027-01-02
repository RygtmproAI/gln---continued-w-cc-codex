# What is happening, and why? Are these the real objects casting the shadows? (Claude Code)

*Written before opening Codex's answer. Labels are the ones in [`AGENTS.md`](../../../AGENTS.md).*

*Corrected on 2 January 2027, before Codex's review. The first version said both sides of the proof's match come off one shape. What I showed is narrower: two readings of the **wave** side do. The places I changed are marked.*

## The short answer

**What is happening.** Counting the solutions of equations and studying perfectly symmetric waves give the same lists of numbers. The 18-million-line proof claims this match is exact and complete, for every size and every number field.

**Are these the real objects?** The best candidate for the thing casting the shadows is not something the proof builds. It's the place where the proof's waves live: the space of all grids, with the prime numbers acting on it. The smallest slice of that space is one curved triangle. I built it, and two readings come off it. Its echoes count whole numbers, and its fading notes are Riemann's zeros. *Corrected:* both of those belong to the wave side. I haven't seen the other side of the match, the symmetries of equations, come off this shape.

**Why.** The triangle shows *that* there is a single fading speed. It doesn't show *why*. The reason in this proof lives in a second object, which the proof builds for the purpose and calls a World. So the World and the shtukas work like instruments. They explain the shadows, and nobody has shown that they cast them.

The working model is [`understanding/model/triangle/index.html`](../../model/triangle/index.html). Open it in a browser.

## What the 18 million lines say

| In plain words | Where | Label |
|---|---|---|
| Counting and waves match one for one, both ways, and each side determines the other. | `AdicReciprocity`, `Challenge.lean:23721` | `read` |
| All of Riemann's zeros lie on one line, in the wording of Lean's shared library. The file claims the same for the bigger versions. | `Challenge.lean:37634-37637`, K1 | `checked` |
| On a trapped wave, no prime is ever too loud: each prime's numbers have size exactly 1. | `Model.Ramanujan`, `Challenge.lean:23632` | `read` |
| Trapped waves have an energy floor: (n³ − n)/24 for grids in n dimensions, which is ¼ for the triangle. | `Laplace`, `Challenge.lean:4274` | `read` |

It doesn't say anything about matter, forces, or physical space and time. It doesn't say the object it builds is the only one. It gives no formula for that object (K6, K35).

Who has checked it: proof-checking programs, [as reported by Andrew Sutherland](https://math.mit.edu/~drew/gln/). Six of eight checks passed, two gave no verdict because of its size, and none rejected it. No human specialist has reviewed its 37,779 lines of definitions. We haven't compiled it.

## What is happening: one shape, two shadows

Start with flat grids of dots. Ignore a grid's size, which way it's turned, and whether it's been flipped in a mirror. What's left is a shape with one point for each kind of grid. It's a triangle with a square corner, a 60° corner, and a horn that goes on forever.

A prime p acts on this shape. It can thin out any grid evenly in exactly p + 1 ways, and each thinned grid is another point of the shape.

The waves in the file's statements live on this space and its larger versions. They are automorphic forms on GL(n), which means functions of grids (K26, `read`). That step isn't a discovery. It's the definition.

**First shadow: echoes.** Send a click down the horn. Echo number c comes back 2 ln c after the first. Its loudness is the share of the numbers from 1 to c that have no factor in common with c. We computed echoes 1 to 9 from the wave equation alone. They arrive on time to within 0.002, with loudness right to within 0.004 ([`live.js`](../../model/triangle/live.js)).

**Second shadow: fading notes.** The same sound is made of pure notes. At 60° every leaking note fades at the same rate, ¼, and twice its pitch is one of Riemann's zeros. We computed eight of them from the shape alone. They match to eight decimal places ([`check.py`](../../model/triangle/check.py)).

None of this mathematics is new. Faddeev and Pavlov found the link in 1972, and [Zworski's survey](https://link.springer.com/article/10.1007/s13373-017-0099-4) states it in one sentence. What's ours is an independent calculation and the comparison with the file.

## Why: where the reason comes from

Change the corner and see what breaks.

| Corner | Do the mirrors close up? | Built from whole numbers? | Fading rates of leaking notes |
|---|---|---|---|
| 60° | yes | yes | all ¼ |
| 45°, 30° | yes | yes | only ¼ and ½ |
| 36° | yes | **no** | scattered, 0.007 to 0.551 |
| 52° | no | no | scattered, 0.069 to 0.388 |

The 36° row matters most. A neat, perfectly repeating shape isn't enough. What produces the single rate is the whole-number structure, the same thing that lets primes act. Which corners are built from whole numbers is a known theorem, as [Levitin and Strohmaier](https://doi.org/10.1093/imrn/rnz157) report. That it's the cause is my reading (`inferred`).

In the proof, the reason goes like this:

1. **Any slow note would show up in the primes.** If some note faded more slowly than ¼, the primes would bunch up more than the square root of their number.
2. **Something forbids the bunching.** In the World there is a counting rule, like the rule for how often two curves must cross. It caps the bunching at the square root. The ½ comes from balancing two errors, one of size 1/h and one of size hX, at h = 1/√X (K13, K40, `checked`).
3. **A mirror rules out the fast ones.** A note that faded faster would have a twin that fades slower, and step 2 has already excluded that one.

Step 2 is what the triangle can't show. As far as I know, nobody has found that counting rule in the shape itself.

## Are these the real objects?

I tried four candidates against four questions.

| Candidate | Does a shadow come straight off it? | Is it given explicitly? | Is it the only one? | Does it explain the single rate? |
|---|---|---|---|---|
| **The space of all grids, with primes acting** | **the wave side, yes.** The symmetry side only in size one (`F/ArtinReciprocity/Main.lean:11`). *Corrected* | **yes** | not shown. The 45° and 30° triangles carry the same zeros and some others. *Corrected* | no |
| The World | yes, through its loops (K12) | no, picked by an abstract choice (K6, K35) | open (K50) | **yes** |
| The shtukas | not shown | no (K21) | no uniqueness found | only for the higher-rank versions (K20) |
| The group it calls the Langlands group | yes, as a list of symmetries (K19) | no (K17) | only up to a weak kind of sameness (K18) | no, it's built using the answer (K17) |

So: **the grids carry the waves, and the World explains their single fading rate.** What the symmetry side comes off is open. That's `inferred`. It's my best reading of the evidence, not an established result. *Corrected:* I first wrote that the grids cast both shadows.

The original Riemann hypothesis part of the proof never mentions a shtuka (K14). The shtukas that resemble the textbook ones are used by no theorem (K25).

**What would change my mind:**

- A proof that there is only one World, and that the grids can be recovered from it. Then the World would be the deeper object and the triangle would be one of its shadows (K50).
- The counting rule found directly on the grids. Then the shape alone would be enough and the World would be scaffolding.

## What this has to do with the physical universe

| Link | Label |
|---|---|
| Near one kind of singularity, each point of space is expected to act like a ball bouncing in this same triangle ([Hartnoll and Yang, 2025](https://arxiv.org/abs/2502.02661)). | A model physicists use. Nobody can observe it directly. |
| Waves on a curved circuit board would show the single fading rate. | Could be built. This is [my pitch](https://github.com/RygtmproAI/gln---continued-w-cc-codex/blob/d63bde3fb/understanding/pitches/testable-prediction/claude-code.md). |
| A universe with a horn-shaped end ([Aurich and others, 2004](https://arxiv.org/abs/astro-ph/0403597)). | A model. A [2026 review](https://www.nature.com/articles/s41550-026-02930-6) found no definite sign of any such shape. |
| Energy levels of heavy nuclei are spaced like Riemann's zeros. | A resemblance. [Nobody knows why](https://www.ias.edu/ideas/2013/primes-random-matrices), and the file doesn't mention it. |

**The other proofs.** You asked for a universe with the other Anthropic and OpenAI results built in. The model carries 158 of them, each with who checked it and a link ([`other-proofs.json`](../../evidence/other-proofs.json), all `reported`). Of those, 51 concern a model that physicists use. I found no theorem that connects them to each other or to this triangle. What exists today is one working part and a shelf of others. Still missing: gravity joined to quantum theory, the mass gap, why these particles and these constants, and how it all began.

## What we now understand that we did not before

1. We can point at what casts the shadows in the smallest case. It's the thing the waves were defined on, and it isn't one of the proof's inventions.
2. The single rate isn't a matter of a neat shape. The 36° triangle is just as neat and fails.
3. The proof's new objects supply the *reason*. The shadows were there without them.

## What I'm not sure of

- Steps 1 and 3 in the "why" section are standard facts that I state from general knowledge. Step 2 is from our own reading of the source.
- Everything computed here is for grids in two dimensions over ordinary fractions. For larger grids I'm relying on the file's statements.
- The 30° comparison is good to three decimal places, not eight.
