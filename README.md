# Sentry traces and scoring for the PHPatch hunt agent

These files back the numbers in our post for the Sentry Agent Tracing Challenge. You can recompute them with one command and no packages:

```
python3 verify.py
```

## What is here

| File | What it holds |
|---|---|
| `scoring-sheet.md`, `scoring-sheet.csv` | Which finding we matched to each published fix, and how sure the match is |
| `traces/` | 26 agent runs exported from Sentry, one JSON file each |
| `verify.py` | Checks the traces, then prints the stage table, the costs and the limit table |
| `limit-vs-cost.csv`, `catches-vs-cost.png` | Catches against cost at each limit |
| `handoff-check/` | The small check for your own agent, with its tests and Sentry monitor queries |
| `post-appendix.md` | The appendix of the post: the first test in full, the advisories, where each lost fix went and the details behind sections 4 to 7 |
| `blind-test/` | The data behind sections 6 and 7 of the post, with its own README and hashes |
| `SHA256SUMS` | A hash for every file |

## The three run sets

- **before:** ten updates that each fix a published bug, on the old build.
- **after:** the same ten, on the build that also sends up to five fix records.
- **fresh:** six more updates with a published fix, on the new build.

Each update was run once per build. The model's answers can change between runs, so read 8 of 10 and 2 of 6 as one sample.

## What was removed

Prompts, code, tool output, reasons and file paths are not in the traces. Each span keeps its ID, parent, type, name, start, length, tokens, cost, verdict and outcome. The other 16 runs that day were ordinary updates with no published fix. They are left out here and counted only in the post's totals.

## What you can and can't rerun

You can recompute every table from these files. You can't rerun the agent itself, because the diff engine is closed source. The plugin versions are public on wordpress.org, so you can open the same code changes and check our matches.

## What the matches rest on

Many advisories give only a bug type. Of our 10 catches, 3 match the exact code that the advisory names, 5 match by type only, and 2 are on another part of the same fix. The scoring sheet says which is which.
