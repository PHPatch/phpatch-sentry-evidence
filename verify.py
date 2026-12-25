#!/usr/bin/env python3
"""Recompute the numbers in the post from the files in this folder.

    python3 verify.py

Needs Python 3 and nothing else. It reads scoring-sheet.csv and traces/*.json,
checks that they agree, and prints the tables. It stops at the first mismatch.
"""
import csv
import glob
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
IN, OUT = 4e-6, 20e-6  # dollars per token, without caching


def load(path):
    with open(os.path.join(HERE, path), encoding="utf-8") as fh:
        return json.load(fh)


runs = {"traces/" + os.path.basename(p): load("traces/" + os.path.basename(p))
        for p in sorted(glob.glob(os.path.join(HERE, "traces", "*.json")))}
with open(os.path.join(HERE, "scoring-sheet.csv"), newline="", encoding="utf-8") as fh:
    sheet = list(csv.DictReader(fh))


def reviews(run):
    return [s for s in run["spans"] if s["op"] == "phpatch.triage"]


# 1. Every trace is complete.
for name, run in runs.items():
    ids = {s["span_id"] for s in run["spans"]}
    assert len(ids) == run["span_count"] == len(run["spans"]), name
    assert all(s.get("parent_span_id") in ids for s in run["spans"] if "parent_span_id" in s), name
    assert sum("parent_span_id" not in s for s in run["spans"]) == 1, name
    assert sum(s["op"] == "gen_ai.chat" for s in run["spans"]) == run["model_calls"], name
print(f"Traces: {len(runs)} runs, {sum(len(r['spans']) for r in runs.values())} spans, none missing a parent.")

# 2. The scoring sheet agrees with the traces.
for row in sheet:
    run = runs[row["trace_file"]]
    assert run["trace_id"] == row["trace_id"], row["plugin"]
    assert str(run["fix_records_found"]) == row["fix_records_found"], row["plugin"]
    assert str(run["fix_records_sent"]) == row["fix_records_sent"], row["plugin"]
    by_rank = {s["finding_rank"]: s for s in reviews(run)}
    flagged = [int(x) for x in row["records_flagged"].split(",") if x]
    assert all(by_rank[r]["verdict"] == "security_relevant" for r in flagged), row["plugin"]
    assert (row["caught"] == "yes") == bool(flagged), row["plugin"]
    late = [int(x) for x in row["records_past_the_limit"].split(",") if x]
    assert not any(r in by_rank for r in late), row["plugin"]
print(f"Scoring sheet: {len(sheet)} rows agree with their traces.\n")

# 3. Where each published fix got to.
print(f"{'Set':<11}{'published':>10}{'recorded':>10}{'sent':>6}{'verdict':>9}{'caught':>8}")
for name in ("first ten", "fresh six"):
    rows = [r for r in sheet if r["set"] == name]
    n = {k: sum(r[k] == "yes" for r in rows) for k in ("recorded", "sent", "verdict", "caught")}
    print(f"{name:<11}{len(rows):>10}{n['recorded']:>10}{n['sent']:>6}{n['verdict']:>9}{n['caught']:>8}")
print("User Registration can't be placed, so it counts only as published.")
basis = Counter(r["match_basis"] for r in sheet if r["caught"] == "yes")
print("How sure each catch is: " + ", ".join(f"{n} {k}" for k, n in basis.items()) + "\n")

# 4. Cost of each run set.
print(f"{'Run':<8}{'hunts':>6}{'reviews':>9}{'calls':>7}{'tool errors':>13}{'no verdict':>12}{'cost':>8}")
for kind in ("before", "after", "fresh"):
    rs = [r for r in runs.values() if r["run"] == kind]
    rv = [s for r in rs for s in reviews(r)]
    cost = sum(s.get("cost_usd", 0) for r in rs for s in r["spans"])
    print(f"{kind:<8}{len(rs):>6}{len(rv):>9}{sum(r['model_calls'] for r in rs):>7}"
          f"{sum(r['tool_errors'] for r in rs):>13}{sum(s['outcome'] != 'verdict' for s in rv):>12}{cost:>8.2f}")
print("These are the 16 updates with a published fix. The post's totals also include 16 ordinary updates.\n")

# 5. Replay smaller limits: leave out every review past the limit.
print(f"{'Limit':<7}{'caught of 16':>13}{'per update, cached':>20}{'not cached':>12}")
for limit in range(6):
    cached = plain = caught = 0
    for row in sheet:
        run = runs[row["trace_file"]]
        fixes = sorted(s["finding_rank"] for s in reviews(run) if s["picked_as"] == "fix_record")[:limit]
        keep = {s["span_id"] for s in reviews(run)
                if s["picked_as"] == "high_medium" or s["finding_rank"] in fixes}
        for s in run["spans"]:
            if s["op"] == "gen_ai.chat" and s["parent_span_id"] in keep:
                cached += s["cost_usd"]
                plain += s["input_tokens"] * IN + s["output_tokens"] * OUT
        caught += bool({int(x) for x in row["records_flagged"].split(",") if x} & set(fixes))
    print(f"{limit:<7}{caught:>13}{'$%.3f' % (cached / len(sheet)):>20}{'$%.3f' % (plain / len(sheet)):>12}")
print("A replay of one recorded run, not a fresh run at each limit. The not cached column is calculated.")
