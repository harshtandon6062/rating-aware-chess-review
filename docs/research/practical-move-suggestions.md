# Whether a practical best move helps players learn more than the engine's best move

Research for issue #16. Researched 2026-11-17.

A **practical best move** here means a move nearly as good as Stockfish's best that a player at the reviewed rating could realistically find and follow up. It would be chosen by filtering Stockfish's good moves, then ranking them with a human-move model such as Maia.

## Answer

- **No study tests the actual question.** I found no study, in chess or elsewhere, that compares how much players *learn* from a level-appropriate suggested move against the engine's best move. The Maia papers measure move-matching (and, once, engagement), not learning. Chess.com (Torch Human), Maia Chess (`!?`) and Duolingo publish no learning outcomes. **Direct chess evidence on learning: none.**
- **One small chess study supports the "follow-up" half of the idea, for results within a game, not learning.** In a 2026 preprint (20 players, 600 games), playing on from a human-aware recommended move won significantly more often than playing on from Stockfish's move for players under 2000, and made no difference from 2000 to 2400. The positions were hand-picked where the gap was expected to be large, the opponent was a bot, and nobody was tested later. **Direct chess evidence on playing results: weak, one small study.**
- **Learning science points the same way in general, at moderate strength, but never tested on chess review.** Meta-analyses (studies that pool many studies) show worked examples help (g = 0.48 in maths), that the best instruction depends on what the learner already knows (the expertise reversal effect), and that feedback helps on average (d = 0.48) but varies hugely. About a third of feedback effects in the classic review were *negative*. The "sweet spot of difficulty" idea (zone of proximal development, the 85% rule) is mostly theory and simulation, not human trials. **Transferable evidence: moderate in other domains (school maths, memory tasks); untested for chess.**
- **There is real evidence that people learn from the engine's best move too.** Professional Go players' moves got better after superhuman Go AI arrived (two large studies, 5.8 million and 749,190 moves), and weaker professionals gained more. Four top grandmasters improved at finding AlphaZero's moves after seeing them (no control group). Chess computers raised Western players' ratings by about 11 Elo, but only for players weaker than the machine. These are strong players and observational data, so they do not show the best move is better for a 1200. They do show "too far beyond" is not automatically useless.
- **It could backfire in four ways.** (1) Ceiling: always showing the easier move may stop the player meeting the ideas that would take them past their level. Learners also tend to choose the easier option because effort *feels* like poor learning. (2) Crutch: answers handed over without effort can make people worse once the help is removed (a high-school maths trial: 17% lower grades). (3) Hope chess: a "practical" move that only works because the opponent will probably go wrong teaches playing for tricks. (4) Model error: Maia is least accurate at low ratings, which is where the suggestion matters most. In one kitchen-game experiment, a stepping-stone tip between the person's habit and the best action did not help and may have slowed learning.
- **Recommendation for #17 [inference]:** show the practical move *beside* the engine move, never instead of it. Ask the player to find a better move first, and accept any near-best move. Aim modestly above the player's level. Always show the short follow-up line. Show only sound moves in the "practical best" slot. Treat it as an experiment, because the evidence does not settle it.

## How far to trust this

This session could read arXiv (abstracts and HTML full text), PubMed abstracts, Europe PMC full text, the ERIC API (abstracts), raw GitHub and shallow clones, and some university and journal PDFs. It could not read psycnet.apa.org or sciencedirect.com (known paywall or bot check, not tried again). `pmc.ncbi.nlm.nih.gov` pages showed a reCAPTCHA bot check, so PMC articles were read through Europe PMC and NCBI E-utilities instead. `core.ac.uk` showed a Cloudflare bot check. `bjorklab.psych.ucla.edu` reset the connection three times. That is a tunnel failure, not a policy refusal.

| Mark | Meaning |
| --- | --- |
| **[source read]** | I read the primary source: the full text, or, where it says "(abstract)", only its official abstract. |
| **[via snippet]** | Seen only in a search-result excerpt or a secondary summary. Re-check before relying on it. |
| **[community]** | Forum posts, blogs, third-party sites. |
| **[inference]** | My own reasoning. |
| **[unverified]** | From memory, not checked here. |

Most learning-science findings below come from school maths, memory tasks or classroom feedback. Applying them to chess is itself an inference.

## 1. Learning science

### Difficulty: just beyond versus far beyond

