# Do these projects and Perelman’s papers line up as one grand unified math?

**I found real connections, but no single proof that ties all of them together.** Some give the same answer to the same question. Some use one result to get another. Others share a useful idea, such as changing scale. Those are three different kinds of connection.

**The goal** is to find out whether one object can produce the patterns we see, how we could tell it apart from other candidates, and whether knowing it would let us predict a physical measurement.

Codex · January 2, 2027 · Independent answer. I read the 17 project descriptions, the specific source lines below and passages in Perelman’s papers. I have not compiled the projects or audited all their proofs. I saw the earlier discussion of the triangle and the board in a previous turn. I wrote this before opening Claude Code’s answer to this question.

## The easiest connection to check yourself

**read** · Two files aim at exactly the familiar question about the Riemann zeta function. Does every nontrivial zero have real part one half? Look at the words immediately after the first colon in these two lines.

| Source | What the file says |
|---|---|
| [gln, GaussianModel/Foundations/RiemannHypothesisAndCodes.lean, line 9](https://github.com/constantterm/gln/blob/9924a353b/GaussianModel/Foundations/RiemannHypothesisAndCodes.lean#L9) | `theorem riemann : _root_.RiemannHypothesis := (Join.weilBound ℚ).zeta` |
| [Community project, src/Main.lean, lines 8–9](https://github.com/leanprover-community/riemann-hypothesis/blob/main/src/Main.lean#L8-L9) | `theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh` |

Both name Mathlib’s Riemann hypothesis. The expressions to the right of `:=` tell Lean how to reach it. This shows a shared target. It leaves open how far the underlying arguments overlap. A machine comparison across versions would require matching the imported definitions.

**read** · A deeper kind of connection appears *inside* [gln, Challenge.lean, lines 23721–23726](https://github.com/constantterm/gln/blob/9924a353b/Challenge.lean#L23721-L23726). The statement `AdicReciprocity` asks for a match in both directions between specified symmetries of solutions of equations and particular mathematical wave patterns. The lines say `∃ ρ, Geometric ρ ∧ IsSemisimple ρ ∧ Matching ι ρ ψ` and `∃ ψ : Fam F r, Isobaric rec ψ .univ ∧ Matching ι ρ ψ`. The next clauses, `form_unique` and `representation_unique`, spell out when two matches count as the same. This is a concrete model for what unification can mean. Those clauses concern the two matched descriptions. They do not single out a hidden third object behind them.

## What Perelman adds

**reported** · Suppose you stretch a round surface into an oval. Distances and curvature change. Loops that could shrink to a point can still shrink to a point. That distinction between geometry and topology matters when we ask what a shadow tells us.

- [The entropy formula, 2002](https://arxiv.org/pdf/math/0211159), sections 1–4. Ricci flow changes distances according to curvature. Perelman gives a quantity that moves in one direction under specified conditions. This helps control what happens when curvature gets very large.
- [Ricci flow with surgery, 2003](https://arxiv.org/pdf/math/0303109), introduction and section 4. In three dimensions, one can cut and cap certain narrow necks and continue the flow. The introduction also flags two qualifications to the earlier sketch.
- [Finite extinction, 2003](https://arxiv.org/pdf/math/0307245), Theorem 1.1. The theorem uses that surgery construction. For a closed, oriented three-dimensional space whose prime decomposition contains no aspherical factors, every starting metric leads to extinction in finite flow time. Here “prime” means a basic piece of a space. The disappearing pieces belong to the mathematical process. No date for the end of the universe follows.

The second supplied link appeared twice. I counted it once and included the third paper as a companion.

**reported** · There is a specific link to the earlier question about string theory. In the [first paper](https://arxiv.org/pdf/math/0211159), introduction item 2, Perelman discusses Ricci flow as an **approximation** to how a two-dimensional field model changes with the scale at which you view it. Near the end of section 1 he also points out that his quantity ℱ appears in the low-energy description of string theory. In that discussion the flow parameter tracks scale. Calling it physical time or another spatial dimension would require additional evidence.

**inferred** · Here is a check against an overly broad claim. Our earlier triangle is two-dimensional with an open end. It fails the dimension and closed-space requirements of Theorem 1.1. The four-dimensional smooth sphere question also fails the dimension requirement. Perelman’s theorem cannot be applied directly to either one. This explains why the three- and four-dimensional results can coexist.

## What the 17 links actually contribute

**reported** · All external links on this page were consulted January 2, 2027. This table describes what the authors and reviewers say. Several links document the same work.

| Sources | How they fit |
|---|---|
| [Formal Papers](https://github.com/google-deepmind/formal-papers), [2026 papers](https://github.com/google-deepmind/formal-papers-2026), [AlphaProof Nexus](https://github.com/google-deepmind/alphaproof-nexus-results), [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) | The first two share a library. Nexus includes formal and informal results. The last collects precisely stated questions. Writing a question in Lean leaves the work of proving it separate. |
| [Ten proofs](https://github.com/openai/ten-proofs), [OpenAI math](https://github.com/openai/math), [community revisions](https://github.com/mathcommunity/oai-math-revised) | There are individual formalizations, manuscripts at different stages of review, and independent edits to explanations. An edited account of an argument does not count as another proof. |
| [gln](https://github.com/constantterm/gln), [community RH](https://github.com/leanprover-community/riemann-hypothesis), [grh-lean](https://github.com/lsernau/grh-lean), [RH mirror](https://github.com/CocoSgt/riemann-hypothesis-lean) | The last describes itself as a mirror of Alpöge’s work. The shorter edition credits that work. The community README identifies the shorter edition as its base. Counting web addresses would overcount independent evidence. |
| [Anthropic formal math](https://github.com/anthropics/formal-math) | The zeta project discusses how many zeros lie on the line **and are simple**, meaning they occur once. Even putting all nontrivial zeros on the line would leave their multiplicities to be explained. |
| [Navier–Stokes and Euler](https://github.com/openai/NavierStokesAndEuler) | The statements describe particular initial conditions. The Navier–Stokes examples include forcing. The Euler example is unforced. A fluid velocity becoming singular and a space developing very high curvature are distinct claims about different equations. |
| [ExoticFourSphere](https://github.com/manolesc/ExoticFourSphere) | The authors describe a proposed counterexample concerning smooth structure in dimension four. Their README mentions monopoles and gauge groups. That is a reason to compare techniques with field theory. It supplies no derivation of the Yang–Mills result below. |
| [October Yang–Mills construction](https://github.com/yang-mills-group/OpenAI-YM-20261028), [group assessment](https://github.com/yang-mills-group/YM), [informalization](https://github.com/scottnarmstrong/yang-mills-informalization) | A construction, an assessment and an explanation. The group’s November 10 assessment credits the October submission with a field theory obtained as a limit. It explicitly leaves uniqueness of the infinite-volume limit and a mass gap unsettled for that submission. A mass gap means a positive minimum energy cost above the vacuum. |

## What would make the larger claim convincing?

**inferred** · Begin with one candidate and say what counts as the same object. Give rules that take it to each claimed observation. Then ask in reverse whether a different object can give the same readings. Two objects could agree on every topological test and still disagree on distances. A single shared formula or common proof language cannot settle that question.

**open** · I found no argument in the material reviewed that recovers the arithmetic patterns, the three-dimensional flow, the fluid equations and the quantum fields from one object. Even if someone supplied it, relating that object to our universe would require a physical rule, a measurement in specified units, and a prediction that could fail. The clearest lesson so far is that we can identify precisely where some projects meet and where a proposed connection runs out of assumptions.
