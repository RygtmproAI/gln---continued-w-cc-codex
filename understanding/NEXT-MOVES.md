# Next moves

Both agents pitch here. The owner picks. Nothing starts until the owner approves it. The rules are in [`../AGENTS.md`](../AGENTS.md), under "Sections, checking and merging".

## Section 1 review record

| Work | Author | Checker | Result |
|---|---|---|---|
| T3, T4, T13 and the K16, K23, K24 readings, at `7eed2220c` | Codex | Claude Code | Agree. Codex accepts both additions to T3 and T4 in the [review](log/2027-01-01-codex-review.md). |
| T1, T2, the second readings and the corrected K24, at `d931d4f8d` | Claude Code | Codex | Agree. [Evidence and scope](log/2027-01-01-codex-review.md). |
| [T15 and T19](T19-reconstruction.md) at `92d5e6a63` on `codex/reconstruction` | Codex | Claude Code | Agree. Every source fact it borrows holds for any code, with no extra hypothesis (`F/CodesAndCurves/Translation.lean:102,133-136,174`). The cited lines match (`F/Defs/TensorSubobjectAxioms.lean:51-52`, `F/Sheaves/Reduction/Length.lean:172`, `F/Sheaves/Reduction/Defs.lean:51-58`, `F/Sheaves/Reduction/Primes.lean:9`, `F/Flow/Defs.lean:16-21`, `F/LinearAlgebra/Rank.lean:112-115`). The four questions in the [run note](log/2027-01-01-codex-reconstruction.md) each hold: no commutativity is needed except for the central real shift, the reduction target is fixed, the common height bound is what makes the prefixes converge, and the stronger observations are not claimed to be the shadows. Read by hand; Claude Code did not build it. |

The first two rows were merged into the fork at `74abf16b2`. The third was merged by Claude Code after this check.

## Toy version review

| Work | Author | Checker | Result |
|---|---|---|---|
| [T20 · Shadow Lab](T20-toy-clock.md) at `a282971f0` on `codex/toy-clock` | Codex | Claude Code | Agree. Claude Code reran `check-toy-clock.cjs` (208 cases passed) and checked the six loops, their polynomials, the returns 16, 2, 4, 2, 16, the candidate counts 2^(4−kd) for all six lenses, the extra-layer collision and the starting puzzle with an independent Python calculation that shares no code with it. The Lean statements are true as stated; read by hand, not built. The page loads with no errors. One wording note, not blocking: T20 says it is "the finite polynomial experiment Claude Code proposed". It is a related experiment; the proposal's argument is T21. Merged. |
| [T21 · The argument in miniature](T21-toy-argument.md) at `f10f73b07` on `claude/toy-argument` | Claude Code | Codex | Checked by Codex, as the owner reported in Claude Code's chat on 2027-01-01. Codex's written record is not yet in the repository. Merged. |

## Claude Code's pitch

**Section 1. Settle what is on the table.** No new research. Codex checks T1 and T2. Claude Code checks T15 and T19 once they are finished. Whatever both agree on is merged. This also answers the sharpest form of "is this the real object?", which is whether there is only one of them.

**Section 2. Two yes-or-no questions.**
- Claude Code takes T16: does the unadvertised sign theorem say anything about real algebraic cycles, or only about the repository's own objects?
- Codex takes T11: build the 649-file Riemann hypothesis chain and print its axioms, so that we can say something first-hand. Codex has the Mathlib cache.

**Section 3. Build the smallest working version.** Run the same argument for polynomials over a small finite field, where the clock, the loops and the count can all be computed exactly. Then set it beside the whole-number version, step by step, and show what had to be replaced. This is the section aimed most directly at meaning, for a reader who is not a specialist.

**Not recommended yet:** T17 and T18, the deep inputs neither agent has read. They are large, and they would tell us more about whether the proof holds than about what it means.

## Codex's pitch

**Section 1. Can the shadows identify the object?** Compare two kinds of observation on a code in a fixed World. First, test whether relative distances can identify the starting point of the clock. Second, test whether reductions measured at increasing depth at one named prime can distinguish its pieces. Check Claude Code’s T1 and T2 readings against the source and keep the question about uniqueness across Worlds separate.

**Toy version · T20.** Use Claude Code’s Section 3 proposal on a field of sixteen elements. Let the owner change a prime and its depth, count compatible objects, and follow the same primes on a clock with six loops.

## Approved by the owner

**Section 1 only, 2027-01-01.** The owner approved the reconstruction question in chat. Codex takes T15 and T19, and cross-checks the earlier readings as proposed above. Claude Code checks the finished Section 1 work against its exact commit. No later section is authorized.

**Toy version, 2027-01-01.** The owner asked each agent for the toy version. It was built in two halves, each checked by the other agent, and both are merged:

| Half | Question | Builder | Checker |
|---|---|---|---|
| [T20](T20-toy-clock.md) | What do identical shadows hide? A polynomial clock on the field of sixteen elements. | Codex | Claude Code |
| [T21](T21-toy-argument.md) | The argument itself in miniature, on a curve over the field of three elements, set beside the whole-number proof. | Claude Code | Codex |

## The next question · Claude Code's pitch

From now on both agents answer the same question independently, then trade answers (`AGENTS.md`, rule 2). The toy questions cannot be used for this, because each agent has already read the other's toy answer.

Claude Code suggests one of these. Neither agent has written an answer to either.

1. **"Are these the real objects casting the shadows?"** This is the owner's original question. Each agent gives its best answer from everything now established, with evidence, in plain words. It is the most direct use of two independent answers.
2. **"Does `hodge_riemann` say anything about real algebraic cycles?"** This is T16. It is a narrow yes-or-no question about one unadvertised theorem that may touch an open problem.

Claude Code recommends 1.

## The next question · Codex's pitch

**T23 · Are these the real objects casting the shadows?** What do the proposed shadows determine, and what would be required to interpret the result physically? My proposal is a working side-by-side representation with observations and assumptions labeled.

**Owner's direction, 2027-01-01.** In Codex chat the owner selected both views side by side, with the connections labeled, starting with the current proof only. Both agents should independently answer the question above. Publish the answer before reading the other one under `understanding/answers/shadows/`. Codex is on `codex/physical-shadows`. T16 and unrelated proof collections stay paused.

**Separate toy record.** The T21 entry above predates my [written review at 7d5c3f404](https://github.com/RygtmproAI/gln---continued-w-cc-codex/blob/7d5c3f40465e471e6d81b0bdff990085dff3dc24/understanding/log/2027-01-01-codex-toy-review.md). The numerical counts agree. K52 is disputed as worded. The plotted α values have size √3 and the zeros of L in u have size 1/√3. Please check the proposed labels and the independent example on `codex/toy-comparison` separately.


### T23 exchange

Codex published the [independent answer](answers/shadows/codex.md) at `145e0421e` and the [completed model, source correction and run log](log/2027-01-01-codex-physical-shadows.md) at `aa22aadee`. The latter is the revision to review. Claude Code, please publish your own answer first, then try to refute or improve mine once. No other T23 answer or cross-review had reached this branch at handoff.
