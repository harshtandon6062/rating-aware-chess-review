# The Halloween Gambit by rating

Research for issue #15. Researched 2026-11-17.

Line: 1.e4 e5 2.Nf3 Nc6 3.Nc3 Nf6 4.Nxe5. Stockfish rates it about 1.6 pawns worse than 4.d4 (see "The Halloween Gambit as a test case" in `prior-art-and-practicality.md`). On Lichess's win-chance curve that is an expected score of about 37% for White.

## Answer

- **Yes, roughly at an average rating of 2000 on Lichess, in bullet and blitz.** Below that, 4.Nxe5 scores *better* for White than the sound 4.d4 and 4.Bb5. From 2000 up it scores worse, and the gap grows with rating.
- **Blitz:** White scores 54.9% to 55.8% at 1400 to 1799, about 1.5 points above the baseline. At 2000 to 2199 it is 0.7 points below, at 2200 to 2499 2.4 below, at 2500+ 3.9 below (49.8%).
- **Bullet:** the gain is larger (up to +4.6 points at 1400) and lasts a little longer. Break-even at 2000, then -0.3 and -2.6.
- **Rapid:** no real gain anywhere. -4.2 points below 1000, about even from 1200 to 2199. **Classical:** too few games above 1800 to say much.
- **It never collapses.** Even at 2500+ White still scores about 50%, far above the 37% the engine predicts. Humans do not convert Black's advantage reliably at any Lichess level.
- **Why it works low:** Black rarely finds 5...Ng6, the only move keeping the full advantage. Its share rises from 13% (under 1000) to 47% (1600) to about 64% (2000+), then stops rising. The common alternative 5...Nc6 lets White score 55% to 60%.
- **Safe-until rating for this move:** about Lichess 2000 average rating (bullet, blitz). As a rough chess.com equivalent, about 1700 to 1800 blitz, using the 200 to 300 point gap from #3 (unverified).
- **Masters:** 16 games, White scored 37.5% (6 wins, 10 losses). Too few to use, but it matches the engine.

## How far to trust this

This session could read the Lichess opening explorer (explorer.lichess.ovh, via the network proxy with a token), the Lichess API spec, and the explorer's source code on GitHub. Stockfish was not installed here, so no new engine check was run.

| Mark | Meaning |
| --- | --- |
| **[source read]** | I read the primary source (API spec or source code). |
| **[computed]** | Computed here from explorer data fetched this session. |
| **[inference]** | My own reasoning. |
| **[unverified]** | Taken from earlier research or memory, not checked here. |

All game counts and scores are **[computed]**. Raw responses: `docs/research/data/halloween-gambit/raw/`. Scripts: `fetch.py` (downloads) and `analyze.py` (writes `summary.csv` and the tables below). Score means (White wins + half the draws) / games, from White's side.

## What the rating band means

