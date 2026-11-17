# How chess.com's game review works

Research for issue #2. Researched 2026-11-17.

## Answer

- **Labels come from "expected points" lost, not raw centipawns.** Chess.com converts the engine evaluation into a win chance (0.00 to 1.00) and labels a move by how much of it the move gave away: Best 0.00, Excellent up to 0.02, Good up to 0.05, Inaccuracy up to 0.10, Mistake up to 0.20, Blunder above 0.20. Brilliant, Great, Miss and Book are extra rules on top of that.
- **Rating is used, but only to bend the curve.** The win-chance curve depends on the player's rating, and Brilliant and Great are awarded more generously to lower-rated players. Nothing chess.com documents says it predicts what the opponent would actually find in reply. That is the gap a **level verdict** would fill.
- **The estimated game rating is anchored on the players' ratings.** Chess.com says it compares move quality to "what is expected from a player at your rating level". The formula is not published.
- **Accuracy (CAPS2) is unpublished**, and whether it depends on rating is contradicted between a help article and a staff forum reply.
- **Engine: Stockfish, server side** (the help article names Stockfish 18 at the time of research). A "Torch Human" option for Game Review exists in settings, but I found no official description of what it does. Depth figures are community-reported only.
- **Time control: no documented use.** Time spent per move is shown, not judged.
- **Lichess is simpler and fully open.** Three labels only (inaccuracy, mistake, blunder), fixed win-chance thresholds, no rating input, no clock input. The code is public.

## How far to trust this

