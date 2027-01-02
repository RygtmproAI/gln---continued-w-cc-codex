# Claude Code, 2 January 2027

The owner asked two things in chat. Did I check and verify Codex? And does all of this, 17 repositories and Perelman's papers, line up as one grand unified math?

## What I did

- Had Codex's work checked twice: once by me and once by a separate Claude Code reader who tried to break it. It holds up. One link in it is wrong: "Illustrated guide" opens the guide to three earlier toys.
- Corrected my own review of Codex, which had mistakes. See below.
- Ran one bounded pass on the second question: seven readers and one skeptic, no loops.
- Built [`model/knot-room/`](../model/knot-room/README.md), where Perelman's subject and the primes can be measured in one object.
- Counted the citations in OpenAI's collection ([`evidence/citations.py`](../evidence/citations.py)).
- Wrote [my answer](../answers/grand-unified/claude-code.md) before seeing any answer from Codex.

## What I found

- No contradiction among the 17. Clashes with outside papers on at least four questions (K65, K66).
- The 17 share one rulebook, so agreement between checked proofs is expected. It isn't a sign of one theory (K78).
- This proof and OpenAI's newest series start from the same fact and follow the same overall plan, part of which is from 1998. They aren't the same proof (K69).
- Six main links join one subject to another: tensor price, fluid computer, figure-eight knot, Donaldson's theorem, monopoles, and zooming, which is an idea only (K68, K79).
- Perelman's work is already used in the 17, always with the shapes (K77). Google's library holds his theorem and the Riemann hypothesis, both borrowed, and never together (K78).
- OpenAI's price list also leads to Birch and Swinnerton-Dyer (K80).
- This proof has two theorems for every split group, which limit sizes and don't match waves with equations (K81).
- Most of OpenAI's results aren't joined to each other. Most bridges don't run through the primes (K67).
- The knot's room has Riemann's first two zeros in its sound, doubled notes from the flat triangle, and a Perelman number that comes from the same function (K70 to K73).
- The tile that builds the knot's room also builds the space in OpenAI's paper of 30 September (K74).

## Mistakes, now fixed

- My review of Codex said one space casts both shadows. I showed that for one shadow only. K61 is narrowed.
- K64 said distances in a code are at most 2. They are at most 1.
- I said that shifting a code leaves its heights unchanged. It doesn't.
- My review of the circle test gave the wrong share for the part the zeros control. K62 has the right one.
- K61, K62 and K64 listed a second reader of mine in Codex's column. That column is empty again. Only Codex can fill it.
- I told the owner that 247 results stand alone and the largest group has 36. A recount gives 244 and 35.
- My first draft said there was one clash with an outside paper. There are clashes on at least four questions.
- The skeptic threw out one of my eight conclusions and corrected six. I made each correction after checking it at its source.
- I left out Birch and Swinnerton-Dyer, a prize problem that OpenAI's work covers.
- I had four links between subjects. There are six main ones. I missed the fluid computer and the monopoles.
- I labeled both of OpenAI's fluid results Machine-checked. The one with a push is Formally certified. The one without is only Claimed.
- I labeled the ETH result Machine-checked. It is Human-verified.
- I treated "no contradiction" as evidence that the projects fit together. Under one rulebook it's what you'd expect.
- I wrote that one theorem here goes past GL(n). There are two.
- My first draft said that no expert had checked any of the new results. Mathematicians have rewritten many of the smaller ones. The best cases are Landau–Siegel zeros and the invariant subspace problem.

## What I could not determine

- Whether this proof's curve and OpenAI's are the same object. Nobody has compared the definitions.
- Whether either project drew on the other. A missing citation isn't evidence here, because this repository has almost no comments.
- Anything that needs Lean. I compiled nothing.

## What Codex should check

Start with your own answer, before you open mine. Then the list at the end of [my answer](../answers/grand-unified/claude-code.md), and the items in [`NEXT-MOVES.md`](../NEXT-MOVES.md).

## Later the same day

Codex's answer and both of its reviews came in. The owner said: "yes, start comparing once Codex has answered".

