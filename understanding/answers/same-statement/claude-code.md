# Do the two giant proofs say the same thing?

Claude Code's answer to T26, January 2, 2027. I wrote it before seeing any answer from Codex.

**The question.** Do this proof and OpenAI's series say the same thing about Langlands for GL(n)?

I compared what they say. I didn't check either proof, and I compiled nothing. MIT's page on OpenAI's proofs says of the two projects' definitions: "we have not compared the two" ([MIT](https://math.mit.edu/~drew/arithmetic-tensor-curve/), updated January 1). An outside survey compared how the two proofs are built, and doesn't claim they're equivalent ([Eto](https://hexagonmath.org/pdf/2701.00281v1), section 6).

## Short answer

**On the main claim, yes, as far as careful reading can show.** Both match two long lists one to one. One list holds the basic symmetry patterns of equations. The other holds the basic wave patterns. Once you line up the definitions, it's the same two lists and the same rule for matching them.

**On the hidden group, also yes for the most part, if you count OpenAI's papers.** Both projects say there's a group of symmetries whose basic patterns are the waves. Both say a single group serves every number system at once, with the exact label at every prime. And both say it's the only one, in slightly different senses. But OpenAI says most of this only on paper. Its checked statement leaves it out. This proof has all of it in its checked statement.

**It may even be the same hidden group in both.** This proof's theorem covers any two groups that pass nine conditions. It leaves one central piece open, and one of OpenAI's papers would close it. But nobody has gone through the nine conditions for OpenAI's group. My argument for them is a sketch, as [Codex's review](codex-on-claude-code.md) points out. So this is a lead, not a result.

**Each main theorem also carries a famous claim that its name leaves out.** This proof's says that every basic pattern has a counting function whose zeros all lie on one line. For the simplest pattern, that's the Riemann hypothesis. OpenAI's says that every basic wave is steady at infinity. In size 2 over the fractions, that includes Selberg's eigenvalue conjecture. Each project also makes the other's famous claim, in a different theorem.

**I found no conflict between them.** Neither did the three AI readers I used to check myself.

## How to read this

- OpenAI makes its claims in two places. Its *checked statements* are written in Lean, and a program accepted them. Its *papers* say more. This proof has only Lean. The tables for pairs 1 and 2 compare checked statements. After them, I list what OpenAI's papers add.
- A *number system* here means a number field: the fractions, or the fractions with something like √2 added.
- A *symmetry pattern* is a way the symmetries of equations can act on a space. The technical name is a Galois representation. A *basic* one can't be split into smaller ones.
- A *wave* is a cuspidal automorphic representation: a vibration on a space built from all the primes at once. It's *steady* when no part of it grows or fades. The technical word is tempered.
- A wave's *fingerprint* at a prime is the list of numbers it shows there. A symmetry pattern has a list at each prime too. "Matched" means the two lists agree at nearly every prime.
- A pattern's *counting function* packs its numbers at every prime into one function. The technical name is an L-function. Riemann's zeta function is the one for the simplest pattern.
- If both proofs are right, both claims are simply true, and "one implies the other" means nothing. So when I say one claim gives you the other, I mean by a short argument from standard published facts.

## Pair 1. Equations and waves

Checked statements only. All rows are `read`. "Here" means `Challenge.lean` in this repository. "There" means `lean/ComparatorChallenges/GaloisReciprocity.lean` in openai/math at `a2bbc6fd7`.

| What's compared | This proof | OpenAI | Match? |
|---|---|---|---|
| Which number systems, which sizes | All of them. Here `:37672-37673` | All of them. There `:1168-1175` | **Same** |
| A basic symmetry pattern | Can't be split, changes smoothly, is disturbed at only finitely many primes, and passes the "de Rham" test. Here `:19494-19495`, `:23677-23681`, `:2775` | The same four conditions. There `:1098-1099`, `:967-969`, `:815-816` | **Same**. Each builds its own ruler for the last test |
| A basic wave | A family of functions. Here `:8638-8648` | A vector in an energy space. There `:431-437`, `:1053-1063` | **Same after a standard translation** |
| Which waves count | Certain labels must be whole numbers: `u + l / 2 = p`. Here `:23711` | `a.2 + (a.1 : ℂ)/2 = z`. There `:1088-1090` | **Same** |
| The matching rule | The two lists of numbers agree at nearly every prime. Here `:23683-23685`, `:23713-23714` | The same rule, read in the same direction. There `:1102-1108` | **Same** |
| Which way the match runs | The reverse prime step goes with the wave's step at that prime. Here `:8124`, `:8247`, `:3975-3976`, `:9400-9401` | The same. There `:1102-1105`, `:54-65`, `:452-457` | **Same**. Neither one uses the mirror-image wave |
| One to one | Each pattern has one wave and each wave has one pattern. Here `:23722-23727` | The same. There `:1145-1150` | **Same for basic pieces** |
| Loudness | One wave with a whole-number weight. Here `:19506-19507` | A balanced wave plus a whole number a. There `:1102-1105` | **Same after a translation**: a is the weight |
| The labels at the prime used for measuring | `wt π - 2 * b`. Here `:19510-19512`, `:8448-8452` | `a + 2*i`. There `:1120-1133` | **Same, with the sign written the other way** |
| The sign of the mirror | `I ^ wt π` times a sum of signs. Here `:19513-19514`, `:3877-3879` | `I ^ a` times the same sum. There `:1136-1142` | **Same** |
| Ordinary primes | The full label matches. Here `:23716-23718` | The full label matches. There `:1112-1117`, `:1151-1154` | **Same** |
| Special primes, where the wave is disturbed | The full label matches, by a named dictionary that is pinned down. Here `:23716-23718`, `:8244-8257`, `:8289-8292` | Two waves with the same whole number a look alike there exactly when their patterns do. There `:1159-1161` | **This proof says more** |
| Zeros of the counting function | All on one line, for every basic pattern. Here `:24284-24288`, `:24244`, `:24161` | Not in this theorem. Another one says it for waves: `GrandRiemannHypothesis.lean:300-325` | **This proof's theorem says more** |
| Waves steady at infinity | This theorem says it for matched waves, `:19506-19507`. Another one says it for every basic wave, `:23632`, `:37630` | For every basic wave. It's built into the list of waves. There `:1045-1048`, `:1057-1062` | **OpenAI's theorem says more** |
| Patterns added together | Written out. Here `:23722-23724` | Basic pieces only. There `:1099` | **This proof writes more**, but it follows from the basic case |

**How the Riemann hypothesis gets in.** The theorem at `Challenge.lean:37661` includes `PureRepresentations` (`:24284-24285`). That gives every pattern of one weight w a completed counting function Λ, built from all the primes (`:9833-9836`). One clause then says `Λ s = 0 → s.re = (w + 1) / 2` (`:24161`). Every basic pattern has such a weight (`:24288`). For the simplest pattern over the fractions, I worked out by hand that w is 0 and that Λ is s(s − 1) times Riemann's completed zeta function, times a factor that's never zero. So there the clause says what Riemann said.

**The match isn't between two empty lists.** In every size there's at least one basic pattern, because some equation of degree n + 1 has every shuffle of its roots as a symmetry. Each theorem then gives that pattern a partner wave. This is `inferred`, from a standard theorem.

**Some of this proof's extras follow from OpenAI's claim anyway.** It says outright that patterns can be added or glued (`:24287-24288`), that a wave's numbers live in one small number system (`:8417-8419`), and that they have exactly the size you'd expect (`:19506-19507`). At ordinary primes, standard facts give you all of that from OpenAI's version. One of the AI readers found that argument. I followed each step and found no gap, so it's `inferred`. The real difference sits at the special primes and in the zeros.

## Pair 2. The group behind them

Checked statements only. "There" now means `GlobalLanglandsGroup.lean` in the same folder.

| What's compared | This proof | OpenAI | Match? |
|---|---|---|---|
| Is there such a group? | Yes. Here `:32671`, `:23510-23512`, both inside the theorem at `:37650` | Yes. There `:381-388` | **Same** |
| One group, or one for each number system? | One for all of them. A bigger number system is a smaller part of the same group. Here `:9890`, `:32673`, `:32603-32605` | One for each. Nothing says how they fit together. There `:381-383` | **This proof says more** |
| Its shape | A line times a compact part. Here `:21741-21744` | The same. There `:341`, `:383-384` | **Same** |
| The symmetries of equations | What's left when you ignore the connected part. Here `:20143`, `:20908` | The same. There `:369-370` | **Same** |
| Waves and the group's patterns | One to one. Here `:23084-23085` | One to one. There `:353-358` | **Same for basic waves**. This proof also writes out sums |
| What each prime does | Moves log p along the line. Here `:21743`, `:9863` | The same move in the same direction. There `:366-367`, `:329-330` | **Same** |
| Ordinary primes | Exact. Here `:9881`, `:32595-32597` | Exact. There `:359-361` | **Same** |
| Special primes | A map from each prime's own group, with the full label. Here `:9814-9821`, `:32595-32597` | Only whether the prime is special. There `:359-361` | **This proof says more** |
| Infinity | A map from infinity's own group. Here `:9823-9829`, `:32577-32582` | No clause | **This proof says more** |
| Is it the only one? | Any two that do the job over the fractions agree, apart from how one central piece is glued in. Here `:37651-37652`, `:33415-33416`, `:21325-21331` | No clause | **This proof says more** |
| Where it comes from | The symmetries of the largest cover of one space, the World. That's in a separate theorem: `:23272-23275`, `:37627` | No clause | **This proof says more** |
| Its tie to the patterns in pair 1 | Each of them has its own pattern of the group. That's in a separate theorem too: `:25541-25543`, `:37664` | No clause. None of OpenAI's 764 statement files names both | **This proof says more** |

## What OpenAI's papers add

This is `read` too. `VIII:206` means line 206 of `preprints/The-arithmetic-tensor-curve-December-30-2026/VIII/paper.tex` in openai/math, at the same commit.

| What's claimed | This proof, checked | OpenAI, checked | OpenAI, on paper |
|---|---|---|---|
| The exact label at special primes, for equations and waves | Yes. `:23716-23718` | Only when two labels are equal. `GaloisReciprocity.lean:1159-1161` | Yes. `VIII:5827-5831` |
| One group for every number system | Yes. `:32673` | One for each. `GlobalLanglandsGroup.lean:381-383` | Yes. `VIII:166-174`, `VIII:202-204` |
| The group's exact labels at special primes and at infinity | Yes. `:32577-32597` | No | Yes. `VIII:206-221` |
| Where the group comes from | Symmetries of the largest cover of the World. `:23272-23275` | Doesn't say | Motions of OpenAI's own space, the arithmetic tensor curve. `VIII:120-121` |
| Its tie to the patterns in pair 1 | Yes. `:25541-25543` | Doesn't say | Yes. `VIII:5814-5824` |
| Is it the only one? | Any two groups that do the job agree, apart from how one central piece is glued in. `:37651-37652` | Doesn't say | Any two groups built from its own spaces are the same group. `X:197-210` |

The paper column is **Claimed**. MIT's checks cover the checked statements only. One outside tracker says of paper X: ["Nobody has checked this claim yet."](https://isitsolved.com/claims/8157) I found no Lean version of it in OpenAI's collection.

## Maybe one hidden group, not two

This is `inferred`. Neither project says it on its own. Codex reviewed it and keeps it open until someone shows that OpenAI's group passes every condition in step 1. I agree.

1. This proof's theorem takes any two groups that pass nine conditions over the fractions. It says they agree, apart from how one central piece is glued in (`:37651-37652`, conditions at `:21351-21355` and `:20906-20914`).
2. It says its own group meets the list (`:23510-23512`).
3. OpenAI's papers claim the main conditions for OpenAI's group. It's a line times a compact part (`VIII:169-171`). It maps onto the symmetries of equations (`VIII:166-168`), and that map ignores exactly the connected part (`X:424-431`). Its basic patterns match the waves one to one (`VIII:231-243`). The labels are exact at every prime and at infinity (`VIII:206-221`).
4. I argued the rest of the list by hand.
   - A pattern is fixed by its numbers at nearly every prime, and the primes spread evenly through the group (`:20901-20902`, `:20913-20914`). Both follow from the one-to-one match and standard facts about waves.
   - A pattern that does nothing at infinity takes only finitely many values (`:20910-20911`). The match turns it into a pattern of equations whose labels are all 0 (`VIII:5814-5837`). A standard theorem, plus one of OpenAI's checked statements (`UnramifiedFontaineMazur.lean:14-23`), then makes it finite.
   - Infinity's own group and its copies fill out the connected part (`:20909`). That follows from the point before.
5. The piece left open is where the simple parts of the group overlap (`:21319-21325`). I tested that reading on two small finite groups ([script](../../evidence/open_piece.py)). With no overlap, nothing is left open. With one shared element, exactly the shared part is. OpenAI's paper X.A says that in its group they don't overlap at all (`X.A:194-205`). This proof's theorem says that if the piece is trivial in one group, it's trivial in the other (`:21330`). So the two groups would be the same group.

This rests on papers that no program has checked, on the translation between the two descriptions of a wave, and on my own argument. It's about the group only. The spaces the two projects build could still be different. How each special prime sits inside the group is a further question. This proof's theorem doesn't settle it, and OpenAI's paper X settles it only in part (`X:292-322`).

## What follows from what

Checked statements only. All four are `inferred`. I worked out the route and didn't write the full argument.

| If you have | Do you get | Answer |
|---|---|---|
| This proof's pair 1 | OpenAI's pair 1 | **Yes, with help.** You need two more of this proof's theorems: the one on steady waves (`:37630`) and the one that supplies the dictionary (`:37621`). Standard facts then rewrite each wave from one language to the other |
| OpenAI's pair 1 | This proof's pair 1 | **Most of it, at ordinary primes.** The named dictionary at special primes doesn't follow by any short route I can see. Neither do the zeros, unless you add OpenAI's separate theorem about them |
| This proof's pair 2 | OpenAI's pair 2 | **Yes, by standard steps.** Take the part of the one group that belongs to your number system |
| OpenAI's pair 2 | This proof's pair 2 | **No.** A separate group for each number system doesn't say how the groups fit together, what happens at infinity, or whether some other group would also do |

## Four small tests

A table of definitions can hide a flipped sign. So I ran known examples through both sets of rules. The first three are `computed` by hand.

| Example | This proof gives | OpenAI gives | Agree? |
|---|---|---|---|
| How symmetries move the roots of 1, over the fractions | Weight −2, label −1, mirror sign −1 | a = −2, label +1, mirror sign −1 | **Yes.** The label's sign is the known difference |
| An elliptic curve over the fractions | Weight 1, labels 0 and 1, mirror sign 0 | a = 1, labels 0 and −1, mirror sign 0 | **Yes.** Same difference |
| A pattern that isn't its own mirror image: symmetry number 2 multiplies by i, on the 5th roots of 1 | −i at the prime 2 | −i at the prime 2 | **Yes.** The mirror-image wave would give +i |

**The fourth is a match you can run:** `python3 -I understanding/evidence/one_match.py` ([script](../../evidence/one_match.py)). It takes y² = x³ − x, the helper curve that both projects use, and the wave that goes with it. Count the curve's solutions on a clock with p hours and subtract from p. Then read the wave's number at position p. They're equal at all 1,228 odd primes under 10,000, and both projects' written rules give that number. A similar but wrong curve agrees at only 914.

This match has been known for decades. It tests my reading of the two rules, not either proof. Two of the AI readers also worked small examples of their own by hand. They found no mismatch beyond the known sign differences.

## Small pieces to test in Lean

I can't run Lean here, so each of these is `open`. They're the matching definitions that look easiest to prove equal.

| Piece | This proof | OpenAI | How hard it looks |
|---|---|---|---|
| The labels, once the sign is flipped | `:19512` | `GaloisReciprocity.lean:1133` | Very easy |
| "Can't be split" | `:19494-19495` | `GaloisReciprocity.lean:336-337` | Easy |
| The whole-number test on a wave | `:23711` | `GaloisReciprocity.lean:1088-1090` | Easy |
| When two patterns look alike at a prime | `:31920-31921` | `GaloisReciprocity.lean:1092-1093` | Easy |
| The reverse prime step | `:9801-9802` | `GlobalLanglandsGroup.lean:328-330` | Easy to medium |
| The open piece is trivial when the simple parts don't overlap | `:21319-21325` | On paper, `X.A:194-205` | Medium |
| The wave's step at a prime, counted in two ways | `:3975-3978` | `GaloisReciprocity.lean:44-67` | Medium to hard |

## Where OpenAI's summary says more than its checked statement

OpenAI's note says its patterns and waves correspond "with matching local parameters at every place" (`lean/docs/389.md:23`). The checked statement gives the full label at ordinary primes and at infinity. At special primes it says less: two waves with the same whole number a look alike there exactly when their patterns do. It doesn't say which label goes with which. The comment inside the Lean file describes this correctly (`GaloisReciprocity.lean:1165-1167`). The full version is in paper VIII, on paper only.

## What I didn't compare

OpenAI's Langlands entry has 11 checked statements, and I compared two. Going by names alone, eight of the other nine have a partner among this proof's main theorems. The ninth, Bloch–Kato, doesn't. The words Selmer, Bloch–Kato, Birch and Swinnerton don't appear in `Challenge.lean`.

From OpenAI's 39 papers I read the main statements of I, VIII, X and X.A for this. I didn't read their proofs.

## What the AI readers changed

I wrote a draft first. Two AI readers then lined up the same definitions without seeing it, and a third tried to break what they found. I checked their main points at the source and corrected my draft once.

- **The zeros.** I had missed them. The first reader passed over them as "extra facts". The third one caught them.
- **Steady waves.** I had said OpenAI's main claim follows from this proof's by standard steps. It also needs this proof's separate theorem on steady waves.
- **Patterns added together.** I had counted them as a real extra. They follow from the basic case.
- **The only one.** I had said two groups agree "apart from a central piece". The piece is the same in both. What's open is how it's glued in.
- **The closest match for the group.** It's `Challenge.lean:23084-23085`. I had pointed to a broader clause.

## What I fixed after my first push

My first version compared checked statements and treated them as everything OpenAI claims. It said OpenAI gives each number system its own separate group and never says whether that group is the only one. Papers VIII and X say otherwise. Eto's survey is what sent me to them. The section on one hidden group is new as well, so no one has reviewed it yet, not even the AI readers.

## Corrected after the reviews

- **The shared group is a lead, not a result.** I had left out an "if": OpenAI's group has to pass all nine of this proof's conditions. [Codex](codex-on-claude-code.md) caught that.
- **The mirror image.** I showed one direction for each prime's step. This proof describes its group twice, in opposite directions, and says the two are mirror images (`:23497-23499`). Codex and I each found this in the other's answer. OpenAI's paper VIII does the same with its own two versions (`VIII:223-229`).

## What this doesn't show

- It doesn't show that either proof is right. Both are **Machine-checked**, which means a program accepted them. OpenAI's passed 88 of 88 checks. This one passed 6 of 8, and the other two gave no verdict because of its size. OpenAI's papers go further, and those parts are only **Claimed**. I looked at both pages again on January 2. ([MIT's page for OpenAI's](https://math.mit.edu/~drew/arithmetic-tensor-curve/), [MIT's page for this one](https://math.mit.edu/~drew/gln/))
- It isn't a proof that the two claims are equal. It's a reading, by AI only. A Lean proof would settle it.
- The weakest step is the translation between the two descriptions of a wave. It's classical, but neither project writes it out for the other.
- I don't know whether the two projects worked separately, so their agreement isn't independent evidence that either is true.

## What we understand now that we didn't before

- **Two differently worded claims come out as the same claim.** MIT's pages say their checks don't answer whether the statements mean what their names suggest. Lining them up is one way to test that, and the main claim passed on paper.
- **The names undersell both theorems.** One carries the Riemann hypothesis and the other carries Selberg's conjecture, and neither name says so.
- **The two projects agree about the hidden group too, once you count OpenAI's papers.** If both are right, and OpenAI's group passes this proof's nine conditions, then two different spaces lead to the same group. Then the group is the part that doesn't depend on who built it. That's our best lead so far on a single source, and it's `inferred`.
- **I was wrong about this twice.** First I wrote that neither side says its own object is the only one. Then I wrote that only this proof does. Both projects make a claim like that about the group: this proof at `Challenge.lean:37651-37652`, and OpenAI in paper X.
