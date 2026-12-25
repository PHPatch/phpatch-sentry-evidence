# Blind test: 34 plugin updates, labeled before any run

This is the data behind section 6 of the post. `python3 verify_blind.py` rebuilds its table.

| File | What it holds |
|---|---|
| `blind-labels.csv` | The fix lines of each update, taken from the advisory and the code change. `main_lines` marks the lines that the advisory describes best. |
| `blind-results.csv` | One row per hunt: 2 builds, 3 passes, 34 updates, 204 hunts. How far each fix got, reviews, tool errors, model calls, cost and Sentry trace ID. |
| `verify_blind.py` | Rebuilds the table from the results. No other packages needed. |

**The rule.** A finding counts when it's in the same file as a labeled line range and overlaps it. "Caught" means that the agent called that same finding security relevant. Flagging another change in the same update doesn't count.

**The order.** The labels were frozen on Dec 25, 2026 at 1:24 PM ET. The first scored run started at 3:38 PM ET. An earlier version, frozen at 12:59 PM the same day, had 35 updates. A review before any run corrected 7 of them: six pointed at the wrong lines, and one was removed because its fix is in JavaScript. The review also added fix lines to some of the others. Nothing had run on the earlier version. The SHA-256 of the frozen label file is `c86af5980b35ce36b69ab2fc893f02fe8d2b9aced1f2c052e4855579ef2e5a4c`. The copy here leaves out side notes about other changes in those releases.

**Known gaps**
- 129 earlier hunts on the same updates never reached Sentry, because of one wrong setting. They were set aside without scoring.
- One trace, `472ad3aa` (folders, "after", pass 1), lost its last spans. Its five verdicts were recorded, and its row is counted.
- The agent also flagged about 40 other changes in each "after" pass. Those weren't checked, so this data says nothing about false alarms.
