# Can the shadows identify the object?

**Section 1 · T15 and T19** · Codex · 1 January 2027

Imagine two recordings of the same clock. One starts an hour later. Even if you know the exact distance between every pair of readings, the two recordings can look identical. If those are the only two candidates, one known reading at a named time tells them apart.

There is a second way to tell them apart in this mathematics. Pick one prime. Keep the **full local reading** at that prime and make it more precise. When the setting and the measuring rule are fixed, those readings can determine a whole piece. Whether the original “shadows” give us those readings is still open.

## What exactly did we try to recover?

Here a **World** is the mathematical setting that defines which pieces exist, their sizes and their distances. A **code** assigns a piece `A(z)` to each clock label `z`. A “shadow” in this test means a specified selection of information about those pieces. We tried two selections. Neither is a physical shadow.

| What you keep | What it tells you | Limit |
|---|---|---|
| Each piece’s rank and every pairwise distance | The relative geometry | Real shifts of the clock remain indistinguishable. |
| One actual piece at one named label | Which real shift fits, given the original code | Other changes to the code could agree at that label. |
| One full local reading of each of two known pieces | A finite test if their separation is large enough | Equality gives an error bound when both heights are bounded. |
| Full local readings at one prime, with depths tending to infinity | At most one possible piece in this World | The data must also be realizable. |
| Those same readings at a dense set of known clock labels | The entire function `A`, if such a continuous code exists | The World and the rule for measuring must already be fixed. |

**read** · The new arguments are in [Reconstruction.lean](lean/Reconstruction.lean). The source references below use `F/` for `GaussianModel/Foundations/` at `9924a353b`.

## Test 1 · Can two different answers look exactly alike?

**read** · Start with any code `c`. Make another by putting `Aᵣ(z) = A(real(r) * z)`. We only move the origin of the clock. Every label still exists. Multiplication by this fixed element is a bijection, so the collection of unlabelled pieces is unchanged.

