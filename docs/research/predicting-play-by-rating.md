# Predicting what a player at a given rating would play

Research for issue #3. Researched 2026-11-17.

## Answer

- **Use a human-move model, not a weakened engine.** Models trained on human games (the Maia family) output a probability for every legal move given the position and the players' ratings. For a mistake, the **level verdict** comes from one number: the probability that an opponent at the given rating plays the punishing move (or any move that keeps most of the advantage). The **safe-until rating** comes from sweeping the rating input and finding where that probability crosses a chosen threshold. Stockfish stays the judge of *what* punishes the mistake; the human model judges *who would find it*.
- **Start with Maia-2; try Maia-3.** Maia-2 (MIT licence, `pip install maia2`, CPU is fine) takes both players' ratings and has separate Rapid and Blitz models. Its rating input is bucketed: under 1100, 100-point bands from 1100 to 1999, and 2000+. Maia-3 (released 2026, runs as a UCI engine) takes a continuous rating and is more accurate: 55.4% (5M) to 57.1% (79M) exact-move match against 52.0% for Maia-2 on the same Lichess blitz test set (paper, read 2026-11-17). Its weights are AGPL-3.0 like its code (the 79M model card says "AGPLv3"; the 5M and 23M cards point to the repo licence). **It is trained on Lichess blitz games only** (January 2023 to July 2025), balanced across ratings 600 to 2600. So for rapid games Maia-2's rapid model is still the only model trained on rapid [inference].
- **Weakened engine as reviewer: not recommended.** Stockfish's `Skill Level` / `UCI_Elo` works by searching shallowly, then picking among its top 4 moves with added randomness ([source read](#stockfish-skill-level-and-uci_elo)). Its mistakes are random small-eval slips, not the human pattern (missed tactics, natural-looking blunders). Its Elo scale is engine-vs-engine (CCRL Blitz, floor 1320; the official docs say it was "calibrated at a time control of 120s+1s and anchored to CCRL 40/4"), not a human pool. The Maia paper found depth-limited Stockfish matches human moves 33 to 41% of the time, and better for stronger players at every depth, so it does not target its "level". Chess.com's bots cannot be run outside chess.com: there is no play or bot API.
- **Database statistics: good for the opening and for calibration, useless for a specific middlegame position.** The Lichess explorer reports move counts by rating band and speed, but only for positions many games have reached. A specific mistake in the middlegame has almost always been seen 0 or 1 times. The full Lichess database (CC0) is best used to *validate* the model: about 6% of standard games carry Stockfish evals, and clocks are present since April 2017.
- **Rating scale gap.** Every candidate uses Lichess ratings (or CCRL for Stockfish). The owner plays on chess.com. A mapping is needed. Community comparisons put Lichess roughly 200 to 300 points above chess.com in blitz, with the gap varying by level [community, not verified].
- **Time control:** Maia-2 is the only verified option that splits by time control (separate Rapid and Blitz models, training drops positions with 30 s or less on the clock). Maia-3 is blitz-only, and also drops moves made with under 30 s left. Neither Maia-2 nor the released Maia-3 UCI takes the clock as input. Allie and ChessMimic model thinking time, but are research code.

## How far to trust this

This session could read GitHub (READMEs, source code, configs) and web search results. It could **not** open arxiv.org, proceedings.neurips.cc, csslab.cs.toronto.edu, huggingface.co, lichess.org, explorer.lichess.org, database.lichess.org, official-stockfish.github.io or chess.com. So:

| Mark | Meaning |
| --- | --- |
| **[source read]** | I read the primary source in full (README, source file or config on GitHub). |
| **[via snippet]** | From the official page or paper, but I only saw a search-result excerpt or a summary of it. Re-check before building on the number. |
| **[community]** | Forum posts or third-party sites. |
| **[inference]** | My own reasoning. |
| **[unverified]** | From memory, not checked this session. |

