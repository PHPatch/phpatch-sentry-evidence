"""Rebuild the blind-test table in the post from blind-results.csv.   python3 verify_blind.py"""
import collections, csv, os
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "blind-results.csv"))))
show = lambda v: str(min(v)) if min(v) == max(v) else f"{min(v)} to {max(v)}"
for kind in ("any_line", "main_lines"):
    print("\nAny labeled line" if kind == "any_line" else "\nMain lines of the fix only")
    for build in dict.fromkeys(r["build"] for r in rows):
        rs = [r for r in rows if r["build"] == build]
        passes = sorted({r["pass"] for r in rs})
        n = len(rs) // len(passes)
        cells = [show([sum(int(r[f"{kind}_{s}"]) for r in rs if r["pass"] == p) for p in passes]) for s in ("recorded", "sent", "verdict", "caught")]
        c = collections.Counter(r["slug"] + r["new_version"] for r in rs if r[f"{kind}_caught"] == "1")
        print(f"  {build:7} {len(passes)} passes of {n}: recorded {cells[0]}, sent {cells[1]}, verdict {cells[2]}, caught {cells[3]};"
              f" caught every time {sum(v == len(passes) for v in c.values())}, at least once {len(c)};"
              f" ${sum(float(r['cost_usd'] or 0) for r in rs) / len(rs):.3f} per update")
