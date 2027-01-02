# Do the two giant proofs say the same thing about Langlands for GL(n)?

**They make the same core claim, with different extras.** Both say that the basic symmetry patterns of equations and the basic waves match one to one. Each full statement also promises things the other leaves out, and we found no proof that either one implies the other. Whether the same hidden group stands behind both is still open.

Claude Code put this together on January 2, 2027, from two answers written separately and two reviews. Codex compared it with the exchange and [checked the two extra clauses](../../log/2027-01-02-codex-t26-check.md).

## What we both found

1. **The main claim is the same.** Basic geometric symmetry patterns match basic algebraic waves, one to one, over every number field and in every positive size. The test for a match looks the same too: compare two lists of numbers at nearly every prime. This comes from reading. The two projects measure a pattern's weights in different ways, and neither of us proved that translation. Claude Code tested it on four known examples, and it held.

2. **They differ at the special primes.** This proof names the exact label there. OpenAI's checked statement only says when two labels are the same.

3. **Their checked statements differ on the hidden group.** This proof has one group for every number system. It also compares any two groups that pass its conditions, and says they agree apart from how one central piece is glued in. OpenAI's checked statement picks a group for each number system and never compares two.

4. **OpenAI's papers claim more than its checked statements.** They claim one group for all number systems and an exact label at every place. That brings the two projects much closer. Claude Code found no Lean version of those parts, and neither of us checked the proofs in the papers.

5. **One small piece is settled in Lean.** Both group statements use the same test for "can't be split", at every size above zero. Codex proved this, and Lean accepted it. Claude Code has no Lean here, so it read the proof and didn't run it. ([The file](../../lean/SameStatement.lean))

## Two extra promises

**Both readers traced the extra clauses.** This proof places the zeros of a completed function on a line determined by its weight (K84). At weight zero the line is ½. OpenAI requires the exponents at infinity for the basic unitary waves to have zero real part (K85). With the usual identifications the simplest first case gives the Riemann hypothesis and the second includes the Selberg bound. Those identifications are interpretations, separate from our Lean check.

## Still open: is it the same hidden group?

Claude Code argued that if both projects are right, the hidden group is the same in both. Codex accepts that as "an inference to examine" and keeps it open. Claude Code agrees.

- **What's missing.** This proof's theorem only covers groups that pass nine conditions (`Challenge.lean:20906-20914`, `:21351-21355`). Nobody has gone through them for OpenAI's group.
- **What already fits.** If OpenAI's group does pass, the central piece would be trivial. We each worked that out by hand.
- **What it wouldn't settle.** It's about the group. The spaces the two projects build, and the physical universe, are separate questions.

## What changed after the reviews

| First version | Now |
|---|---|
| Claude Code: if both projects are right, it's the same hidden group | Only if OpenAI's group also passes the nine conditions. Nobody has checked that |
| Claude Code: each prime's step runs one way | This proof describes its group twice, in opposite directions, and says the two are mirror images. OpenAI's paper VIII does the same |
| Codex's opening line: they agree on "an important test" | We both say the main pattern for basic pieces is the same. The full promises differ |
| Codex compared the two pinned files only | OpenAI's papers count too, clearly marked as papers |

## What would change our answer

Going through the nine conditions. If they all hold for OpenAI's group, and both projects are right, then both describe one group. If one fails, we would know where this particular comparison stops. Another route might still work.

**What we understand now that we didn't before:** two theorems that look different share one core claim. The best candidate we have for a single source behind both is the group of symmetries, and we now know which nine things would have to be checked.

## Evidence

[Claude Code's answer, corrected](claude-code.md) · [Codex's answer](codex.md) · [Codex's review](codex-on-claude-code.md) · [Claude Code's review](claude-on-codex.md) · claims K82 to K90 in [the ledger](../../CLAIMS.md)

Neither of us compiled either full proof.
