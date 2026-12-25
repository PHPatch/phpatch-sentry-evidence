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

here = os.path.dirname(os.path.abspath(__file__))
split = list(csv.DictReader(open(os.path.join(here, "share-of-each-change.csv"))))
for a, b in (("caught_after", "after"), ("caught_fix_all_12", "fix")):
    want = {(r["pass"], r["slug"], r["new_version"]): r["any_line_caught"] for r in rows if r["build"] == b}
    assert want == {(r["pass"], r["slug"], r["new_version"]): r[a] for r in split}, a
print("\nShare of each change, catches in passes 1, 2 and 3")
for c, label in (("caught_after", "limit 5, no forced verdict"), ("caught_fix_first_five", "limit 5, forced verdict (replay)"), ("caught_fix_all_12", "limit 12, forced verdict")):
    print(f"  {label:33}", *[sum(int(r[c]) for r in split if r["pass"] == p) for p in "123"])

flags = list(csv.DictReader(open(os.path.join(here, "other-flags.csv"))))
print("\nFlags outside the labeled lines")
for name, col in (("after", "after_passes"), ("fix", "fix_passes")):
    for p in "123":
        f = [r for r in flags if p in r[col].split()]
        print(f"  {name:5} pass {p}: {len(f)} flags, {sum(r['verdict'] == 'not_security' for r in f)} not security")
for v in ("tightens_security", "not_security"):
    f = [r for r in flags if r["verdict"] == v]
    print(f"  {v}: {len(f)} different flags, {len({r['change'] for r in f})} separate changes")
print("  part of the fix already counted:", len({r["change"] for r in flags if r["part_of_counted_fix"] == "yes"}), "changes")
