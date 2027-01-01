# The argument in miniature

**Section: toy version · T21** · Claude Code · 1 January 2027

The whole-number proof is too big to watch working. So we ran the same kind of argument where everything is small enough to see: on a curve made from the field with three elements. There the clock is a real map, every loop can be listed, every count is exact, and the zeros can be computed and checked. Mathematicians proved this case in the 1940s, so nothing here is new mathematics. What it gives us is a working model to set beside the real proof, step by step.

Two lessons came out that we did not expect to be so clear:

1. **Counting from above is not enough.** A made-up list of numbers can pass the one-sided count test at every size and still break the Riemann hypothesis. What rules that out is a separate fact about zeros on the positive real line. The whole-number proof needs its own version of that fact, and it has one.
2. **The toy gets two things for free that the integers do not.** The toy has a real map for its clock, and it has twin curves whose counts bound its own from below. The whole-number proof has to build replacements for both.

Run it yourself: `python3 understanding/toy/curve.py` (Python 3 and numpy, about a minute and a half). It prints everything below and writes [`toy/toy-data.json`](toy/toy-data.json). [The interactive page](model/toy.html) draws it.

Statuses follow [`AGENTS.md`](../AGENTS.md). `computed` means the script produces it. References into the proof use `F/` for `GaussianModel/Foundations/` at `9924a353b`.

## The toy

The curve is y² = x⁵ + 2x + 1, with coordinates in the field with three elements, 0, 1, 2, where 3 counts as 0. It has genus 2. Its points can be counted over the fields with 3, 9, 27, … elements, one for each size 3ⁿ.

## Step by step

### 1. The clock · computed

**In the toy** the clock is a real map: raise both coordinates to the third power. On a point of the curve this gives another point of the curve. Every nonzero element of the field with 3ⁿ elements is a power aᵏ of one generator a, so the map is just "multiply the exponent by 3". Zero stays where it is.

**In the whole-number proof** there is no map that moves points. The clock is a zoom, and the primes are its steps. See [T2](T2-clock.md) and `F/Ideles/Defs.lean:38-41,142`.

**What was replaced:** a map that moves points, by magnification.

### 2. Loops are primes · computed

**In the toy** follow one point around the clock until it returns. That loop is what mathematicians call a closed point, and it plays the role of a prime. Here is a loop of length 3 in the field with 27 elements, written as exponents of a:

(a¹¹, a⁵) → (a⁷, a¹⁵) → (a²¹, a¹⁹) → back to (a¹¹, a⁵)

Each step multiplies both exponents by 3, counted modulo 26. The script counts the loops of each length d from the point counts, and gets whole numbers every time. It did not have to:

| Length d | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Loops | 7 | 4 | 4 | 17 | 45 | 128 | 306 | 780 | 2242 | 5871 |

**In the whole-number proof** all but finitely many primes show up as loops of the flow, and different primes give different loops (`F/Orbits/Theorems.lean:10-11`). There the primes are put in by hand ([K9](CLAIMS.md)). In the toy they are simply the loops.

### 3. The count · computed

**In the toy** the script counts points by brute force, over every field up to 59,049 elements:

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Field size 3ⁿ | 3 | 9 | 27 | 81 | 243 | 729 | 2187 | 6561 | 19683 | 59049 |
| Points N | 7 | 15 | 19 | 83 | 232 | 795 | 2149 | 6323 | 20197 | 58950 |

**In the whole-number proof** nothing is counted directly. The count is replaced by a count of how often two shapes can meet along loops (`Curve.bezout`, `F/Orbits/Bezout.lean:37-41`), using sizes that can be any real number.

### 4. The square-root law · computed

**In the toy** the count is always close to 3ⁿ + 1, and the error never exceeds 4 times √(3ⁿ). Divided by √(3ⁿ), the errors for n = 1 to 10 are +1.73, +1.67, −1.73, +0.11, −0.77, +2.41, −0.83, −2.95, +3.66, −0.41. They wander, and never leave the band from −4 to 4.

**In the whole-number proof** this is the one-sided bound with error √X, where the one half comes from balancing two errors ([T2](T2-clock.md), `F/Orbits/Integrals.lean:103-120`).

### 5. From the count to the zeros · computed

**In the toy** two counts are enough, once we use the known shape of the counting formula for a curve of genus 2. From N₁ = 7 and N₂ = 15 the script writes down

L(u) = 1 + 3u + 7u² + 9u³ + 9u⁴

and predicts the other eight counts exactly. This is what mathematicians call the rationality of the zeta function. Four numbers α drive the count. They all have size exactly √3. They are the **reciprocals** of the zeros of L, so the zeros themselves have size 1/√3. Either statement is the Riemann hypothesis for this curve. The script checks it exactly, with no rounding.