- **Zone of proximal development.** This is Vygotsky's idea that people learn best in the space between what they can do alone and what they can do with help. It is a theory, not a measured effect. I found no meta-analysis that tests it directly [inference, from not finding one]. The AlphaZero concept paper itself invokes it ([arXiv 2310.16410](https://arxiv.org/abs/2310.16410), section 1) [source read].
- **Region of proximal learning.** Kornell & Metcalfe (2006), three experiments: people learned more when they controlled what they studied, and when forced to choose among items they did not know, they chose the easiest ones and *benefited* from doing so ([ERIC EJ742317](https://eric.ed.gov/?id=EJ742317)) [source read (abstract)]. That is a memory task (word pairs), far from chess.
- **The "85% rule".** Wilson et al. (2019) prove that for a broad class of machine-learning algorithms on yes/no classification, learning is fastest when training accuracy is about 85%. They show it in artificial neural networks and a model of animal perceptual learning. They say a test of the effect in people is "an important direction for future work" ([Nature Communications, via Europe PMC](https://europepmc.org/article/PMC/PMC6831579)) [source read]. It is a mathematical result, not evidence about chess players.

**Strength:** theory plus memory-task experiments. It suggests "a bit beyond" beats "far beyond" in general. It gives no number for chess.

### Cognitive load, worked examples and the expertise reversal effect

- **Worked examples.** Cognitive load theory says novices have little working memory to spare, so studying a solved example beats solving from scratch at first. A meta-analysis of 55 studies (181 effect sizes) found g = 0.48 for worked examples in maths. Correct examples alone beat incorrect or mixed ones. Adding self-explanation prompts gave a *negative* effect compared with examples alone ([Barbieri et al. 2023, ERIC EJ1364058](https://eric.ed.gov/?id=EJ1364058)) [source read (abstract)].
- **Expertise reversal effect.** Help that benefits novices can hurt more knowledgeable learners, so instruction should be fitted to the learner's prior knowledge ([Kalyuga 2007 review, ERIC EJ785056](https://eric.ed.gov/?id=EJ785056)) [source read (abstract)]. One experiment (104 students) replicated it: extra explanatory text helped novices and hurt experts ([Rey & Buchwald 2011, ERIC EJ919603](https://eric.ed.gov/?id=EJ919603)) [source read (abstract)]. A 2025 meta-analysis (Tetzlaff et al., *Learning and Instruction* 98, 102142) reportedly covers 60 studies, 176 effect sizes and almost 6,000 participants, with the effect stronger in older learners ([blog summary](https://www.learningandthebrain.com/blog/one-size-doesnt-fit-all-teaching-experts-and-novices/)) [via snippet]. I could not read its pooled effect size.

**Relevance [inference]:** a practical best move with its line is a kind of worked example fitted to the learner's level. That is the strongest general argument *for* the idea. The expertise reversal effect also implies the right amount of help changes as the player improves, so the target level must move with the player.

### Desirable difficulties

- **Generation effect.** People remember what they produce themselves better than what they read: 86 studies, effect about 0.40 ([Bertsch et al. 2007, PubMed 17645161](https://pubmed.ncbi.nlm.nih.gov/17645161/)) [source read (abstract)].
- **Problem first, then instruction.** In 53 studies, trying a problem *before* being taught beat the reverse, g = 0.36. The effect reversed for young children and for domain-general skills ([Sinha & Kapur 2021, ERIC EJ1308129](https://eric.ed.gov/?id=EJ1308129)) [source read (abstract)].
- **Learners misjudge effort.** In three studies, people who found a strategy more effortful rated it as worse for learning and chose it less, even though the effortful strategy gave better long-term retention ([Kirk-Johnson et al. 2019, PubMed 31470194](https://pubmed.ncbi.nlm.nih.gov/31470194/)) [source read (abstract)].
- Bjork & Bjork's "desirable difficulties" overview (2011) could not be fetched (connection reset) [unverified].

**Relevance [inference]:** these favour making the player *search* for a better move before seeing any answer, and warn that a player's sense that "the easy move made sense to me" is not proof they learned.

### Feedback research

- **Wisniewski, Zierer & Hattie (2020):** 435 studies, over 61,000 people. Average effect of feedback d = 0.48, with very large variation between studies. "High-information feedback" (what was wrong, why, and how to improve) had d = 0.99. Reinforcement or punishment alone had d = 0.24, and corrective feedback d = 0.46. Feedback affects cognitive and motor skills more than motivation ([Frontiers in Psychology](https://doi.org/10.3389/fpsyg.2019.03087); full text via E-utilities, PMC6987456) [source read].
- **Hattie & Timperley (2007):** feedback is powerful but "this impact can be either positive or negative". Feedback about the task, the process and self-regulation works. Feedback about the person (praise) is the least effective ([ERIC EJ782448](https://eric.ed.gov/?id=EJ782448)) [source read (abstract); the praise point read via Wisniewski et al.].
- **Kluger & DeNisi (1996):** 131 studies, over 12,000 participants, average effect 0.38, "about a third of the effects were negative" [source read, as quoted by Wisniewski et al.; the original on psycnet was not opened]. Their theory that feedback hurts when it draws attention to the self rather than the task is [unverified] here.

**Relevance [inference]:** a suggestion that explains *why* (high-information) should beat a bare "best was X". Feedback can make things worse, so "more helpful-looking" is not safe by default.

## 2. How chess players improve

- **Serious study matters most among chess activities.** Charness et al. (2005) found total hours of serious study (working alone on chess: studying games, positions, books) was a stronger predictor of rating than formal instruction or tournament play. A 2019 reanalysis of their data found that experience factors explained 63% of the variance in peak rating, and that formal instruction did *not* make serious study more effective ([Burgoyne et al. 2019](https://englelab.gatech.edu/articles/2019/Burgoyne_et_al_2019_AJP.pdf)) [source read; the 2005 original is paywalled].
- **Practice is necessary but not sufficient.** Among 104 Argentinian players, one player needed eight times as much practice to reach master level as another ([Gobet & Campitelli 2007, PubMed 17201516](https://pubmed.ncbi.nlm.nih.gov/17201516/)) [source read (abstract)]. Across domains, deliberate practice explained 26% of performance differences in games ([Macnamara et al. 2014, PubMed 24986855](https://pubmed.ncbi.nlm.nih.gov/24986855/)) [source read (abstract)]. After correcting for measurement error, deliberate practice explained 34% of the variance in chess (Burgoyne et al. 2019, above) [source read].
- **Familiar ideas block better ones (Einstellung effect).** Expert players who had found one familiar solution said they were looking for a better one, but their eyes kept going back to the first idea ([Bilalić, McLeod & Gobet 2008, PubMed 18565505](https://pubmed.ncbi.nlm.nih.gov/18565505/)) [source read (abstract)].
- **Chess computers as training partners helped.** Using the staggered arrival of chess computers (Western Europe from 1977, the Soviet Union from 1989; about 20,000 players, over 500,000 games), Gaessler & Piezunka estimate an increase of "about 11 Elo points" in annual rating. The effect appeared only when the best available computer was stronger than the player. Players who trained with computers became *less* able to exploit human blunders ([Strategic Management Journal 2023, open-access copy](https://repositori.upf.edu/bitstreams/a448d798-36a3-44f0-b825-409a7478bb33/download)) [source read]. This is about computers as sparring opponents, not as game reviewers.
- **No study of engine review as feedback.** I found no controlled study of whether reviewing your own games with an engine (best-move feedback) helps or hurts chess learning [inference, from searches]. A blog cites a "randomized field experiment" at the University of British Columbia on personalised Aimchess lessons, but I could not find the paper ([Substack post](https://aicentral.substack.com/p/experience-beats-analysis)) [community, via snippet].

**Relevance [inference]:** the chess-expertise research supports *studying your own positions seriously*. It says nothing about whether the move shown should be the engine's or a level-appropriate one. The Einstellung result is a warning: a suggestion that matches the player's familiar patterns may make the better, unfamiliar idea harder to see.

## 3. Skill-aware chess AI and AI-as-teacher studies

| Work | What it measured | Learning outcome measured? |
| --- | --- | --- |
| Maia (McIlroy-Young et al. 2020, [arXiv 2006.01855](https://arxiv.org/abs/2006.01855)) | Move-matching by rating; predicting big mistakes. Motivation: engine moves "may be uninterpretable, hard to learn from" | No [source read] |
| Maia-2 (Tang et al. 2024, [arXiv 2409.20553](https://arxiv.org/abs/2409.20553)) | Move-matching and "coherence" across ratings; a randomised Lichess test where players rematched Maia-2 41.2% vs 40.3% for Maia-1. Says it "cannot currently replace skilled human tutors and coaches" and that building learning aids is "out of scope" | No, engagement only [source read] |
| Chessformer / Maia-3 ([arXiv 2605.19091](https://arxiv.org/abs/2605.19091)) | Move-matching (57.1%), engine strength, interpretability. Mentions "teaching and tutoring systems" as an application | No [source read] |
| Hamade et al., "Designing Skill-Compatible AI" (ICLR 2024, [arXiv 2405.05066](https://arxiv.org/abs/2405.05066)); **verified, it exists** | A strong engine teamed with a weak partner (Maia 1100, a bot, not people) in two team chess variants. Skill-compatible agents beat an AlphaZero-style engine as partners while being weaker at normal chess. The paper notes players often "cannot successfully follow" engine recommendations. Testing with human players is left to "future work" | No; no humans [source read] |
| Narayanan et al. 2026, "Value-Aware Interventions" ([arXiv 2604.14465](https://arxiv.org/abs/2604.14465)) | Recommending the move that is best *for the player's own likely follow-up* (by a human model at the player's rating), against Stockfish's move. 20 club players (7 rated 800 to 1600, 6 rated 1600 to 2000, 7 rated 2000 to 2400), 600 blitz games played on against a bot. Win rate significantly higher than with Stockfish's move under 2000 (p < 0.001); no difference at 2000 to 2400 | No. In-game results only; positions hand-picked; "recommendations are followed exactly" [source read] |
| Schut et al., AlphaZero concepts ([arXiv 2310.16410](https://arxiv.org/abs/2310.16410)) | Four top grandmasters solved puzzles, studied AlphaZero's lines, then solved new puzzles. Scores rose by +42, +25, +16 and +6 points. Concepts were first filtered for being "teachable" to a student network. No control group. Grandmasters sometimes named AlphaZero's move but still chose a familiar one | Yes, short-term, n = 4 [source read] |
| Shin et al. 2023, Go ([arXiv 2303.07462](https://arxiv.org/abs/2303.07462), PNAS) | 5.8 million professional Go moves, 1950 to 2021: decision quality improved after superhuman AI, along with more novel moves | Indirect (observational) [source read (abstract)] |
| Choi et al. 2025, Go ([arXiv 2310.08704](https://arxiv.org/abs/2310.08704), SMJ) | 749,190 professional moves: quality rose after a public AI Go program; moves moved closer to the AI's; "less skilled players gain higher marginal benefits"; younger players gained more | Indirect (observational) [source read (abstract)] |

Two related non-chess experiments:

- **Bastani, Bastani & Sinchaisri** (randomised, virtual kitchen game; [arXiv 2108.08454](https://arxiv.org/abs/2108.08454)): tips chosen to bridge the gap between what people did and the optimal policy improved performance. People did not follow tips blindly, but tested them against experience. In a follow-up (1,496 participants), a "Curriculum" arm first gave an intermediate tip between people's habit and the optimal action. It did not raise final compliance, and the authors say "providing an intermediate step between human intuition and the optimal action might even backfire" [source read]. That is the closest experimental analogue to "practical move first, engine move later" that I found, and it did not favour the stepping stone.
- **Bastani et al. 2025** (field experiment, about 1,000 high-school maths students; [PNAS, PubMed 40560616](https://pubmed.ncbi.nlm.nih.gov/40560616/)): unrestricted GPT-4 raised practice grades by 48% but lowered later exam grades by 17% once removed. A tutor that gave "teacher-designed hints instead of giving away answers" largely removed the harm [source read].

**Answer to "did anyone measure learning outcomes?"** For chess, only the four-grandmaster AlphaZero study, and it taught *the AI's best moves*, not easier ones. Nobody has measured learning from human-aware suggestions.

## 4. Products

- **Chess.com Torch Human.** Game Review picks, among the strongest moves, the one most like what a human would play. Users can choose Stockfish or Torch Human. Per the repo's earlier research ([prior-art-and-practicality.md](prior-art-and-practicality.md)), nothing public says it uses rating, and the announcement needs a login. I found no public user reaction or outcome data in this pass [via snippet; earlier pass: community]. No learning evidence.
- **Maia Chess `!?` mark.** `!?` means "not Stockfish's move, but these players' best try". It is given when a move is within 1 point of the players' best practical try while Stockfish's move would have done at least 2 points worse for these players. It shipped 11 to 16 November 2026 ([prior-art-and-practicality.md](prior-art-and-practicality.md), from [CSSLab/maia-platform-frontend](https://github.com/CSSLab/maia-platform-frontend)) [source read in the earlier pass]. It marks a *played* move. It does not suggest one. It can also mark a move whose objective loss is up to 10 points, so it is not limited to sound moves. Too new for any reaction.
- **Lichess "Learn from your mistakes".** Read from lila source at commit `08cca27` (2026-11-17) [source read]:
  - It picks the player's moves that swung win chance by more than 10 points ([`nodeFinder.ts`](https://github.com/lichess-org/lila/blob/master/ui/analyse/src/nodeFinder.ts), `evalSwings`).
  - It hides the engine's line and asks "Find a better move for white/black". The player must try first.
  - It **accepts any move** that loses less than 4 points of win chance against the evaluation before the mistake (`diff > -0.04` in [`retroCtrl.ts`](https://github.com/lichess-org/lila/blob/master/ui/analyse/src/retrospect/retroCtrl.ts); `povDiff` in [`winningChances.ts`](https://github.com/lichess-org/lila/blob/master/ui/lib/src/ceval/winningChances.ts) is on a 0 to 1 scale). It answers "Good move".
  - In the opening it also accepts any move played more than once in the masters database. If the played move itself is a masters move, the mistake is skipped.
  - On "View the solution" it shows only the engine's move ("Best was X").
  - So Lichess already rewards *any near-best move the player finds themselves* and shows the engine move as the answer. It does not rank by human likelihood or rating.
- **Duolingo Chess Game Review** ([engineering blog, 2026-09-08](https://blog.duolingo.com/engineering-game-review/)) [source read]: it shows only "key moments" to avoid overload. Mistake and blunder thresholds take "the user's level into account". It uses Maia-like human models (the original Maia author works there) to define brilliant moves as good moves humans rarely find. The blog says that later "we can ... start regarding mistakes that are extremely difficult for humans to take advantage of as practically good moves". It does not describe suggesting easier moves, and gives no learning data.
- **User reaction:** I found none specific to practical-move suggestions in this pass. A [chess.com forum post](https://www.chess.com/forum/view/help-support/thing-in-chess-com-game-analysis-settings-what-is-it) (September 2026) only notes the Stockfish/Torch Human setting [community, from the earlier pass].

## 5. Risks

- **Ceiling on growth.** If the suggestion always matches the player's level, they mostly see ideas they almost had. The Go and AlphaZero evidence shows strong players can learn from far-above-level moves. The chess-computer study found benefit only when the computer was *stronger* than the player. Learners also prefer the less effortful option and misread effort as failure (Kirk-Johnson et al. above). Whether this applies to a 1200 is unknown [inference].
- **Stepping stones may slow learning.** The kitchen-game "Curriculum" arm is weak, single-domain evidence that an intermediate suggestion does not help and might hurt (Bastani, Bastani & Sinchaisri above).
- **Crutch effect.** Seeing an answer without effort can reduce later independent performance (Bastani et al. 2025). Asking the player to try first (generation effect; problem-first instruction) reduces this.
- **Hope chess.** Dan Heisman's term is about moving without checking the opponent's threats ([reader's summary](https://lichess.org/@/TomEaton/blog/hope-chess/SxRLomNz)) [community, via snippet]. The risk in #17 is close to it: a move that is "practically best" only because the opponent will likely go wrong. The value-aware study's recommended moves maximise *the player's* expected result against a bot, so they can include such moves [inference from arXiv 2604.14465]. Maia's `!?` can mark moves losing up to 10 points objectively. The Halloween Gambit work ([halloween-gambit-by-rating.md](halloween-gambit-by-rating.md)) shows tricks that stop working at a known rating. Chess-computer training made players *worse* at exploiting human mistakes, so human-aware play has value, but it is a different skill from sound play.
- **Unreliable models at low ratings.** Maia-3's move-matching accuracy rises from the mid-40s (%) at low ratings to about 60% above 2200. Maia-2 puts everyone under 1100 in one bucket ([predicting-play-by-rating.md](predicting-play-by-rating.md)) [source read in the earlier pass]. The "findable" ranking is least trustworthy for the players it is most meant to help. The value-aware study also found its simulations misjudged the Stockfish strategy in both directions at the extremes of the rating range [source read].
- **Following up is hard to model.** Both the value-aware study and Hamade et al. stress that a move's worth depends on the follow-up. A one-move Maia ranking does not check the follow-up [inference; see #17 edge case 4].
- **Familiarity bias.** The most "findable" move is often the familiar pattern. The Einstellung effect and the grandmasters' reversion to familiar moves suggest the suggestion could reinforce habits rather than stretch them [inference].
- **Rating-scale and time-control mismatch.** These are covered in #13 and #17. They add noise to "realistically find" [inference].

## What this means for the practical-move suggestion

All of this is [inference] from the evidence above, for decision ticket #17.

1. **Show it beside the engine move, never instead.** Label the engine move "best" and the practical one, for example, "best at your level". No evidence shows that hiding the best move helps. Go, AlphaZero and chess-computer evidence shows people learn from stronger moves. This covers edge case 7 (ceiling).
2. **Make the player try first.** Copy Lichess: on a mistake, ask "find a better move", accept any move in the good set, then reveal both moves. This turns the review into retrieval and problem-first practice (generation effect g ≈ 0.40; problem-first g = 0.36). It also avoids the crutch effect. If the player's own try *is* the practical best, praise it specifically (edge case 10).
3. **"Nearly as good" threshold.** Lichess accepts a 4-point loss of win chance as "good". Maia's `!?` needs Stockfish's move to be 2+ points worse for these players. A limit of 2 to 3 points, with no change of outcome class (winning to unclear), is consistent with both (edge case 2). This is not evidence-based; it is a convention.
4. **Aim a little above the player, and move the target with them.** Evidence supports "fit the help to the learner's level" (expertise reversal) and "a bit beyond is best" (theory). It gives no number. Ranking at about the player's Lichess-scale rating + 100 to 200 is a reasonable start (edge case 7). Make it a setting, and raise it as the player's rating rises.
5. **Only one practical suggestion, and only when it differs.** If the engine's best is already likely to be found at the target rating, show only the engine move (edge cases 9 and 11). This also keeps the review short, as Duolingo argues.
6. **Always explain why.** Show the short Stockfish follow-up line, plus one plain sentence on the idea where possible. High-information feedback had d = 0.99, against 0.24 for bare right/wrong. Do not require the player to type their own explanation: in the maths meta-analysis, self-explanation prompts lowered the worked-example effect (edge case 8).
7. **Sound moves only in the practical-best slot.** Tricks go in a separately labelled "practical try" and never replace a sound move (edge case 5). Check the follow-up: play Maia at the player's rating for a few moves and require the line to stay within the threshold (edge case 4).
8. **Fall back at low ratings.** Below about 1100 (Lichess), or wherever the model is shaky, show the engine move with a simple explanation and no "findable" ranking. Alternatively, show both without claiming either is "your level" (edge case 12).
9. **Treat it as an experiment.** Because no study answers #16, log which suggestion type was shown for each mistake. Re-test the same or similar positions a week or two later (a tiny personal spaced-retrieval check). That would give the owner direct evidence on whether practical suggestions are remembered and used better than engine ones.

## Could not verify

- Any study measuring learning from level-appropriate move suggestions, in chess or another game. None found.
- The UBC "randomized field experiment" on personalised chess lessons (blog mention only).
- Tetzlaff et al. 2025 expertise reversal meta-analysis: pooled effect size and exact counts (blog summary only; the publisher is ScienceDirect).
- Kluger & DeNisi 1996 original (psycnet, paywalled). Its figures are taken from Wisniewski et al.'s description. The "attention to self" mechanism is from memory.
- Bjork & Bjork 2011 on desirable difficulties (bjorklab.psych.ucla.edu reset the connection).
- Charness et al. 2005 original (Wiley, paywalled). Read through the 2019 reanalysis.
- Gobet & Jansen, "Training in chess: a scientific approach": only a Scribd upload found, not read.
- Chess.com Torch Human announcement (login required): how it measures "human-like", and whether it uses rating.
- Heisman's original definition of "hope chess" (reader summary only).
- Full texts of the two Go papers (abstracts only), including effect sizes by skill level.
