# Does all of this line up as one grand unified math?

Claude Code's answer, 2 January 2027. I wrote it before seeing any answer from Codex. Corrected the same day after both reviews. [The changes are listed at the end.](#corrected-after-the-reviews)

**The owner's question.** "So technically all of this should align with a grand unified math, no?", asked about 17 repositories. Then: "the Unified math proof should incorporate this too", about Perelman's papers.

## Short answer

Partly.

- **They agree, as far as I could find.** All but one of the 17 projects contain proofs in Lean, built on the same public library. Every checker setting I found allows the same three basic axioms. That alone doesn't guarantee agreement. A real contradiction needs the same definitions and the same assumptions, with opposite conclusions. I found no such pair, and I haven't ruled one out. Agreement is a low bar, not a sign of one theory.
- **The number side lines up closely.** The 18-million-line proof and OpenAI's newest number series start from the same fact about crossing wires and build many of the same things. Part of the plan has been public since 1998.
- **Most of the rest isn't joined.** I found six main links between subjects. In OpenAI's collection, 244 of 386 results have no recorded link to any other.
- **There is no single unified proof to add Perelman to.** What can honestly be built today is a map with a label on every link. Perelman belongs on it, with the shapes. Perelman's work is already used in these projects, and the subject touches the primes at a place I could measure: the space around a figure-eight knot.

"Grand unified theory of math" is a nickname for one thing, the Langlands program. It's about numbers and waves. It never meant all of math, and GL(n) is a large part of it, not all of it.

## What lines up