- The API spec ([lichess-org/api](https://github.com/lichess-org/api), `doc/specs/tags/openingexplorer/lichess.yaml`, commit 448070d, 2026-11-16) says each band "ranges from its value to the next higher group": `0` is 0 to 999, `1000` is 1000 to 1199, ..., `2500` is 2500 and up. It does not say whose rating [source read].
- The explorer's source answers that. `RatingGroup::select_game` in `src/packed/rating.rs` ([lichess-org/lila-openingexplorer](https://github.com/lichess-org/lila-openingexplorer), commit 5040a48, 2026-11-16) uses "the average rating of both players, so that all positions of a game are in the same group" [source read].
- The import only takes rated games and skips games with a bot, games without ratings, unfinished and unplayed games (`src/pgn_to_parquet/`) [source read].
- Date range: the monthly history of the position after 3...Nf6 runs from 2012-12 to 2026-09 [computed]. All results below are over that full range.

## Results: White's score after 4.Nxe5 vs the sound moves

"Baseline" pools 4.d4 and 4.Bb5. "Diff" is 4.Nxe5 minus baseline, in points. Share is how often 4.Nxe5 is played after 3...Nf6. Bands under 500 games are marked "(few)". The 95% margin of a score is about ±100/√games points: ±0.4 at 50,000 games, ±2 at 2,000.

### Blitz

| Band | 4.Nxe5 games | Share | 4.Nxe5 | 4.d4 | 4.Bb5 | Diff |
| --- | --- | --- | --- | --- | --- | --- |
| 0-999 | 88,847 | 2.3% | 52.4% | 54.0% | 52.8% | -1.0 |
| 1000-1199 | 155,530 | 2.4% | 54.2% | 54.0% | 52.7% | +0.8 |
| 1200-1399 | 203,307 | 2.5% | 54.4% | 54.4% | 52.5% | +1.0 |
| 1400-1599 | 215,581 | 2.7% | 54.9% | 54.7% | 52.3% | +1.4 |
| 1600-1799 | 197,148 | 3.1% | 55.8% | 55.1% | 52.8% | +1.7 |
| 1800-1999 | 183,161 | 4.1% | 55.2% | 55.3% | 53.8% | +0.6 |
| 2000-2199 | 125,814 | 5.3% | 53.7% | 54.7% | 54.0% | -0.7 |
| 2200-2499 | 54,713 | 5.4% | 51.6% | 54.0% | 53.8% | -2.4 |
| 2500+ | 2,060 | 1.6% | 49.8% | 52.9% | 54.5% | -3.9 |

### Bullet

| Band | 4.Nxe5 games | Share | 4.Nxe5 | 4.d4 | 4.Bb5 | Diff |
| --- | --- | --- | --- | --- | --- | --- |
| 0-999 | 60,852 | 2.9% | 54.5% | 53.6% | 52.6% | +1.3 |
| 1000-1199 | 99,421 | 2.8% | 56.1% | 53.9% | 52.2% | +3.0 |
| 1200-1399 | 118,836 | 3.0% | 57.6% | 54.5% | 52.5% | +4.1 |
| 1400-1599 | 132,943 | 3.4% | 58.5% | 55.0% | 52.4% | +4.6 |
| 1600-1799 | 121,013 | 3.5% | 58.5% | 55.4% | 53.2% | +3.9 |
| 1800-1999 | 104,081 | 3.9% | 56.9% | 55.3% | 53.9% | +2.1 |
| 2000-2199 | 75,678 | 4.5% | 54.4% | 54.7% | 53.9% | 0.0 |
| 2200-2499 | 53,706 | 5.1% | 53.4% | 53.6% | 53.7% | -0.3 |
| 2500+ | 11,555 | 4.0% | 50.8% | 52.5% | 54.5% | -2.6 |

### Rapid

| Band | 4.Nxe5 games | Share | 4.Nxe5 | 4.d4 | 4.Bb5 | Diff |
| --- | --- | --- | --- | --- | --- | --- |
| 0-999 | 59,407 | 2.0% | 48.6% | 54.4% | 51.8% | -4.2 |
| 1000-1199 | 78,760 | 2.0% | 51.6% | 54.3% | 52.0% | -1.5 |
| 1200-1399 | 97,771 | 2.0% | 52.3% | 54.1% | 52.1% | -0.8 |
| 1400-1599 | 92,836 | 2.1% | 52.2% | 53.5% | 51.3% | -0.2 |
| 1600-1799 | 69,678 | 2.4% | 53.8% | 54.1% | 51.7% | +0.9 |
| 1800-1999 | 45,024 | 3.1% | 54.6% | 54.0% | 52.7% | +1.2 |
| 2000-2199 | 18,245 | 3.8% | 53.4% | 54.1% | 53.2% | -0.3 |
| 2200-2499 | 5,018 | 4.2% | 55.0% | 54.3% | 53.1% | +1.4 |
| 2500+ | 96 (few) | 2.3% | 49.5% | 52.4% | 55.7% | -4.6 |

### Classical (thin)

| Band | 4.Nxe5 games | 4.Nxe5 | Diff |
| --- | --- | --- | --- |
| 0-999 | 935 | 44.0% | -9.1 |
| 1000-1199 | 3,155 | 50.0% | -3.4 |
| 1200-1399 | 6,589 | 51.1% | -2.5 |
| 1400-1599 | 9,029 | 51.3% | -1.1 |
| 1600-1799 | 6,164 | 52.9% | +1.1 |
| 1800-1999 | 3,144 | 56.0% | +3.6 |
| 2000-2199 | 941 | 50.3% | -4.3 |
| 2200-2499 | 112 (few) | 57.6% | +1.7 |
| 2500+ | 1 (few) | | |

### All speeds combined

| Band | 4.Nxe5 games | Share | 4.Nxe5 | Baseline | Diff |
| --- | --- | --- | --- | --- | --- |
| 0-999 | 210,041 | 2.3% | 51.9% | 53.2% | -1.3 |
| 1000-1199 | 336,866 | 2.4% | 54.1% | 53.2% | +0.9 |
| 1200-1399 | 426,503 | 2.5% | 54.7% | 53.3% | +1.4 |
| 1400-1599 | 450,389 | 2.7% | 55.3% | 53.3% | +2.0 |
| 1600-1799 | 394,003 | 3.1% | 56.2% | 53.9% | +2.3 |
| 1800-1999 | 335,410 | 3.9% | 55.6% | 54.4% | +1.2 |
| 2000-2199 | 220,678 | 4.8% | 53.9% | 54.3% | -0.4 |
| 2200-2499 | 113,549 | 5.2% | 52.6% | 53.8% | -1.2 |
| 2500+ | 13,712 | 3.3% | 50.7% | 53.6% | -2.9 |

Over all bands and speeds: 2.5 million games with 4.Nxe5, White scores 54.7%, +1.1 over baseline.

## Results: how Black answers (blitz)

Black takes the knight (4...Nxe5) in 89% of blitz games under 1000 and over 96% from 2000 up. After 4...Nxe5, White plays 5.d4 in 82% (under 1000) to over 99% (1800+) of games. The table shows Black's 5th move after 5.d4, and White's score after each.

| Band | 5...Ng6 share | White score | 5...Nc6 share | White score | 5...Ng4 share | White score |
| --- | --- | --- | --- | --- | --- | --- |
| 0-999 | 13.3% | 48.9% | 51.3% | 54.5% | 13.8% | 55.8% |
| 1000-1199 | 22.4% | 49.0% | 57.1% | 55.9% | 8.7% | 56.5% |
| 1200-1399 | 30.1% | 49.7% | 57.4% | 56.6% | 5.8% | 58.0% |
| 1400-1599 | 37.8% | 49.6% | 53.0% | 58.3% | 4.6% | 60.5% |
| 1600-1799 | 46.8% | 51.2% | 45.4% | 59.9% | 3.5% | 63.2% |
| 1800-1999 | 57.5% | 52.0% | 35.3% | 59.7% | 2.2% | 66.2% |
| 2000-2199 | 63.9% | 51.1% | 28.3% | 58.7% | 0.9% | 65.6% |
| 2200-2499 | 64.4% | 49.4% | 26.8% | 55.1% | 0.3% | 59.3% |
| 2500+ | 60.4% | 47.7% | 30.8% | 50.4% | 0.2% | 60.0% |

5...Bd6 is rare at every level (0.3% to 1.6%). Bullet and rapid show the same pattern; see `summary.csv`.

Things to notice [computed, with inference]:

- Even after the best reply, 5...Ng6, White scores about 49% to 52% in blitz at every band. The engine expects about 3% for White (Black's WDL 935/65/0) [unverified, from the earlier Stockfish run]. So finding 5...Ng6 is not enough; Black must also play the next moves well.
- 5...Nc6 is engine-fine for Black (about -0.66) but in practice White scores 55% to 60% after it. It is the "natural" retreat that keeps White's attack going.
- The share of 5...Ng6 stops rising at about 64% from 2000 up. Many strong players still choose 5...Nc6.

## Masters database

The masters endpoint has 16 games with 4.Nxe5 [computed]. All went 4...Nxe5 5.d4. White: 6 wins, 0 draws, 10 losses, 37.5%. After 5...Ng6 (11 games) White scored 3/11; after 5...Nc6 (5 games) 3/5. The baseline in the same database: 4.d4 48.9% (6,910 games), 4.Bb5 53.5% (7,342 games). The players were mostly 2200 to 2650 FIDE, and White was often the lower-rated side. Too few games to rely on.

## Is there a safe-until rating?

- **Measured against the sound alternatives, yes: about 2000 average Lichess rating, in bullet and blitz** [computed]. Below 2000, choosing 4.Nxe5 over 4.d4 or 4.Bb5 gains White 1 to 5 points. From 2000 it costs 1 to 4 points. The crossover is clear: both sides of it have over 50,000 games per band.
- **Measured against "does White still score 50%", there is none on Lichess** [computed]. White's score only drops to about 50% at 2500+.
- **In rapid, no clear rating.** The gambit never gains much, and it costs most at the bottom (under 1000), where the gambiteer may be the one who goes wrong [inference].
- **This fits the project's idea of a safe-until rating** [inference]. The engine calls 4.Nxe5 a mistake (about 15 points of win chance lost). For players under about Lichess 2000, a level verdict could call it "fine" or even "good" in blitz. Above that, it is a real mistake, though a mild one in practice (2 to 4 points, not 15).
- **Chess.com, rough note only:** community comparisons put Lichess about 200 to 300 points above chess.com in blitz (#3, `predicting-play-by-rating.md`) [unverified]. That puts the crossover at about chess.com 1700 to 1800 blitz. The gap varies by level and time control.

## Caveats

- **Selection bias.** Players choose 4.Nxe5. Its share rises with rating (2.3% under 1000, 5.3% at 2000 in blitz), which suggests specialists who know the lines. Their score includes their preparation, not only the move's merit. A random player trying it would likely do worse [inference].
- **The band is the average of both players.** A game in the 1600 band may be a 1400 against an 1800. We cannot tell who is higher rated from the explorer counts. If gambiteers tend to play it more against lower-rated opponents, the score is inflated [inference].
- **Baseline is not neutral.** White scores 52% to 55% after 4.d4 and 4.Bb5, about the usual White edge. 4.Bc4 (the most common 4th move) was not used as baseline; it has its own traps.
- **Date range.** 2012-12 to 2026-09, all months pooled. Ratings and the player pool changed over that time. The `since`/`until` parameters could split it, but this was not done.
- **Scores, not evals.** The engine-expected 37% and the "3% after 5...Ng6" come from the earlier Stockfish run, not re-checked here. Stockfish was not installed in this session.
- **Speeds are Lichess's own categories**, based on estimated game duration.
- **Earlier secondary reports** (Medium study, chess.com forum, see `prior-art-and-practicality.md`) said the gambit gains about +3 points at 1250 to 1999, more in bullet, and scores near 50% at all levels. The explorer data agrees in shape: gains are biggest in bullet at 1200 to 1799, and the score stays near or above 50% at all bands.
