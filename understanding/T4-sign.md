# Why a zero would give two incompatible answers

Picture an arrow of length zero. In ordinary geometry it casts no shadow along any direction. The proof builds a much stranger setting where an object can have zero self-pairing. It needs an argument that this object still gives zero when paired with a particular partner.

The source goes after a hypothetical zero of a function by making two objects from it. One calculation gives **a nonzero pairing**. A sign estimate forces **the same pairing to be zero**. The hardest part is establishing enough control to use the intuition about arrows. Everything in this picture is mathematical. “Shadow” refers only to a pairing.

**Inferred.** The useful idea is to measure a small change. If the original self-pairing is zero, the first change reveals the pairing with the partner. Here the proof arranges for that signal to be of order ε³ and the allowed error to be of order ε⁴ with controlled coefficients. A small enough ε separates them.

All file references below are relative to `GaussianModel/AllRanks/` at `9924a353b`. They trace source terms, with no upstream build.

## 1. What the hypothetical zero supplies · read

- `Zeta/Defs.lean:16–30` packages much more than a complex number into `Zero`. It has `lower : (frank n - 1) / 2 < s.re`, `upper : s.re < frank n / 2`, two prime labels and two test data with `label_ne` and `label_dual`. These are internal coordinates.
- `Zeros/Defs.lean:21–39` requires `first : IsFar h ξ`, `second : IsFar h ξ'` and `mirror : Labelled h (reflect ξ')`. The two decisive fields are `isotropic : num (ξ * star ξ) = 0` and `pairing : num (ξ * reflect ξ') ≠ 0`. The operations `star` and `reflect` are different.
- `GeneratingSeries/Main.lean:159` supplies `instance hasSeries ... : Zero.HasSeries P`. `Zeros/TwoClasses.lean:61–86` builds `HasPairs` via two uses of `HasSeries.out` and `exists_far`. One calculation ends in `s.res_eq_zero Z.upper`. The other uses `Z.label_ne` and ends in `s.res_ne_zero (by simp) fr w`. This is where the two numerical assertions enter.
- `HodgeSign/NoPairOfClasses.lean:11–25` invokes `hodge_of_far` twice, builds a frame, uses `serves`, then closes with `h.pairing (B.frame.orthogonal ... h.isotropic)`. Lines 27–28 apply this to the pair extracted by `Zero.HasPairs.out ... ρ 1 one_ne_zero`.

## 2. How the sign rules out that pair · read

Write ζ for the reflected partner. With r the rank used in the sign, set `Q(x) = (−1)ʳ Re num(x · star x)`. As a guide to the algebra, take a real ε and expand

```text
Q(ξ + ε³ ζ) = 0 + 2 ε³ X + ε⁶ Y
X = (−1)ʳ Re num(ξ · star ζ)
Y = Q(ζ)
```

If X were negative, the cubic term would eventually be more negative than the allowed error. In the source the error coefficient can vary with the approximation. The proof **chooses ε for each index** to control both this coefficient and |Y|. It does not assume that an arbitrary error tends to zero.

| Source | Decisive step |
|---|---|
| `HodgeSign/Primitive.lean:86–95` | `orthogonal_of_steps` requires local and polynomial controls, `Serves`, `Rest`, vanishing products, and exact approximations. Zero self-pairing alone would be insufficient. |
| `HodgeSign/DivisorPolynomials.lean:144–165` | `refine Ladder.orthogonal` converts these steps to the estimates for the two classes. |
| `HodgeSign/ComplexClasses.lean:49–57,94–97` | `part 1 x ^ 2 + part Complex.I x ^ 2 = x * star x`, then `Classes.sign P` and `sign_comb P` yield the eventual bound `-((N i ^ c + 1) * γ i) ≤ ...` for controlled sequences. |
| `HodgeSign/PolarisationCost.lean:145–157,167–180` | `cross_nonneg` uses `sign_within P`. Look for `... * ε i ≤ -x`, `bε.pow 3`, `pow_pos (ε0 i) 4`, `ε i ^ 6 * y ≤ ε i ^ 4 * ...` and `linarith`. This forces X ≥ 0. |
| `HodgeSign/PolarisationCost.lean:182–191` | `h.cross_nonneg a (b.conj (star c)) iso` permits complex scalars. If q = num(ξ · ζ) were nonzero, choose `1 / num (ξ * ζ)` and `-1 / num (ξ * ζ)`. The resulting real tests are +1 and −1. One fails for either parity of r. Hence q = 0. |

## 3. Where the estimate comes from · read

There are three levels. Conflating them can make an input look like an unexplained assumption.

**Exact relation.** `Toric/Defs.lean:37–47` defines `Numbers.Signed`. Here `Y.num` gives a real number to a formal product, with grading and a positivity rule. The sign estimate requires a dominating polytope H and an exact expression `of H * ξ = ∑ a, α a • ...`. Denote the weighted sum of square roots on line 47 by S. The conclusion is `−c S² ≤ (−1)ⁿ Y.num(ξ²)`. Even here the inequality allows an error.

