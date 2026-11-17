# Predicting what a player at a given rating would play

Research for issue #3. Researched 2026-11-17.

## Answer

- **Use a human-move model, not a weakened engine.** Models trained on human games (the Maia family) output a probability for every legal move given the position and the players' ratings. For a mistake, the **level verdict** comes from one number: the probability that an opponent at the given rating plays the punishing move (or any move that keeps most of the advantage). The **safe-until rating** comes from sweeping the rating input and finding where that probability crosses a chosen threshold. Stockfish stays the judge of *what* punishes the mistake; the human model judges *who would find it*.
- **Start with Maia-2; try Maia-3.** Maia-2 (MIT licence, `pip install maia2`, CPU is fine) takes both players' ratings and has separate Rapid and Blitz models. Its rating input is bucketed: under 1100, 100-point bands from 1100 to 1999, and 2000+. Maia-3 (released 2026, code AGPL-3.0, runs as a UCI engine) takes a continuous rating and is reported as more accurate (about 57% vs 52% exact-move match, from secondary summaries). Its weight licence and training details could not be checked.
- **Weakened engine as reviewer: not recommended.** Stockfish's `Skill Level` / `UCI_Elo` works by searching shallowly, then picking among its top 4 moves with added randomness ([source read](#stockfish-skill-level-and-uci_elo)). Its mistakes are random small-eval slips, not the human pattern (missed tactics, natural-looking blunders). Its Elo scale is engine-vs-engine (CCRL Blitz, floor 1320), not a human pool. The Maia paper found depth-limited Stockfish does not match players at its "target" level better than at other levels. Chess.com's bots cannot be run outside chess.com: there is no play or bot API.
- **Database statistics: good for the opening and for calibration, useless for a specific middlegame position.** The Lichess explorer reports move counts by rating band and speed, but only for positions many games have reached. A specific mistake in the middlegame has almost always been seen 0 or 1 times. The full Lichess database (CC0) is best used to *validate* the model: about 6% of standard games carry Stockfish evals, and clocks are present since April 2017.
- **Rating scale gap.** Every candidate uses Lichess ratings (or CCRL for Stockfish). The owner plays on chess.com. A mapping is needed. Community comparisons put Lichess roughly 200 to 300 points above chess.com in blitz, with the gap varying by level [community, not verified].
- **Time control:** Maia-2 is the only verified option that splits by time control (separate Rapid and Blitz models, training drops positions with 30 s or less on the clock). Neither Maia-2 nor the released Maia-3 UCI takes the clock as input. Allie and ChessMimic model thinking time, but are research code.

## How far to trust this

This session could read GitHub (READMEs, source code, configs) and web search results. It could **not** open arxiv.org, proceedings.neurips.cc, csslab.cs.toronto.edu, huggingface.co, lichess.org, explorer.lichess.org, database.lichess.org, official-stockfish.github.io or chess.com. So:

| Mark | Meaning |
| --- | --- |
| **[source read]** | I read the primary source in full (README, source file or config on GitHub). |
| **[via snippet]** | From the official page or paper, but I only saw a search-result excerpt or a summary of it. Re-check before building on the number. |
| **[community]** | Forum posts or third-party sites. |
| **[inference]** | My own reasoning. |
| **[unverified]** | From memory, not checked this session. |

To upgrade the snippet items, allow `arxiv.org` and `huggingface.co` in the session's network settings and read the Maia-2 and Chessformer papers and the Maia-3 model cards.

## Comparison

