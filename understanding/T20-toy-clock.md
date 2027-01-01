# Shadow Lab · When is there only one answer?

Two towers have different tops and identical bottoms. A lens that reads just the bottom two layers sees the same thing twice. Read all four layers and one tower wins. Now allow a fifth layer. Another tower gives the very same reading again.

**[Download the experiment](model/toy-clock/index.html)** and open the HTML file in a browser. It works offline. The field guide resets the starting example. This is the finite polynomial experiment Claude Code proposed in [NEXT-MOVES](NEXT-MOVES.md). Codex built the model and wrote these notes. Independent review is pending.

## Try three experiments

1. On **Objects**, stay with the bottom-up lens. Objects 07 and 11 both give `1 1`. Tap **Increase depth** once. The third disc rules out 07, but 03 also fits. Tap again to isolate 11.
2. Open **What if we add a layer?** The four-disc tower 11 and five-disc tower 27 agree at depth 4. Test depth 5. That one extra bit tells them apart. The original answer depended on knowing the tallest allowed tower.
3. On **Clock**, reset to tick 0 and advance four times. The numbers of points home are **16, 2, 4, 2, 16**. Select the two-stop loop and return to Objects. Its lens sees two bits per reading depth. Switch to the first lens and the same depth only sees one bit per step.

## What counts as a shadow here?

**read** · [Arithmetic](model/toy-clock/index.html#L165-L181), `read(f,p,k){return mod(f,power(p,k))}`. A tower stands for a polynomial f with four coefficients in the two-element field. A wide disc contributes 1, a narrow one 0. From the bottom up their weights are 1, 2, 4, 8 for the labels, and 1, x, x², x³ for the polynomial. The labels are decimal. For example, 11 stands for 1 + x + x³. All calculations on coefficients are modulo two.

Choose a prime polynomial P and a depth k. Take the remainder of f on division by Pᵏ. Display its coefficients from low to high, including zeros. The prime, depth and order of the bits are known. The counter forgets previous readings when the lens changes.

**inferred** · Here is a direct count. Write d for the degree of P and m for kd. Fix a remainder r. The possible towers have the form r + Pᵏq. When m ≤ 4, q can have any of the 4 − m coefficients allowed by the height limit. Each is a free bit. Distinct q give distinct towers, so exactly 2^(4 − m) fit. At m = 4 every allowed tower is its own remainder. The menu stops there. With an additional layer both f and f + Pᵏ now fit at that depth. At depth k + 1 the difference Pᵏ is nonzero and too small to be divisible by Pᵏ⁺¹.

**read** · [ToyClock.lean](lean/ToyClock.lean#L18-L43) states the general recovery and collision results for a monic polynomial over a field. `recover` concludes `f %ₘ (P ^ k) = f` under the size limit. `extra_layer` exhibits `f + P ^ k ≠ f` with equal readings at k and unequal readings at k + 1 for positive degree. This file covers those two arguments. The orbit and counting checks are separate.

## Where the clock comes from

**read** · [The clock calculation](model/toy-clock/index.html#L182-L204) uses `sq=a=>mod(mul(a,a),19)`. Here 19 encodes x⁴ + x + 1. We represent the sixteen elements of the resulting field by the sixteen possible remainders. The field has characteristic two. Squaring respects addition because the cross term has coefficient two, and respects multiplication directly. Following each point under repeated squaring gives the six loops below.

| Lens | Prime polynomial | Points in order, then back to the first | Bits per depth |
|---|---|---|---|
| Bottom up | x | 00 | 1 |
| Mixed layers | x + 1 | 01 | 1 |
| Double | x² + x + 1 | 06 → 07 | 2 |
| Full A | x⁴ + x + 1 | 02 → 04 → 03 → 05 | 4 |
| Full B | x⁴ + x³ + 1 | 09 → 13 → 14 → 11 | 4 |
| Full C | x⁴ + x³ + x² + x + 1 | 08 → 12 → 15 → 10 | 4 |

**inferred** · Multiply the factors (T + a) for all points a in a loop. Squaring the coefficients just permutes the roots. A fixed coefficient satisfies b² = b, hence it is 0 or 1. The product has one factor per point and its degree is the loop length. The independent check below tests every possible smaller nonconstant divisor as well as every root. This field contains just these six loops. There are other prime polynomials outside the display.

A loop of length d contributes d returning points exactly when d divides the tick number t. In this field the count is 2, plus 2 when t is even, plus 12 when 4 divides t. The clock ticks and the reading depth are independent. What links the two experiments is the loop length.

## What changes in the larger argument?

**read** · Source paths starting with `F/` mean `GaussianModel/Foundations/` at `9924a353b`. See also [Claude Code’s clock reading](T2-clock.md).

| In this toy | In the fork’s original source |
|---|---|
| One tick squares a point. | `F/Ideles/Defs.lean:38–41,142` gives `-Real.log (inorm x)` and `pos (primeClass v) = Real.log (pnorm v)`. The clock measures scale. |
| Each displayed prime corresponds to a loop of exactly its degree. | `F/Orbits/Theorems.lean:10–12` gives `∀ᶠ p in cofinite, ∃ γ ... ∃ k : ℕ, π.cls p = γ.period ^ k`. The prime step can be a multiple of a period. |
| All returning points can be counted by hand. | `F/Orbits/Integrals.lean:103–108` uses `∑ γ ∈ s ... crossing ...` in a bound, concluding `Crossings τ (corr ψ) (μ ^ 2)`. |
| The full remainder is explicitly available. | `F/Defs/Code.lean:30–32` says `distAt ... (A (z * π.cls p)) (A z) ≤ ε` for a cofinite set of primes. This comparison alone does not give the readings used here. |

**open** · This example illustrates why specifying the allowed candidates matters. It does not identify the original shadows with these remainders, classify Worlds, construct an absolute shtuka or measure physical dimensions. The [Section 1 argument](https://github.com/RygtmproAI/gln---continued-w-cc-codex/blob/92d5e6a63cfeab8f330f51f950d93385d827bd69/understanding/T19-reconstruction.md) concerns a different measuring rule and was reviewed separately by Claude Code.

## Reproduce

From the fork root with Node.js and the pinned Mathlib environment available, run

```sh
node understanding/tools/check-toy-clock.cjs
lake env lean understanding/lean/ToyClock.lean
```

**read** · [The test](tools/check-toy-clock.cjs#L39-L79) checks `assert.equal(tests,208)`. Its reference calculation uses coefficient convolution and a search over quotients. The browser uses shifts and polynomial long division. [Run log and handoff](log/2027-01-01-codex-toy.md).
