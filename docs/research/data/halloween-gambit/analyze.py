#!/usr/bin/env python3
"""Turn raw explorer JSON (from fetch.py) into summary.csv and printed tables.

Usage: python3 analyze.py DIR   (DIR holds raw/; summary.csv is written to DIR)
Score = (White wins + draws/2) / games, from White's side.
"""
import csv, json, os, sys

D = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
BANDS = ["0", "1000", "1200", "1400", "1600", "1800", "2000", "2200", "2500", "all"]
SPEEDS = ["bullet", "blitz", "rapid", "classical", "all"]


def load(pos, sp, band):
    return json.load(open(os.path.join(D, "raw", f"lichess_{pos}_{sp}_{band}.json")))


def n(x):
    return x["white"] + x["draws"] + x["black"]


def score(x):
    return (x["white"] + x["draws"] / 2) / n(x) if n(x) else float("nan")


def move(data, uci):
    for m in data["moves"]:
        if m["uci"] == uci:
            return m
    return {"white": 0, "draws": 0, "black": 0}


def pool(*xs):
    return {k: sum(x[k] for x in xs) for k in ("white", "draws", "black")}


rows = []
for sp in SPEEDS:
    for band in BANDS:
        p3, p4, p4x, p5 = (load(p, sp, band) for p in ("p3", "p4", "p4x", "p5"))
        hg, d4, bb5 = move(p3, "f3e5"), move(p3, "d2d4"), move(p3, "f1b5")
        base = pool(d4, bb5)
        r = {"speed": sp, "band": band,
             "games_after_3Nf6": n(p3), "score_all_4th_moves": score(p3),
             "games_4Nxe5": n(hg), "share_4Nxe5": n(hg) / n(p3) if n(p3) else 0,
             "score_4Nxe5": score(hg),
             "games_4d4": n(d4), "score_4d4": score(d4),
             "games_4Bb5": n(bb5), "score_4Bb5": score(bb5),
             "score_baseline_d4_Bb5": score(base),
             "diff_vs_baseline": score(hg) - score(base)}
        for uci, lab in (("c6e5", "4...Nxe5"), ("f6e4", "4...Nxe4")):
            m = move(p4, uci)
            r[f"share_{lab}"] = n(m) / n(p4) if n(p4) else 0
            r[f"score_after_{lab}"] = score(m)
        m = move(p4x, "d2d4")
        r["share_5d4_after_4...Nxe5"] = n(m) / n(p4x) if n(p4x) else 0
        r["games_after_5d4"] = n(p5)
        r["score_after_5d4"] = score(p5)
        for uci, lab in (("e5g6", "5...Ng6"), ("e5c6", "5...Nc6"),
                         ("e5g4", "5...Ng4"), ("f8d6", "5...Bd6"), ("e5c4", "5...Nc4")):
            m = move(p5, uci)
            r[f"share_{lab}"] = n(m) / n(p5) if n(p5) else 0
            r[f"score_after_{lab}"] = score(m)
        rows.append(r)

with open(os.path.join(D, "summary.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader()
    for r in rows:
        w.writerow({k: (f"{v:.4f}" if isinstance(v, float) else v) for k, v in r.items()})

pct = lambda v: f"{100*v:.1f}"
for sp in SPEEDS:
    print(f"\n## {sp}")
    print("| Band | 4.Nxe5 games | 4.Nxe5 share | 4.Nxe5 score | 4.d4 | 4.Bb5 | diff vs d4+Bb5 | 4...Nxe5 | 5...Ng6 | after Ng6 | 5...Nc6 | after Nc6 | 5...Ng4 | after Ng4 | 5...Bd6 | after Bd6 |")
    for r in (r for r in rows if r["speed"] == sp):
        flag = " (few)" if r["games_4Nxe5"] < 500 else ""
        print(f"| {r['band']} | {r['games_4Nxe5']}{flag} | {pct(r['share_4Nxe5'])} | {pct(r['score_4Nxe5'])} | {pct(r['score_4d4'])} | {pct(r['score_4Bb5'])} | {100*r['diff_vs_baseline']:+.1f} | {pct(r['share_4...Nxe5'])} | {pct(r['share_5...Ng6'])} | {pct(r['score_after_5...Ng6'])} | {pct(r['share_5...Nc6'])} | {pct(r['score_after_5...Nc6'])} | {pct(r['share_5...Ng4'])} | {pct(r['score_after_5...Ng4'])} | {pct(r['share_5...Bd6'])} | {pct(r['score_after_5...Bd6'])} |")
