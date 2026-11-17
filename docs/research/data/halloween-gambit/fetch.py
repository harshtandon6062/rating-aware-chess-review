#!/usr/bin/env python3
"""Fetch Lichess opening explorer data for the Halloween Gambit (issue #15).

Usage: python3 fetch.py OUT_DIR
Writes one raw JSON file per query into OUT_DIR/raw/. Skips files that exist.
One request at a time, 1 s pause, 60 s wait on HTTP 429.
The network proxy injects the API token; no Authorization header is sent here.
"""
import json, os, sys, time, urllib.parse, urllib.request, urllib.error

BASE = "https://explorer.lichess.ovh"
START = "e2e4,e7e5,g1f3,b8c6,b1c3,g8f6"          # position after 3...Nf6
POSITIONS = {
    "p3": START,                                   # White's 4th move (baseline + 4.Nxe5 share)
    "p4": START + ",f3e5",                         # after 4.Nxe5: Black's replies
    "p4x": START + ",f3e5,c6e5",                   # after 4...Nxe5: White's 5th move
    "p5": START + ",f3e5,c6e5,d2d4",               # after 5.d4: Black's replies
}
BANDS = ["0", "1000", "1200", "1400", "1600", "1800", "2000", "2200", "2500", "all"]
SPEEDS = ["bullet", "blitz", "rapid", "classical", "all"]
ALL_SPEEDS = "bullet,blitz,rapid,classical"
# Cloudflare refuses the default Python-urllib agent (error 1010).
UA = "opening-research-script/1.0"
ALL_BANDS = "0,1000,1200,1400,1600,1800,2000,2200,2500"


def get(url):
    while True:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                print("429, waiting 60 s", file=sys.stderr)
                time.sleep(60)
                continue
            raise


def main(out):
    raw = os.path.join(out, "raw")
    os.makedirs(raw, exist_ok=True)
    jobs = []
    for pos, play in POSITIONS.items():
        for sp in SPEEDS:
            for band in BANDS:
                q = {"variant": "standard", "play": play,
                     "speeds": ALL_SPEEDS if sp == "all" else sp,
                     "ratings": ALL_BANDS if band == "all" else band,
                     "moves": 20, "topGames": 0, "recentGames": 0}
                jobs.append((f"lichess_{pos}_{sp}_{band}.json", "/lichess", q))
    # date range: monthly history of the start position, all speeds and bands
    jobs.append(("lichess_p3_history.json", "/lichess",
                 {"variant": "standard", "play": START, "speeds": ALL_SPEEDS,
                  "ratings": ALL_BANDS, "moves": 0, "topGames": 0,
                  "recentGames": 0, "history": "true"}))
    for pos in ("p3", "p4", "p4x", "p5"):
        jobs.append((f"masters_{pos}.json", "/masters",
                     {"play": POSITIONS[pos], "moves": 20, "topGames": 15}))
    for name, path, q in jobs:
        f = os.path.join(raw, name)
        if os.path.exists(f):
            continue
        url = BASE + path + "?" + urllib.parse.urlencode(q)
        data = get(url)
        data["_query"] = url
        with open(f, "w") as fh:
            json.dump(data, fh, indent=1)
        print(name, data.get("white", 0) + data.get("draws", 0) + data.get("black", 0))
        time.sleep(1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
