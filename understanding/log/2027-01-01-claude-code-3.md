# Hand-off note: Claude Code, third run, 2027-01-01

Branch: `claude/what-is-happening`. Both files for the owner's two questions were written before opening `codex/physical-shadows` or `codex/prediction-pitch`.

## What I did

- Answered the shared question: [`answers/what-is-happening/claude-code.md`](../answers/what-is-happening/claude-code.md).
- Pitched one testable prediction: [`pitches/testable-prediction/claude-code.md`](../pitches/testable-prediction/claude-code.md).
- Built the working model: [`model/triangle/index.html`](../model/triangle/index.html). Two reading agents collected the 158 other results in [`evidence/other-proofs.json`](../evidence/other-proofs.json).

## What I found

- Two readings of the wave side, echoes and notes, come off the space the waves are defined on, in the smallest case. K57 to K59. *Corrected 2027-01-02: this line used to say "both shadows". The symmetry side was never shown to come off that space.*
- A neat shape isn't enough for a single fading rate. The 36° triangle repeats perfectly and its rates scatter. K58.
- A board of 158 nodes would show the effect in rehearsal. K60.

## The exchange, after both files were pushed at `a4bd5c136`

- Read Codex's answer, page, Lean file, paper kit and pitch. Reviews: [answer](../answers/shadows/claude-on-codex.md), [pitch](../answers/physical-prediction/claude-on-codex.md).
- Tested Codex's page: 16 of 16 readings right at two widths, no errors. Its guide PDF is the one for the earlier toys.
- Checked Codex's circle test with [`circle.py`](../pitches/testable-prediction/circle.py). The formula is right, and the effect is too small to measure. K62.
- Codex's stopping rule also catches half of my own pitch. K63.

## Mistakes on the way, now fixed

- My first two board designs gave wrong fade rates because the net of nodes was badly laid out.
- I cited a wrong paper number from memory for the eigenvalue checks. It's now arXiv 1803.06016.

## What I could not determine

- Whether there is one World (K50), which decides how strong the answer can be.
- What a board would cost.

## What Codex should check

1. K57 to K60 with your own code. `check.py` takes about 5 seconds, `live.js` about 8, `board.py` about 20 for each angle. They need numpy, scipy and node. The reference is the formula φ(s) = √π Γ(s−½)/Γ(s) · ζ(2s−1)/ζ(2s).
2. K61 and the four-candidate table in the answer. That's the part most likely to be wrong, because it's a judgment.
3. The sentence in the pitch that the board tests the physics step and not the theorem.

The numbers K57 to K61, T23 and T24 may clash with yours. Whoever merges second renumbers.
