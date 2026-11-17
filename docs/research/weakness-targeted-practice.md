# Whether a tool already finds your weak themes and gives you targeted practice

Research for the "practice by weak theme" idea on the project map (#1). Researched 2026-11-17.

## Answer

- **Yes, the basic loop exists, many times over.** "Analyse my games, find my recurring mistakes, turn them into puzzles" is a crowded space in 2026. Aimchess, Chessable's Puzzle Connect, Noctie, Chessiro, Chessy, Knightly, Lumichess and several open-source projects all do some version of it.
- **Aimchess is the most complete mainstream version.** It scores you on six skills against players at your rating, then gives puzzles built from your own mistakes plus themed drills. A free tier exists; premium is $7.99 a month [source read].
- **The big sites do the halves, not the whole loop.** Chess.com Insights counts found and missed forks, pins, mates and hanging pieces across your games (Diamond only). Separately, Custom Puzzles let you pick themes. Nothing found joins the two automatically [source read]. Lichess's "Improvement areas" are worked out from your *puzzle* results, not your games [source read].
- **Lichess is the best place to link out to.** Its trainer serves rated puzzles by theme with a difficulty setting of +300 or +600 above your puzzle rating. The public API does the same (`/api/puzzle/next?angle=fork&difficulty=harder`). Its 6.2 million puzzles are a free CC0 download, tagged with themes and ratings [source read].
- **Rating-aware in this project's sense: not found.** No tool found ranks your weaknesses by whether opponents at your level, or the next level up, actually punish them. The nearest things are peer comparisons: Aimchess and Lumichess score skills "against players at your own rating", and chess.com Insights has a "Similar Players" tab. These compare *you* with your peers. They do not ask whether *your peers' opponents* exploit the mistake [source read; inference].
- **The gap the project can fill:** weight each weak theme by how often it is punished at your level and the next level up. Use real game data or a human-move model such as Maia, then send the player to existing themed puzzles. Do not rebuild the puzzle trainer [inference].

## How far to trust this

This session could read lichess.org, the lila and lichess-puzzler source (shallow clone and raw GitHub), database.lichess.org, support.chess.com, some www.chess.com pages, and the product pages of Aimchess, Noctie, Knightly, Chessiro, Chessy, Lumichess, DecodeChess and Chessbook. It could not read chesstempo.com or chessable.com (Cloudflare bot checks; not bypassed). It did not log in anywhere, so no feature was tried as a user.

| Mark | Meaning |
| --- | --- |
| **[source read]** | I read the primary source: source code, an official help page or the product's own page. |
| **[via snippet]** | From an official page, but I saw only a search-result excerpt. Re-check before relying on it. |
| **[community]** | Forum posts, blogs, third-party sites. |
| **[inference]** | My own reasoning. |
| **[unverified]** | From memory, not checked here. |

Product pages say what the product claims to do, not what it actually does. "Detects your weaknesses" can mean anything from a careful classifier to a simple count of blunders.

## Comparison

| Tool | What it detects from your games | How it picks practice | Your own positions? | Rating-aware (opponents at your level punish it)? | Price |
| --- | --- | --- | --- | --- | --- |
| **Lichess** puzzle dashboard | Nothing from games; weak themes come from puzzle results | You pick a theme; difficulty from -600 to +600 around your puzzle rating | Only if one of your games made it into the global puzzle set | No | Free |
| **Lichess** "Learn from your mistakes" | Win-chance swings of more than 10% in one game | Replays those moves from that game | Yes, one game at a time | No | Free |
| **Chess.com** Insights + Custom Puzzles | Found and missed forks, pins, mates, hanging pieces, across games | You pick themes by hand (Custom Puzzles are unrated) | Insights lists the missed positions; Game Review has "Retry" | No ("Similar Players" compares your stats only) | Insights: Diamond |
| **Chessable** Puzzle Connect | Mistakes in your chess.com games | Not documented | Yes | No evidence | 10 puzzles basic, up to 1,000 PRO |
| **Aimchess** | Six skills (tactics, endgame, advantage capitalisation, resourcefulness, time, openings), compared to same-rated players | Personalised puzzles from your mistakes plus themed lessons; weekly plan | Yes | Peer comparison only | Free tier; $7.99/month |
| **Lumichess** Profile Report | Up to 1,000 games, six skills scored against same-rated players, "what it has cost you in rating" | Daily sessions on the two weakest skills | Puzzle training (details not read) | Peer comparison only | Report free |
| **Knightly** | Up to 1,000 games; mistakes classified by theme; weak openings | Nightly puzzles on your weak themes | Not clear | No evidence | $8.99/month |
| **Chessiro**, **Chessy**, **Noctie** | Mistakes in your games, by type | Puzzles from your mistakes; Chessiro adds drills on weak themes | Yes | No | Mixed; Noctie €8 to €14/month |
| **ChessTempo** | Tactics from your rated games | Custom sets; repeats your mistakes | Yes | No evidence | Premium [via snippet] |
| **Open source** (Chess Coach, pgn-tactics-generator, Puzzly, isuckatchess, woodpecker) | Blunders, some with motif labels | Puzzles from your blunders | Yes | No | Free |

## Details

### Lichess

**Puzzle dashboard and "Improvement areas"** [source read]. `PuzzleDashboard.scala` in lila groups your recent *puzzle* rounds by theme. A theme counts as weak when you failed at least 3 of its puzzles and your performance on it is below your overall puzzle performance. Up to 8 are shown. The page says "Train these to optimise your progress!" Your games are not used. Mate-in-N, length and evaluation tags are left out of the list. Source: [PuzzleDashboard.scala](https://raw.githubusercontent.com/lichess-org/lila/master/modules/puzzle/src/main/PuzzleDashboard.scala).

**Themed puzzles at a chosen difficulty** [source read]. Difficulty is a rating offset from your puzzle rating: easiest -600, easier -300, normal 0, harder +300, hardest +600 ([PuzzleDifficulty.scala](https://raw.githubusercontent.com/lichess-org/lila/master/modules/puzzle/src/main/PuzzleDifficulty.scala)). The API route `GET /api/puzzle/next` takes `angle` (a theme or opening) and `difficulty` ([routes](https://raw.githubusercontent.com/lichess-org/lila/master/conf/routes), [Puzzle.scala](https://raw.githubusercontent.com/lichess-org/lila/master/app/controllers/Puzzle.scala)). This is exactly "rated puzzles of that theme, a little above my level". The theme list is at [lichess.org/training/themes](https://lichess.org/training/themes).

**"From my games"** [source read]. The trainer has a "From my games" page, which lists puzzles in the global set that came from a player's games. Its empty-state text says to play rapid and classical games "to increase your chances of having a puzzle added from your games". So it is not a generator for your own mistakes. It may also include tactics your opponent missed.

**"Learn from your mistakes"** [source read]. After a game is analysed, it picks your moves where the win chance swung by more than 10%, or where a mate in 3 or less was lost. Then it asks you to find a better move ([retroCtrl.ts](https://raw.githubusercontent.com/lichess-org/lila/master/ui/analyse/src/retrospect/retroCtrl.ts), [nodeFinder.ts](https://raw.githubusercontent.com/lichess-org/lila/master/ui/analyse/src/nodeFinder.ts)). It works on one game only and has no themes or ratings. Nothing found links these mistakes to puzzle themes.

**Puzzle generator and theme tagger** [source read]. [lichess-puzzler](https://raw.githubusercontent.com/ornicar/lichess-puzzler/master/README.md) (AGPL-3.0) makes puzzles from games with Stockfish. Its tagger, [cook.py](https://raw.githubusercontent.com/ornicar/lichess-puzzler/master/tagger/cook.py), labels them with themes such as `fork`, `hanging_piece`, `skewer` and `back_rank_mate`. The [puzzle database](https://database.lichess.org/) has 6,193,530 puzzles, updated 2026-11-11, with fields `Rating`, `Themes`, `GameUrl` and others.

### Chess.com

**Insights** [source read]. For Diamond members. "Tactics" shows "Found vs. Missed Forks, Pins, Mates, as well as the pieces you and your opponent left hanging". You can list the positions where you missed, for example, a mate in 1. Several sections have a "Similar Players" tab that "compares your stats with those of players at a similar rating level". Help page dated January 27, 2026: [What is Insights on Chess.com?](https://support.chess.com/en/articles/8708925-what-is-insights-on-chess-com). The help page does not say that Insights sends you to puzzles. A forum user says you can retry missed tactics from Insights [community].

**Game Review "Retry"** [source read]. In Game Review, "If a key move could have been better, you'll have the chance to 'Retry' the move" ([How does Game Review work?](https://support.chess.com/en/articles/8584089), September 25, 2026). Per game only. A new "Skills" feature (September 2026) gives points for good habits such as spotting a fork ([What are Skills?](https://support.chess.com/en/articles/16243840-what-are-skills-on-chess-com)). It rewards good moves. It is not a weakness report.

**Puzzles** [source read]. Rated puzzles are drawn at random "from a pool of puzzles with ratings close to your own". Custom Puzzles let you tick themes but are unrated. The theme list was changed in September 2026 and some themes are temporarily missing ([How are the next puzzles chosen?](https://support.chess.com/en/articles/8708983-how-are-the-next-puzzles-chosen-for-me-when-i-am-training)). Puzzles are made from blunders in games played on the site, so "any position from your own games could become a puzzle" ([Where do Chess.com puzzles come from?](https://support.chess.com/en/articles/8709004-where-do-chess-com-puzzles-come-from)). Basic members get 3 puzzles a day.

**No automatic link.** None of the help pages read here describes a "personalised" mode that sets Custom Puzzles from your Insights weaknesses.

### Chessable Puzzle Connect (Chess.com group)

[Announced May 2023](https://www.chess.com/news/view/announcing-chessable-3) [source read]. Once you connect your chess.com account, "Chessable identifies mistakes you've made to create personalized puzzles". Basic members get 10 and PRO members up to 1,000. How puzzles are chosen and how hard they are is not stated. chessable.com could not be read, so the current state is unknown.

### Aimchess (Play Magnus Group, now Chess.com group)

From [aimchess.com](https://aimchess.com/) [source read]: "we analyze every move from your recent games and measure your skill set across six core aspects of chess. Then we compare you to others with the same rating." Drills include Retry Mistakes, Blunder Preventer, a 360 Trainer that mixes "mistakes from your past games" with other positions, an Advantage Capitalization Trainer from games you lost after being better, and an Opening Improver. It claims its personalised puzzles raise rating "31% faster than standard tactics puzzles", from a 12-week randomised experiment by University of British Columbia researchers. I did not find or read that study. Free tier: one 40-game report a month and one daily session. Premium: $7.99 a month. The ownership line is [unverified].

### Lumichess Profile Report

[lumichess.com/profile-report](https://lumichess.com/profile-report) [source read]. Reads up to your last 1,000 games in one time control with Stockfish 18. Six dimensions, "each scored against players at your own rating rather than against a perfect game". It shows "which mistake you keep making ... and what it has cost you in rating", then suggests a daily puzzle session on your two weakest dimensions. The report is free. This is the closest wording to rating-aware found. But it measures your cost against your peers' average, not whether opponents at your level punish the mistake. The method is not published.

### Knightly

[knightlychess.com](https://knightlychess.com/) [source read]. A mobile app. It scans up to 1,000 games from Lichess and chess.com, "classifies your most frequent mistakes by theme", and builds nightly puzzles and opening training for your weak spots. $8.99 a month after a 2-week trial. Nothing about rating.

### Chessiro, Chessy, Noctie

- **Chessiro** ([blog post, July 2026](https://chessiro.com/blog/find-your-chess-weaknesses)) [source read]: builds puzzles from your misplayed positions and "drills on your weakest themes". Its bots are built on Maia. Its advice is to rank weaknesses by "frequency times cost". Not by how often your opponents punish them.
- **Chessy** ([chessyapp.com](https://chessyapp.com/)) [source read]: "Every position where you hung a piece or missed a mate becomes a puzzle", plus a weekly report and plan.
- **Noctie** ([noctie.ai](https://noctie.ai/)) [source read]: makes flashcard puzzles from your mistakes after each game against its human-like bot, with spaced repetition. It can import chess.com and Lichess games. €14 a month, or €8 a month billed yearly.

### ChessTempo

Bot check, not read. A search snippet of its mobile page says premium members can "have tactics problems extracted from your rated games", selected through custom sets [via snippet]. Its app listing mentions sets "that target your previous mistakes" [via snippet].

### Others checked briefly

- **DecodeChess** ([decodechess.com](https://decodechess.com/)) [source read]: explains engine moves in words. No weakness-to-puzzle loop found.
- **Chessbook** ([chessbook.com](https://chessbook.com/)) [source read]: opening repertoire training. Prioritises "moves that are common at your level", and can find opening mistakes in your online games. This is rating-aware for openings, not for tactics.
- **Maia Chess platform**: has puzzles, but a third-party review says it gives no weakness diagnosis [community]. Its site could not be read.
- **ChessKid, Chess Mentor**: not checked [unverified].

### Open source (puzzles from your own games)

All [source read], from their READMEs:

- [ln-dev7/chess-coach](https://raw.githubusercontent.com/ln-dev7/chess-coach/master/README.md) (MIT, Next.js, Stockfish WASM): fetches chess.com and Lichess games and classifies motifs ("hanging pieces, missed tactics, allowed forks, mating-net issues, bad trades"). It builds a weakness profile, turns every blunder into a puzzle, and generates lessons. It has an optional LLM coach with an "opponent Elo" filter. This is the closest open-source match to the owner's idea, minus rating-awareness.
- [vitogit/pgn-tactics-generator](https://raw.githubusercontent.com/vitogit/pgn-tactics-generator/master/README.md) (Python): makes tactics from a PGN or your Lichess games.
- [Georgehen/Puzzly](https://raw.githubusercontent.com/Georgehen/Puzzly/master/README.md): Lichess blunders become puzzles.
- [calint/isuckatchess](https://raw.githubusercontent.com/calint/isuckatchess/main/README.md): chess.com games become puzzles from both sides' missed chances. You sort them by hand.
- [pnodet/woodpecker](https://raw.githubusercontent.com/pnodet/woodpecker/main/README.md): a TODO-stage plan for "problems from your games (close to your chess level)".
- chess-self-coach (PyPI, Stockfish plus spaced repetition) [via snippet].

## What this means for the project

- **Do not build a puzzle trainer.** Link out to Lichess themed puzzles at "harder" difficulty (+300), using the theme names from lichess-puzzler, or the chess.com Custom Puzzles theme list. Lichess is the better target: free, an API, CC0 data and an exact difficulty offset [inference].
- **Borrow the theme tagging.** To label the owner's own mistakes with themes, reuse lichess-puzzler's `cook.py` logic (AGPL-3.0, so it is fine for a personal tool; check before redistributing). The other option is to look up the theme names directly [inference].
- **Build the one missing piece: the ranking.** For each weak theme, ask how often a mistake of that kind is punished by opponents at the owner's rating and one band up. This uses the project's existing ideas (level verdict, safe-until rating). A theme that is punished 70% of the time at 1500 matters more than one that is punished 10% of the time, even if it happens less often. No tool found does this [inference].
- **Puzzles from the owner's own games are optional.** Many tools already do it, and the open-source ones show it is a small job (Stockfish, then a filter, then a tagger). Add it only if linking out turns out to be too generic [inference].
- **Learning value is not proven.** Aimchess's "31% faster" claim is the only evidence found, and it was not checked. See the learning-science notes in [practical-move-suggestions.md](practical-move-suggestions.md).

## Could not verify

- ChessTempo and Chessable pages (bot checks). Puzzle Connect's current limits and how it chooses puzzles.
- The chess.com Insights announcement and forum threads (need a login). Whether Insights now links straight to Custom Puzzles.
- How Aimchess, Lumichess and Knightly actually classify mistakes and compare peers. Their methods are not published, and no account was used.
- The UBC study behind Aimchess's "31% faster" claim.
- ChessKid, Chess Mentor, Gambito, Chessigma, BlackboxChess and Audit Chess (seen only as search results or not at all).
- Whether any tool not found here, for example a 2026 app, ranks weaknesses by punishment rate at your level. The search was not exhaustive.
