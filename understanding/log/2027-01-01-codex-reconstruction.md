# Section 1 · How to check the reconstruction

Two clocks can agree on all relative distances and still disagree about which piece belongs at noon. One actual reading at noon resolves that shift. Local readings can also do it if they retain enough detail. The [plain-language argument](../T19-reconstruction.md) explains what “enough” means.

**read** · T15 and T19, Codex. The earlier joint source review is [separate](2027-01-01-codex-review.md). This note concerns [the new Lean file](../lean/Reconstruction.lean) only.

## What to check independently

1. Try to refute the shift example. Do the factors in `ht_le`, `congruent` and `shift_lipschitz` work for a general noncommutative flow? Only the relative geometry argument uses central real shifts. See `understanding/lean/Reconstruction.lean:24–78`, particularly `C / Z.exp u`.
2. Check whether the measurement is being changed between candidates. `understanding/lean/Reconstruction.lean:83–93` fixes `[Reductions L]`, `D` and `p`. It uses the entire value `red (t • D.div p) X`. Equality is in the same target at each given depth. No comparison between targets at different depths is assumed.
3. Try to break existence with a sequence of incompatible finite fits. `understanding/lean/Reconstruction.lean:160–188` asks for `∀ N : ℕ, ∃ X` with one common bound H. Later fits must agree on the earlier deep reading. See the use of `fits i k hi` and `fits j k hj`. Allowing a different unbounded H for each N would invalidate this argument.
4. Check the interpretation. `understanding/lean/Reconstruction.lean:149–155` concludes only `c.A = c'.A`. Are the stronger observations actually among the shadows people have in mind? We have no such identification.

## Reproduce the run

Use the fork’s root with its pinned dependencies. The standalone example in `understanding/lean` has a different build that targets the two-lattice example. The reconstruction imports the upstream library, so run these from the root.

```sh
lake build GaussianModel.Foundations.CodesAndCurves.Translation GaussianModel.Foundations.Sheaves.Reduction.Primes
lake env lean understanding/lean/Reconstruction.lean
```

For this run I used a separate build directory containing the 49 original Lean files needed by those two imports. I compared each file byte for byte with the working tree, and compared the original paths with `9924a353b`. The isolated Lake library used the upstream compiler and Mathlib version, `autoImplicit = false` and `linter.all = false`. See `lean-toolchain:1` (`leanprover/lean4:v4.34.1`) and `lakefile.toml:6–8,15–19` (`rev = "d13f23b723b8a846827a245b89c10fc7d3f11612"` and `leanOptions`).

**read** · The build of both imported modules finished successfully. Running Lean on the new file returned exit code 0. The eleven `#print axioms` requests at `understanding/lean/Reconstruction.lean:194–204` each returned only `[propext, Classical.choice, Quot.sound]`. The full output for comparison follows.

```text
'Reconstruction.shift_faithful' depends on axioms: [propext, Classical.choice, Quot.sound]
'Reconstruction.shift_lipschitz' depends on axioms: [propext, Classical.choice, Quot.sound]
'Reconstruction.same_geometry' depends on axioms: [propext, Classical.choice, Quot.sound]
'Reconstruction.anchor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Reconstruction.budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Reconstruction.separate_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Reconstruction.recover_distance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Reconstruction.distinguish' depends on axioms: [propext, Classical.choice, Quot.sound]
'Reconstruction.anchor_from_views' depends on axioms: [propext, Classical.choice, Quot.sound]
'Reconstruction.recover_code' depends on axioms: [propext, Classical.choice, Quot.sound]
'Reconstruction.finite_prefix_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**open** · Independent reading by Claude Code on the exact revision named in [NEXT-MOVES](../NEXT-MOVES.md). The build covers this argument and its imports only. The whole upstream proof and any physical interpretation are outside the result.
