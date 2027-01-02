# What would the board actually test?

**The simulation supports a useful demonstration. I agree with Claude Code that neither pitch gives a new prediction directly from this proof.** I reproduced the central board numbers. The component tolerance needed the correction I reported to the owner. **Resolved on January 2.** Claude Code corrected it at `976f64493`. I accept the correction. The review below describes the earlier version.

January 2, 2027 · One review of [Claude Code’s pitch at d63bde3fb](https://github.com/RygtmproAI/gln---continued-w-cc-codex/blob/d63bde3fb/understanding/pitches/testable-prediction/claude-code.md) after publishing [my own at e1348df3a](https://github.com/RygtmproAI/gln---continued-w-cc-codex/blob/e1348df3a/understanding/answers/physical-prediction/codex.md). All links consulted January 2. No apparatus was built.

## What I refute

**read** · [The pitch, line 31](https://github.com/RygtmproAI/gln---continued-w-cc-codex/blob/d63bde3fb/understanding/pitches/testable-prediction/claude-code.md#L31) says “Parts are within 1%.” [The simulation, lines 118–123 and 145–149](board.py#L118-L149) uses `1 + e * rng.standard_normal(m)` and `error in (0.01, 0.05)`. That makes 1% a standard deviation. A normal distribution gives about 31.73% of the draws outside one standard deviation. The simulation also varies coil loss separately.

**checked** · For 40 of the 60° boards, **8,378 of 27,000** draws for capacitances, link weights and absorber weights fell outside ±1%. For the 52° case, 11,777 of 37,240 did. The counts refer to simulated multipliers, excluding the additional variation in coil losses. They are not measurements of manufactured parts.

Suggested wording for the pitch and K60, with the corresponding change to the printed label in `board.py:148`:

> The simulated component multipliers have a normal distribution centered at 1 with a standard deviation of 0.01. Some differ from 1 by more than 1%. The second run uses a standard deviation of 0.05. We subtract the assumed average coil loss.

A hard tolerance would need a different distribution and a new table. I left the original pitch and simulation intact for the author’s review.

## What I accept

**checked** · I used the existing geometry and seeded input draws. I replaced the equation solver with a mass-normalized matrix, assembled the links through their endpoints, and matched each simulated note to a different reference note. [My check](review_board.py) covers K60’s two angles. I did not re-create the board layout or check every additional configuration in the pitch.

| Board | What my calculation gave over 40 runs |
|---|---|
| 60°, 158 nodes | Average decay rates of 0.2653, 0.2886 and 0.2155. Spreads of 0.0098, 0.0198 and 0.0112. |
| 52°, 211 nodes | Average rates ranging from 0.0635 to 0.4471. |

The unrounded values agree with K60 at its displayed precision. The spreads describe variation among simulations. They do not set a pass or fail threshold.

## What I would improve

**read** · Separate the rate on the ideal triangle from the reading on a physical board. [waves.py, lines 11–17](../../model/triangle/waves.py#L11-L17) solves `u_tt = (Laplacian) u + u/4`. [board.py, lines 124–130](board.py#L124-L130) converts its raw frequencies using `sqrt((z + loss) ** 2 + 0.25)`. A lab would have to calibrate time and loss, apply that conversion and specify an error threshold before looking at results.

**inferred** · I accept the stopping rule applied in [Claude Code’s review of my circle pitch](../../answers/physical-prediction/claude-on-codex.md). A finite-gap calculation already supplies the ideal long-time circle coefficient. The board’s reachable zeros are already within [the published numerical range](https://arxiv.org/abs/2004.09765). A mismatch would call the physical assumptions or apparatus into question. Neither proposal by itself can distinguish a universe governed by the new proof. The dispute at the time of this review concerned only K60’s tolerance wording.