**Update 2026-11-17:** a second pass could open `arxiv.org`, `huggingface.co`, `official-stockfish.github.io` and `support.chess.com`. It read the Maia, Maia-2 and Chessformer papers, the three Maia-3 model cards and the official Stockfish docs, and upgraded matching items to [source read]. See "Verified on 2026-11-17" at the end.

## Comparison

| | Maia-2 | Maia-3 | Maia (v1) | Lichess database / explorer | Weakened Stockfish | Chess.com bots |
| --- | --- | --- | --- | --- | --- | --- |
| What it gives | Probability of each legal move, plus a win/draw/loss estimate, for given self and opponent rating | Same, with continuous rating input; top-N moves with WDL as UCI MultiPV | One move (or policy) per fixed-rating model | Real counts of moves played by rating band and speed, where enough games reached the position | One move per call, chosen with randomness | Nothing usable outside chess.com |
| Rating range | <1100, 1100 to 1999 in 100 bands, 2000+ [source read] | Input clamped 0 to 5000 [source read]; training balanced over 600 to 2600, plus one bin each below 600 and above 2600 [source read: paper] | 1100 to 1900, nine models [source read] | Bands 0, 1000, 1200, ..., 2200, 2500+ [source read] | `UCI_Elo` 1320 to 3190 [source read] | Bot ratings unexplained [source read: help article silent] |
| Rating scale | Lichess | Lichess [source read: paper] | Lichess | Lichess | CCRL Blitz (engines) | Chess.com, method unpublished |
| Accuracy at predicting human moves | ~2 points better than Maia (v1) on its own test set (53.3% average); 52.0% on Allie blitz test set [source read: papers] | 55.4% (5M) to 57.1% (79M) on Allie test set; rises with rating [source read: paper] | Over 52% at best [source read: paper] | Exact counts, but only where data exists | Poor; 33-41% and not level-specific [source read: Maia paper] | Unknown |
| Time control | Separate Rapid and Blitz models; no clock input [source read] | Trained on blitz only; no clock input in released UCI [source read] | Not checked | Filter by speed [source read] | None | n/a |
| Licence | Code MIT [source read] | Code AGPL-3.0; weights AGPL-3.0 (79M card) or "see repo" (5M, 23M) [source read] | GPL-3.0 [source read] | Data CC0 [source read]; explorer server AGPL-3.0 | GPL-3.0 [unverified, well known] | Proprietary |
| Cost to run | One forward pass per position and rating; CPU fine [source read] | 5M model meant for CPU; 79M heavier [source read] | lc0 with `go nodes 1` [source read] | Explorer: HTTP call; full DB: TBs and a big indexing job [source read] | Cheap | n/a |
| Level verdict | Good | Good, likely better | Fair (fixed ratings, coarse) | Opening only | Poor | No |
| Safe-until rating | Yes, at 100-point resolution in 1100-1999 | Yes, continuous | Yes, at 100-point steps 1100-1900 | Opening only | Not meaningful | No |

## How a level verdict and safe-until rating would work

[inference] This is a sketch to make the comparison concrete, not a design.

1. Stockfish finds that move *M* is a mistake and lists the opponent's punishing replies (the moves that keep most of the gain).
2. Ask the human model, for the position after *M*, for the move probabilities with self rating = opponent's rating and opponent rating = mover's rating. Sum the probability of the punishing replies: P(punish | rating).
3. **Level verdict:** compare P(punish) at the opponent's actual rating against thresholds (for example "usually punished", "sometimes", "rarely").
4. **Safe-until rating:** repeat step 2 across ratings and take the lowest rating where P(punish) passes 50% (or another threshold).

Two caveats from the sources:

- A one-ply probability measures "finds the first move". Punishing often takes several accurate moves. A fuller version would let the model play out a few plies by sampling and check the eval at the end [inference].
- Step 4 needs P(punish) to rise steadily with rating. The Maia-2 paper names this "coherence": Maia-2 treats 27% of positions monotonically across ratings versus 1% for Maia (v1), on a test set of 100K positions [source read: paper]. The paper adds that coherence is encouraged, not enforced. So curves will often be bumpy; smoothing or a rule like "first rating above which it stays over threshold" will be needed [inference].

