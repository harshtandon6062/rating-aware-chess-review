# How chess.com's game review works

Research for issue #2. Researched 2026-11-17.

## Answer

- **Labels come from "expected points" lost, not raw centipawns.** Chess.com converts the engine evaluation into a win chance (0.00 to 1.00) and labels a move by how much of it the move gave away: Best 0.00, Excellent up to 0.02, Good up to 0.05, Inaccuracy up to 0.10, Mistake up to 0.20, Blunder above 0.20. Brilliant, Great, Miss and Book are extra rules on top of that.
- **Rating is used, but only to bend the curve.** The win-chance curve depends on the player's rating, and Brilliant and Great are awarded more generously to lower-rated players. Nothing chess.com documents says it predicts what the opponent would actually find in reply. That is the gap a **level verdict** would fill.
- **The estimated game rating is anchored on the players' ratings.** Chess.com says it compares move quality to "what is expected from a player at your rating level". The formula is not published.
- **Accuracy (CAPS2) is unpublished.** The current help article no longer says it is based on your rating (corrected 2026-11-17; see below). It only says moves are compared with the engine's top moves.
- **Engine: Stockfish, server side** (the help article, dated 3 August 2026, names Stockfish 18). A "Torch Human" engine option for Game Review exists in settings (a user saw "stockfish or torch human" on 2 September 2026). Its official announcement is behind a chess.com login and could not be read. Torch's lead developer wrote in June 2024 that Torch's many-line search would be used to avoid "confusing engine lines that are only marginally better than what a strong player would have done". Nothing found says it uses the opponent's rating. Chess.com publishes no depth numbers for Game Review, only that Deep and Maximum strength are Diamond-only.
- **Time control: no documented use.** Time spent per move is shown, not judged.
- **Lichess is simpler and fully open.** Three labels only (inaccuracy, mistake, blunder), fixed win-chance thresholds, no rating input, no clock input. The code is public.

## How far to trust this