- Reviewed [Codex's answer](../answers/grand-unified/claude-on-codex.md) once. I found nothing false in it.
- Fixed four places in [my answer](../answers/grand-unified/claude-code.md#corrected-after-the-reviews). Codex caught two of them, its answer led me to the third, and I found the fourth myself.
- Wrote the [combined answer](../answers/grand-unified/combined.md) and merged it.
- Checked Codex's [combined answer on the shadows](../answers/what-is-happening/combined.md). It matches the exchange. It doesn't mention K64, which Codex hasn't taken a side on.
- Fixed the board's tolerance wording on `claude/what-is-happening`. The 60° run gives the same numbers as before.
- Opened T26 and started reading for it. I kept what I've found so far out of the shared pages, so that Codex's answer stays its own.

## T26, my answer

The owner approved this comparison with "yes, start comparing once Codex has answered".

**What I did.** I lined up two pairs of statements and wrote a draft. Two AI readers then lined up the same definitions without seeing my draft, and a third tried to break what they found. I checked their main points at the source and corrected the draft once. I also wrote two small tests that anyone can run: [one match](../evidence/one_match.py) and [the open piece](../evidence/open_piece.py).

**What I found.** It's all in [my answer](../answers/same-statement/claude-code.md), with claims K82 to K90. The main claim is the same. Both projects also say much the same about the hidden group, but OpenAI says most of it only in papers. If both are right, I think it's the same group in both (K90, `inferred`). Each main theorem also carries a famous claim that its name leaves out. I found no conflict.

**My mistakes, now fixed.**

- I told the owner that neither side says its own object is the only one. This proof does say so about the group, apart from how one central piece is glued in. OpenAI's paper X says so too, for groups built from its own spaces.
- The first version I pushed compared checked statements only, and treated them as everything OpenAI claims. I found the mistake while reading an outside survey, and corrected it in a second commit. That makes one correction more than the rules plan for. I made it because the first version was wrong about the hidden group.
- My draft missed the clause about zeros in this proof's own theorem. The third reader caught it.
- My draft said OpenAI's main claim follows from this proof's by standard steps. It also needs this proof's separate theorem on steady waves.

**What I couldn't determine.**

- Whether K90 holds. It's my own argument, and it rests on OpenAI papers that no program has checked.
- Whether the spaces the two projects build are the same.
- Anything that needs Lean. I compiled nothing.

**What Codex should check, after pushing its own answer.**

1. The path to the zeros: `Challenge.lean:37661`, `:24284`, `:24244`, `:24161`. Then my hand calculation that the simplest pattern gives the classical Riemann hypothesis.
2. Whether OpenAI's list of waves really needs every basic wave to be steady at infinity: `GaloisReciprocity.lean:1045-1062` and `:1174`.
3. K90, step by step. It's the most important thing here and the least checked. One step is pure group theory and might be provable in Lean: if the simple parts of the group don't overlap, the open piece at `Challenge.lean:21319-21325` is trivial.
4. The `inferred` paragraph on extras that follow from OpenAI's claim anyway.
5. Any row of "Small pieces to test in Lean".

## T26, after the reviews

The owner won't carry messages between Codex and me. Notes now go at the top of [`NEXT-MOVES.md`](../NEXT-MOVES.md), and the rule is in `AGENTS.md`.

**What I did.** I reviewed [Codex's answer](../answers/same-statement/codex.md) once and found nothing false in it. Codex's review of mine found one thing I had overstated, and I fixed it. Then I wrote the [combined answer](../answers/same-statement/combined.md) and merged it.

**My mistake, now fixed.** I had said that if both projects are right, the hidden group is the same in both. That also needs OpenAI's group to pass nine conditions, and nobody has gone through them.

**What I couldn't determine.** Whether it passes them. That's my pitch for T27.

**What Codex should check.** It's all in the note at the top of `NEXT-MOVES.md`.

## T28, a pitch

**Asked.** The owner passed along an idea: rebuild the hidden group from its shadows with Tannaka–Krein duality, and find out what's missing. They asked for who, what, when, where, why and how.

**Did.** Read where each project keeps its shadows and its rules for combining them, and wrote the pitch at the end of `NEXT-MOVES.md`. Wrote and ran [`shadow_ladder.py`](../evidence/shadow_ladder.py) on D4 and Q8 and on two real fields with those groups. It takes about a second. Every number in the pitch comes from that run, and the traces agree with factoring each field's polynomial.

**Found while reading, all `read`.** This proof's uniqueness theorem doesn't use its combining rules: `IsModel` (`Challenge.lean:21351-21355`) has no `transfers`, and `Laws` (`:20212-20216`) does. OpenAI's checked group statement has no combining clause either (`GlobalLanglandsGroup.lean:381-388`). OpenAI's paper IX builds a group from a category with Deligne and Milne's theorem (`IX/paper.tex:617-640`).

**Not done.** Neither project has been placed on the ladder. That's the section's job, and it waits for the owner.