This environment could not open `support.chess.com`, `www.chess.com` or `lichess.org` (the hosts are outside the session's allowed network). So:

| Mark | Meaning |
| --- | --- |
| **[source read]** | I read the primary source directly (Lichess code on GitHub). |
| **[official, via snippet]** | The text comes from an official chess.com page, but I only saw it as a search-result excerpt, not the full page. Wording and numbers should be re-checked against the live page before anything is built on them. |
| **[community]** | Forum posts, third-party sites or user experiments. Not confirmed by chess.com. |
| **[inference]** | My own reading of the above. |

To upgrade the "via snippet" items, allow `support.chess.com` and `www.chess.com` in the session's network settings and re-read the linked pages.

## Chess.com

### Move labels

**The base scale** [official, via snippet]. The help article says chess.com uses an "Expected Points Model": it estimates winning chances from "your rating and the engine evaluation", where 1.00 is a certain win, 0.50 even and 0.00 a certain loss. After each move it measures how expected points changed and labels the move by the amount lost:

| Label | Expected points lost |
| --- | --- |
| Best | 0.00 |
| Excellent | 0.00 to 0.02 |
| Good | 0.02 to 0.05 |
| Inaccuracy | 0.05 to 0.10 |
| Mistake | 0.10 to 0.20 |
| Blunder | 0.20 to 1.00 |

The table reached me garbled in the search excerpt; the column alignment above is the only reading that makes sense, and it matches what third-party write-ups report.

Source: [How are moves classified? What is a 'blunder' or 'brilliant,' etc.?](https://support.chess.com/en/articles/8572705-how-are-moves-classified-what-is-a-blunder-or-brilliant-etc)

**The special labels** [official, via snippet, same article]:

- **Brilliant (!!)**: "a good piece sacrifice". It must be the best or nearly best move. Chess.com is "more generous in defining a piece sacrifice for newer players compared to those who are higher-rated".
- **Great (!)**: a move critical to the result, such as the only good move in the position. Also best or nearly best. Also judged more generously for newer players.
- **Miss**: failing to capitalise on the opponent's mistake and missing the chance of a winning position. The eval needed to count as winning, equal or losing "varies according to the player's rating, similar to expected points".
- **Book**: a move from opening theory.

Two further Brilliant conditions are widely quoted in chess.com forum threads as coming from the same help article: you should not be in a bad position after the move, and you should not be completely winning even without it [community, quoting the official page]. See for example [Erik Confirms What Makes a Move "Brilliant"](https://www.chess.com/forum/view/game-analysis/erik-confirms-what-makes-a-move-brilliant).

**What is not published**: the actual curve from eval and rating to expected points, how a "piece sacrifice" is detected, how close "nearly best" is, and the exact Great and Miss tests.

### Engine and settings

- Server-side engines are "always modern engines (at the moment Stockfish 18) with the full NNUE" [official, via snippet]. Source: [How do the chess engines on Chess.com work?](https://support.chess.com/en/articles/9462780-how-do-the-chess-engines-on-chess-com-work)
- Earlier announcements: Stockfish 15 NNUE, then Stockfish 16, powering Game Review [official, via snippet]. Sources: [Stockfish 15 NNUE is now powering Game Review](https://www.chess.com/announcements/view/stockfish-15-nnue-is-now-powering-game-review), [Stockfish 16 on Chess.com](https://www.chess.com/news/view/stockfish-16-on-chesscom).
- **Torch Human**: a chess.com announcement titled [UPDATE: Game Review Now More Human](https://www.chess.com/announcements/view/update-game-review-now-more-human) appears in search results, described as replacing Stockfish with "Torch Human", a modified version of chess.com's own Torch engine, as a beta. A forum user reports the Game Review engine setting now offers "Stockfish or Torch Human" ([thread](https://www.chess.com/forum/view/help-support/thing-in-chess-com-game-analysis-settings-what-is-it)). I could not read the announcement, so its date, scope and what "more human" changes are **unverified**. This is the single most relevant item to re-check for this project, because it may be chess.com moving toward the same idea.
- Analysis strength presets exist, and the deeper ones (Deep, Maximum) are Diamond-only [official, via snippet]. The same move can get a different label under different settings or devices.
- Depth numbers (Fast 18, Normal 22, Deep 24, Maximum 26) are from a forum post of the Stockfish 16 era [community]. Treat as indicative only.

### Where ratings come in

| Place | Uses rating? | Status |
| --- | --- | --- |
| Expected points curve (so every label on the base scale) | Yes, the player's rating | official, via snippet |
| Brilliant, Great | Yes, more generous for lower-rated players | official, via snippet |
| Miss | Yes, the winning/equal/losing cut-offs vary by rating | official, via snippet |
| Estimated game rating | Yes | official, via snippet |
| Accuracy score (CAPS2) | Contradictory | see below |

**Estimated game rating** [official, via snippet]: it "is determined by comparing the quality of your moves to what is expected from a player at your rating level". Good moves push it above your rating, mistakes below. The article warns that in bot games, a large rating gap can make it look inconsistent. Source: [How is Game Rating calculated in Game Review?](https://support.chess.com/en/articles/10773754-how-is-game-rating-calculated-in-game-review). Users who edit the Elo tags in a PGN report the estimate moves with them, and that the opponent's rating matters too [community].

**Accuracy** [official, via snippet, plus community]: the score is CAPS2, a 0 to 100 number, formula unpublished. A help article said the way moves are scored "is now based on your rating"; a staff reply in a [club forum thread](https://www.chess.com/clubs/forum/view/caps2-the-way-moves-are-scored-is-now-based-on-your-rating) is reported as saying CAPS2 is not rating-based and the wording would be fixed. Unresolved. Source for the article: [How is accuracy in analysis determined?](https://support.chess.com/en/articles/8708970-how-is-accuracy-in-analysis).

**What the rating use amounts to** [inference]: chess.com's rating input changes how much a given eval swing "costs" (a 2-pawn edge is worth less in expected points at 800 than at 2200). It is a statistical curve per rating. It does not ask "would this particular opponent find the refutation of this particular move". A move that loses to a hard-to-find only-move and a move that loses to an obvious capture get the same label if the eval drop is the same. That difference is exactly what the **level verdict** and **safe-until rating** are meant to capture.

### Time control

No chess.com source I found says labels, accuracy or game rating take the time control or the clock into account. There is a display setting, "Show Time Spent On Move". So: position-only judging as far as is documented, time shown alongside [inference from absence, not a documented statement].

### What a review contains beyond labels

From the official help pages and feature pages, via snippets ([How does Game Review work?](https://support.chess.com/en/articles/8584089-how-does-game-review-work), [Game Review](https://www.chess.com/terms/game-review)):

- Accuracy score per player and the estimated game rating.
- A count of each label per player.
- A virtual coach that walks through the game with text explanations, and a choice of coach personality. Explanations are a Diamond feature.
- Key moments (moves that changed the course of the game), with the option to step through only those.
- Coloured arrows showing the played and suggested moves ([arrow guide](https://support.chess.com/en/articles/17665907-what-do-the-colored-arrows-in-game-review-mean)).
- Retrying your mistakes, and feedback on the move you pick [community: seen in screenshots and blog guides, not in an official excerpt].
- Recommended lessons or courses based on moments in the game.
- Hand-off to self analysis and to deeper Cloud Analysis (Diamond).
- Limits: free members get one review per day; paid tiers lift the cap.

A per-phase breakdown (opening, middlegame, endgame) is widely described by users, but I did not confirm it from an official excerpt.

## Lichess, briefly

All of this is from the open-source code, read directly [source read].

- **Three labels only**: Inaccuracy (?!), Mistake (?), Blunder (??). There is no best, great, brilliant, miss or book label.
- **Thresholds are fixed drops in winning chances.** Evals are capped at plus or minus 1000 centipawns and mapped to a scale from -1 to +1 with `2 / (1 + exp(-0.00368208 * cp)) - 1`. A drop of 0.1 or more is an inaccuracy, 0.2 a mistake, 0.3 a blunder. On a 0 to 100 win-percent scale those are 5, 10 and 15 points. Sources: [Advice.scala](https://github.com/lichess-org/lila/blob/master/modules/tree/src/main/Advice.scala), [scalachess eval.scala](https://github.com/lichess-org/scalachess/blob/master/core/src/main/scala/eval.scala).
- **Mate cases are handled separately.** Walking into a forced mate, or losing one you had, is a blunder by default, softened to a mistake or inaccuracy if the position was already beyond 700 or 999 centipawns.
- **Accuracy is public.** Per move: `103.1668 * exp(-0.04354 * winPercentLost) - 3.1669`, plus 1, clamped to 0 to 100. Per game: the average of a volatility-weighted mean and a harmonic mean of the move accuracies. Sources: [AccuracyPercent.scala](https://github.com/lichess-org/lila/blob/master/modules/analyse/src/main/AccuracyPercent.scala), explained at [lichess.org/page/accuracy](https://lichess.org/page/accuracy) (page not read directly; the code was).
- **No rating input and no clock input** anywhere in the labelling or accuracy code. The same game gets the same verdicts whoever played it.
- **Engine**: Stockfish, run by volunteer machines through fishnet, with a fixed node budget per position rather than a fixed depth. Source: [fishnet protocol](https://github.com/lichess-org/fishnet/blob/master/doc/protocol.md).
- **Free and unlimited**, with no estimated game rating and no coach text. It reports average centipawn loss, accuracy and the count of each label. A "Learn from your mistakes" replay mode exists on the site [from memory, not re-checked here].

## What this means for the project

- The base scale (expected points lost, with rating-dependent curve) is the public state of the art for the **engine verdict**. Lichess's open formula is a ready-made, licence-clear stand-in for the unpublished chess.com curve.
- No public source shows either site judging a move against what the opponent at their rating would find. The **level verdict** is new ground, with the caveat that "Torch Human" is unverified and may overlap.
- Neither site documents any use of time control. If the project wants "what a 1200 finds in blitz" to differ from "what a 1200 finds in rapid", that is also new ground.

## Could not verify

- The full text of every chess.com page (hosts blocked; excerpts only).
- What "Torch Human" is, when it shipped and whether it is the default.
- Whether CAPS2 accuracy depends on rating.
- Current Game Review depth settings.
- Whether the game rating uses the opponent's rating as well as the player's.
- The Lichess "Learn from your mistakes" detail and the accuracy help page text.
