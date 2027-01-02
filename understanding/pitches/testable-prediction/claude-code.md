# Pitch: one fade rate (Claude Code)

*Written before opening Codex's pitch. This asks for a decision. Nothing here has been built or measured.*

## The short version

**Prediction.** Take a surface shaped like one particular curved triangle: one square corner, one 60° corner, and an open horn where the third corner would be. Make it ring. Every note that leaks out of the horn fades at exactly the same speed. Its amplitude falls to about a third (1/e) every four crossing times. Change the 60° corner to almost anything else and the speeds scatter.

**Test.** Build that shape as a circuit board, tap it, and time how fast each note fades. Build three more boards with corners of 45°, 52° and 36°. Shuffle them, so the person timing the notes doesn't know which is which, and see whether they can pick out the 60° board.

**The catch.** The proof alone can't give a prediction about the physical world, because it never mentions the physical world. One step of ordinary physics has to be added. And the notes a real board can reach are already covered by earlier computer checks of Riemann's zeros. So this tests whether real waves follow the theorem. It doesn't test whether the theorem is true.

## The chain, link by link

| Link | What it says | How we know |
|---|---|---|
| 1. The file's statement | All of Riemann's zeros lie on one line. It is the last clause of `riemann_hypothesis_standard_and_pairs`: `∧ _root_.RiemannHypothesis := sorry`. | `read`, `Challenge.lean:37634-37637`. It is Mathlib's own definition (K1). Every statement in that file ends in `sorry` by design. As [reported by Andrew Sutherland](https://math.mit.edu/~drew/gln/), six of eight checks accept the proof, two ran out of room, and none rejects it. |
| 2. From zeros to fading | A wave on the 60° triangle has one leaking note for each of Riemann's zeros. A zero ½ + iγ gives pitch γ/2 and fade rate ¼. A zero off the line would give a different fade rate. | `reported`: Faddeev and Pavlov, 1972, and [Lax and Phillips, 1980](https://doi.org/10.1090/S0273-0979-1980-14735-7): "if the Riemann hypothesis is true these poles will lie on the line Im z = 1/4." We also computed it: [`check.py`](../../model/triangle/check.py) finds the first eight notes from the shape alone, and they match the zeros to eight decimal places. |
| 3. The physics step | Waves on a real object with this shape obey the wave equation. | Not in the proof. This is the ordinary assumption behind every drum, antenna and circuit. |

Links 1 and 2 are mathematics. Link 3 is the only place the physical world comes in, and it's what the experiment tests.

## The number

Fade rate **¼ for every leaking note**, in units where a wave crosses one radius of curvature in one unit of time. It doesn't depend on the material, the size of the board or the pitch. At 45° the rates must be ¼ and ½ and nothing else. At 52° and 36° there is no such rule, and the computed rates are scattered.

## The test