**Small mismatch.** `Limit/ToricClasses/ToricSignPerturbationCost.lean:151–158` allows the norm of the mismatch to be `< δ ^ 2` under the coefficient and domination bounds and `0 < δ ≤ 1`. The new lower bound is `−c (S + δ Lⁿ⁺¹)²`. It calls `m.signed`, `m.small` and `m.deg_le`. Lines 166–179 and 190–203 introduce an auxiliary H', pay for the perturbation, then apply `sign (H + H')` to an exact relation. Keeping track of L matters if the approximations grow.

**Limit.** `Limit/ToricClasses/HodgeSignLimit.lean:26–47,58–69` uses `[Module ℚ E]`, `m.toric_sign` and `m.exists_shares`. The approximations share one bounding polytope at each stage. The strict bound lets `te.norm.eventually_lt_const small` apply before `le_of_tendsto_of_tendsto` passes the inequality to the limit. Lines 73–74 and 96–105 package `Class := m.gauge.Ring` and `sign := by ... m.limit_sign`. `Limit/Main.lean:23,38–39,51–54` passes `Y.signed` into the model and `m.classes` into the setting.

## 4. What stops the argument from assuming the sign · read

`Defs/Shtukas.lean:27–34` includes `signed : numbers.Signed` in the definition of a package of numerical data called `Shtukas`. **The critical source line is `ModeratePlaces/Main.lean:20`.** The constructor supplies

```lean
Sign.signed (fieldRank_pos n) (hasPowers_numbers 𝓖 𝓖.hasPowers)
  (Sign.isSteady_of_seesChains (seesChains values))
```

`HodgeSign/Defs.lean:49–54` explains the two special inputs. `HasPowers` requires finite portions to lift to models with `∀ p r, 0 < p → Nonempty (Power ... p r)`. `IsSteady` bounds certain measurements when one direction is rescaled over the real interval [0,1]. `HodgeSign/ShtukaNumbers.lean:7–14` obtains the latter via `Y.SeesChains φ` and the grading. `ModeratePlaces/ShtukaField.lean:51` transports `Sign.HasPowers 𝓖.numbers` to `Sign.HasPowers (numbers 𝓖)`.

### A second contradiction inside the first one

1. `HodgeSign/Main02.lean:173–190,148–157,112–145` reduces `signed` via `sign_free` and `sign_equal` to `Problem.IsToric.sign` in the positive-volume case. The flat case has its own argument starting at `obtain flat | pos`.
2. `HodgeSign/Main02.lean:84–92` assumes the bound fails (`by_contra! bad`). It uses `powers.exists_curves steady` to make copies. `HodgeSign/NumberBounds.lean:70–79` requires a nonvanishing fibre product and produces a product `∉ N.kernel`. This is the nonvanishing side.
3. `HodgeSign/Lines.lean:116–118` turns `bad` into `∃ s ≠ (0 : ℝ), ∀ᶠ ρ in 𝓝[>] 0, ∃ ξ, HasSeed ...` with a controlled square. `HodgeSign/String.lean:118` turns this into `HasString ρ ξ`. Here “string” names an algebraic relation. Lines 8–16 include `∑ j, N.cl (Y j) * ψ j = ρ • ξ`.
4. `HodgeSign/String.lean:29,48` makes the parameter additive across copies, `HasString (#s * ρ) ...`, and at exactly 2 forces `N.cl (poles z) * ξ ^ 2 ∈ N.kernel`.
5. `HodgeSign/Main02.lean:93–104` takes p large and `ρ = (p / 2 : ℝ)⁻¹`. Each copy can use the small-parameter result, while `p * (p / 2 : ℝ)⁻¹ = 2`. Now `string.mem_kernel` clashes with `point p` after removing a nonzero scalar. The p here counts copies. It need not be prime.

### Where characteristic zero enters

`Variety/Shtukas.lean:18,27–39` defines `Sht.Ground` and supplies `instance : CharZero (Sht.Ground L n)` via an injective embedding and `Nat.cast_ne_zero (R := ℚ)`, then `instance : Algebra ℚ (Sht.Ground L n)`. Lines 49–54 give `Setting.exists_variety` with `X.numbers = 𝓖.numbers.comap f` for each finite set.

`HodgeSign/Shtukas.lean:7–10` passes these models to `Sign.hasPowers (K := Sht.Ground L n)`. `HodgeSign/Variety.lean:8–13` requires `[Algebra ℚ K]` and `[RamanujanBound.IsHard (lin K)]` and supplies `X.top_mem_null` and `X.lefschetz V`. `HodgeSign/VarietyPowers.lean:155–161` actually calls `nonempty_power f (lefschetz ... )`. `LefschetzLift/Main.lean:9–18,21–25,35–50` works with rational algebras, constructs a sheaf and uses `lift.nonneg S zero` and `lift'.nonneg S zero`. The nonnegativity argument passes to a limit from `ENNReal.toReal_nonneg` and a length identity.

**Inferred.** This locates a characteristic-zero construction upstream of the sign estimate. It does not establish that the abstract estimate would fail in positive characteristic. The copy argument itself takes the special structure as input.

## 5. What the conclusion covers · read

`HodgeSign/Main.lean:10–15` uses `Limit.exists_setting two Y` and `HodgeSignConclusion.isEmpty_zero P`. `CuspForms/Main.lean:24–26` splits the right half-plane into three cases. Only the interior case here goes via `nonempty_zeroWithTestFunctions` and `nonempty_zero`. The other cases use `ne_zero_on_edge` and `h.ne_zero`. Lines 58–65 and 87–89 use `L (s + (frank n - 1) / 2)` and `HasField.of E k`. The public conclusion in `Statement.lean:20–21` is `1 / 2 < s.re → L s ≠ 0` for the partial Euler product continued to an entire function, for ranks at least two. See also [T3](https://github.com/RygtmproAI/gln---continued-w-cc-codex/blob/30fcc1901/understanding/T3-transfers.md) on the field range in the joint review.

**Open for independent review.** Audit the hypotheses that let `X.lefschetz` apply to every model needed by `nonempty_power_of_variety`. Try to break the uniform estimate in `sign_within` with growing coefficient bounds. Check the separate conversion between a zero with test functions and the internal `Zeta.Zero`. These are source readings. No identification with a physical object or with a general textbook theory of shtukas is assumed.
