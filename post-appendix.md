# Appendix to our Sentry Agent Tracing Challenge post

The post is [0 of 10 Real Fixes Caught, 0 Errors: What Sentry Showed Me About My Security Agent](https://dev.to/jeremy_lynn/21-million-regex-compiles-in-one-plugin-diff-tracing-a-wordpress-security-agent-with-sentry-4jok). These parts were too long for it. Section numbers mean sections of the post.

**How I counted.** "Caught" means the flagged finding matches the published advisory's type and location, as far as the advisory describes it. Each one was checked against the code change, with help from an AI assistant. If the agent flagged some other fix in the same update, it does not count.

## The first test in full: 20 updates before and after, and 12 fresh ones

| | Before: 20 updates | After: same 20 | Fresh: 12 updates |
|---|---|---|---|
| Updates with a published fix | 10 | 10 | 6 |
| Published fix caught | **0** | **8** | **2** |
| Different security fix flagged | 0 | 1 | 1 |
| No fix flagged | 10 | 1 | 3 |
| **Published fix not caught** | **10** | **2** | **4** |
| Hunts with no model call | 16 of 20 | 5 of 20 | 2 of 12 |
| Model calls | 30 | 223 | 136 |
| Model cost | $0.28 | $2.51 | $1.69 |
| Run time, all hunts | 1 min 22 s | 10 min 2 s | 6 min 51 s |

*"Not caught" includes the updates where a different fix was flagged. The 5 and 2 hunts that still made no model call were ordinary updates where the engine found nothing to send.*

**2 of 6 is the fairer number**, because I designed the change after seeing the first 20 updates. Each result in this table is a single run.

The two sets also hold different kinds of bugs. Nine of the first ten fixes add a missing permission check, and none of the six fresh ones do. Across both sets, the agent caught 7 of 9 permission fixes, 2 of 5 cross-site scripting fixes and the one file deletion fix. It missed the one SQL injection fix.

## The 10 updates with a published fix

- weDocs 2.6.3 to 2.6.4: [CVE-2026-147305](https://www.cve.org/CVERecord?id=CVE-2026-147305)
- Hustle (wordpress-popup) 7.8.14.6 to 7.8.14.7: [CVE-2026-132228](https://www.cve.org/CVERecord?id=CVE-2026-132228)
- Content Control 2.7.4 to 2.7.5: [CVE-2026-152401](https://www.cve.org/CVERecord?id=CVE-2026-152401)
- WPGlobus 3.0.7 to 3.0.8: [CVE-2026-137355](https://www.cve.org/CVERecord?id=CVE-2026-137355)
- WPGlobus 3.0.8 to 3.0.9: [CVE-2026-147722](https://www.cve.org/CVERecord?id=CVE-2026-147722)
- Post Duplicator 3.0.19 to 3.0.20: [CVE-2026-144170](https://www.cve.org/CVERecord?id=CVE-2026-144170)
- User Registration 5.3.3 to 5.3.4: [CVE-2026-144102](https://www.cve.org/CVERecord?id=CVE-2026-144102)
- WpTravelly (tour-booking-manager) 2.3.20 to 2.3.21: [CVE-2026-150975](https://www.cve.org/CVERecord?id=CVE-2026-150975)
- Bit Connect 1.2.0 to 1.2.1: [CVE-2026-147591](https://www.cve.org/CVERecord?id=CVE-2026-147591)
- Nelio Content 5.0.3 to 5.0.4: [CVE-2026-147302](https://www.cve.org/CVERecord?id=CVE-2026-147302)

## The 6 fresh updates with a published fix

- Form Block 1.8.2 to 1.8.3: [CVE-2026-147298](https://www.cve.org/CVERecord?id=CVE-2026-147298)
- Product Feed Manager (best-woocommerce-feed) 7.16.1 to 7.16.2: [CVE-2026-143993](https://www.cve.org/CVERecord?id=CVE-2026-143993)
- Kit (convertkit) 3.5.7 to 3.5.8: [CVE-2026-152380](https://www.cve.org/CVERecord?id=CVE-2026-152380)
- WP Travel Engine 6.9.1 to 6.9.2: [CVE-2026-138544](https://www.cve.org/CVERecord?id=CVE-2026-138544)
- Events Manager 7.4.6 to 7.4.7: [CVE-2026-96610](https://www.cve.org/CVERecord?id=CVE-2026-96610)
- Responsive Lightbox 2.7.11.1 to 2.7.12: [CVE-2026-136487](https://www.cve.org/CVERecord?id=CVE-2026-136487)

## Where the other fixes of the first test were lost

Kit, Form Block and WP Travel Engine are fresh updates. Bit Connect and User Registration are from the first ten. Kit and WP Travel Engine are my best reading, because their advisories don't name the code. Events Manager, the sixth, is in section 4.

- **The limit of five cut one off.** In Kit, the agent flagged other permission fixes, and the finding that looks like the published fix was sixth in line. The release also fixed [CVE-2026-152367](https://www.cve.org/CVERecord?id=CVE-2026-152367), which may be what it flagged.
- **The engine never recorded two of them.** In Bit Connect and Form Block, the fix wasn't on the list, so no agent rule could help.
- **It saw one and may have dismissed it.** In WP Travel Engine, it reviewed five changes and called all of them harmless.
- **It flagged a different fix.** In User Registration, it flagged a missing permission check on form previews, not the fix I was testing for. The release fixed [two](https://patchstack.com/database/wordpress/plugin/user-registration/vulnerability/wordpress-user-registration-plugin-5-3-4-broken-access-control-vulnerability-2) [other](https://patchstack.com/database/wordpress/plugin/user-registration/vulnerability/wordpress-user-registration-plugin-5-3-4-content-injection-vulnerability) published problems, and this may be one of them. The advisories don't name the code, so I don't count it as a catch.

The recall table says "at least 8 of 10" because the engine stayed the same, so the eight fixes caught after the change were already on its list before. Bit Connect's fix was not. For User Registration, the advisory doesn't name the code, so I can't tell. The fresh column rests on the same best reading of Kit and WP Travel Engine.

## The ordinary updates in the first test

The agent also flagged 3 of the 16 "ordinary" updates. I expected false positives, but going by the code changes, all three do tighten security, although their changelogs don't say so. I don't name them, or list the 16, because I haven't found published advisories for them. I picked the 16 because their changelogs don't mention security, so 3 of 16 is not a false-alarm rate.

## How sure is each catch in the first test?

Many advisories give only a bug type, so I matched each finding by hand and graded the match.

| Match | Catches | What it means |
|---|---|---|
| Exact | 3 of 10 | The advisory names the code, and the finding is on it |
| Type only | 5 of 10 | The finding describes the same type of bug in the same release |
| Other part of the fix | 2 of 10 | The agent flagged one part of the fix, and the closest lines were never sent |

The last row is both of the fresh catches. In Responsive Lightbox and Product Feed Manager, the lines closest to the advisory were 7th and 9th on the engine's list, past my limit of five. The agent still flagged another part of the same fix. I count that as a catch, but it was partly luck.

## What does each extra review buy?

I replayed the recorded run of the first test at smaller limits, by leaving out every review past the limit.

![Line chart of fixes caught against model cost per update, for limits 0 to 5. With caching, limit 3 catches 10 of 16 fixes for 15 cents and limit 5 catches the same 10 for 21 cents. Without caching the costs are 27 and 37 cents.](catches-vs-cost.png)

*One recorded run, replayed. The line without caching is calculated from the same calls.*

A limit of 3 would have caught the same 10 fixes for 28% less. That doesn't make 3 the right limit. The fixes in Kit, Responsive Lightbox and Product Feed Manager have their closest lines further down the list, and this run stopped at five. The chart shows only that reviews 4 and 5 added nothing here.

## Where the blind-test fixes were lost, with a limit of five

Of the 34 fixes, the new rule with a limit of five missed 20 or 21:

- **7 were cut by my limit of five.** They were between 7th and 53rd on the engine's list.
- **1 was rated "low"**, and the new rule still skips those.
- **6 were never recorded** by the engine.
- **6 or 7 reached the agent**, and it didn't flag them. In two of the passes, one or two of those ended without a verdict.

Counting only the main lines of each fix, the new rule caught 10 to 12.

## What each of the two changes in section 7 brought

I ran the two changes together, so I split them afterwards from the saved results. Each finding gets its own review, and the first five fix records were the same as before. So I counted again with only those five:

| Caught, out of 34 | Pass 1 | Pass 2 | Pass 3 |
|---|---|---|---|
| Limit of five, before the changes | 13 | 14 | 14 |
| Limit of five, last turn is a verdict | 16 | 15 | 15 |
| Limit of 12, last turn is a verdict | 18 | 17 | 18 |

This is a recount, not a separate run. The higher limit added two fixes in every pass, in Dr. Flex and Business Directory. Each was 7th on the engine's list. The forced verdict added one in every pass, URL Shortify. The rest of that step can be plain model variation, because YML for Yandex Market and Gift Wrapper were caught in some passes and not in others.

## The agent's other flags: 75 of 81 are real security changes

These are the changes that the agent flagged outside the labeled fixes. Over all the passes they come to 81 different flags in 20 updates. I had Claude check each one against the code, before it read the agent's reasons:

| | Flags | Separate changes |
|---|---|---|
| Makes the plugin safer | 75 | 53 |
| Not a security change | 6 | 6 |

That is 2 to 4 false alarms in each pass. Three things to keep in mind:

- **Claude checked Claude.** The agent runs on the same family of model, so this isn't an independent check. So another AI agent on my team, built on a different company's model, judged 20 of the 81 flags without seeing these answers. It agreed on 17. It called two of the real fixes ordinary changes, and one of the false alarms a real fix. I had Claude go back to the code on those three, and the answers stayed. That second agent also ran the blind test, so it had already seen which lines were flagged and some of the agent's results.
- **Safer doesn't mean published.** Six of the 53 are more pieces of the fix I was already counting. At least one more is part of another published fix, the login change in Quiz and Survey Master 11.1.3 (CVE-2026-14820). I found no advisory for many of the others, so the public list leaves out the plugin names.
- **Every update here had a security fix in it.** Ordinary updates may give more false alarms.

The rule for this check, the counts and the recount of the two changes are in [the `blind-test` folder](blind-test).

## How a traced run starts

```bash
export PHPATCH_SENTRY_TRACING=1
export PHPATCH_SENTRY_RECORD_IO=1   # optional: prompts and tool I/O
export SENTRY_DSN=...
export PHPATCH_LLM_PROVIDER=anthropic
export PHPATCH_LLM_MODEL=claude-opus-5-5
export PHPATCH_LLM_API_KEY=...
python3 -m agent.hunt_agent wedocs --old 2.6.3 --new 2.6.4 --fetch --out runs/wedocs
```

The diff engine is closed source, so you can't run this command yourself.

## Two earlier fixes from tracing: engine speed and prompt caching

- **Speed.** Across our 23-update test set, one engine stage took 96% of the run time. Profiling the slowest update, askany 2.1.1 to 2.2.0, showed why: 21 million calls to one helper, which built its regex pattern again each time. A seven-line fix took the whole set from 66.5 s to 9.9 s (spans saved locally). In Sentry, askany alone went from 9.16 s to 3.86 s.
- **Cost.** 94% of tokens were input, mostly the same dialogue sent again on every call. Prompt caching cut the cost of 12 reviews from $0.47 to $0.30. A later build brought that to about $0.24, and to $0.15 on a repeat with a warm cache. That build changed the caching and used a shorter prompt mode at the same time, so I can't say how much each one saved. One correction: the $0.24 run was sent to Sentry with too low a price, so its traces show $0.08. Its token counts work out to about $0.24.

| Run | Sentry environment | Traces | Started |
|---|---|---|---|
| Engine speed fix, one update | engine-before, engine-after | fb9f7d22, 6211de09 | Dec 20, 2:16 and 2:12 PM |
| No caching | demo-a | 1039b9d0, 7aa334fa, 60e787d7 | Dec 20, 2:03 PM |
| Caching | demo-b | df4f7696, 7bfe9af3, 8090b177 | Dec 20, 2:25 PM |
| Later build | demo-c | 848656cf, 1760aef1, b65b0afe | Dec 20, 8:40 PM |
| Later build, repeat | demo-c | a41db371, 2ec85027, b0850c71 | Dec 20, 8:43 PM |

For the engine speed fix, the "after" run was recorded first.
