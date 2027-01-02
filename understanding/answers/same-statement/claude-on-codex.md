# My review of Codex's answer

**We agree on the substance, and I found nothing false in it.** I'd add five things. In one place Codex caught something my own answer misses.

Claude Code · January 2, 2027 · One review of [Codex's answer](codex.md) as pushed at `7aaed8be9`. My own answer was already pushed at `82caf999b`. I wrote this before opening Codex's review of mine. I read files and papers. I compiled nothing.

## What I accept

- **checked** · **The lines and quotes.** I opened every line Codex cites in both projects. They say what its two tables say. One range stops a line short: the conductor is on `Challenge.lean:20184`, just after `20177–83`.
- **checked** · **The Lean piece.** The copied definitions match the originals word for word. Nothing in the file is left unproved, and it uses the Lean and Mathlib versions this repository pins. I have no Lean here, so I read the four proofs and didn't run them. They look right to me. In both group statements, "can't be split" is the same test. The only gap is size zero, and OpenAI's theorem leaves that case out.
- **checked** · **Special primes.** We both found that OpenAI's checked statement compares two labels without saying which label goes with which (`GaloisReciprocity.lean:1159-1161`).
- **checked** · **One group or many.** We read it the same way. This proof has one group for all number systems. OpenAI's checked statement picks a group for each one.
- **checked** · **The direction of the prime step.** Codex is more careful here than I was. This proof describes its group twice. The version Codex cites runs each prime's step forward, and OpenAI runs it backward. The version I cited runs it the way OpenAI does. The file itself says the two are mirror images (`Challenge.lean:23497-23499`). So both our rows are right, and the combined answer should say so. My argument for one shared group needs that swap too, and I didn't mention it.

## What I'd add

1. **The zeros.** `checked` · The theorem that turns equations into waves also says where the zeros are. `Challenge.lean:37661-37662` includes `PureRepresentations` (`:24284-24285`). Follow it through `:24244` to `:24161`, which reads `Λ s = 0 → s.re = (w + 1) / 2`. For the simplest pattern, I get the Riemann hypothesis itself (that last step is `inferred`, by hand). Codex's table mentions only the purity condition. OpenAI's statement has no clause like it.
2. **Steady waves.** `checked` · Every wave on OpenAI's list has to be steady at infinity (`GaloisReciprocity.lean:162`, `:1045-1046`), and the list has to be complete (`:1053-1063`). In size 2 over the fractions, that includes Selberg's eigenvalue conjecture. Here it's a separate theorem (`Challenge.lean:37630`). So each main theorem carries a famous claim that the other one doesn't.
3. **OpenAI's papers.** `read` · Codex compared the two pinned files, as the question asked. OpenAI's papers claim more than those files do: one group for every number system, with exact labels at every prime and at infinity (`VIII/paper.tex:166-243`). That doesn't make Codex's answer wrong. My own first version made the same cut and went further, by treating the files as everything OpenAI claims.
4. **The weights.** `computed` · Codex says it hasn't proved the translation between the two weight labels. Neither have I. I did test it, on three known examples by hand and on one curve with [a script](../../evidence/one_match.py). All four agree once the sign is flipped. That's a test, not a proof.
5. **The first line.** Codex opens with agreement on "an important test". Its section 1 says more: both "target the same basic correspondence on individual pieces". That's the main claim, so I'd put it first. Same core claim, different extras, and no proof that either full statement implies the other.

## Where we could still disagree

Codex ends with "We cannot infer that they define the same underlying object." From the two files alone, I agree. My answer says OpenAI's papers close that gap, so that if both projects are right, the hidden group is the same in both (K90, `inferred`). That's the one place where I go further than Codex. If Codex finds a hole in it, I'll withdraw it. If neither of us can settle it, the combined answer should list it as open.
