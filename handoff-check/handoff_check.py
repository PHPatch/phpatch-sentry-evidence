#!/usr/bin/env python3
"""handoff_check: find agent runs where work was found but never sent on.

An agent run can finish with no error and still miss everything, because an
earlier step found the work and a filter dropped it. Record two numbers on the
run, and this check (or a Sentry monitor on the same numbers) will notice.

  found   items the first step produced for the agent
  sent    items the agent was actually given

Use it on JSON files, one run per file:

    python3 handoff_check.py traces/*.json

Exit code 1 means at least one run failed. No packages are needed.
"""
import argparse
import json
import sys

FOUND = ("handoff.found", "phpatch.fix_sites.found", "fix_records_found")
SENT = ("handoff.sent", "phpatch.fix_sites.sent", "fix_records_sent")


def record_handoff(span, found, sent):
    """Put the numbers on the run's root span. Works with Sentry's streamed
    spans (set_attribute) and with the older transaction spans (set_data)."""
    put = getattr(span, "set_attribute", None) or span.set_data
    put("handoff.found", int(found))
    put("handoff.sent", int(sent))
    put("handoff.dropped", int(found) - int(sent))


def _count(run, names):
    places = [run, run.get("attributes") or {}, run.get("data") or {}]
    for name in names:
        for place in places:
            value = place.get(name)
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                return int(value)
    return None


def check_run(run):
    """Return a list of (level, message). Levels: fail, warn, unknown."""
    out = []
    found, sent = _count(run, FOUND), _count(run, SENT)
    if found is None or sent is None:
        out.append(("unknown", "the run doesn't say how many items were found and sent"))
    elif sent > found:
        out.append(("fail", f"sent {sent} but found only {found}, so the counts are wrong"))
    elif found and not sent:
        out.append(("fail", f"found {found}, sent none"))
    elif sent < found:
        out.append(("warn", f"found {found}, sent {sent}, dropped {found - sent}"))
    open_reviews = [s.get("name", "review") for s in run.get("spans") or []
                    if s.get("outcome") and s["outcome"] != "verdict"]
    if open_reviews:
        out.append(("warn", f"{len(open_reviews)} ended without a verdict: " + ", ".join(open_reviews)))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="+", help="JSON files, one run each")
    ap.add_argument("--strict", action="store_true", help="also fail on warnings and on missing counts")
    args = ap.parse_args(argv)
    tally = {"ok": 0, "warn": 0, "unknown": 0, "fail": 0}
    for path in args.files:
        with open(path, encoding="utf-8") as fh:
            run = json.load(fh)
        problems = check_run(run)
        levels = {level for level, _ in problems}
        tally[next((x for x in ("fail", "unknown", "warn") if x in levels), "ok")] += 1
        name = path.replace("\\", "/").rsplit("/", 1)[-1]
        for level, message in problems:
            print(f"{level:8}{name}: {message}")
    print(f"{len(args.files)} runs: " + ", ".join(f"{n} {k}" for k, n in tally.items()))
    bad = tally["fail"] + (tally["warn"] + tally["unknown"] if args.strict else 0)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