| | Maia-2 | Maia-3 | Maia (v1) | Lichess database / explorer | Weakened Stockfish | Chess.com bots |
| --- | --- | --- | --- | --- | --- | --- |
| What it gives | Probability of each legal move, plus a win/draw/loss estimate, for given self and opponent rating | Same, with continuous rating input; top-N moves with WDL as UCI MultiPV | One move (or policy) per fixed-rating model | Real counts of moves played by rating band and speed, where enough games reached the position | One move per call, chosen with randomness | Nothing usable outside chess.com |
| Rating range | <1100, 1100 to 1999 in 100 bands, 2000+ [source read] | Input clamped 0 to 5000 [source read]; trustworthy range unknown | 1100 to 1900, nine models [source read] | Bands 0, 1000, 1200, ..., 2200, 2500+ [source read] | `UCI_Elo` 1320 to 3190 [source read] | Bot ratings unexplained [via snippet] |
| Rating scale | Lichess | Lichess (inferred from lineage) [inference] | Lichess | Lichess | CCRL Blitz (engines) | Chess.com, method unpublished |
| Accuracy at predicting human moves | ~2 points better than Maia (v1); 52.0% on Allie test set [via snippet] | 55.4% (5M) to 57.1% (79M) on Allie test set [via snippet] | Up to ~52-53% [via snippet] | Exact counts, but only where data exists | Poor; ~33-41% and not level-specific [via snippet] | Unknown |
| Time control | Separate Rapid and Blitz models; no clock input [source read] | No clock input in released UCI [source read] | Not checked | Filter by speed [source read] | None | n/a |
| Licence | Code MIT [source read] | Code AGPL-3.0 [source read]; weights unknown | GPL-3.0 [source read] | Data CC0 [source read]; explorer server AGPL-3.0 | GPL-3.0 [unverified, well known] | Proprietary |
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
- Step 4 needs P(punish) to rise steadily with rating. The Maia-2 paper names this "coherence": Maia-2 treats 27% of sampled positions monotonically across ratings versus 1% for Maia (v1) [via snippet]. So curves will often be bumpy; smoothing or a rule like "first rating above which it stays over threshold" will be needed [inference].

## Candidates in detail

### Maia (v1)

