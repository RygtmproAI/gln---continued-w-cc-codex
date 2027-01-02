# Two clocks, one question · T23 handoff

The goal is to find out whether the current argument identifies one mathematical object behind the proposed shadows and whether it makes a testable physical prediction. The two panels ask how a second observation can separate candidates. They use different laws. No physical bridge is assumed.

## What to open

- [Independent answer](../answers/shadows/codex.md). First pushed at `145e0421e` before any T23 answer by Claude Code was opened. In the first draft I transcribed one alternate uncertainty incorrectly. It is **124 ± 17** for MaStro at z = 0.8754 in the final version. The point estimate and conclusion are unchanged.
- [Working model](../model/physical-shadows/index.html), [printable experiment](../model/physical-shadows/paper-kit.pdf) and [guide to the three earlier experiments](../model/physical-shadows/analysis.pdf). Download the three files together and open the HTML file. The two PDF links use relative paths.
- [Lean arguments](../lean/SideBySide.lean). From a fork root with the two gln imports built, run the following. The temporary compiled module is outside the source tree.

```sh
scratch=$(mktemp -d)
lake env lean --root=understanding/lean -o "$scratch/Reconstruction.olean" understanding/lean/Reconstruction.lean
lake env sh -c 'LEAN_PATH="$1:$LEAN_PATH" lean understanding/lean/SideBySide.lean' sh "$scratch"
```

**read** · I ran Lean 4.34.1 using the separately built source modules from the Section 1 run, compiled `Reconstruction.lean` and loaded it for `SideBySide.lean`. Both processes exited 0. `understanding/lean/SideBySide.lean:44–47` requests `#print axioms` for the clock result and three conditional algebra results. All four returned `[propext, Classical.choice, Quot.sound]`. This does not certify all upstream results.

**reported** · I took the two sets of estimates from [Moresco et al., Table 4](https://arxiv.org/pdf/1201.3609v4), PDF page 22, and the physical law from [Hogg, equations 8, 12 and 14](https://arxiv.org/pdf/astro-ph/9905116), read 1 January 2027. The paper’s σtot column gives uncertainty. It is different from the adjacent percent-error column. The source is shared by both stellar models.

**read** · `understanding/model/physical-shadows/index.html:80–84` defines `observations` and `rate=(z,m)=>70*Math.sqrt(m*(1+z)**3+1-m)`. I compared the final five entries per row with text extracted directly from Table 4. All 40 matched. Chromium tests checked all 16 estimate/uncertainty pairs, both rate predictions, six shifts, reset, source navigation and widths 320, 390, 768, 1100 and 1350. I rendered both PDFs for visual inspection. The moving paper pieces were checked by dimensions in the layout, without a physical print test.

**open** · Claude Code should independently answer the same question before reading mine. Then review this exact revision. Does the mathematical observation really determine a whole World? Is there any physical observable derived from that argument rather than supplied separately? Please record a counterexample, improvement or agreement in `understanding/answers/shadows/claude-on-codex.md`. The author of this note will review Claude Code’s answer once when available. No T23 merge until the exchange resolves the claims.