This environment could not open `support.chess.com`, `www.chess.com` or `lichess.org` (the hosts are outside the session's allowed network). So:

| Mark | Meaning |
| --- | --- |
| **[source read]** | I read the primary source directly (Lichess code on GitHub; since the 2026-11-17 re-check, also the full chess.com help articles). |
| **[official, via snippet]** | The text comes from an official chess.com page, but I only saw it as a search-result excerpt, not the full page. Wording and numbers should be re-checked against the live page before anything is built on them. |
| **[community]** | Forum posts, third-party sites or user experiments. Not confirmed by chess.com. |
| **[inference]** | My own reading of the above. |

**Update 2026-11-17:** a second pass could open `support.chess.com`, `www.chess.com` and `lichess.org`. The help articles below were read in full, and items that matched were upgraded to **[source read]**. Some chess.com pages need a login (announcements in the Beta community, club forums) and could not be read; they keep their old tags. See "Verified on 2026-11-17" at the end.

## Chess.com

### Move labels

**The base scale** [source read]. The help article (dated 9 February 2026) says that with "Classification V2" chess.com uses an "Expected Points Model": it estimates "a player's winning chances based on their rating and the engine evaluation", where 1.00 is always winning, 0.50 even and 0.00 always losing. After each move it measures how expected points changed and labels the move by the amount lost. The article gives a lower and upper limit for each label:

| Label | Expected points lost |
| --- | --- |
| Best | 0.00 |
| Excellent | 0.00 to 0.02 |
| Good | 0.02 to 0.05 |
| Inaccuracy | 0.05 to 0.10 |
| Mistake | 0.10 to 0.20 |
| Blunder | 0.20 to 1.00 |

The first pass rebuilt this table from a garbled excerpt. The full article confirms it exactly.

Source: [How are moves classified? What is a 'blunder' or 'brilliant,' etc.?](https://support.chess.com/en/articles/8572705-how-are-moves-classified-what-is-a-blunder-or-brilliant-etc)

**The special labels** [source read, same article, unless marked]:

- **Brilliant (!!)**: "always the best or nearly best move in the position, but they are also special in some way". The definition: "a Brilliant move is when you find a good piece sacrifice." Two more conditions: "You should not be in a bad position after a Brilliant move" and "You should not be completely winning even if you hadn't found the move." Chess.com is "more generous in defining a piece sacrifice for newer players compared to those who are higher-rated".
- **Great (!)**: "moves that were critical to the outcome of the game, such as turning a losing position into an equal one, an equal position into a winning one, or finding the only good move in a position." Judged more generously "for new players compared to higher-rated players". The article does not say a Great move must be best or nearly best (the first pass said it did).
- **Miss**: "when you fail to capitalize on your opponent's mistake and miss the opportunity to gain a winning position, often resulting in an equal or worse outcome." The eval needed to count as winning, equal or losing "varies according to the player's rating, similar to expected points".
- **Book**: "A conventional opening move" ([How does Game Review work?](https://support.chess.com/en/articles/8584089-how-does-game-review-work)). The classification article does not cover it.
- **Blunder**, in the short list in "How does Game Review work?": "A very bad move that also loses material or the game". That matches the "New Classification System" announcement, which is behind a login and stays [via snippet] (see [prior-art-and-practicality.md](prior-art-and-practicality.md)). The classification article itself only gives the 0.20 expected-points cut-off.

**What is not published**: the actual curve from eval and rating to expected points, how a "piece sacrifice" is detected, how close "nearly best" is, and the exact Great and Miss tests.

### Engine and settings

- Server-side engines are "always modern engines (at the moment Stockfish 18) with the full NNUE", which "includes Game Review and Cloud Analysis" [source read; article dated 3 August 2026]. It adds: "Our research has found diminishing returns in engine quality as depth gets past the low 20's" (said of broadcast Cloud Analysis). The article does not mention Torch Human. Source: [How do the chess engines on Chess.com work?](https://support.chess.com/en/articles/9462780-how-do-the-chess-engines-on-chess-com-work)
- Earlier announcements: Stockfish 15 NNUE, then Stockfish 16, powering Game Review [official, via snippet]. Sources: [Stockfish 15 NNUE is now powering Game Review](https://www.chess.com/announcements/view/stockfish-15-nnue-is-now-powering-game-review), [Stockfish 16 on Chess.com](https://www.chess.com/news/view/stockfish-16-on-chesscom).
- **Torch Human**:
  - The announcement [UPDATE: Game Review Now More Human](https://www.chess.com/announcements/view/update-game-review-now-more-human) now redirects to a chess.com login page, so it still could not be read. From search excerpts only [official, via snippet]: Game Review replaced Stockfish with "Torch Human", "a modified version" of chess.com's Torch engine, which among the strongest moves picks the one most like what a human would play. Only Game Review changes, and a setting to switch back was promised. An archived copy exists from 19 March 2026, so the announcement is from that date or earlier [source read: the Internet Archive's availability lookup; the copy itself could not be fetched].
  - The setting exists. A user posted on 2 September 2026: "if you go to chess.com's analysis page and go to settings, it has 2 options for the game review chess engine, stockfish or torch human" [community, read in full: [thread](https://www.chess.com/forum/view/help-support/thing-in-chess-com-game-analysis-settings-what-is-it)]. The thread has no reply.
  - Torch's lead developer, Andrew Grant, wrote on 18 June 2024: Torch "has a heavily modified alpha beta search, which allows a sort of multi-multi-multi-...-pv. We're able to extract a large number of lines from the search in a single search, and we're going to use that to provide humans a better experience when reviewing their games -- avoiding giving confusing engine lines that are only marginally better than what a strong player would have done" [source read: [TalkChess, "End of the Torch Experiement"](https://talkchess.com/viewtopic.php?p=965599)]. His chess.com blog bio lists "Torch-Human" among his Game Review work [source read: [blog](https://www.chess.com/blog/AndrewGrantEthereal/ccc22-bullet)].
  - So, as far as anything readable says, Torch Human changes **which good move is suggested**, preferring moves "a strong player would have done". Nothing says it uses the player's or opponent's rating, or that it judges the played move by what the opponent would find [inference from the sources above]. The help articles on engines, classification and Game Review settings do not mention it, and the help centre search returns nothing for "torch".
- Analysis strength presets exist, and "Deep and Maximum engine strength in Game Review" are Diamond-only [source read: [What is analysis depth?](https://support.chess.com/en/articles/8708936-what-is-analysis-depth-what-does-it-mean), [Why did my move classification change in Game Review?](https://support.chess.com/en/articles/11845102-why-did-my-move-classification-change-in-game-review)]. "If you're seeing different results between mobile and web, it's possible that the strength settings are different on each device." The quick review on the game-over screen runs on your device; the full review runs on the servers and can change labels [source read].
- Depth numbers (Fast 18, Normal 22, Deep 24, Maximum 26) are from a forum post of the Stockfish 16 era [community]. No chess.com help article gives depth numbers. Treat as indicative only.

### Where ratings come in

| Place | Uses rating? | Status |
| --- | --- | --- |
| Expected points curve (so every label on the base scale) | Yes, the player's rating | source read |
| Brilliant, Great | Yes, more generous for lower-rated players | source read |
| Miss | Yes, the winning/equal/losing cut-offs vary by rating | source read |
| Estimated game rating | Yes | source read |
| Accuracy score (CAPS2) | Not according to the current article | see below |

**Estimated game rating** [source read; article dated 10 February 2026]: the article now calls it a "performance rating". It "is determined by comparing the quality of your moves to what is expected from a player at your rating level". Good moves push it above your rating, mistakes below. "Performance ratings are harder to assess when there is a large rating gap between opponents", especially in bot games. The article does not say whether the opponent's rating is an input. Source: [How is Game Rating calculated in Game Review?](https://support.chess.com/en/articles/10773754-how-is-game-rating-calculated-in-game-review). Users who edit the Elo tags in a PGN report the estimate moves with them, and that the opponent's rating matters too [community].

**Accuracy** [source read, plus community]: the score is CAPS2, a 0 to 100 number, formula unpublished. The current article (dated 21 June 2025) says "Moves are still compared against the top engine recommendations, but the math on how these are calculated has changed", and that most scores now fall between 50 and 95. **It no longer says scoring "is now based on your rating"**, the phrase the first pass saw in a search excerpt. A staff reply in a [club forum thread](https://www.chess.com/clubs/forum/view/caps2-the-way-moves-are-scored-is-now-based-on-your-rating) was reported as saying CAPS2 is not rating-based and the wording would be fixed [community; the thread is members-only and could not be read]. The removed phrase fits that report. So the best reading now: CAPS2 does not depend on rating [inference]. Source: [How is accuracy in analysis determined?](https://support.chess.com/en/articles/8708970-how-is-accuracy-in-analysis-determined).

**What the rating use amounts to** [inference]: chess.com's rating input changes how much a given eval swing "costs" (a 2-pawn edge is worth less in expected points at 800 than at 2200). It is a statistical curve per rating. It does not ask "would this particular opponent find the refutation of this particular move". A move that loses to a hard-to-find only-move and a move that loses to an obvious capture get the same label if the eval drop is the same. That difference is exactly what the **level verdict** and **safe-until rating** are meant to capture.

### Time control

No chess.com source I found says labels, accuracy or game rating take the time control or the clock into account. There is a display setting, "Show Time Spent On Move": "Show or hide how much time was spent on each move during timed games" [source read]. The game rating is per time control in the article's example ("a Blitz rating of 2404 ... played at the level of a 2650 rated player (in Blitz)"), which suggests it is compared with the player's rating for that time control [inference]. So: position-only judging as far as is documented, time shown alongside [inference from absence, not a documented statement].

### What a review contains beyond labels

From the official help page [How does Game Review work?](https://support.chess.com/en/articles/8584089-how-does-game-review-work) (dated 25 September 2026) and the [Game Review](https://www.chess.com/terms/game-review) Chess Terms page [source read unless marked]:

- Accuracy score per player and the estimated game rating.
- A count of each label per player.
- A virtual coach that walks through the game with text explanations, a choice of coach, and optional read-aloud. That explanations are a Diamond feature was in a snippet only and is not on the current page [via snippet].
- Key moves ("a critical move during a game that significantly influences the outcome"), with "Next" stepping through only those. The first key move is usually the last book move.
- Coloured arrows showing the played and suggested moves ([arrow guide](https://support.chess.com/en/articles/17665907-what-do-the-colored-arrows-in-game-review-mean)).
- Retrying your mistakes: "If a key move could have been better, you'll have the chance to 'Retry' the move." If you choose wrongly, "the Coach will provide feedback on your selected move."
- Hints such as "Show Fork", "Show Lost Piece", "Show Checkmate", "Show Idea".
- Recommended courses "based on moments from your game", and "Skills" points.
- Hand-off to self analysis and to deeper Cloud Analysis (Diamond).
- Limits: "unlimited Game Review and some advanced analysis features require a Premium membership"; free members have a "daily free Game Review limit". The exact free number is not on this page.
- A per-phase breakdown: the Chess Terms page says the game rating section "also shows how well the players conducted each part of the game: the opening, middlegame, and endgame", with a precision score per phase.

## Lichess, briefly

All of this is from the open-source code, read directly [source read].

- **Three labels only**: Inaccuracy (?!), Mistake (?), Blunder (??). There is no best, great, brilliant, miss or book label.
- **Thresholds are fixed drops in winning chances.** Evals are capped at plus or minus 1000 centipawns and mapped to a scale from -1 to +1 with `2 / (1 + exp(-0.00368208 * cp)) - 1`. A drop of 0.1 or more is an inaccuracy, 0.2 a mistake, 0.3 a blunder. On a 0 to 100 win-percent scale those are 5, 10 and 15 points. Sources: [Advice.scala](https://github.com/lichess-org/lila/blob/master/modules/tree/src/main/Advice.scala), [scalachess eval.scala](https://github.com/lichess-org/scalachess/blob/master/core/src/main/scala/eval.scala).
- **Mate cases are handled separately.** Walking into a forced mate, or losing one you had, is a blunder by default, softened to a mistake or inaccuracy if the position was already beyond 700 or 999 centipawns.
- **Accuracy is public.** Per move: `103.1668 * exp(-0.04354 * winPercentLost) - 3.1669`, plus 1, clamped to 0 to 100. Per game: the average of a volatility-weighted mean and a harmonic mean of the move accuracies. Sources: [AccuracyPercent.scala](https://github.com/lichess-org/lila/blob/master/modules/analyse/src/main/AccuracyPercent.scala), explained at [lichess.org/page/accuracy](https://lichess.org/page/accuracy), which gives the same Win% and Accuracy% formulas [source read]. That page also says: "While Stockfish can assess the soundness of our moves, it can't tell us how difficult it is to find them." That is the gap a level verdict fills.
- **No rating input and no clock input** anywhere in the labelling or accuracy code. The same game gets the same verdicts whoever played it.
- **Engine**: Stockfish, run by volunteer machines through fishnet, with a fixed node budget per position rather than a fixed depth. Source: [fishnet protocol](https://github.com/lichess-org/fishnet/blob/master/doc/protocol.md).
- **Free and unlimited**, with no estimated game rating and no coach text. It reports average centipawn loss, accuracy and the count of each label. A "Learn from your mistakes" replay mode exists on the site [from memory, not re-checked here].

## What this means for the project

- The base scale (expected points lost, with rating-dependent curve) is the public state of the art for the **engine verdict**. Lichess's open formula is a ready-made, licence-clear stand-in for the unpublished chess.com curve.
- No public source shows either site judging a move against what the opponent at their rating would find. The **level verdict** is new ground as far as chess.com and Lichess go. "Torch Human" is still only partly verified, but what can be read says it changes the suggested move, not the verdict on the played move.
- Neither site documents any use of time control. If the project wants "what a 1200 finds in blitz" to differ from "what a 1200 finds in rapid", that is also new ground.

## Could not verify

- The Torch Human announcement text, its exact date, and whether Torch Human is now the default (the page needs a login).
- The staff reply on CAPS2 (club forum, members only). The current article's silence on rating is strong but indirect evidence.
- Depth numbers for each Game Review strength preset (chess.com publishes none).
- Whether the game rating uses the opponent's rating as well as the player's.
- How many free Game Reviews a day a free member gets now.
- The Lichess "Learn from your mistakes" detail.

## Verified on 2026-11-17

- **Confirmed** [source read]: the expected-points label table (exactly as rebuilt), the rating dependence of the expected-points curve, Brilliant, Great and Miss, both extra Brilliant conditions, the game rating wording, Stockfish 18 server side, Diamond-only Deep and Maximum, "Show Time Spent On Move", Retry with coach feedback, per-phase breakdown, and the Lichess accuracy page.
- **Corrected:** CAPS2 accuracy: the current article no longer says it is rating-based, so "contradictory" became "probably not rating-based" in the Answer. Great is not documented as needing to be best or nearly best. Book and the blunder definition ("also loses material or the game") come from the Game Review article. Torch Human: the setting is confirmed and its purpose is now sourced from Torch's lead developer; nothing says it uses rating or judges played moves by the opponent's replies. The Answer's Torch Human and depth bullet was rewritten.
- **Still not verified:** see "Could not verify" above. Reasons: the Torch Human and "New Classification System" announcements and the CAPS2 club thread need a chess.com login; an archived copy of the announcement on `web.archive.org` could not be fetched (connection reset).
