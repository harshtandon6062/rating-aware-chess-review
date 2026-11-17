# Whether a rating-aware review already exists, and how practical it is

Research for issue #5. Researched 2026-11-17.

## Answer

- **It partly exists, and the closest version shipped this month.** The Maia Chess platform (University of Toronto's CSSLab, the team behind the Maia human-move models) added "human bars" and human-aware move marks to its analysis page on 11 to 16 November 2026. A move gets `?!` when it is "a mistake, yet for these players it is about as good a try as any", and `!?` when it is "not Stockfish's move, but these players' best try". The bars give win/draw/loss chances *for these two players* (ratings, time control, clocks) and each player's chance of a `??` in the next 1 or 5 moves. That is very close to the **level verdict**. It does not compute a **safe-until rating**, and it does not test whether a good move was understood. Several small open-source tools (2025 to 2026) do pieces of the same thing with Maia plus Stockfish.
- **Chess.com's "Torch Human" is something else.** Per its announcement (seen only as search excerpts; the page needs a chess.com login), Game Review's engine was swapped from Stockfish to Torch Human, a modified Torch that, *among the strongest moves*, suggests the one most like what a human would play. Torch's lead developer described the aim in June 2024: avoid "confusing engine lines that are only marginally better than what a strong player would have done" [source read]. By September 2026 users could pick "stockfish or torch human" in settings [community, read]. It makes the *suggested* move more natural. Nothing found says it uses rating, or judges a move by whether the opponent at your rating would punish it.
- **Why it was not built earlier:** the enabling piece, a single human-move model that takes both players' ratings and is reasonably calibrated across levels, only arrived with Maia-2 (NeurIPS 2024) and Maia-3 (ICLR 2026). Before that it needed one model per rating band. On top of that: it costs a neural-net pass per position per rating on top of the engine; the predictions are probabilities, so a verdict is a judgement call on thresholds; mainstream sites have a reason to avoid telling players a bad move is "fine"; and nobody has measured whether such feedback helps players improve.
- **Practical for a personal version 1: yes, with known hard parts.** Maia-2 (MIT, `pip install maia2`, CPU) plus Stockfish is enough to get a level verdict and a sweep-based safe-until rating. The hard parts: calibration (is "Maia says 12%" really 12%?), one-move-deep thinking (a refutation that takes three precise moves), the chess.com versus Lichess rating gap, the second half of the idea (crediting good moves only if "understood"), which nobody has a good method for, and the risk of rewarding hope chess.
- **Halloween Gambit: the line is confirmed and the engine verdict is clear, but I could not get rating-band data.** Stockfish 16 at depth 28 (run here) gives Black about +1.5 after 4.Nxe5, against +0.15 for White's best 4th move. That is about 15 points of win chance, Lichess's mistake/blunder boundary. Secondary reports of Lichess data say it scores close to 50% at all levels, slightly better than the baseline (about +3 points) at roughly 1250 to 2000, and poorly in the small set of master games. Whether there is a clean rating "where it stops working" needed the Lichess explorer, which was blocked here. **Answered later in #15** ([halloween-gambit-by-rating.md](halloween-gambit-by-rating.md)): it stops paying off at about 2000 Lichess average rating in bullet and blitz.

## How far to trust this

This session could read GitHub (READMEs, source code) and web search results, and could run Stockfish locally. It could **not** open chess.com, lichess.org, explorer.lichess.ovh, maiachess.com, arxiv.org, medium.com, wikipedia.org, huggingface.co or trueelo.app (outside the session's allowed network).

| Mark | Meaning |
| --- | --- |
| **[source read]** | I read the primary source in full (code or README on GitHub, or a computation run here). |
| **[via snippet]** | From the official page or paper, but I saw only a search-result excerpt or a summary. Re-check before relying on wording or numbers. |
| **[community]** | Forum posts, blogs, third-party sites. |
| **[inference]** | My own reasoning. |
| **[unverified]** | From memory, not checked here. |

To upgrade the snippet items: allow `www.chess.com` (Torch Human announcement), `explorer.lichess.ovh` (Halloween Gambit by rating band) and `medium.com` (the largest Halloween Gambit data study), then re-read the linked pages.

**Update 2026-11-17:** a second pass could open `www.chess.com`, `support.chess.com`, `arxiv.org` and raw GitHub files. It re-checked Torch Human, the papers and the three tool READMEs; see "Verified on 2026-11-17" at the end. The Halloween Gambit section was not part of that pass.

## Prior art

### Maia Chess platform: human bars and human-aware move marks (closest match)

The Maia platform's frontend is open source, and its README says `main` is synced with the live site. I read the code at commit of 2026-11-17 [source read]. Source: [CSSLab/maia-platform-frontend](https://github.com/CSSLab/maia-platform-frontend).

What is there:

- **Blunder Meter** (since the July 2025 "Platform v1" release). It sums Maia's probabilities for the moves that Stockfish classes as good (loses under 5 win-rate points), ok (5 to 10) and blunder (over 10), so it shows how likely a player of the chosen rating is to go wrong in this position. Code: `src/hooks/useAnalysisController/utils.ts`, `calculateBlunderMeter`; thresholds in `src/constants/analysis.ts`. Blog post: `src/lib/blog/posts/platform-v1.md` (dated 2025-07-10), which also lists a "Moves by Rating Graph" (likelihood of each candidate move at each rating) and a "Move Map".
- **Human bars** (commits dated 2026-11-11 to 2026-11-16). For a Lichess game, the page sends each position with Stockfish's eval, Maia-3's win/draw/loss head and internal representation, both players' ratings, the time control, the clocks and the players' Lichess game counts to a Maia backend (`/v1/bars`). It gets back, per move:
  - win/draw/loss for these two players, beside the plain engine bar ("Engine expected score for White (Lichess's curve on the eval)");
  - each player's chance of a `??` on their next move and within their next 5 and 10 moves, and of losing on time within 5;
  - a "one-move mix": half the position's bar, half the Maia-weighted average of the bars after Maia's likely replies.
  Types: `src/types/humanBar.ts`. Panel: `src/components/Analysis/HumanBarPanel.tsx`. A table of the typical blunder risk per rating and speed: `src/constants/typicalDanger.ts`.
- **Human-aware move marks.** `moveMark` in `src/lib/humanBar.ts` combines two costs: the objective win-rate loss, and "these players' chance" after the move against the best practical try. In short: under 10 points objective loss, a move gets `!?` if it is within 1 point of the players' best practical try while Stockfish's move would have done at least 2 points *worse* for these players; otherwise no mark. At 10 or more, it gets `?!` if it is still within 5 points of the best practical try, else `?` (10 to 15) or `??` (over 15). Tooltips (`src/components/Common/MoveIcons.tsx`): `?!` "Dubious: a mistake, yet for these players it is about as good a try as any"; `!?` "Interesting: not Stockfish's move, but these players' best try".
- A later commit (2026-11-16) extends marks to any position at a rating picked on the page ("any-position bar"), and adds "the opening book at every rating, blended with Maia" (counts of Lichess games per move per rating band, served by the Maia backend).

What it does **not** do [source read, by absence]:

- No safe-until rating. The bars are for the two actual players, or one chosen rating. Nothing sweeps the rating.
- Nothing about whether a good move was understood.
- The bar model runs on a Maia server whose code is not in this repo, and the commit messages refer to a "practical LOG" that is not public. How the bars are trained and calibrated is not documented in what I could read. The human bars only run for Lichess games.

Reception: too new to judge. I found no public discussion. The Maia site in general is reviewed positively on third-party sites [community, via snippet].

**What we can reuse** [inference]: the mark rule is a ready-made, simple starting definition of the level verdict, and the "typical danger" table is a useful idea for "is this position unusually risky for this rating". The frontend is GPL-3.0 and Maia-3 is AGPL-3.0 [source read: Maia-3 `LICENSE`], so copying code into this project brings those licences with it. Taking ideas does not.

### Chess.com "Torch Human"

- **What it is** [via snippet]: an announcement in chess.com's Beta community, ["UPDATE: Game Review Now More Human"](https://www.chess.com/announcements/view/update-game-review-now-more-human), says Game Review now runs on Torch Human, "a modified version" of chess.com's Torch engine, instead of Stockfish. Among the strongest candidate moves it picks the one most similar to what a human would play, with the aim of feedback that relies less on unnatural engine moves and is easier for learners to follow. Only Game Review changes; self-analysis and Play Computer stay the same. At the time of the announcement users could not switch back, but a setting was promised. The announcement now redirects to a chess.com login page and could not be read on the re-check either.
- **The setting exists** [community, read in full]: a forum post of 2 September 2026 says the analysis settings offer "2 options for the game review chess engine, stockfish or torch human" ([thread](https://www.chess.com/forum/view/help-support/thing-in-chess-com-game-analysis-settings-what-is-it)). No one replied.
- **The developer's own description** [source read]: Andrew Grant, Torch's lead developer, wrote on TalkChess on 18 June 2024 that Torch's search can "extract a large number of lines from the search in a single search, and we're going to use that to provide humans a better experience when reviewing their games -- avoiding giving confusing engine lines that are only marginally better than what a strong player would have done" ([post](https://talkchess.com/viewtopic.php?p=965599)). His chess.com blog bio lists "Torch-Human" among his Game Review work ([blog](https://www.chess.com/blog/AndrewGrantEthereal/ccc22-bullet)).
- **Date:** not found exactly. The Internet Archive lists a copy of the announcement from 19 March 2026, so it is no later than that [source read: archive availability lookup; the copy itself could not be fetched]. The plan dates from June 2024.
- **Rating input, and how "human-like" is measured:** not found. No chess.com help article mentions Torch Human (the help centre search finds nothing for "torch"). The developer's wording ("what a strong player would have done") points to one fixed notion of a natural strong move, not one per rating [inference].
- **How it relates** [inference]: Torch Human changes *which good move is recommended*. It does not appear to change *how the played move is judged*, and nothing says it uses the opponent's rating. The re-check did not change this conclusion. It overlaps with the "credit only moves the player plausibly understood" half of this idea only loosely (it prefers natural moves), and not with the level verdict or the safe-until rating.
- Separately, chess.com's ["New Classification System in Game Review"](https://www.chess.com/announcements/view/new-classification-system-in-game-review) made "blunder" require losing material or allowing forced mate as well as a big eval drop, and added "Miss" [via snippet]. That is a move toward human-meaningful labels, but still not opponent-aware.

### Open-source tools combining Maia and Stockfish

All read from their READMEs [source read] unless marked.

| Project | What it does that is close |
| --- | --- |
| [jlcuadros/maia-stockfish-analysis](https://github.com/jlcuadros/maia-stockfish-analysis) (live as "jquads") | Browser-only, Maia-3 at a chosen rating (600 to 2600) plus Stockfish 17. Optional **h-eval**: "how a move scores in practice against an opponent of the selected rating — the opponent's likely replies (Maia at that rating) valued by Maia 2600"; the best gets a bomb icon. Also auto-assigns `!`, `!!`, `!?` using Maia. AGPL-3.0. |
| [ericfeng2008/master-chess-analysis](https://github.com/ericfeng2008/master-chess-analysis) | Local PGN review with Stockfish and Maia3 at both players' Elo. Metrics: "Critical Tension Index" (practical difficulty of finding a good move), "Minefield", "Master Blunder Index" (classifies blunders by human likelihood, e.g. "human-natural blunders"), "Engine-Intuition Gap", "Brilliancy" (strong moves humans rarely find). Reports 5 to 6 minutes for an 80-ply game at depth 18 on a fast laptop. |
| [icy-001/maia-fish](https://github.com/icy-001/maia-fish) | Side-by-side Stockfish and Maia 2 GUI; flags "tricky positions" dangerous for humans and detects brilliant moves using Maia's weights. |
| [Dash1971/maia-chess-android](https://github.com/Dash1971/maia-chess-android) ("Mobile Maia") | Android app, AGPL-3.0-only. Maia-3 79M (as ONNX) and Stockfish 19 run on the phone. Full game review with Stockfish, with "Maia's likely human move" shown beside Stockfish at each position at a chosen review rating (1500 by default), and an optional second rating (2600). Browser edition with Maia-3 5M. No verdict on whether a move would be punished. |
| [ASKretik/chessvision](https://github.com/ASKretik/chessvision) | Web app: imports Lichess and chess.com links, grades moves with Lichess's Win% and Accuracy formulas, and uses Maia-2 (ONNX) to estimate "the strength each side actually played at" by maximum likelihood over rating bands. An LLM writes grounded comments. Also compares `%clk` time with position complexity. No licence stated in the README. |
| [rlefko/chessbeast](https://github.com/rlefko/chessbeast) | CLI that writes an annotated PGN: Stockfish analysis, Maia-2 "human-move prediction and rating estimation", OpenAI-written commentary. One comment type is `human_move`. |

The first pass described these three from search excerpts as giving "would a player at this level find the better move" annotations. Their READMEs do not say that: they show Maia's likely move or estimate the rating played at [source read: READMEs, and `docs/concepts.md` for chessbeast]. None of these computes a safe-until rating by sweeping the rating, as far as their descriptions go [inference from READMEs].

### Research behind it

- **Maia** (McIlroy-Young et al., KDD 2020) [source read: paper]: human-move prediction per rating band (best over 52%, against 33 to 41% for depth-limited Stockfish and at most 46% for Leela). Two blunder tasks: whether a given player blunders on the next move (best 71.7% accuracy on a balanced test set, residual CNN with game metadata), and whether more than 10% of the players who reached a recurring position blundered there (76.9%). The 76.9% is the second, easier task. [arXiv 2006.01855](https://arxiv.org/abs/2006.01855).
- **Maia-2** (Tang et al., NeurIPS 2024): one model taking both players' ratings; "coherent" across skill (the probability of the correct move rises with rating in 27% of 100K test positions versus 1% for Maia) [source read: paper]. [arXiv 2409.20553](https://arxiv.org/abs/2409.20553). Its `inference_each` returns move probabilities and a White expected score for given self and opponent Elo [source read: [README](https://github.com/CSSLab/maia2)].
- **Maia-3 / Chessformer** (Monroe et al., ICLR 2026): transformer models with `SelfElo` and `OppoElo` UCI options; WDL output is "human-game outcome predictions ... not Stockfish-style search evaluations" [source read: [README](https://github.com/CSSLab/maia3)].
- **Assessing Human Error Against a Benchmark of Perfection** (Anderson, Kleinberg, Mullainathan, KDD 2016): using tablebase positions, "features describing the inherent difficulty of an instance are significantly more powerful than features based on skill or time" [source read: abstract]. [arXiv 1606.04956](https://arxiv.org/abs/1606.04956). This matters: a level verdict is mostly about the position, not the rating.
- **Allie** (Zhang et al., ICLR 2025): human-like play including think time; in online games against players rated 1000 to 2600, its adaptive search "leads to a skill gap of only 49 Elo on average" [source read: [arXiv 2410.03893](https://arxiv.org/abs/2410.03893)]. [ICLR paper](https://proceedings.iclr.cc/paper_files/paper/2025/file/0ef1afa0daa888d695dcd5e9513bafa3-Paper-Conference.pdf).
- **Leela odds bots**: Lc0 networks trained against a human-like (Maia) network to find moves humans are likely to miss when giving piece odds; a working example of "practically good, objectively bad" play [community, via snippet: [Lc0 blog](https://lczero.org/blog/2023/11/play-with-knight-odds-against-lc0-on-lichess), [TalkChess](https://talkchess.com/viewtopic.php?p=972402)].
- **Lichess feedback forum**: users have asked for "is this position hard at my rating", complexity metrics and intrinsic performance ratings; no sign Lichess adopted them [community, via snippet: e.g. [feature request](https://lichess.org/forum/lichess-feedback/please-implement-this-intrinsic-performance-ratings)].
- **"Expected score by rating" for openings**: sites such as trueelo.app show opening win rates by rating band (e.g. a Vienna Gambit near 0.0 eval scoring 57% at 1600, per a forum post) [community, via snippet].

## Why it has not been built (or only now)

- **The model came late** [inference from the dates above]. Before Maia-2 (late 2024) a rating-conditioned human model meant nine separate Maia nets at 1100 to 1900. Maia-3, with continuous ratings and both players' Elo, is from 2026. The full product (Maia's human marks) followed within months.
- **Cost** [inference]: each position needs Stockfish plus a neural pass per rating tested; a safe-until sweep multiplies that. One project reports 5 to 6 minutes per game on a fast laptop at depth 18 [source read]. Fine for a personal tool, costly at chess.com scale on every free review.
- **Accuracy and calibration** [inference]: human-move models match the exact move about 52 to 57% of the time (see the #3 research). A verdict built on "the opponent finds the refutation with 12% chance" is only as good as that 12%. Maia's own marks use hand-picked thresholds that changed three times in one day of commits [source read], which shows the definitions are judgement calls.
- **Teaching bad habits / product risk** [inference]: a review that says "this blunder is fine at 1200" can reward hope chess. Mainstream sites sell improvement, so they prefer to flag the objective error and soften the tone, not bless the move. Chess.com's direction (more natural suggested moves, stricter "blunder" definition) fits that.
- **Demand is unclear** [inference]: forum requests exist, but there is no sign of large demand, and no study shows players improve faster with rating-aware feedback.

## Practicality: risks and hard parts for a personal version 1

1. **Calibration.** Check, on real Lichess games with evals, that "Maia gives the refutation 20% at 1500" really means about 20% of 1500s found it. Without this, safe-until ratings are guesses. (The Lichess database is CC0; see #3.)
2. **Depth of the refutation.** Maia predicts one move. If punishing a move takes a sequence of only-moves, one-ply probabilities overstate how often it is found. Maia's bars handle this with a one-move look-ahead; a better version multiplies probabilities along Stockfish's line [inference].
3. **Rating scale.** Maia ratings are Lichess ratings; the owner plays on chess.com. A conversion is needed (see #3).
4. **Time control.** Blitz and rapid differ; Maia-2 has separate models; clocks matter (Maia's bars use them).
5. **"Understood" credit is the hardest half.** Judging whether a player knew *why* a good move was good is not observable from the move. A proxy (Maia at the player's rating rates the move as likely, or the player's follow-up is consistent with the idea) is possible but weak [inference].
6. **Thresholds and wording.** Pick and document the probability cut-off for "usually punished" and keep the engine verdict visible beside the level verdict, so the review never hides the objective error [inference].

## The Halloween Gambit as a test case

**The line** [source read, computed here; community for the name]: 1.e4 e5 2.Nf3 Nc6 3.Nc3 Nf6 4.Nxe5, also called the Müller-Schulze Gambit. Confirmed by many opening sites and Lichess's own opening page name "Four Knights Game: Halloween Gambit" [via snippet].

**What the engine says** [source read: Stockfish 16, Debian package, 4 threads, depth 28, MultiPV, run in this session]:

| Position | Move | Eval (White's view, pawns) | Stockfish WDL (per mille, W/D/L for side to move) |
| --- | --- | --- | --- |
| After 3...Nf6, White to move | 4.d4 (best) | +0.15 | 15/982/3 |
| | 4.Bb5 | +0.11 | |
| After 4.Nxe5, Black to move | 4...Nxe5 (best) | -1.47 | 942/58/0 for Black |
| | 4...Nxe4 | +0.94 | |
| | 4...Qe7 / 4...Nd4 | +1.53 / +1.57 | |
| After 4...Nxe5 5.d4, Black to move | 5...Ng6 (best) | -1.44 | 935/65/0 for Black |
| | 5...Nc6 | -0.66 | |
| | 5...Ng4 / 5...Bd6 | +0.17 | |

So 4.Nxe5 costs about 1.6 pawns. On Lichess's win-chance curve (see the #2 research) that is 51.4% to 36.8%, a loss of about 14.6 points: a "mistake", just under the 15-point blunder line [computed]. The practical point shows in the table: Black must take the knight, and after 5.d4 only 5...Ng6 keeps the full advantage. The natural-looking 5...Ng4 or 5...Bd6 throws it all away. Known refutation lines continue 5...Ng6 6.e5 Ng8 7.Bc4 with ...d5 or ...c6 (attributed to Euwe) [community, via snippet: [Wikipedia](https://en.wikipedia.org/wiki/Halloween_Gambit)].

**How it scores by rating** [community, via snippet; not verified]:

- The largest study found: about 574,000 non-bot Lichess games (January 2025 to May 2026). White wins 52.8% against 49.8% in a reweighted baseline (+3.0 points). The gain is largest in faster games and at average ratings of about 1250 to 1999 (e.g. +5.8 points in 1500 to 1749 bullet). The "average Elo 2000" subset had only 56 games. Sources: [Medium, "Is the Halloween Gambit as scary as it sounds?"](https://medium.com/elo-chess/frequency-and-success-of-halloween-gambit-for-online-players-ce5ccc878c5f), [chess.com forum, "Halloween Gambit Revisited"](https://www.chess.com/forum/view/chess-openings/halloween-gambit-revisited-engines-hate-it-players-keep-winning). One excerpt also quotes 54.4% overall, which conflicts with 52.8%.
- A chess.com forum post: "for all ratings, the win rates were near 50%, peaking at 55% for 1600 lichess.org ... (both blitz)" ([thread](https://www.chess.com/clubs/forum/view/halloween-gambit-62)).
- Master games: a Lichess study reports 14 games in the masters database, White won 5 and drew 1 (so about 39%) [community, undated].

**Update (#15):** the Lichess explorer data is now in [halloween-gambit-by-rating.md](halloween-gambit-by-rating.md). Against 4.d4 and 4.Bb5, 4.Nxe5 pays off below about 2000 Lichess average rating in bullet and blitz and stops paying off above it. The paragraph below is the earlier view, kept for the record.

**Does real data show a rating above which it stops working?** Not that I could verify. What the secondary data suggests [inference]: there is no sharp cut-off. The gambit scores close to 50% at all club levels, a few points better than expected around 1250 to 2000 Lichess (about 1000 to 1700 chess.com, using the #3 gap estimate), and games above about 2000 are too few to judge, except that the small master sample is poor for White. If the owner wants a definite safe-until rating for 4.Nxe5, the next step is to query the Lichess explorer once `explorer.lichess.ovh` is allowed: fetch the position after 4.Nxe5 for each rating band (1000, 1200, ..., 2500) and speed, and compare White's score and Black's choice of 4...Nxe5 and 5...Ng6 with the same bands' score after 4.d4 or 4.Bb5.

It is also a good test of the level-verdict method itself [inference]: the safe-until rating should come out roughly where Maia's probability of Black finding both 4...Nxe5 and 5...Ng6 gets high. Comparing that model estimate with the explorer numbers is a cheap calibration check.

## Could not verify

- Torch Human: the full announcement text and exact date (the page needs a chess.com login), whether it uses rating, and how "human-like" is measured.
- How Maia's human bars are trained and calibrated (server code not public), and how the feature is received.
- Halloween Gambit scores by rating band from the Lichess explorer (host blocked), and the Medium study's full tables.

## Verified on 2026-11-17

Re-check of everything except the Halloween Gambit section.

- **Confirmed** [source read]: Maia paper figures (best over 52%; Stockfish 33 to 41%; blunder prediction up to 76.9%), Maia-2 coherence (27% vs 1%), Anderson et al.'s finding that position difficulty beats skill and time, Allie's 49 Elo average gap. Torch Human's setting exists (forum post, 2 September 2026), and its purpose is now sourced from Torch's lead developer (June 2024).
- **Corrected:** the 76.9% is for predicting whether over 10% of players blunder in a recurring position; predicting one player's blunder reaches 71.7%. The three tools (chessvision, chessbeast, Mobile Maia) do not claim "would a player at this level find the better move" annotations; they show Maia's likely move or estimate the rating played at. No Answer conclusion changed; the Torch Human bullet gained sources but says the same thing.
- **Still not verified:** the Torch Human announcement text and date (behind a chess.com login; an archived copy on `web.archive.org` could not be fetched, connection reset), whether Torch Human uses rating, and how Maia's human bars are calibrated.