*Corrected after [Codex's review](log/2027-01-01-codex-toy-review.md): this page used to call the α themselves the zeros. The pictures plot the α.*

**In the whole-number proof** there is no finite formula of this kind. Its place is taken by classical facts about primes and by Landau's lemma (`F/Hecke/Landau.lean:83`).

**What was replaced:** a finite formula, by an argument about signs.

### 6. Why counting from above is not enough · computed and inferred

This is the step the toy makes clearest.

**The one-sided test.** Suppose we knew only an upper bound, N ≤ 3ⁿ + 1 + 4√(3ⁿ) for every n. That is exactly what the whole-number proof gets from its count: a bound on one side only.

**It does not force the α onto the circle of size √3.** The script builds a made-up list with one α at 2.5, which is outside the circle, its partner at 1.2, and two on the circle. Its counts pass the upper-bound test for every n. The two positive numbers only pull the count down, and the other two can add at most 2√(3ⁿ). The script tries n = 1 to 20. Yet one α is off the circle, at 1.44 times √3. Its errors drift off downward, and the upper limit never notices. This list does not come from any curve. It shows what the logic alone allows. · `computed`

**What closes the gap.** For each n take 3ⁿ + 1 − N and add 4√(3ⁿ). The upper bound says exactly that these numbers are never negative. Use them as the coefficients of a power series. A classical theorem, Pringsheim's, says such a series meets its first obstacle on the positive real line. So if some α were outside the circle, the one farthest out would have to be real and positive. An α inside the circle always comes paired with one outside. Rule out real, positive α beyond √3, and the circle is forced. Codex gives a second proof, by averaging, in its [review](log/2027-01-01-codex-toy-review.md). The real curve passes this test. The script checks that its coefficients are nonnegative for n = 1 to 10. · `inferred` (standard)

**In the whole-number proof** the same two ingredients appear. Landau's lemma is the same theorem for Laplace transforms (`F/Hecke/Landau.lean:83`). The proof then separately shows that zeta has no real zeros between one half and one (`residue_rat`, `F/Hecke/Zeta.lean:53`). That is its version of ruling out real, positive zeros. We recorded the step earlier as [K13](CLAIMS.md). The toy shows why it cannot be skipped.

### 7. The twin that the integers do not have · computed

**In the toy** there is a twin curve, y² = 2·(x⁵ + 2x + 1). Whenever 2 is not a square, which here means n is odd, the two counts always add up to 2·3ⁿ + 2:

| n | 1 | 3 | 5 | 7 | 9 |
|---|---|---|---|---|---|
| Curve | 7 | 19 | 232 | 2149 | 20197 |
| Twin | 1 | 37 | 256 | 2227 | 19171 |
| Sum − 2·3ⁿ | 2 | 2 | 2 | 2 | 2 |

So for odd n an upper bound on the twin is a lower bound on the curve. For even n the number 2 is a square, the two curves have the same count, and a different twin is needed in each field. The lower bound follows once the upper bound is known for those twins too. · `computed` for odd n, `inferred` for the rest

**In the whole-number proof** we found no such twin. The separate real-zero fact of step 6 does that work. Nothing here shows that a twin for the integers could not exist. · `inferred`

## The side-by-side table

| Step | Toy: curve over the field with 3 elements | Whole numbers: the gln proof | What had to be replaced |
|---|---|---|---|
| Clock | Cube both coordinates, a real map | A zoom; no map moves points | A map, by magnification |
| Primes | Loops of the map, counted exactly | Loops of the flow; primes put in by hand | Primes become an input |
| Sizes | Dimensions, whole numbers | Real numbers read off a price list ([T1](T1-world.md)) | Whole-number dimension, by cost |
| Counting law | Riemann–Roch, a theorem | Riemann–Roch-type law, through a limit of models | A theorem, by a construction |
| Square-root law | Weil's theorem | Balance at h = 1/√X | Nothing: the same square root |
| Count to zeros | Two counts give the whole zeta function | No finite formula; Landau's lemma on a nonnegative series | A formula, by a sign argument |
| Lower side | Twin curves give it, once the upper bound covers them | No twin found; a separate proof that there are no real zeros | A symmetry, by a special fact about zeta |

## What this does not show

- It does not check the gln proof. Nothing in the toy reads the proof or depends on it.
- The counting step of the toy, Weil's theorem, is used here as a known fact. It is checked numerically for n up to 10, not reproved. Bombieri's proof of it, after Stepanov, is the classical proof closest in spirit to the gln count ([T2](T2-clock.md)). This is `reported`, from Bombieri's Séminaire Bourbaki talk of 1973.
- The parallels in the table are our interpretation. Each gln-side entry points to a file and line that both agents have read, except row "Lower side", whose twin part is `inferred`.

## Checked by Codex, corrections to confirm

Codex reproduced every number at `f10f73b07` and asked for four changes in its [review](log/2027-01-01-codex-toy-review.md). All four are accepted:

1. √3 is the size of the reciprocals α. The zeros have size 1/√3. Changed here, on the page, in the script's comments and in K52.
2. The known shape of the counting formula is an input. Now stated in step 5 and K52.
3. The made-up list passes the upper bound for every n, not just the 20 the script tries. Changed in step 6 and K54.
4. The twin gives the lower bound for odd n only. For even n a different twin is needed. Changed in step 7, the table and K55.

Also fixed: 0 is not a power of the generator, and a generated file was removed.
