# What already exists that we can build on

Research for issue #4. Researched 2026-11-17.

## Answer

- **Fetching games: chess.com's Published-Data API covers it, by username and month.** It is free, read-only and needs no key. `GET https://api.chess.com/pub/player/{username}/games/archives` lists the months that have games. `.../games/{YYYY}/{MM}` returns that month's finished games as JSON, each with the full PGN, both players' ratings, time control, end time and accuracies when they exist. `.../games/{YYYY}/{MM}/pgn` returns the same month as one PGN file. **There is no documented endpoint for a single game by its link or ID.** To review a pasted game link, fetch the player's month and find the game whose `url` matches. Serial requests are documented as unlimited, parallel ones can get HTTP 429. Data can be up to 12 to 24 hours stale. A User-Agent with contact details is required (since 2023). No formal terms of use were found. A help article welcomes non-commercial tools that don't compete with chess.com and forbids undocumented endpoints and scraping. That rules out the community's single-game `callback` route.
- **Lichess's API is richer and more open.** One call exports any user's games, with filters and optional clocks, engine evals and accuracy. A single game can be fetched by its 8-character ID, which is in the game link. One request at a time, and wait a minute after a 429.
- **Engines and libraries: all ready-made.** Stockfish 19 (GPL-3.0) runs natively. `python-chess` (GPL-3.0) reads PGN, including `%clk` clock comments, and drives Stockfish and Maia-3 over UCI with MultiPV. Maia-2 (MIT) is a Python package. For a browser: `stockfish` on npm (Stockfish 19 in WebAssembly, lite build about 1.7 MB, GPL-3.0), `chess.js` (rules and PGN, BSD-2) and a board UI: `chessground` (GPL-3.0, Lichess's own board) or `react-chessboard` / `cm-chessboard` (MIT). Maia has no browser build, so **v1 is easiest as a local Python program**, with any browser UI talking to it [inference].
- **Review interfaces: Chesskit is the closest thing to fork.** It is a free, open-source chess.com-style game review site (Next.js/React, AGPL-3.0). It imports from chess.com and Lichess and has an eval graph and Brilliant-to-Blunder labels. WintrChess (React, GPL-3.0) is similar but young and looking for maintainers. Its older version, freechess, is abandoned and under a non-commercial licence. En Croissant (desktop app, GPL-3.0) imports chess.com and Lichess games and runs any UCI engine. The cheapest v1 needs no UI at all: **write the review as an annotated PGN** (labels as comments and move symbols) and open it in En Croissant or any PGN viewer [inference].
- **Own playing app vs reviewing games played elsewhere** [inference, rough sizes]:
  - *Review games played elsewhere:* **small**. Days for fetching, a week or two for the Stockfish + Maia pipeline, more only if a custom UI is built.
  - *Own app, you vs bots* (for example Maia at a chosen rating): **medium**. A board, clocks, and an engine opponent are all off the shelf. But the games are not your chess.com games or rating.
  - *Own app, human vs human:* **large**. Real-time server, matchmaking, clocks, accounts, a rating system, fair-play checks, and a player pool, which is not a code problem.
  - *Self-hosting Lichess (lila):* **large to operate and overkill.** AGPL, Scala + MongoDB + Redis + a separate WebSocket server; the dev setup alone needs about 12 GB RAM to build.

  Recommendation: review games played elsewhere first.

### Shortlist: most promising building blocks

| Building block | What it saves | Licence |
| --- | --- | --- |
| chess.com Published-Data API | All game fetching: no scraping, login or key needed | chess.com terms (non-commercial tools welcome) |
| Stockfish 19 (native) via `python-chess` | The whole engine side: analysis, MultiPV, win/draw/loss conversion, PGN reading incl. clocks | GPL-3.0 (both) |
| Maia-2 (`pip install maia2`), later Maia-3 UCI | The human-move model behind level verdicts (see issue #3) | MIT / AGPL-3.0 code |
| Annotated PGN output, viewed in En Croissant or another PGN viewer | The whole v1 UI | En Croissant GPL-3.0 |
| Chesskit (fork) **or** chessground/react-chessboard + chess.js + `stockfish` npm | A custom web UI later: board, move list, eval graph, move labels, chess.com import already done (Chesskit) or the parts to build one | AGPL-3.0 / GPL-3.0 or MIT + BSD-2 + GPL-3.0 |
| Lichess API | A second game source, and per-game links that can be fetched directly | API docs AGPL-3.0; game data CC0 [unverified for API output] |

**Licences in a personal tool** [inference, not legal advice]: GPL and AGPL obligations start when you distribute the program (GPL) or let others use a modified version over a network (AGPL). A tool only the owner runs has no obligations. If it is ever offered to others as a website, AGPL parts (Chesskit, Maia-3) and GPL parts (chessground, `stockfish` npm) mean publishing the site's source. MIT/BSD parts (react-chessboard, cm-chessboard, chess.js, Maia-2) avoid that.

## How far to trust this

This session could read GitHub pages, raw GitHub files, the npm and PyPI registries and web search results. It could **not** open `www.chess.com`, `support.chess.com`, `lichess.org`, `python-chess.readthedocs.io` or `jhlywa.github.io` (outside the session's allowed network). I did not try to route around those blocks.

| Mark | Meaning |
| --- | --- |
| **[source read]** | Primary source read in full: a repo README, source file, licence file, official API spec on GitHub, or a package registry entry. |
| **[copy read]** | A third-party copy of the official chess.com doc page (a GitHub gist) read in full. It is dated "Last reviewed and updated: 2022-05-10", so it predates later changes. |
| **[via snippet]** | From the official page, but seen only as a search-result excerpt. |
| **[community]** | Forums or third-party sites. |
| **[inference]** | My own reasoning. |
| **[unverified]** | From memory, not checked this session. |

To upgrade the chess.com items, allow `www.chess.com` and `support.chess.com` and read [the Published-Data API page](https://www.chess.com/news/view/published-data-api) and [the PubAPI help article](https://support.chess.com/en/articles/9650547-what-is-the-pubapi-and-how-do-i-use-it) directly.

## 1. Fetching games

### chess.com Published-Data API

Official doc: [chess.com/news/view/published-data-api](https://www.chess.com/news/view/published-data-api) (blocked). Read via a [gist copy](https://gist.github.com/andreij/0e3309200c0a6bb26308817a168203f3) [copy read] and search excerpts [via snippet].

- **What it is.** Read-only, returns JSON-LD. Public data only, no key or OAuth [copy read; via snippet]. You cannot send moves or play through it [via snippet].
- **Games by username** [copy read]:
  - `GET /pub/player/{username}/games/archives`: "Array of monthly archives available for this player", as URLs in ascending date order.
  - `GET /pub/player/{username}/games/{YYYY}/{MM}`: "Array of Live and Daily Chess games that a player has finished". The month is when the game ended [via snippet]. Each game has: `white` and `black` (username, rating, result, profile URL), `accuracies` (when calculated), `url`, final `fen`, `pgn`, start and end times, `time_control`, `rules`, `eco` link, tournament and match links. `rated` and `time_class` also appear [via snippet; community].
  - `GET /pub/player/{username}/games/{YYYY}/{MM}/pgn`: "standard multi-game format PGN containing all games for a month", served as `application/x-chess-pgn` with filename `ChessCom_username_YYYYMM.pgn`.
  - Only games played on chess.com's main Play section; games from the separate Variants server are not included [via snippet].
- **What a game link gives you.** The documented API has **no single-game endpoint**. Games only appear inside other responses (archives, current daily games, team match boards) [copy read]. Developers asking how to get one game by ID were told to fetch the monthly archive and search it for the ID [community: [forum thread](https://www.chess.com/clubs/forum/view/is-there-a-public-api-call-for-getting-the-pgn-of-a-single-game), via snippet]. So from a link like `chess.com/game/live/<id>` you need the player's username and the month, then match on the `url` field [inference]. Live games are not available until they end [community]. The route `www.chess.com/callback/live/game/{id}` that community wrappers use is undocumented. The `chess-web-api` wrapper says its `getGameById` "is not an official endpoint" [community: [andyruwruw/chess-web-api](https://github.com/andyruwruw/chess-web-api), via snippet]. Do not use it (see terms below).
- **Clock data.** Whether the archive PGN carries `[%clk ...]` comments per move is not in what I could read [unverified; community tools suggest it does]. This matters if the review ever uses time spent. Check one real download.
- **Rate limits** [copy read; via snippet, support article]: "Your serial access rate is unlimited." Parallel requests "may be blocked depending on how much work it takes to fulfill your previous request", with HTTP 429. Community reports say fast serial loops can also get 429 [community]. Fetch one request at a time and back off on 429.
- **Freshness and caching** [copy read]: the page says both "refresh at most once every 12 hours" and "at most once every 24 hours, if not noted otherwise". Responses carry `ETag` and `Last-Modified`, so conditional requests can return 304. A game just played may not appear for up to a day.
- **User-Agent.** Since 20 June 2023 every client must send "a recognizable user-agent that contains contact information" [via snippet: chess.com Developer Community announcement]. Third-party SDKs report HTTP 403 without one [community].
- **Terms of use.** No formal API terms appear on the doc page [copy read]. The [PubAPI help article](https://support.chess.com/en/articles/9650547-what-is-the-pubapi-and-how-do-i-use-it) [via snippet] says:
  - non-commercial tools that don't directly compete with chess.com are welcome to use public data;
  - extensions may use the published, documented APIs, subject to those APIs' own terms;
  - scraping, undocumented endpoints and other backend workarounds are prohibited.

  A beta-era forum post says chess.com keeps full rights to the data [community]. A personal review tool fits the "welcome" case [inference]. Commercial use has no official answer [community].
- **Browser use (CORS):** not documented in what I read [unverified]. If the browser cannot call it directly, a small local backend can.

### Lichess API (for comparison)

Source: the official OpenAPI spec in [lichess-org/api](https://github.com/lichess-org/api) on GitHub: `doc/specs/lichess-api.yaml`, `tags/games/api-games-user-username.yaml`, `tags/games/game-export-gameId.yaml` [source read]. lichess.org itself was blocked.

- **Games by username:** `GET /api/games/user/{username}`, PGN or NDJSON, newest first, streamed. Filters: `since`/`until`, `max`, `vs`, `rated`, `perfType` (blitz, rapid ...), `color`, `analysed`. Options: `clocks` (`[%clk]`), `evals` (`[%eval]` when the game was analysed), `accuracy`, `opening`, `division`, and `literate` (Lichess's own mistake annotations as text). Throttled to 20 games/s anonymous, 30 authenticated, 60 for your own games.
- **One game by link:** `GET /game/export/{gameId}`. The ID is the 8 characters in the game URL. No auth needed. Ongoing games are delayed 3 moves.
- **Rate limits:** "Only make one request at a time." After a 429, "waiting one minute before retrying will be sufficient" in most cases.
- **User-Agent:** must include a site URL, app name or contact email, or requests "may be rejected or rate limited".
- **Licence:** the spec is AGPL-3.0-or-later. Lichess's game database is CC0 (see issue #3 findings).
- **Extra:** Lichess hosts Maia bots `maia1`, `maia5`, `maia9` (targeting 1100, 1500, 1900) [source read: [maia-chess README](https://github.com/CSSLab/maia-chess)]. Its Board API lets a custom UI play games on Lichess [source read, spec]. Both are relevant only if the owner plays on Lichess.

## 2. Engine analysis

| Piece | What it does | Licence | Status |
| --- | --- | --- | --- |
| [Stockfish](https://github.com/official-stockfish/Stockfish) | UCI engine, no GUI. NNUE net embedded in binaries | GPL-3.0; distributing it means including the licence and source or a link to it [source read] | Stockfish 19 released 5 Sep 2026; dev builds to 15 Nov 2026 [source read, releases page] |
| [python-chess](https://github.com/niklasf/python-chess) (`pip install chess`) | PGN read/write with variations, comments, NAGs; `node.clock()`, `node.eval()`, `node.emt()` read `%clk`/`%eval`/`%emt`; async and sync UCI driving; `analyse(board, Limit(depth/nodes/time), multipv=N)`; `PovScore.wdl()` converts centipawns to win/draw/loss; SVG boards | GPL-3.0+ | 1.11.2, Python 3.8+ [source read: README, `chess/engine.py`, `chess/pgn.py`, PyPI] |
| [stockfish.js](https://github.com/nmrugg/stockfish.js) (npm `stockfish`) | Stockfish 19 in WebAssembly for browser and Node. Full builds about 94 MB; **lite builds about 1.6 to 1.7 MB** (smaller net, recommended for most projects). Multi-threaded builds need `SharedArrayBuffer`, so the page must be served with `Cross-Origin-Opener-Policy: same-origin` and `Cross-Origin-Embedder-Policy: require-corp`. Single-threaded builds work on any static host | GPL-3.0 (engine), MIT (non-engine code) | 19.0.1 [source read: README, npm] |
| [lichess-org/stockfish-web](https://github.com/lichess-org/stockfish-web) | Lichess's own WASM builds. README says it is optimised for lichess.org, "not straight-forward to load and use", and points to stockfish.js instead | GPL-3.0 | Active [source read] |
| [chess.js](https://github.com/jhlywa/chess.js) | TypeScript rules: move generation and validation, check/mate/draw, FEN `load`/`fen`, `loadPgn`/`pgn`, `history({verbose})`, `getComments`/`setComment`. "Everything but the AI" | BSD-2-Clause | 1.4.0 [source read: README, `src/chess.ts`, npm] |
| [chessops](https://www.npmjs.com/package/chessops) | Lichess's TypeScript rules and PGN library | GPL-3.0+ | 0.15.1 [source read: npm registry only] |

**How Maia fits** (details in `docs/research/predicting-play-by-rating.md`):

- **Maia-2** is a Python/PyTorch package. Give it a FEN and two ratings and it returns move probabilities. It sits beside python-chess and Stockfish in the same Python process [source read in #3].
- **Maia-3** ships as a UCI engine. python-chess can drive it exactly like Stockfish, with options `Elo`/`SelfElo`/`OppoElo` and `MultiPV` [source read in #3].
- **Maia (v1)** runs as lc0 weights with `go nodes 1` [source read].
- None of these has a browser/WebAssembly build that I found [inference from READMEs; not searched exhaustively]. Running Maia in a browser would need an ONNX export or similar, which is new work [inference]. So the natural v1 shape is a **local Python pipeline**: python-chess reads the PGN, native Stockfish judges each move (engine verdict), and Maia judges who would find the punishment (level verdict). Any web UI then just displays the results [inference].

## 3. Review interfaces to extend or fork

| Project | What it has | Stack | Licence | Notes |
| --- | --- | --- | --- | --- |
| [Chesskit](https://github.com/GuillaumeSD/Chesskit) | Game review: imports from chess.com and Lichess, eval graph, live engine eval, arrows, move labels "Brilliant, Great, Good, Mistake, Blunder", play vs Stockfish, games saved in browser | Next.js, React, MUI, TypeScript | **AGPL-3.0** | 438 stars, 267 commits, 21 open PRs [source read]. Closest to "chess.com review, open source". Adding a level verdict = new labels + a Maia call. It runs Stockfish in the browser [unverified how], so Maia would need a backend |
| [WintrChess](https://github.com/wintrcat/wintrchess) | Move classifications; rebuilt successor of freechess | React + TS client, server, shared package; Docker | GPL-3.0 | 32 commits; README asks for maintainers [source read] |
| [freechess](https://github.com/wintrcat/freechess) | Game report with Brilliant etc., chess.com/Lichess import | Node 20, TypeScript | **CC BY-NC-SA 4.0** (non-commercial, not a software licence) | Archived: "abandoned project and no longer maintained" [source read: README, LICENSE] |
| [En Croissant](https://github.com/franciscoBSalgueiro/en-croissant) | Desktop chess GUI: imports chess.com and Lichess games, multi-engine analysis with any UCI engine, position database, repertoire training | Tauri (Rust) + React | GPL-3.0 | About 2k stars, 1,857 commits [source read]. Can display an annotated PGN, and could even run Maia-3 as a second UCI engine [inference] |
| [Lichess PGN Viewer](https://github.com/lichess-org/pgn-viewer) | Embeddable widget: board, navigation, variations, PGN comments, players and clocks | TypeScript | GPL-3.0+ | 2.7.3 [source read]. Display-only, "not a replacement for a full analysis board" |
| [lila](https://github.com/lichess-org/lila) analysis board | The full Lichess analysis UI | Scala 3 + TypeScript | AGPL-3.0 | Not extractable on its own [inference]; see section 4 |

Board components to build a custom UI from:

- [chessground](https://github.com/lichess-org/chessground) (GPL-3.0+, 10.5.0, about 10 KB gzipped, no dependencies): board, drag/click moves, arrows and circles, last-move/check highlights. "No chess logic inside", so pair it with chess.js or chessops. Its README says a site using it must be GPL and release its source [source read].
- [react-chessboard](https://github.com/Clariity/react-chessboard) (MIT, 5.12.1) and [cm-chessboard](https://www.npmjs.com/package/cm-chessboard) (MIT, 8.15.7): permissive alternatives [source read: README / npm]. Arrow support in react-chessboard was not confirmed from the README [unverified].

**Cheapest UI** [inference]: emit an annotated PGN with the engine verdict and level verdict as move comments and NAG symbols (`?`, `??`, `!`), plus the safe-until rating in a comment. Open it in En Croissant, the Lichess PGN Viewer, or import it into a Lichess study. This needs no UI code. A custom page or a Chesskit fork can come later.

## 4. Playing platforms: own app vs reviewing games played elsewhere

All sizes are rough judgments for one developer [inference].

| Option | What it takes | Reuse available | Rough size | Catch |
| --- | --- | --- | --- | --- |
| **Review games played elsewhere** (chess.com, optionally Lichess) | Fetch games, run Stockfish + Maia per move, output labels | Published-Data API, python-chess, Stockfish, Maia-2; UI via annotated PGN | **Small**: days for fetching, 1 to 2 weeks for the pipeline; a custom UI adds 1 to 3 weeks, or a Chesskit fork | chess.com data can be up to a day stale; no single-game lookup; chess.com terms favour non-commercial tools |
| **Own app, play vs bots** | Board UI, clocks, an engine opponent (Maia at a chosen rating, or Stockfish), save PGN, then the same review | chessground/react-chessboard, chess.js, stockfish npm or a Maia backend | **Medium**: the review pipeline plus 1 to 3 weeks | Games are vs bots, not the owner's real chess.com games or rating; Maia needs a server process |
| **Own app, human vs human** | Real-time server (WebSockets), matchmaking, clocks with lag handling, accounts, ratings (e.g. Glicko-2), abort/resign/draw flows, fair-play checks, hosting | Board and rules libraries only; or a lila fork | **Large**: months | Needs a player pool, which code cannot solve |
| **Self-host Lichess (lila)** | Run lila + lila-ws + MongoDB + Redis (+ Elasticsearch), then patch in the review | Everything Lichess has | **Large to operate** | AGPL; the dev setup ([lila-docker](https://github.com/lichess-org/lila-docker)) "requires about 12GB of RAM to build" and is local-dev only, not production [source read]; no players |
| **Play on Lichess with own UI** | Lichess Board API | Lichess API | Medium | Only useful if the owner moves to Lichess [inference] |

**Recommendation** [inference]: build v1 to review games played elsewhere, starting with chess.com. The owner's games, opponents and ratings are already there, and every piece of the pipeline exists. An own playing app adds weeks to months and does not produce the owner's chess.com games.

## Not verified

- The current text of the official chess.com Published-Data API page and help article (read only via a 2022 copy and search excerpts). In particular: whether archive PGNs carry `%clk`, whether the API allows browser (CORS) calls, and any terms added since 2022.
- How Chesskit runs Stockfish in the browser, and its code structure (only its README was read).
- Whether any browser build of Maia exists.
- Effort sizes are estimates, not measurements.