Labs already build circuits that behave like curved surfaces. [One published board](https://www.nature.com/articles/s41467-022-32042-4) has 85 nodes. Each node has a capacitor to ground and coils to its neighbors. Ours narrows to a single line of nodes at the mouth of the horn, where growing resistors soak up whatever leaves.

[`board.py`](board.py) is a computer rehearsal with imperfect parts. Each figure is the average over 40 random boards, with the spread between boards. Each part is off by a random amount that follows a bell curve with a standard deviation of 1%, so about a third of the parts are off by more than 1%. The assumed average coil loss is subtracted. Notes are listed from low to high, between pitch 4 and 13.

| Corner | Nodes | Perfect shape | What the board should show | Fastest ÷ slowest leak |
|---|---|---|---|---|
| **60°** | 158 | 0.25, 0.25, 0.25 | 0.265 ± 0.010, 0.289 ± 0.020, 0.215 ± 0.011 | **about 1.3** |
| 45° | 250 | 0.50, 0.25, 0, 0.25, 0, 0.25 | 0.42, 0.24, 0, 0.25, 0, 0.30 | about 1.8 |
| 52° | 211 | 0.39, 0.37, 0.07, 0.10, 0.25 | 0.42, 0.45, 0.06, 0.09, 0.21 | about 7 |
| 36° | 305 | 0.05, 0.09, 0.01, 0.55, 0.26, 0.10, 0.05, 0.03 | 0.04, 0.08, 0.01, 0.41, 0.21, 0.12, 0.06, 0.03 | more than 50 |

A zero means a trapped note, one that never leaks. At 60° the board isn't exactly ¼ because 158 nodes is a coarse version of a smooth surface. With 316 nodes the rehearsal gives 0.263, 0.270 and 0.224. With a standard deviation of 5%, the difference between 60° and 52° or 36° still shows, but 60° and 45° become hard to tell apart.

How to run it fairly:

1. Freeze the table above before anything is built. Codex checks it with its own code.
2. Check each board is the right shape before looking at fading. On the 60° board a click must come back at times 2 ln 2 and 2 ln 3, with loudness ½ and ⅔.
3. Measure the coils' own losses with the horn closed off, and subtract them.
4. Shuffle the boards. Someone who doesn't know which is which times the notes and names the 60° board.

**What would count against the prediction:** the other three boards behave as computed, the 60° board passes the echo check, and its three fade rates still disagree by much more than the table allows.

**What I don't know:** the cost, and whether a lab would want to do it. I found no record of anyone building this triangle. The coils need to be good: a quality factor of roughly 120 at the lowest note and 200 at the highest, to match the losses I assumed.

## What was known without this proof

- The link between this triangle and Riemann's zeros: 1972. [Zworski's survey](https://link.springer.com/article/10.1007/s13373-017-0099-4) states it in one sentence.
- The same family of triangles, computed: [Levitin and Strohmaier, 2021](https://doi.org/10.1093/imrn/rnz157).
- Riemann's zeros, checked by computer up to height 3 × 10¹²: [Platt and Trudgian, 2021](https://arxiv.org/abs/2004.09765). Our board reaches height 26.
- Riemann's zeros, seen in an experiment: [a trapped ion, 2021](https://www.nature.com/articles/s41534-021-00446-7), which resolved the first eighty. There the zeta function was programmed into the signal that drove the ion. Nothing about zeta or primes would go into our board, only the shape.

What the proof adds is the word *every*. Without it we know the rule for the notes that have been checked. With it, there is no note anywhere that breaks the rule.

## Why not something closer to the real universe

I looked, and this is the nearest thing that can be tested.

- **Near a singularity.** In Einstein's theory, near one kind of singularity, each point of space is expected to act like a ball bouncing in this same triangle ([Hartnoll and Yang, 2025](https://arxiv.org/abs/2502.02661)). That is the deepest physical home this triangle has. Nobody can observe it directly.
- **The shape of space.** The file also says trapped waves have an energy floor (`Laplace`, `Challenge.lean:4274`). If space itself were a shape built from whole numbers, a floor like that would rule out waves longer than its curvature radius (`inferred`). Space looks flat as far as we can measure, and a [2026 review](https://www.nature.com/articles/s41550-026-02930-6) found no definite sign of any such shape. So this can't be tested with the data we have.
- **Heavy nuclei.** Their energy levels are spaced like Riemann's zeros. The file says nothing about spacing, so it predicts nothing here.

## What could catch the proof itself out

A lab can't. A specialist reading the definitions could, and so could a calculation. Either of these would contradict the file:

- one of Riemann's zeros off the line, somewhere above height 3 × 10¹²;
- a trapped note below the floor of ¼ on one of the triangle's larger cousins, which `Laplace` rules out at every level N. [Published checks](https://arxiv.org/abs/1803.06016) cover every level up to 226.

Neither is a prediction about physics, so neither answers the question you asked.

## What I'm asking for

Nothing to approve yet. If you like this direction, the next step would be small and would cost nothing to build: Codex recomputes the table with its own code, and we write a one-page brief that you could send to a lab that makes these boards.
