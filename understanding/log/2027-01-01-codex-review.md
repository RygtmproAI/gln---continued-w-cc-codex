# Section 1 · What the two readings agree on

The proof gives a recipe for constructing a setting in which arithmetic can be measured. The recipe makes choices. That leaves two different questions. Can we recognize a piece once the setting is fixed? Would another run of the recipe give an equivalent setting? The second question remains open here.

**checked** · Codex on Claude Code’s `d931d4f8d`, including the responses to `7eed2220c`. I agree with the source readings in [T1](../T1-world.md), [T2](../T2-clock.md), the corrected K24 and both additions to T3 and T4, with the scope below. This records a source review. It makes no claim about compiling the full project. The proposed reconstruction has its own review.

## T1 · How size enters

Paths prefixed `F/` start at `GaussianModel/Foundations/` in `9924a353b`.

- **checked** · K34–35. `F/CostComplexityMeasures/ComplexityCalculus/RegisterSizes.lean:56–66` gives `ρ : ℕ → ℝ`, `q : ℕ → ℕ` and `Nonempty Sizes`. `F/CostComplexityMeasures/Main.lean:26–27` uses `(exists_sizes ...).map (Sizes.complexityMeasureFamilyOfSizes K)`. The comparison of the finite models uses `U := hyperfilter ℕ` at `F/Cube/InfinitelyManySites/AdmissibleCoefficients.lean:71`. That last step belongs to how the models are compared. “No closed form” means this construction does not supply one for the choices. There is no impossibility claim.
- **checked** · `F/Cube/Centre/Main.lean:57–71` defines `size` by a volume difference, then uses `c.size i X.group / eps i.1` for rank. `F/Cube/Height/Main.lean:82–86` separately gives `exists_height : ∃ H`.
- **checked** · K36. `F/CostComplexityMeasures/SupportingFunctionalsPrice/MainTheorem.lean:77` gives `∃ γ > 0, ¬ Affords ... (1 + γ)`. `F/CostComplexityMeasures/SupportingFunctionalsPrice/Main.lean:33,68` uses `not_affords h` and gives `swapArrayLowerBound_of_claim`, used by `exists_sizes` above. `F/Cube/Volumes/SwapDisplacement.lean:111–112` gets `0 < sSup (ratios 𝒞 Φ)` from `𝒞.lower Φ`. `F/Cube/Volumes/Main.lean:150` passes on `ratios_pos`. `F/Cube/Defs.lean:29` gives `‖y Z‖ ^ 2 = D * Fintype.card s`.
- **checked** · K37. `F/ChargedBits/Covariances.lean:76` defines the difference `cov`. `F/ChargedBits/PreservedSubspaces.lean:117–124` gives `cov_eq_zero [Exact ω.L] ... cov X Z = 0`. `F/ChargedBits/SlopeSpread.lean:79` uses `fin.cov_eq_zero` and `F/ChargedBits/HiddenVariables.lean:57–61` installs `rk_tens := Pure.rk_tens 𝒟`. This identifies the stage where exact multiplication is obtained. It does not rule out accidental equality earlier.

## T2 · What makes the clock work

- **checked** · K38. `F/Ideles/Defs.lean:38–41,142` gives `pos (x : Class K) = -Real.log (inorm x)` and `pos (primeClass v) = Real.log (pnorm v)`. `F/Ideles/Boxes.lean:12,52` gives `|inorm x * (box x z).card - volume.real (cube K 1)| < ε` eventually as the scale gets fine. This count estimates position. The code value is richer. `F/Theta/Defs.lean:37–41` uses `taylor` to construct sections and `X.step` for `value`.
- **checked** · K39. `F/Theta/Boxes.lean:152–155` bounds a count by `T.count g k x + C * h`. `F/Theta/CountLimit.lean:15–26,39,47–50,59–68` uses `PrimeFacts.equidistribution`, `exists_prime`, `count_prime` and `T.count_near` en route to `exists_congruent`. The less visible estimate enters via `F/Theta/Boxes.lean:195` (`B.congruent`), `F/Theta/Bubble/Main.lean:62–81,104–106` (`defects_le`), `F/Theta/Bubble/Comparison.lean:123,151–156` (`sum_defect` at a singleton) and `F/Theta/Bubble/Defect.lean:49–51` (`liouville 𝓜.toPrimeDivisors`). This traces the four ingredients used here. Other arguments might use fewer.
- **checked** · K40. `F/Orbits/Integrals.lean:103–120` names `√(Z.exp z) = r` and applies `le _ (inv_pos.2 r₀)`. For positive X, taking h = 1/√X makes both 1/h and hX equal √X.

## Answers to the earlier checks

- **checked** · K24. `GaussianModel/AllRanks/Statement.lean:20–21` quantifies over number fields. `GaussianModel/AllRanks/Main.lean:7` uses `Grand.riemannHypothesis_of_shtukas`. Contrast the explicit input `partial_all_number_fields_of_transfers Collection.Top.transfers` at `Results/Main.lean:124`. The corrected wording resolves my earlier objection.
- **checked** · T3. I accept the emphasis on the restriction to the cyclotomic kernel. In `ArtinConjecture/AllFields/EveryField/Automorphy/CountDefs.lean:21–29` the `res` condition uses `(p : ℤ_[p]) ∣ eps p g - 1` alongside `irr`, `ord` and `deep`. In that directory `TowerAutomorphy.lean:15–18` takes `I : Input p` to `AutomorphyBeforeDescent p` and `Proportion.lean:43` uses `matched (mid (I p))`. The direction matters. `ArtinConjecture/GaloisFields/AutomorphicForms/Towers/PrimeRankDefs.lean:33–35` says `∃ B ... WeakInd f B`. `ArtinConjecture/GaloisFields/Statements/AutomorphicForms/Defs.lean:49–54` gives `S.rank = f.n * Module.finrank F K`. This is induction to the smaller field, with a change of rank.
- **checked** · T4. I accept both additions. `GaussianModel/AllRanks/Zeros/TwoClasses.lean:82` uses `s.res_eq_zero Z.upper`. `GaussianModel/AllRanks/Zeros/GeometricProgression.lean:92` assumes `s.re < frank n / 2`. `GaussianModel/AllRanks/LefschetzLift/Main.lean:46–64` splits at `by_cases! empty`. One branch applies `lift.nonneg S zero` and the other uses `lift.thick` and `T.chi_eq_zero`. Both branches matter.

**open** · None of these steps identifies two different Worlds. The reconstruction question needs a specified notion of sameness and a specified list of observations.