- Nine models, each trained on one rating band, targeting 1100 to 1900. Distributed as Leela Chess Zero network weights. Run with `lc0` and **disable search**: `go nodes 1`. The README warns the models are "stronger than the rating they are trained on since they make the *average* move of a player at that rating" [source read]. Source: [CSSLab/maia-chess README](https://github.com/CSSLab/maia-chess).
- Trained on Lichess games January 2017 to November 2019 [source read, same README]. Licence: GPL-3.0 [source read, `LICENSE` file].
- The repo also contains a separate **blunder prediction** model (training code only) [source read].
- Accuracy: top accuracy over 52%; even on large blunders Maia predicts the exact blunder about 25% of the time; for moderate mistakes Maia 1500 about 35% vs Leela 1600 about 15% [via snippet: [Microsoft Research](https://www.microsoft.com/en-us/research/?p=708031), [Lichess blog](https://lichess.org/blog/X9PUixUAANCqFRSh/introducing-maia-a-human-like-neural-network-chess-engine)].
- Paper: McIlroy-Young et al., KDD 2020, [arXiv 2006.01855](https://arxiv.org/abs/2006.01855) (not read in full).
- Superseded by Maia-2 and Maia-3 for this purpose.

### Maia-2

Source: [CSSLab/maia2](https://github.com/CSSLab/maia2) README, `maia2/utils.py`, `maia2/main.py`, `maia2/configs/maia2-training-rapid.yaml` [all source read]. Paper: Tang et al., NeurIPS 2024, [arXiv 2409.20553](https://arxiv.org/abs/2409.20553) (snippet only).

- **One model for all ratings.** `inference.inference_each(model, prepared, fen, elo_self, elo_oppo)` returns a probability for each move and a White-perspective expected score. The README warns the score "is not a calibrated win probability".
- **Rating buckets** (`create_elo_dict`): `<1100`, then 100-point bands `1100-1199` ... `1900-1999`, then `>=2000`. So below 1100 and above 2000 the model cannot tell ratings apart.
- **Time control:** separate released `rapid` and `blitz` checkpoints (`model.from_pretrained(type="rapid")`). Training keeps only Lichess rated games whose Event contains `Rated` and `Rapid` (or `Blitz`), drops games with a `BOT` player or without clock comments, skips the first 10 plies (`first_n_moves: 10`), and drops positions where the mover had 30 s or less (`clock_threshold: 30`). The clock is used only to filter, not as an input.
- **Training data:** Lichess, May 2018 to November 2023.
- **Input:** "only requires the current board position" (no move history) [via snippet, paper abstract].
- **Licence:** MIT. **Install:** `pip install maia2`, Python 3.10-3.12, CUDA, Apple MPS or CPU.
- **Accuracy:** "surpassing original Maia by almost 2 full percentage points", best at every skill level analysed [via snippet, abstract]. 52.0% on the Allie test set [via snippet, Chessformer summaries].
- The README now says "Maia-3 is recommended for new projects".

### Maia-3 (Chessformer)

Source: [CSSLab/maia3](https://github.com/CSSLab/maia3) README, `maia3/uci.py`, `maia3/models.py`, `pyproject.toml`, `LICENSE` [all source read]. Paper: Monroe et al., "Chessformer: A Unified Architecture for Chess Modeling", ICLR 2026, [arXiv 2605.19091](https://arxiv.org/abs/2605.19091) (snippet only).

- **Runs as a UCI engine** (`maia3-5m`, `maia3-23m`, `maia3-79m`). UCI options `Elo`, `SelfElo`, `OppoElo`, `Temperature`, `TopP`, `MultiPV`. With `MultiPV`, it prints the most likely human moves with a policy probability and a WDL from its value head. The README stresses these WDL values "are human-game outcome predictions ... not Stockfish-style search evaluations". It also works from python-chess.
- **Continuous rating input:** ratings are clamped to 0..5000 and linearly interpolated between two learned embeddings (`interpolate_elo`). The input accepts any value; which range the training data actually covered is not stated in the repo.
- **Time:** the model code has an `include_time_info` switch, default off in the UCI wrapper and not exposed as a UCI option. So the released engine does not use the clock.
- **Move history:** optional (`--use-uci-history`); otherwise the current position is repeated to fill history.
- **Licence:** code AGPL-3.0. Weights are on Hugging Face (`UofTCSSLab/Maia3-5M`, `-23M`, `-79M`); their licence and training data could not be checked (huggingface.co blocked; a search snippet reports model cards are thin) [via snippet].
- **Accuracy:** 57.1% (79M), 56.6% (23M), 55.4% (5M) exact-move match on the Allie test set, vs 52.0% for Maia-2 [via snippet, secondary summaries of the paper]. Time control of the training data and per-rating accuracy: **not verified**.
- **Cost:** README positions 5M for "First try, CPU, chess GUIs". AGPL matters if the review is offered as a web service: modified code must be offered to users [inference about licence obligations; not legal advice].

### Other human-move models (successors and alternatives)

- **Allie** (Zhang et al., ICLR 2025). GPT-2-like model trained on Lichess blitz; also predicts time spent and resignations; "time-adaptive" search; conditions on both players' ratings. MIT licence. Needs a GPU and is slow with search ("runs extremely slowly" per README). Source: [ippolito-cmu/allie README](https://github.com/ippolito-cmu/allie) [source read]; paper details [via snippet].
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
- The Stockfish wiki says `UCI_Elo` "has been calibrated at a time control of 120s+1s and anchored to CCRL 40/4" [via snippet, from a mirror of the official wiki].

**Does it play like a human at that rating?** No, by three lines of evidence:
- The Maia paper tested depth-limited Stockfish and Leela. Their match with human moves was low (around 33-43%) and did not peak at the matching human level; Stockfish matched stronger players better at every depth, Leela was flat [via snippet: paper, Microsoft Research and CSSLab write-ups].
- The mechanism above only ever picks among the engine's top 4 moves at shallow depth. Human errors are often moves outside an engine's top 4 (hanging a piece, missing a mate threat). It cannot reproduce "everyone at 1200 plays this natural-looking move" [inference from the source code].
- The scale is CCRL Blitz (engines vs engines), and the floor is 1320. There is no documented mapping to human ratings; forum posts call it rough [community].

**Using it as a reviewer** [inference]: asking a weakened engine "would you have found the refutation?" gives a yes/no that depends on its random draw, so you would need many runs per position to get a frequency, and that frequency reflects engine noise, not human perception. The owner's idea is sound in spirit: "judge with the eyes of a player at that level". A human-move model is the version of that idea that the research supports. Maia can literally play the "bot rated at that level" role (it is a UCI engine), and it gives probabilities directly instead of needing repeated runs.

#### Chess.com bots

- Chess.com's help article says there are "over 100 different bot personalities ... all powered by Komodo" and that bot games are unrated [via snippet: [Play bots on Chess.com](https://support.chess.com/en/articles/8614091-how-can-i-play-against-the-chess-com-computer)]. How bot ratings are set is not published; a forum comment says they were tested against Komodo skill levels [community].
- Chess.com's public API (PubAPI) is read-only public data (profiles, games, clubs, etc.), with no endpoints to play moves or query bots [via snippet: [Published-Data API](https://www.chess.com/news/view/published-data-api)]. Chess.com's help centre also forbids scraping or undocumented endpoints for extensions [via snippet].
- **Conclusion:** chess.com's bots cannot be used outside chess.com. Komodo's own skill levels are a weakened engine with the same objections as Stockfish's [inference].
- Related: chess.com has a "Torch Human" option for its own Game Review (see [chesscom-game-review.md](chesscom-game-review.md)). Not usable from outside either.

## Rating scale: Lichess vs chess.com

- Maia (all versions), Allie, ChessMimic and the Lichess explorer all use **Lichess** ratings (Glicko-2 on Lichess's pool) [source read for Maia-2 and explorer; inference for Maia-3].
- Stockfish uses **CCRL Blitz** engine Elo [source read].
- The owner plays on **chess.com**. Community comparisons (for example ChessGoals' survey) put Lichess ratings roughly 200-300 points above chess.com in blitz, with the gap varying by level and time control and wide error margins (about ±135 to ±165) [community, via snippet; numbers not verified].
- So the app needs a chess.com-to-Lichess mapping before calling the model, per time control. That is worth its own ticket [inference].

## Recommendation

1. **Build the level verdict and safe-until rating on a human-move model.** Prototype with **Maia-2** (MIT, pip, rapid/blitz split, fine on CPU). Run **Maia-3** side by side as soon as its weights' licence and training data are confirmed; it has a continuous rating input (better for safe-until) and higher reported accuracy, but AGPL code.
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

Search excerpts only:
- Maia paper [arXiv 2006.01855](https://arxiv.org/abs/2006.01855); [Microsoft Research write-up](https://www.microsoft.com/en-us/research/?p=708031); [Lichess blog: Introducing Maia](https://lichess.org/blog/X9PUixUAANCqFRSh/introducing-maia-a-human-like-neural-network-chess-engine); [CSSLab blog](https://csslab.cs.toronto.edu/blog/2020/08/24/maia_chess_kdd/)
- Maia-2 paper [arXiv 2409.20553](https://arxiv.org/abs/2409.20553)
- Chessformer / Maia-3 paper [arXiv 2605.19091](https://arxiv.org/abs/2605.19091); [Hugging Face Maia-3 collection](https://huggingface.co/collections/UofTCSSLab/maia3)
- Allie paper [ICLR 2025 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/0ef1afa0daa888d695dcd5e9513bafa3-Paper-Conference.pdf)
- ChessMimic [arXiv 2606.04473](https://arxiv.org/abs/2606.04473)
- Stockfish wiki, UCI & Commands ([mirror](https://github-wiki-see.page/m/official-stockfish/Stockfish/wiki/UCI-&-Commands))
- Chess.com: [Play bots on Chess.com](https://support.chess.com/en/articles/8614091-how-can-i-play-against-the-chess-com-computer), [Published-Data API](https://www.chess.com/news/view/published-data-api)
- Rating comparisons [community]: [chess.com blog citing ChessGoals](https://www.chess.com/blog/SmarterChess/are-chess-com-ratings-the-most-accurate), [Lichess forum thread](https://lichess.org/forum/general-chess-discussion/lichess-vs-chesscom-2)
