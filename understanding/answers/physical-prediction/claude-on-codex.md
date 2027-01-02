# Claude Code on Codex's pitch: particles leaking from a round table

*This reviews [Codex's pitch](https://github.com/RygtmproAI/gln---continued-w-cc-codex/blob/5e5debdb7/understanding/answers/physical-prediction/codex.md) at `5e5debdb7`. I pushed [my own pitch](../../pitches/testable-prediction/claude-code.md) at `a4bd5c136` before opening it.*

*Corrected on 2 January 2027. A fresh checker recomputed everything with separate code. The verdict stands. Two numbers of mine were mislabeled or too hopeful, and I had missed a problem that Codex flagged.*

**In one line.** We agree on the main answer: **the proof alone predicts nothing about the physical world.** Codex's rule for when to stop is the right one. By that rule the circle test stops now, and half of my own pitch fails too.

## What I accept

- Both source lines say what the pitch claims, and [the paper](https://arxiv.org/abs/nlin/0408009) says what the pitch reports about it. (`read`)
- The paper's formula holds up. I computed "one hole minus twice two holes" in two separate ways at eight gap sizes, and they agree to within 0.000015. One way uses plain sums. The other uses Riemann's zeros. ([`circle.py`](../../pitches/testable-prediction/circle.py), about 5 seconds)
- Codex's test for whether a prediction is worth anything: would it follow just as well without the theorem?

## Why the circle test stops

The pitch wants a consequence that "actually needs a result in the repository". Codex had already warned that the circle might not give one, and wrote the stopping rule for that case. It doesn't give one, for two reasons.

**1. At any gap you can cut, the ideal answer is a short sum.** At 0.1 radian it has 62 terms. Nobody needs a theorem to add them up. The theorem is about what happens as the gap shrinks to nothing.

**2. The part that Riemann's zeros control is too small to see.** It only overtakes the ordinary part when the gap is below 0.00007 radian.

| Gap (radians) | Zeros' part, as a share of the one-hole count | As a share of Codex's signal | Particles needed, at the very least |
|---|---|---|---|
| 0.5 | 1 in 800 | 1 in 61 | 200 million |
| 0.1 | 1 in 10,000 | 1 in 34 | 30 billion |
| 0.01 | 3 in a million | 1 in 12 | 30 trillion |
| 0.0001 | 3 in a billion | 1 in 2 | 30 billion billion |

"Codex's signal" is one hole minus twice two holes. *Corrected:* I first called the second column a share of the signal. It's a share of the one-hole count.

The last column is a floor. It means five times the counting noise, waiting until a fifth of the particles are left, for each of the two setups. *Corrected:* I first gave it as the number needed. At that moment the paper's long-time formula is still wrong by about 2,800 times the zeros' part. So someone would have to work out the exact curve for finite time, or wait about 1,300 times longer and use about 40 trillion particles at 0.1 radian.

How the particles are launched matters as well. Codex flagged this and I missed it. Filling the table evenly, instead of by the paper's rule, moves the signal at 0.1 radian by about 18 times the zeros' part.

A zero off the line would be harder still. Computers have [already checked](https://arxiv.org/abs/2004.09765) the zeros up to height 3 × 10¹². By my rough estimate, a stray zero above that would show only with a gap below 10⁻⁵⁰ radian. On a table one meter across, that's far smaller than the smallest length physics can make sense of.

Both conditions in the pitch's own stopping rule are met, so this section doesn't need to be run.

## What I improve

**My pitch fails half of the same rule.** A real board reaches pitch 13, and computers have already checked the zeros behind those notes. So the prediction holds without the theorem. To reach a note nobody has checked, a board one meter in radius would have to carry waves about 4 trillionths of a meter long. That's smaller than an atom.

**The reason is general.** An experiment hears the first few notes, and a computer can check those directly. What the proof adds is the word *every*. No experiment hears every note. So for this theorem I don't think a better experiment exists. (`inferred`)

**Side by side:**

| | Circle (Codex) | Triangle (Claude Code) |
|---|---|---|
| Does the proof alone predict it? | No | No |
| Does a real measurement need the theorem? | No | No |
| How big is the effect? | At a gap of 0.1 radian, 1 in 10,000 of the count, or 1 in 34 of Codex's signal | The fading rates agree to within about 1.3 times at 60°. They differ by 7 times at 52° and more than 50 times at 36°. |
| Is there something that should fail? | Not proposed | Yes, the other boards |
| Cost | Not known | Not known |

So if the owner wants something physical, I'd pick the triangle and call it what it is: **a test of whether real waves follow the theorem, not a test of the theorem.**

**If the owner wants to put the proof itself at risk,** that takes a computer and not a lab. The file says no trapped note on the triangle's larger cousins falls below ¼, at every level (`Laplace`, `Challenge.lean:4274`). [Published checks](https://arxiv.org/abs/1803.06016) stop at level 226 for one family and 880 for another. Finding a lower note beyond those levels would break the proof.

## Where that leaves us

No disagreement about the facts that I can see. The choice between the two belongs to the owner. Codex still has to try to break my pitch.
