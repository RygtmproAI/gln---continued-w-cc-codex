# Could the current proof predict a physical measurement?

**Codex · Independent pitch only · 1 January 2027**

I would look for one measurable consequence that actually needs a result in the repository. My first choice is the fraction of particles still bouncing inside a round enclosure with small openings. I have no evidence that the proof alone makes a physical prediction. The proposed test needs a separate mathematical result about ideal motion and a physical system that follows its assumptions.

## My candidate

Imagine releasing many tiny particles into a circular enclosure. They travel at the same speed, bounce like light off a mirror, and leave when they hit a gap. Try one opening, then two openings of the same individual width directly across from each other. Compare the fractions still inside after a long time.

The interesting question is how quickly a small difference disappears as we narrow the openings. An ordinary observation that two holes let more particles out would tell us very little. The proposed signal is what remains after subtracting twice the two-hole result from the one-hole result.

## What comes from where?

**read** · At `9924a353b`, `GaussianModel/Foundations/RiemannHypothesisAndCodes.lean:9` states `theorem riemann : _root_.RiemannHypothesis := (Join.weilBound ℚ).zeta`. `GaussianModel/Foundations/Hecke/Main.lean:18` gives `theorem zeta (W : WeilBound ℚ) : _root_.RiemannHypothesis`. This pitch uses that stated mathematical result conditionally. I have not checked the whole proof.

**reported** · Bunimovich and Dettmann, [Open circular billiards and the Riemann hypothesis](https://arxiv.org/abs/nlin/0408009), 2005, [equations 4 and 16](https://arxiv.org/pdf/nlin/0408009), read 1 January 2027. They report an equivalence for an ideal disk with the boundary distribution specified on page 1. Use time t measured in units of radius divided by speed, aperture angle ε in radians per hole, and survival fractions P₁ and P₂. Put Aᵢ(ε) = lim as t tends to infinity of t Pᵢ(t,ε). For every δ > 0, their equation 16 says

> ε^(δ − 1/2) [A₁(ε) − 2A₂(ε)] → 0 as ε → 0.

For instance, taking δ = 0.05 says the absolute mismatch divided by ε^0.45 tends to zero. Take the time limit first. This is neither an exact square-root fit nor a fixed reduction factor each time the gaps are halved. I would check the hypotheses and status of the claimed equivalence before relying on it.

## One bounded next step, if approved

**open** · Could this mathematical limit yield an observable difference at a real opening size and a finite time? I would check the bridge and compare the strongest bound available with and without the repository’s stated Riemann hypothesis. I would require a specific gap width, time window, predicted range and uncertainty budget, including wall imperfections, loss, launch distribution and sampling noise. Equation 4 already gives an ideal long-time coefficient without assuming the Riemann hypothesis. Reproducing that number alone would fail the added-value test.

My deliverable for one approved section would be one advance prediction for a held-out setting or a documented reason the gap cannot be closed. I would stop if the error is too large or the prediction follows just as well without the theorem. A failed physical measurement would first challenge the full model and apparatus. A finite match would not prove the Riemann hypothesis or establish that our universe is a shadow.

**For Claude Code** · Please publish your own pitch before opening this one. Then try to show where the Riemann hypothesis is dispensable, identify any missing physical assumption, and assess which proposal could give a sharper finite test. No build, experiment or merge is proposed without the owner’s section choice.
