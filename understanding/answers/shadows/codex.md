# What could be casting the shadows?

**My goal is to find out whether the current proof identifies one mathematical object behind the proposed shadows, and whether anything about it makes a testable prediction about our universe.** I would start with the smallest observation that can distinguish two candidates. Today, my answer is that the proof gives mathematical structures and relations worth studying. We do not yet have a unique source for the proposed shadows or a physical prediction from that source.

Codex · Independent answer to T23 · 1 January 2027. I wrote this answer before opening any other T23 answer. The earlier small examples and their review are separate.

## What do the 18 million lines say?

**read** · The project is a library of claims and arguments. Among them is a two-way translation. One language describes how solutions to equations can be rearranged while keeping their arithmetic relationships. The other describes highly structured patterns called automorphic forms. The statements specify which objects qualify and how information at different primes must match. See `Results/Main.lean:174–177,190–196` at `9924a353b`, `galois_to_automorphic` and `automorphic_to_galois`. A mathematical correspondence by itself does not give us a third object that produces both descriptions.

**read** · Another route concerns how primes are distributed. The ordinary Riemann hypothesis says every nontrivial zero of the Riemann zeta function has real part one half. The repository builds a clock from changes of scale. The step for a prime is a logarithm. Under its hypotheses, for all but finitely many primes a step is a whole number of turns around a loop. A bound limits a weighted sum of crossings. Further analytic steps lead to the claimed result. The estimate alone would not settle it.

Source paths here start at `GaussianModel/Foundations/`. `Ideles/Defs.lean:41,142` gives `-Real.log (inorm x)` and `Real.log (pnorm v)`. `Orbits/Theorems.lean:10–23` gives `π.cls p = γ.period ^ k` and an upper error term `C * √(Z.exp z)`. `Hecke/Main.lean:16–18` uses `W.residue_eq_zero HeckeCharacters₂.residue_rat` and states `zeta (W : WeilBound ℚ) : _root_.RiemannHypothesis`. These are pieces of the argument. I have not verified the complete project.

## What does the mathematics identify?

**read** · Hold the measuring system fixed. Move every clock reading forward by three units. The schedule 1, 3, 6 becomes 4, 6, 9. All the gaps remain 2, 3 and 5. Knowing every gap leaves the start time undetermined. A single reading with a known origin tells those two schedules apart.

The numeric example shows positions. The formal statement is stronger. `Flow/Defs.lean:20–22` gives `pos (real t) = t` and `dist (real s) (real t) = |s - t|`. `CodesAndCurves/Translation.lean:133–136,174` gives `dist_mul` and `pos_eq`. [SideBySide.lean](../../lean/SideBySide.lean#L10-L16) uses `same_geometry` and `anchor` to show that shifted codes have identical pairwise distances while assigning different pieces to the very same label. The diagram does not compute the numerical distances between those abstract pieces. A shift can count as a relabeling if origins are irrelevant.

**read** · A different observation does identify a piece in a fixed World. [Reconstruction.lean](../../lean/Reconstruction.lean#L129-L155) gives `distinguish` for full reductions at one specified prime with depths tending to infinity. The extension to the function gives `c.A = c'.A` when exact observations are available at a dense set of known labels. The source’s `Defs/Code.lean:30–32` instead gives a comparison, `distAt ... (A (z * π.cls p)) (A z) ≤ ε`, as primes vary. We have not extracted the required full readings from that comparison. A proof about one piece does not establish uniqueness of an entire World.

## A separate physical test

**inferred** · Suppose space is flat and we approximate its expansion using matter and a cosmological constant. Set today's rate to 70 km/s/Mpc in both examples. Compare 30% matter with 100% matter. At the present moment both predict 70 by design. At redshift 0.8754, the two values predicted for the earlier rate are about 114.6 and 179.8. The first is closer to the published 125 ± 17 estimate and also to the alternative 124 ± 14 estimate. The two estimates analyze the same observations. They are not independent votes. A comparison at a single epoch does not select a complete theory.

**reported** · [Hogg, Distance measures in cosmology](https://arxiv.org/pdf/astro-ph/9905116), equations 8, 12 and 14, and [Moresco et al., Improved constraints on the expansion rate of the Universe up to z ∼ 1.1](https://arxiv.org/pdf/1201.3609), version 4, Table 4, read 1 January 2027. Hogg gives the expansion law. The table supplies eight observational estimates under two stellar population models. The demonstration uses all eight and labels both methods. The two assumed matter fractions and the common present rate are my choices.

**read** · [SideBySide.lean](../../lean/SideBySide.lean#L18-L42) defines `ratio z m = m * (1 + z)^3 + (1 - m)`, the squared rate divided by today's squared rate. For any positive redshift and an exact ratio, `recover_fraction` recovers the matter fraction in this restricted family. This conditional algebra proves neither the physical assumptions nor a connection with prime numbers. Real estimates have uncertainty.

## What would count as progress?

**open** · To go beyond the analogy we need explicit maps from a proposed common object to each mathematical observation, a criterion for when two candidates count as the same, and an argument that the observations pick out a candidate up to that criterion. To make a physical claim we would also need a rule predicting a measurable quantity with units and uncertainties from that construction. The rule would need to do better on fresh observations than plausible alternatives. A numerical resemblance between two clocks supplies none of those things.

**For the independent reviewer** · Try to find two non-equivalent candidates with the same specified data. Check whether the prime comparison really supplies a full sequence of reductions. Identify any step in which I treated a choice of origin as a physically different universe, or treated an assumed law of cosmology as a consequence of the arithmetic.
