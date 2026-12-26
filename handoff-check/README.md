# handoff_check

A small check for AI agents that get their work from an earlier step. It fails a run when work was found but none of it was sent to the agent, and warns when only part of it was.

Our own agent finished 10 runs with 0 errors and caught 0 of 10 fixes, because a filter dropped every fix record before the agent saw it. Nothing in the run said so. Two numbers on the root span would have.

## 1. Record the numbers

```python
from handoff_check import record_handoff

record_handoff(root_span, found=len(all_items), sent=len(items_for_the_agent))
```

This adds `handoff.found`, `handoff.sent` and `handoff.dropped`. Tested with sentry-sdk 2.78.0 (both span kinds) and 3.1.0.

## 2. Check saved runs

```
python3 handoff_check.py traces/*.json
python3 handoff_check.py --strict traces/*.json
```

| Result | Meaning |
|---|---|
| fail | Items were found and none were sent, or the counts are impossible |
| warn | Some items were dropped, or a review ended without a verdict |
| unknown | The run doesn't record the counts, so nobody can tell |

The exit code is 1 on a fail. With `--strict` it is also 1 on a warn or an unknown, which suits a CI job.

## 3. Get told by Sentry

In Sentry, go to Monitors, press **Create Monitor**, choose **Metric** and the **spans** dataset. Count spans, and open an issue when the count is above 0 in one hour.

**Everything was dropped** (high priority)

```
span.op:gen_ai.invoke_agent tags[handoff.found,number]:>0 tags[handoff.sent,number]:0
```

**Some items were dropped** (low priority, a trend to watch)

```
span.op:gen_ai.invoke_agent tags[handoff.dropped,number]:>0
```

**A review ended without a verdict.** This one uses our own span names, so change them to yours:

```
span.op:phpatch.triage !phpatch.triage.outcome:verdict
```

We ran the first and third queries on our own spans, with our own attribute names (`phpatch.fix_sites.found` and `phpatch.fix_sites.sent`). The first returned nothing for the fixed build, as it should. The third returned the same six reviews that the post reports. A monitor with the first query now runs on our project. On December 25, a test hunt with the new rule switched off recorded 4 found and 0 sent, and the monitor opened an issue nine minutes later.

## Tests

```
python3 -m unittest test_handoff_check
```
