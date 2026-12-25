# Blind test: 34 plugin updates, labeled before any run

This is the data behind sections 6 and 7 of the post. `python3 verify_blind.py` rebuilds the tables.

| File | What it holds |
|---|---|
| `blind-labels.csv` | The fix lines of each update, taken from the advisory and the code change. `main_lines` marks the lines that the advisory describes best. |
| `blind-results.csv` | One row per hunt: 3 builds, 3 passes, 34 updates, 306 hunts. `before` is the old rule, `after` is the new rule with a limit of five, and `fix` adds the two changes in section 7. How far each fix got, reviews, tool errors, model calls, cost and Sentry trace ID. |
| `known-fixes-both-changes.csv` | One run of the `fix` build on the 16 known fixes. We chose its limit of 12 on these, so this is a check, not a test. |
| `share-of-each-change.csv` | Section 7's split of the two changes: for each pass and update, caught by `after`, caught by `fix` when only its first five fix records count, and caught by `fix` with all 12. |
| `other-flags.csv` | The 81 different changes that the agent flagged outside the labeled lines, with the verdict of the check, the separate change each belongs to, and the passes that flagged it. No plugin names, see below. |
| `verify_blind.py` | Rebuilds the tables from the results. No other packages needed. |

**The rule.** A finding counts when it's in the same file as a labeled line range and overlaps it. "Caught" means that the agent called that same finding security relevant. Flagging another change in the same update doesn't count.

**The order.** The labels were frozen on Dec 25, 2026 at 1:24 PM ET. The first scored run started at 3:38 PM ET, and the first `fix` run at 4:49 PM ET. The `fix` build and its settings were set before any blind result was scored. An earlier version of the labels, frozen at 12:59 PM the same day, had 35 updates. A review before any run corrected 7 of them: six pointed at the wrong lines, and one was removed because its fix is in JavaScript. The review also added fix lines to some of the others. Nothing had run on the earlier version. The SHA-256 of the frozen label file is `c86af5980b35ce36b69ab2fc893f02fe8d2b9aced1f2c052e4855579ef2e5a4c`. The copy here leaves out side notes about other changes in those releases.

**Known gaps**
- 129 earlier hunts on the same updates never reached Sentry, because of one wrong setting. They were set aside without scoring.
- One trace, `472ad3aa` (folders, "after", pass 1), lost its last spans. Its five verdicts were recorded, and its row is counted. Trace `5d4396e4` (folders, "fix", pass 3) lost its last five spans in Sentry only.
- The two changes in the `fix` build were never run apart. `share-of-each-change.csv` is a recount of the saved results, not a separate run. It works because each finding gets its own review, and the first five fix records in the `fix` passes are the same as in the `after` passes for all 34 updates. Some of the first step can be plain model variation: YML for Yandex Market and Gift Wrapper were caught in some passes and not in others.

**The other flags.** The agent flagged about 40 other changes in each `after` pass and about 75 in each `fix` pass, 81 different ones in 20 updates.
- **Who checked them.** Claude, on Dec 25, 2026. The agent runs on Claude too, so this is not an independent check.
- **How.** The rule below was written first. Each flag was then judged from the code change, and the verdicts were saved before the agent's own reasons were read, except one reason that was seen by accident. No verdict changed after that. For 20 flags the code in the agent's report wasn't enough, so both full versions of the plugin were used. For one more, the full plugin wasn't at hand.
- **Tightens security.** The change adds or strengthens a barrier, such as a permission check, a token, escaping, or a limit on what a request can name, or it stops showing private data. The old version did the same thing without an equal barrier.
- **Not security.** The old version already had an equal barrier, or the change is about function, display or style. A database query rewritten to the safe form counts here when only the plugin itself sets the value. That line was added during the check, before any reason was read. It moved four flags to this group.
- **Can't tell.** The code doesn't show what the old version did. No flag ended here.
- **What it doesn't say.** "Tightens security" doesn't mean that the old version could be attacked, or that an advisory exists. `part_of_counted_fix` marks six changes that are more pieces of the fix that the test already counts. And every update here has a security fix in it, so ordinary updates may give more false alarms.
- **Why there are no names.** For many of these changes we found no published advisory. The full list has the SHA-256 `1877991504537f3f4d1320ba392d2df039a9afd49baaf0748843ee87c320608a`, so it can be checked later.