## Candidates in detail

### Maia (v1)

- Nine models, each trained on one rating band, targeting 1100 to 1900. Distributed as Leela Chess Zero network weights. Run with `lc0` and **disable search**: `go nodes 1`. The README warns the models are "stronger than the rating they are trained on since they make the *average* move of a player at that rating" [source read]. Source: [CSSLab/maia-chess README](https://github.com/CSSLab/maia-chess).
- Trained on Lichess games January 2017 to November 2019 [source read, same README]. Licence: GPL-3.0 [source read, `LICENSE` file].
- The repo also contains a separate **blunder prediction** model (training code only) [source read].
- Accuracy: "Maia's highest accuracy is over 52%" [source read: paper]. The paper's Figure 8 shows every Maia model beating every Leela model "across the entire range, including large errors" [source read]. The specific figures (exact blunder about 25% of the time; Maia 1500 about 35% vs Leela about 15% on moderate mistakes) are not in the paper's text; they come from write-ups [via snippet: [Microsoft Research](https://www.microsoft.com/en-us/research/?p=708031), [Lichess blog](https://lichess.org/blog/X9PUixUAANCqFRSh/introducing-maia-a-human-like-neural-network-chess-engine)]. The Lichess blog now shows a Cloudflare bot check and was not read.
- Paper: McIlroy-Young et al., KDD 2020, [arXiv 2006.01855](https://arxiv.org/abs/2006.01855) [source read].
- Superseded by Maia-2 and Maia-3 for this purpose.

### Maia-2

Source: [CSSLab/maia2](https://github.com/CSSLab/maia2) README, `maia2/utils.py`, `maia2/main.py`, `maia2/configs/maia2-training-rapid.yaml` [all source read]. Paper: Tang et al., NeurIPS 2024, [arXiv 2409.20553](https://arxiv.org/abs/2409.20553) [source read 2026-11-17].

- **One model for all ratings.** `inference.inference_each(model, prepared, fen, elo_self, elo_oppo)` returns a probability for each move and a White-perspective expected score. The README warns the score "is not a calibrated win probability".
- **Rating buckets** (`create_elo_dict`): `<1100`, then 100-point bands `1100-1199` ... `1900-1999`, then `>=2000`. So below 1100 and above 2000 the model cannot tell ratings apart.
- **Time control:** separate released `rapid` and `blitz` checkpoints (`model.from_pretrained(type="rapid")`). Training keeps only Lichess rated games whose Event contains `Rated` and `Rapid` (or `Blitz`), drops games with a `BOT` player or without clock comments, skips the first 10 plies (`first_n_moves: 10`), and drops positions where the mover had 30 s or less (`clock_threshold: 30`). The clock is used only to filter, not as an input.
- **Training data:** Lichess, May 2018 to November 2023.
- **Input:** "only requires the current board position as input (as opposed to six)" (no move history) [source read: paper].
- **Licence:** MIT. **Install:** `pip install maia2`, Python 3.10-3.12, CUDA, Apple MPS or CPU.
- **Accuracy** [source read: papers]: "surpassing original Maia by almost 2 full percentage points". On the paper's Table 1, Maia-2 averages 53.25% top-1 (51.7% for players up to 1600, 54.2% for 1600 to 2000, 53.9% above 2000), against 51.4% for the best single Maia (v1), about 44% for Leela and 38 to 40% for depth-limited Stockfish. The paper's experiments use Rapid games. On the Allie blitz test set the Chessformer paper reports 52.0% for Maia-2.
- The README now says "Maia-3 is recommended for new projects".

### Maia-3 (Chessformer)

Source: [CSSLab/maia3](https://github.com/CSSLab/maia3) README, `maia3/uci.py`, `maia3/models.py`, `pyproject.toml`, `LICENSE` [all source read]. Paper: Monroe et al., "Chessformer: A Unified Architecture for Chess Modeling", ICLR 2026, [arXiv 2605.19091](https://arxiv.org/abs/2605.19091) [source read 2026-11-17]. Model cards: [Maia3-5M](https://huggingface.co/UofTCSSLab/Maia3-5M), [Maia3-23M](https://huggingface.co/UofTCSSLab/Maia3-23M), [Maia3-79M](https://huggingface.co/UofTCSSLab/Maia3-79M) [source read].

- **Runs as a UCI engine** (`maia3-5m`, `maia3-23m`, `maia3-79m`). UCI options `Elo`, `SelfElo`, `OppoElo`, `Temperature`, `TopP`, `MultiPV`. With `MultiPV`, it prints the most likely human moves with a policy probability and a WDL from its value head. The README stresses these WDL values "are human-game outcome predictions ... not Stockfish-style search evaluations". It also works from python-chess.
- **Continuous rating input:** ratings are clamped to 0..5000 and linearly interpolated between two learned embeddings (`interpolate_elo`), conditioning on both players' ratings. The input accepts any value. The paper says training was re-sampled so skill levels are equally represented, using 20 bins of 100 points from 600 to 2600 plus one bin below 600 and one above 2600 (bins by the average of both players' ratings) [source read: paper, Appendix A.1]. So 600 to 2600 is the well-covered range [inference].
- **Training data** [source read: paper, model cards]: Lichess **blitz** games, January 2023 to July 2025. Moves made after a player first has under 30 seconds left are dropped; the first 10 moves are kept. The model cards say only "Lichess human games, January 2023 – July 2025".
- **Time:** the model code has an `include_time_info` switch, default off in the UCI wrapper and not exposed as a UCI option. So the released engine does not use the clock.
- **Move history:** optional (`--use-uci-history`); otherwise the current position is repeated to fill history.
- **Licence:** code AGPL-3.0. Weights are on Hugging Face (`UofTCSSLab/Maia3-5M`, `-23M`, `-79M`). The 79M card says "**License:** AGPLv3". The 5M and 23M cards say "CC BY 4.0 (paper); see repo for code/weights license", and the repo's only licence is AGPL-3.0. None of the three sets a licence in its Hugging Face metadata [source read: model cards and API metadata]. So treat all weights as AGPL-3.0 [inference]. The cards are short: summary, intended use, training months, and the 57.1% headline.
- **Accuracy** [source read: paper Table 1]: 57.1% (79M), 56.6% (23M), 55.4% (5M) exact-move match on the Allie test set (884,049 positions from 2022 Lichess blitz games, first 10 moves and time-pressure moves removed), vs 52.0% for Maia-2, 55.7% for Allie without search and 55.9% with search. **Per rating** (paper Figure 5, 79M, on a test set topped up with very low and high rated games): accuracy rises with rating, from the mid-40s to about 50% for players below about 1200, to the mid-50s around 1400 to 2000, to about 60% above 2200. The paper says low-rated play is "stochastic and inconsistent", which caps how predictable it is.
- **Cost:** README positions 5M for "First try, CPU, chess GUIs". AGPL matters if the review is offered as a web service: modified code must be offered to users [inference about licence obligations; not legal advice].

### Other human-move models (successors and alternatives)

- **Allie** (Zhang et al., ICLR 2025). GPT-2-like model trained on Lichess blitz; also predicts time spent and resignations; "time-adaptive" search; conditions on both players' ratings. MIT licence. Needs a GPU and is slow with search ("runs extremely slowly" per README). Source: [ippolito-cmu/allie README](https://github.com/ippolito-cmu/allie) [source read]; paper [arXiv 2410.03893](https://arxiv.org/abs/2410.03893): in online games against players rated 1000 to 2600, its adaptive search leaves "a skill gap of only 49 Elo on average" [source read].
- **ChessMimic** (arXiv 2606.04473, June 2026). Per-rating models (14 bands) for move, clock and outcome on Lichess blitz; move accuracy reported between Maia-3-5M and 23M; code and weights said to be on GitHub [via snippet only, not checked].
- Both are interesting if time pressure matters later. Neither is a better starting point than Maia-2/3 [inference].

### Lichess open database and opening explorer

Sources: [lichess-org/database web page template](https://github.com/lichess-org/database) (the source of database.lichess.org), [lichess-org/lila-openingexplorer README](https://github.com/lichess-org/lila-openingexplorer), [lichess-org/api OpenAPI spec](https://github.com/lichess-org/api) for `/lichess` [all source read].

**Database**
- Monthly PGN dumps of all rated games, released under **CC0** ("research, commercial purpose, publication, anything you like").
- Standard games: "About 6% of the games include Stockfish analysis evaluations" (`[%eval ...]`). Clock comments (`[%clk ...]`) to the second since April 2017.
- Also a separate file of Stockfish-evaluated positions (`lichess_db_eval.jsonl.zst`) from the analysis board.

**Explorer (`https://explorer.lichess.org/lichess`)**
- Filters: `speeds` and `ratings`, where rating groups are `0` (0-999), `1000`, `1200`, `1400`, `1600`, `1800`, `2000`, `2200`, `2500` (2500+). Returns the most common moves with results.
- Whose rating the group refers to (average of both players, I believe) is **unverified**.
- The spec lists `OAuth2` under security for this endpoint, so a token may be required; not tested (host blocked).
- Indexes ~500 billion positions from rated games. Positions reached only once are not stored with statistics (`cold_positions`) [source read].

**What it can and cannot tell us** [inference]:
- In the opening, it answers directly "how often do 1400-1600 players find the refutation here", with real data.
- Past the opening, almost every position is unique, so a specific mistake has no statistics. The explorer stops being useful roughly where theory ends (in practice the first 10 to 20 moves for common openings, earlier for rare ones).
- The full database is ideal for **calibrating and testing** the model approach: take games with evals, find mistakes, record whether the opponent punished them, group by rating band, and compare with Maia's P(punish). That also tests whether Maia's probabilities are calibrated. Cost: each month is large and the explorer README describes a ~2.4 TiB indexing job, so use a sample.

### Weakened engine as the reviewer (the owner's idea)

#### Stockfish Skill Level and UCI_Elo

Source: Stockfish `src/search.h`, `src/search.cpp`, `src/engine.cpp` on master [source read].

- Options: `Skill Level` 0-20 (20 = full strength), `UCI_LimitStrength`, `UCI_Elo` from 1320 to 3190.
- Code comment: "Skill 0 .. 19 now covers CCRL Blitz Elo from 1320 to 3190, approximately", fitted to games against the Stash engine. `UCI_Elo` is converted to a fractional skill level by a cubic formula.
- **Mechanism:** with a handicap, the engine forces MultiPV to at least 4, picks when search depth reaches `1 + level`, then for each of the top moves adds a penalty-based term plus a random term scaled by the score gap (`weakness = 120 - 2 * level`), and plays the highest total. So it plays a slightly worse **engine** move, chosen partly at random, from a shallow search.
- The official Stockfish docs say `UCI_Elo` "has been calibrated at a time control of 120s+1s and anchored to CCRL 40/4" [source read: [UCI & Commands](https://official-stockfish.github.io/docs/stockfish-wiki/UCI-Protocol-and-Stockfish-Commands.html)]. The source comment says "CCRL Blitz"; CCRL 40/4 is that list's older name [inference].

**Does it play like a human at that rating?** No, by three lines of evidence:
- The Maia paper tested depth-limited Stockfish and Leela [source read: paper]. Stockfish matched human moves "between 33–41% of the time", and "all of the curves are monotonically increasing in the strength of the human players"; depth 15 matched 1900 players 5 points more than 1100 players. Leela peaked at 46% but its curves were "essentially constant": "Leela ordinal rating 2700 matches human moves 40% of the time, no matter whether they are played by humans rated 1100, 1500, or 1900."
- The mechanism above only ever picks among the engine's top 4 moves at shallow depth. Human errors are often moves outside an engine's top 4 (hanging a piece, missing a mate threat). It cannot reproduce "everyone at 1200 plays this natural-looking move" [inference from the source code].
- The scale is CCRL Blitz (engines vs engines), and the floor is 1320. There is no documented mapping to human ratings; forum posts call it rough [community].

**Using it as a reviewer** [inference]: asking a weakened engine "would you have found the refutation?" gives a yes/no that depends on its random draw, so you would need many runs per position to get a frequency, and that frequency reflects engine noise, not human perception. The owner's idea is sound in spirit: "judge with the eyes of a player at that level". A human-move model is the version of that idea that the research supports. Maia can literally play the "bot rated at that level" role (it is a UCI engine), and it gives probabilities directly instead of needing repeated runs.

#### Chess.com bots

- Chess.com's help article says you can "select from over 100 different bot personalities to play against, all powered by Komodo!" and "Games against bot personalities or the engine are always unrated" [source read: [Play bots on Chess.com](https://support.chess.com/en/articles/8614091-how-can-i-play-against-the-chess-com-computer)]. How bot ratings are set is not published; a forum comment says they were tested against Komodo skill levels [community].
- Chess.com's public API (PubAPI) is read-only public data (profiles, games, clubs, etc.): "You cannot send game-moves or other commands to Chess.com from this system" [source read: [Published-Data API](https://www.chess.com/news/view/published-data-api)]. Chess.com's help centre also forbids scraping or undocumented endpoints for extensions [source read].
- **Conclusion:** chess.com's bots cannot be used outside chess.com. Komodo's own skill levels are a weakened engine with the same objections as Stockfish's [inference].
- Related: chess.com has a "Torch Human" option for its own Game Review (see [chesscom-game-review.md](chesscom-game-review.md)). Not usable from outside either.

## Rating scale: Lichess vs chess.com

- Maia (all versions), Allie, ChessMimic and the Lichess explorer all use **Lichess** ratings (Glicko-2 on Lichess's pool) [source read for Maia-2, Maia-3 and explorer].
- Stockfish uses **CCRL Blitz** engine Elo [source read].
- The owner plays on **chess.com**. Community comparisons (for example ChessGoals' survey) put Lichess ratings roughly 200-300 points above chess.com in blitz, with the gap varying by level and time control and wide error margins (about ±135 to ±165) [community, via snippet; numbers not verified].
- So the app needs a chess.com-to-Lichess mapping before calling the model, per time control. That is worth its own ticket [inference].

## Recommendation

1. **Build the level verdict and safe-until rating on a human-move model.** Prototype with **Maia-2** (MIT, pip, rapid/blitz split, fine on CPU). Run **Maia-3** side by side; its weights' licence (AGPL-3.0) and training data (Lichess blitz, 2023 to 2025) are now confirmed. It has a continuous rating input (better for safe-until) and higher accuracy, but it is AGPL and blitz-only, so for rapid games compare it against Maia-2's rapid model before trusting it.
2. **Keep Stockfish as the engine verdict** and as the source of "which replies punish this mistake". Do not use its strength settings to simulate players.
3. **Use the Lichess database to test it.** Sample evaluated games, measure the real punish rate per rating band for mistakes, compare with the model's predictions, and tune the thresholds. Use the explorer for opening positions, where real counts beat the model.
4. **Drop the weakened-engine reviewer and chess.com bots** as the mechanism; Maia is that idea done in a way the evidence supports.
5. **Open questions for follow-up tickets:** chess.com-to-Lichess rating mapping per time control; whether one-ply "finds the move" is enough or a few plies must be sampled; whether time pressure (clock) needs modelling, which only Allie and ChessMimic address.

## Sources

Read in full (GitHub):
- [CSSLab/maia-chess README](https://github.com/CSSLab/maia-chess) and `LICENSE`
- [CSSLab/maia2 README](https://github.com/CSSLab/maia2), `maia2/utils.py`, `maia2/main.py`, `maia2/configs/maia2-training-rapid.yaml`
- [CSSLab/maia3 README](https://github.com/CSSLab/maia3), `maia3/uci.py`, `maia3/models.py`, `pyproject.toml`, `LICENSE`
- [ippolito-cmu/allie README](https://github.com/ippolito-cmu/allie) and `LICENSE`
- [official-stockfish/Stockfish](https://github.com/official-stockfish/Stockfish) `src/search.h`, `src/search.cpp`, `src/engine.cpp`
- [lichess-org/lila-openingexplorer README](https://github.com/lichess-org/lila-openingexplorer)
- [lichess-org/api](https://github.com/lichess-org/api) `doc/specs/lichess-api.yaml`, `doc/specs/tags/openingexplorer/lichess.yaml`
- [lichess-org/database](https://github.com/lichess-org/database) README and `web/index.html.tpl`

Read in full on 2026-11-17:
- Maia paper [arXiv 2006.01855](https://arxiv.org/abs/2006.01855)
- Maia-2 paper [arXiv 2409.20553](https://arxiv.org/abs/2409.20553)
- Chessformer / Maia-3 paper [arXiv 2605.19091](https://arxiv.org/abs/2605.19091); model cards [Maia3-5M](https://huggingface.co/UofTCSSLab/Maia3-5M), [Maia3-23M](https://huggingface.co/UofTCSSLab/Maia3-23M), [Maia3-79M](https://huggingface.co/UofTCSSLab/Maia3-79M)
- Allie paper [arXiv 2410.03893](https://arxiv.org/abs/2410.03893) (abstract and results checked)
- Stockfish official docs, [UCI & Commands](https://official-stockfish.github.io/docs/stockfish-wiki/UCI-Protocol-and-Stockfish-Commands.html)
- Chess.com: [Play bots on Chess.com](https://support.chess.com/en/articles/8614091-how-can-i-play-against-the-chess-com-computer), [Published-Data API](https://www.chess.com/news/view/published-data-api)

Search excerpts only:
- [Microsoft Research write-up](https://www.microsoft.com/en-us/research/?p=708031); [Lichess blog: Introducing Maia](https://lichess.org/blog/X9PUixUAANCqFRSh/introducing-maia-a-human-like-neural-network-chess-engine) (Cloudflare bot check); [CSSLab blog](https://csslab.cs.toronto.edu/blog/2020/08/24/maia_chess_kdd/)
- ChessMimic [arXiv 2606.04473](https://arxiv.org/abs/2606.04473)
- Rating comparisons [community]: [chess.com blog citing ChessGoals](https://www.chess.com/blog/SmarterChess/are-chess-com-ratings-the-most-accurate), [Lichess forum thread](https://lichess.org/forum/general-chess-discussion/lichess-vs-chesscom-2)

## Verified on 2026-11-17

- **Confirmed** [source read]: Maia-2's "almost 2 full percentage points" gain, board-only input, and 27% vs 1% coherence; Maia-3's 57.1/56.6/55.4% vs Maia-2's 52.0% on the Allie test set; Maia-3 uses Lichess ratings; Stockfish's `UCI_Elo` calibration ("120s+1s ... CCRL 40/4") on the official docs site; depth-limited Stockfish 33 to 41% and not level-targeted (Maia paper); Allie's 49 Elo gap; chess.com bots "powered by Komodo" and unrated.
- **Corrected or added:** Maia-3 weights licence is AGPL-3.0 (79M card; 5M and 23M defer to the AGPL repo). Maia-3 is trained on **Lichess blitz only**, January 2023 to July 2025, balanced over 600 to 2600. Per-rating accuracy rises from the mid-40s at low ratings to about 60% above 2200. Leela's peak in the Maia paper was 46%, not 43%. The Maia "25% of blunders" and "35% vs 15%" figures are not in the paper's text. The Answer (Maia-3 bullet, time control bullet) and Recommendation 1 changed: Maia-3's blockers are cleared, but it is blitz-only.
- **Still not verified:** the Maia blog figures (Lichess blog behind a Cloudflare bot check; Microsoft Research not re-checked), ChessMimic, the explorer token requirement and rating-group meaning (not in this pass's scope), the chess.com-to-Lichess rating gap.