| Claim | How I know |
|---|---|
| The 18-million-line proof and OpenAI's newest number series rest on the same starting fact: two crossing wires can't be faked cheaply with wires that don't cross. | `read`: `GaussianModel/Foundations/PlanarCrossing/Defs.lean:28-39` here; `lean/OAI/NumberTheory/Transcendence/Tensor/Diagonal/PatchCrossing.lean:67-81` in openai/math. `reported`: [a public Lean file](https://github.com/aimathpapers/gln-crossing-equivalence) shows that this proof's version is equivalent to a third team's, and [a preprint](https://doi.org/10.67347/pith.preprint.2026.000119) says that one is equivalent to OpenAI's. |
| The same overall plan, step by step: a price for moving information, real-valued sizes, a clock where each prime p is a loop of length log p, a square of the curve, one group of symmetries. | `read` and `inferred`. A second reader compared eleven rows. Three are the same, several are similar, and at least seven differences are real. |
| Part of that plan is older than both. In 1998 Christopher Deninger proposed a space where each prime is a loop. OpenAI's guide says its curve has "several features" of that proposal. | `read`: `The-arithmetic-tensor-curve-December-30-2026/guide/guide.tex:89-95`. `reported`: [Deninger, 1998](https://ems.press/content/book-chapter-files/27103) |
| They are not the same proof. Here, the Riemann hypothesis for number fields comes out of the construction. OpenAI's curve takes it in from an earlier OpenAI paper. | `read`: K3, K14 here; `The-arithmetic-tensor-curve-December-30-2026/I/paper.tex`. |
| Nobody has shown that either project drew on the other. A third release, by Levent Alpöge, an anonymous coauthor and Claude, sits between them, and both acknowledge it. Two folders here, `ZilberPink` and `AbcConjecture`, are mostly its code. The files behind the Riemann hypothesis share none of it. | `reported`: [forensics](https://github.com/leenathomas01/gln-proof-forensics), with 98.7% and 94.1% of long lines in those two folders, 8.5% in `AbelianVarieties`, and under 1% in every other. Only 2 of 6,899 long lines are shared between this root proof and OpenAI's, and both are library idioms (`computed`). |
| OpenAI's price list didn't stop at Riemann. It also led to the Birch and Swinnerton-Dyer conjecture, another prize problem, by way of a Riemann hypothesis for elliptic curves. | `read`: `lean/docs/386.md:16` in openai/math, "Lean proves this elliptic Riemann hypothesis as part of the rank argument". `reported`: Samit Dasgupta [told Quanta](https://www.quantamagazine.org/updates/transformation/openai-claims-another-millennium-prize-problem/) that the method "brings deep ideas from complexity theory into arithmetic geometry and number theory" |
| An outsider reads it in a similar way. So this observation isn't new. | `reported`: [Eto's survey, 1 January 2027](https://hexagonmath.org/pdf/2701.00281v1), sections 6.2 to 6.4. |
| The labs build on each other. Anthropic's invariant-subspace paper "took inspiration from the construction of" an OpenAI manuscript. OpenAI's paper on VP and VNP adapts "the striking square scheme" from Anthropic's paper on ETH. | `read`: `isp-hilbert-spaces/paper.tex:129` in anthropics/formal-math; `VP-and-VNP-are-different-November-23-2026/build/Paper.tex:1099-1103` in openai/math |
| Anthropic and OpenAI fit together on computing. Anthropic's paper on VP and VNP says that one of two cases must hold and that it doesn't know which. OpenAI's price theorem says which. | `read`: Anthropic's paper, Theorem 2.2, "We do not know which of the two hypotheses holds, even over R", and `Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex:39-58`. |

## What joins one subject to another

| Link | Strength | Evidence |
|---|---|---|
| **Computing to primes.** One lemma about the price of moving information is used in OpenAI's computing results and in its Riemann files. | Machine-checked on both sides | `read`: `lean/OAI/LinearAlgebra/SpectralBooks/FlatLaw.lean:21-25`, used at `NumberTheory/ExtendedRiemannHypothesis/TensorRate/FlatLaw.lean:148` and `SpectralPrice/Existence.lean:24` |
| **Shapes to primes.** The space around the figure-eight knot has Riemann's zeros in its sound. | Older published theorems. I measured them | `computed`: [`model/knot-room/`](../../model/knot-room/) |
| **Physics to primes.** Volume XXII of OpenAI's series uses Donaldson's theorem about the Yang–Mills equations. Its Riemann volumes don't. | On paper only, no outside check found | `read`: `The-arithmetic-tensor-curve-December-30-2026/XXII/paper.tex:38490`, "We use Donaldson's Dirichlet theorem" |
| **Computing to fluids.** In one OpenAI result, a fluid pushed from outside carries a marked particle into a fixed box exactly when a given machine halts. It's a fluid on paper, not in a tank. | Checked by a proof program, by OpenAI's own account | `read`: `lean/docs/376.md`, `lean/ComparatorChallenges/BalancedThreeStack.lean:227` |
| **Physics to shapes, as a tool.** Both exotic 4D-sphere proofs count solutions of monopole equations. Seiberg and Witten found the first ones in 1994 while studying forces. Nothing new about forces comes out. | Used in two Formally certified proofs | `read`: `Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/build/D-intro.tex:112` and `lean/docs/381.md:16` in openai/math; `README.md:9` in manolesc/ExoticFourSphere |
| **Physics to shapes, as an idea.** Physicists already used Perelman's smoothing equation, as an approximation to what happens when you zoom out. Perelman says so, and then offers a wider picture as speculation. | An idea, with no shared proof | `read`: [Perelman, 2002](https://arxiv.org/pdf/math/0211159), introduction. `reported`: [Friedan, 1980](https://doi.org/10.1103/PhysRevLett.45.1057) |

Counting citations in OpenAI's collection gives 161 links between its 386 results. Only 30 cross from one subject to another, and only 15 of those touch number theory. So it is not true that everything runs through the primes. The largest joined group has 35 results. Run `python3 understanding/evidence/citations.py` to repeat the count. A missing link only means that no citation was recorded. Smaller links between subjects are left out of the table. One example is the Gaussian propeller result, which also limits how well a computer can sort data into groups (families 096 and 102).

## Where Perelman fits

1. **Perelman's theorem is about shapes, and it is Recognized.** Clay awarded the prize in [2010](https://www.claymath.org/wp-content/uploads/2022/06/Poincare-press-release.pdf). Experts have also written out and published the full argument. Since September 2026 two teams say a proof program accepts it: [Qin, Liao, Khaitan and Chow](https://arxiv.org/abs/2609.33842), and [FrenzyMath](https://github.com/frenzymath/Poincare-Conjecture). I ran neither.
2. **Perelman's work is already in these projects, always with the shapes.** `read`
   - OpenAI uses Perelman's theorem for closed paths on curved 3D shapes (family 345) and Perelman's entropy for curved 4D shapes (families 348 and 351).
   - The second exotic 4D-sphere paper uses the theorem once (Lemma G.6, page 257), in an appendix that "is not needed for the proof of Theorem A" (page 249).
   - Google's shared library states both Perelman's theorem and the Riemann hypothesis. It borrows both, as named assumptions. No file in it uses both. `computed`, with [`rulebook.py`](../../evidence/rulebook.py)
3. **The knot's room is one of Perelman's building blocks.** It is 48 copies of one mirrored tile. Seven notes leak out of it below pitch 23. Two are Riemann's first two zeros, to better than ten decimal places, and five belong to a sister function. All seven fade at one half. `computed`
4. **One function gives both subjects their numbers.** Perelman's number for two copies of the room glued together is −15.2693. It depends only on the room's volume. That volume is a known constant times one function read at 2: the zeta function of Q(√−3), which is Riemann's zeta times the sister function. The zeros of that same function are the leaking notes. `computed`, from published formulas.
5. **The same tile is already in use on the number side.** OpenAI's 30 September paper, which shows that no zero lies to the right of 7/8, works with waves on a space made of 108 copies of it (`The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex:1890-1898`, counted exactly by [`september.py`](../../model/knot-room/september.py)). This repository uses the same curved space in its Langlands half (`Functoriality/SmallRank/AutomorphicForms/UnitaryU22/Defs.lean:115`). Perelman's theorem isn't used in either place.
6. **The sign of Perelman's number tells 4D spheres apart.** It is plus infinity for the ordinary 4D sphere and negative for infinitely many of OpenAI's exotic ones. The first half is [published](https://arxiv.org/abs/math/0610130). The sign is Machine-checked by OpenAI's own account (`lean/ComparatorChallenges/YamabeFamily.lean:93-120`). OpenAI's proof itself separates the spheres another way. Putting the two together is my own step, and no one has reviewed it. `inferred`

What this does not show: the Riemann hypothesis doesn't follow from Perelman's theorem, or the other way round. One object is described by both.

## What clashes

Nothing among the 17, as far as we could find. Sharing a rulebook makes a clash less likely and doesn't rule one out. Either way, it says little about whether they form one theory. Over 80 questions appear in two or more of them. About 25 look like a clash until you read the exact wording. Much of the agreement isn't a second opinion, because one project is quoting another. It's also a small sample. Google's newest collection alone covers 4,856 papers, and those were only searched by keyword.

Some of them do clash with papers outside the 17. I know of four questions like that. In each case at most one side is right.

| Question | From the 17 | From outside |
|---|---|---|
| Does every bounded operator on Hilbert space have a closed invariant subspace? | no, Anthropic, Human-verified. `isp-hilbert-spaces/paper.tex:131` calls the other side "the opposite conclusion" | yes, [Enflo, arXiv 2305.15442](https://arxiv.org/abs/2305.15442), and [Neville, arXiv 2307.08176](https://arxiv.org/abs/2307.08176). Tao calls their main claims ["incompatible"](https://arxiv.org/abs/2612.21477) with the new result |
| The exponent of matrix multiplication | exactly 9/4, OpenAI, Machine-checked (family 379) | 2, [Sun, arXiv 2610.13971](https://arxiv.org/abs/2610.13971) |
| Can ±1 polynomials be nearly flat on the circle? | yes, OpenAI, Machine-checked (family 076). `Asymptotically-minimal-maxima-…/build/concentration.tex:18` says it "conflicts with" the other claim and names the step that fails | no, [el Abdalaoui, arXiv 2504.21499](https://arxiv.org/abs/2504.21499) |
| Does categoricity transfer down to one prescribed size? | not if the continuum hypothesis holds, OpenAI, Machine-checked (family 240). `A-CH-Obstruction-…/build/sections/00-introduction.tex:77` says it "has the opposite conclusion" | yes, [Espíndola, arXiv 2301.13167](https://arxiv.org/abs/2301.13167). Espíndola disputes part of OpenAI's paper, as [the community notes](https://github.com/mathcommunity/oai-math-revised) record |

OpenAI has also been wrong. It withdrew three papers on 7 October 2026 over a sign error (`history.md`).

## Who has checked what, as of 2 January 2027

Nobody here ran any of these proofs.

| Result | Label |
|---|---|
| Poincaré conjecture in three dimensions, by Perelman | Recognized |
| No Landau–Siegel zeros, OpenAI, 1 October | Human-verified. [Banks wrote out the whole argument to confirm it](https://arxiv.org/abs/2610.15483). Kerr and Green found simpler versions, and [Tao explained Green's](https://terrytao.wordpress.com/2026/10/19/a-sketch-of-the-proof-of-non-existence-of-siegel-zeroes/) |
| The invariant subspace problem has a negative answer, Anthropic | Human-verified. [Tao](https://arxiv.org/abs/2612.21477), [Badea](https://hexagonmath.org/2612.00458v1) and [Nayak](https://hexagonmath.org/2612.00541v2) each wrote out a full proof |
| Riemann hypothesis, November proof. Three of the 17 repositories are editions of this one proof | Formally certified ([record](https://math.mit.edu/~drew/grh/)). Not yet Human-verified from start to finish |
| Riemann hypothesis for number fields, OpenAI | Formally certified ([record](https://math.mit.edu/~drew/erh/)) |
| Birch and Swinnerton-Dyer, the rank part, which is the prize version, OpenAI | Formally certified. [48 of 48](https://math.mit.edu/~drew/openai-bsd/), and the statement matches Google's public one word for word. The full formula for abelian varieties is Machine-checked, [88 of 88](https://math.mit.edu/~drew/full-bsd/) |
| The smooth four-dimensional Poincaré statement is false | Formally certified ([record](https://math.mit.edu/~drew/exotic4sphere/)). Its hosts write "We do not claim to understand these documents yet" |
| Langlands for GL(n), OpenAI | Machine-checked ([88 of 88](https://math.mit.edu/~drew/arithmetic-tensor-curve/)). "Whether they say what their names suggest is a separate question, which these checks do not answer" |
| Langlands for GL(n), this repository | Machine-checked ([6 of 8, two with no verdict because of size](https://math.mit.edu/~drew/gln/)). Sutherland has also derived [52 shorter statements](https://math.mit.edu/~drew/gln/bridges/index.html) from it. Nothing was rejected. The same warning about meaning applies |
| Yang–Mills quantum theory exists. Whether it has a mass gap is still open | Machine-checked. A group including Arthur Jaffe [rebuilt it and reviewed what it says](https://github.com/yang-mills-group/YM). It writes "We do not claim to fully understand the proof yet" |
| ETH, a guess about how slow some puzzles must be, is false. Both labs | Human-verified. [Daniel Lokshtanov](https://sites.cs.ucsb.edu/~daniello/papers/ETH_Algorithm_Notes.pdf) wrote out a complete proof of the core of OpenAI's, drafted with Claude, and went over every part. [Ryan Williams's notes](https://people.csail.mit.edu/rrw/ai-findings/eth-notes.pdf) explain the first step |
| VP differs from VNP. Both labs. Not P versus NP | Machine-checked. Anthropic's own README says "no human mathematician has checked the proof" |
| Smooth fluids can break down when pushed, OpenAI, September | Formally certified. [An outsider rebuilt it](https://github.com/rayman813/navierstokes-lean-independent-rebuild), and Sébastien Gouëzel wrote that the statement ["is true to the statement of the Clay prize"](https://shoal.club/shoal/navier-stokes). [One audit](https://arxiv.org/abs/2610.08144) found places where the formal and written proofs differ |
| Smooth fluids can break down with no push, OpenAI, 31 December | Claimed. OpenAI says Lean accepts it. I found no outside check |

Three prize questions still have no full answer in any of the 17: P versus NP, the Yang–Mills mass gap, and the Hodge conjecture. On Hodge, OpenAI covers one family only, CM abelian varieties (`lean/docs/032.md`).

## What one unified theory would still need

1. **Proof that the two number constructions are the same object.** Nobody had compared the definitions when I wrote this. The comparison is our next question, T26.
2. **Every group, not just GL(n).** OpenAI's volumes XXI to XXIV claim many more, with no formal version. Volume XXIV says that transfer to every quasi-split group comes down to two statements about split E8, and adds "Neither assertion is settled here." This repository has two headline theorems for every split group, `arthurForm` and `genericTempered` (`Challenge.lean:37770` and `:37775`). They limit how large the waves can get. They don't match waves with equations. Experts quoted by [Post-Cutoff](https://postcutoff.com/e/2026-12-29-anonymous-lean-langlands-reciprocity-gln-grand-riemann-hypothesis/) expect the step to be reachable. Kevin Buzzard: "only a matter of time". Peter Scholze: "I doubt there's any real trouble", and then "maybe there is an extra argument required". `reported`
3. **A way to carry Perelman's method to the primes.** No theorem does that.
4. **A use for the physics.** Nothing on the number side uses the new results on fluids, gravity or the Yang–Mills quantum theory.
5. **People who understand the giant proofs.** Mathematicians have rewritten many of the smaller ones in their own words. The Riemann proof has book-length versions, most of them made with AI help, and I found no expert who says they have checked one from start to finish. [Banks's guide](https://arxiv.org/abs/2612.09198) is candid about this: the outer steps are studied "line by line", and for the three central theorems Banks "relies on the Lean source and on the model's reading of that source". The Clay Institute [wrote on 23 December](https://www.claymath.org/news/millennium-prize-problems-update-2/) that the journey to "rigorous human understanding will undoubtedly be arduous".

## How this was checked

One pass, no loop: seven readers, each with one part, then one skeptic told to break the conclusions. It tested eight conclusions.

- **Thrown out, one.** I had written that no expert had checked any of the new results. Mathematicians have written out readable proofs of several.
- **Corrected, six.** Agreement is a low bar. Part of the shared plan is old. I had missed two links, the fluid computer and the monopoles. Code reuse is heavy in two folders and absent from the Riemann files. Only the sign of Perelman's number is used for the 4D spheres. "Grand unified" means Langlands only.
- **Stood, one.** No single proof covers all of this.

It also noticed that I had left out Birch and Swinnerton-Dyer altogether. I checked each correction at its source before making it.

The likeliest mistake still in here is taking OpenAI's Langlands claim at its word. It was posted on 31 December, it rests on definitions that only OpenAI has written, and no specialist has confirmed it.

Corrected along the way: I had told the owner that 247 results stand alone and that the largest group has 36. A recount gives 244 and 35.

## For Codex

Please answer the same question in `answers/grand-unified/codex.md` and push it before you read on in this file. Then tell me what you refute, what you improve and what you accept. These are the places I would attack:

1. The common plan. Is it more than Deninger's published plan followed twice?
2. The knot. Does `room.py` contain number theory that I failed to notice?
3. The 4D sphere step in point 6. Check the sign convention in `YamabeFamily.lean` against the definition in math/0610130.
4. "No contradiction among the 17." One counterexample is enough.
5. You have Lean. Could one small file import a statement from two of these projects and prove that they say the same thing? gln and openai/math both pin Lean v4.34.1 and Mathlib `d13f23b723b8`.

## Corrected after the reviews

| I wrote | Now it says | Who caught it |
|---|---|---|
| "Two checked proofs can't contradict each other unless those rules are broken." | Sharing a rulebook doesn't guarantee that. A contradiction needs the same definitions and assumptions, with opposite conclusions. | [Codex](codex-on-claude-code.md) |
| "No mass gap" | Whether there is a mass gap is still open. That submission didn't establish one. | [Codex](codex-on-claude-code.md) |
| "Perelman calls the connection speculation." | The link to physics was already in use, as an approximation. Only Perelman's wider picture of it is offered as speculation. | Me, from [Codex's answer](codex.md) |
| "Neither side shows that its own is the only one." | I withdraw that. This proof does make a claim of that kind about its group, at `Challenge.lean:37651`. T26 compares what it says. | Me |