- `F/Defs/Code.lean:25–39` requires `A : Z → L.Sub Unit`, `uniformContinuous`, `ht_le`, `congruent` and `exists_ne`, and separately defines `Lipschitz` and `Faithful`. [The construction](lean/Reconstruction.lean#L24-L61) checks all these requirements for the shift, preserving the last two properties whenever the original has them. The height constant scales by `Z.exp u`. The Lipschitz constant scales by its reciprocal.
- `F/CodesAndCurves/Translation.lean:133–136` gives `rk_eq` and `dist (c.A (z * u)) (c.A (z' * u)) = dist (c.A z) (c.A z')`. `F/Flow/Defs.lean:16–21` gives `real_comm`, so the same holds for a real shift on the left. See [same_geometry](lean/Reconstruction.lean#L64-L68).
- Yet two different real shifts disagree at **every** fixed label. `F/CodesAndCurves/Translation.lean:174` gives `c.A z = c.A z' → Z.pos z = Z.pos z'` in curried form. `F/Flow/Defs.lean:16–21` gives `pos_mul` and `pos_real`. Equality would imply `r + pos(z) = s + pos(z)`, hence `r = s`. See [anchor](lean/Reconstruction.lean#L71-L78).

**inferred** · `F/Theta/Main.lean:33–36` asks for `Z.Lie ∧ A.Lipschitz ∧ A.Faithful ∧ ∀ u, q.map u = 1 → u ∈ U K N`. Keeping the same `q` and level, every real shift meets that specification. So the specification cannot single out one literal labelled function. If shifting the origin counts as the same object, this example gives only **one** equivalence class. It leaves uniqueness up to equivalence open. We have not shown that the internal construction itself outputs every shift.

## Test 2 · What stronger observation is enough?

Choose a World, a way to reduce pieces, a family of prime divisors `D` and **one** index `p`. Keep these identical when comparing candidates. A reading at positive depth `t` is the whole reduced piece

`viewAt D p t X = red (t • D.div p) X`.

This is an object that lives in a specified target. Substituting a count, a rank, or a statement that two readings are close would require a separate argument. The symbol `t` here describes precision. It has no relation to physical time.

**read** · `F/Defs/Code.lean:19–23` normalizes `ddeg (div p) = 1`. `F/Sheaves/Reduction/Primes.lean:9` gives `PosDiv (t • π.div p)` at positive depth. `F/Sheaves/Reduction/Defs.lean:51–58` gives `distAt V X Y = dist (red V X) (red V Y)` and `distAt V X Y ≤ dist X Y`. The key bound for two pieces of the special kind called bundles comes from `F/Sheaves/Reduction/Length.lean:170–173`,

> `ddeg V * (dist X Y - distAt V X Y) ≤ 2 * ht X + 2 * ht Y`.

**read** · If each bundle has height at most H, let d be their true distance and dₜ the distance between their two reduced pieces. [The bound and pair test](lean/Reconstruction.lean#L89-L102) give

**dₜ ≤ d ≤ dₜ + 4H/t.**

Height is a measure of arithmetic complexity here. A common height limit lets us put a number on the uncertainty.

| Example with H = 3 and matching readings | Largest possible distance allowed by this bound |
|---|---|
| Depth 12 | 1 |
| Depth 120 | 0.1 |
| Depth 1,200 | 0.01 |

For example, if two known candidates are 0.2 apart, a depth of 120 must distinguish them. At distance exactly 0.1 this particular estimate is inconclusive. These are illustrative numbers, with no claim that we measured such a pair in the source.

### What if we do not know the heights?

**read** · For any two pieces, their local distance tends to their true distance. Approximate each piece by a bundle first, then choose the depth. Reducing a piece cannot increase an approximation error. The two approximations can be made arbitrarily good, so the limiting distance is exact. This argument gives no general numerical rate for arbitrary pieces.

- `F/Defs/TensorSubobjectAxioms.lean:51` gives `Dense {X : L.Sub ι | Bdl X}` and `F/LinearAlgebra/Homomorphisms.lean:156` gives `dist (φ X) (φ Y) ≤ dist X Y`. See [recover_distance and distinguish](lean/Reconstruction.lean#L106-L134).
- If two candidates always give exactly the same local readings on any sequence of depths tending to infinity, their distance is zero. Hence they coincide. In particular, **one clock label at one prime** suffices for the shift problem if we can see that label at those depths. See [anchor_from_views](lean/Reconstruction.lean#L138-L146).
- Apply this argument at every sampled label. If those labels come arbitrarily close to every possible label, continuity gives equality elsewhere. [recover_code](lean/Reconstruction.lean#L149-L155) concludes `c.A = c'.A`. It does not recover their prime-divisor fields.

### Can we recover a piece even if we were never given a candidate?

**read** · [finite_prefix_iff](lean/Reconstruction.lean#L160-L189) gives an existence test for bundles. Take exact observations at positive depths tending to infinity. Fix one height limit H for the entire list. The following are equivalent.

1. Exactly one bundle of height at most H gives the whole list.
2. For every N, some bundle of height at most H fits the readings numbered 0 through N.

The second condition allows a different fit each time. Choose one fit for each prefix. Any two sufficiently late fits agree on a deep reading, so their distance is at most 4H divided by that depth. The fits converge to a single piece. The height condition survives the limit and each individual reading persists by continuity. This gives a mathematical reconstruction by taking a limit. It still requires a way to find the finite fits. Testing one finite list cannot certify all future data.

`F/Defs/TensorSubobjectAxioms.lean:52,97` supplies `IsClosed {X : L.Sub ι | Bdl X ∧ ht X ≤ c}` and `World ... extends Tensor L, Complete L, Degrees L, Invariant L`. `F/LinearAlgebra/Rank.lean:112–115` supplies `CompleteSpace (L.Sub ι)`.

## What would we still need to identify the larger object?

**open** · The missing link is a way to obtain these labelled, comparable readings from the proposed shadows. `F/Defs/Code.lean:30–32` gives a bound `distAt ... (A (z * π.cls p)) (A z) ≤ ε` for almost all primes in the cofinite sense. This compares two readings as the prime varies. It does not hand us the full value of either reading at one fixed prime to arbitrary depth.

**open** · To compare two different Worlds we also need a rule for matching their labels, pieces and reduction targets, and a definition of which changes count as the same object. For instance, should moving the origin count? Even full knowledge of `A` in one World leaves open how much of that World lies outside what `A` sees. The result here is about codes and pieces. It does not reconstruct an absolute shtuka or imply anything about dimensions of spacetime.

[Source review with Claude Code](log/2027-01-01-codex-review.md) · [Lean run and review questions](log/2027-01-01-codex-reconstruction.md)
