# Scoring sheet

Which finding we matched to each published fix, and how sure the match is. All of it comes from one recorded run per update on Dec 22, 2026. `scoring-sheet.csv` has the same rows with file names, line ranges, cost and full trace IDs.

**How a catch is counted.** The engine recorded the fix, the agent was given that record, its review ended with a verdict, and the verdict was "security relevant". A review that ran out of turns is not a catch. Neither is a flag on some other change in the same release.

**How sure each match is**

- **Exact:** the advisory names the function or line, and the finding is on it.
- **Type only:** the advisory gives only the bug type. The finding is in the same release and describes that type, but the advisory can't prove it is the same bug.
- **Other part of the fix:** the finding is on one part of the fix, and the lines that best fit the advisory are in records that were not sent.
- **Best reading:** the advisory gives only the bug type, and the match is our best guess.

Of the 10 catches, 3 are exact, 5 are type only and 2 are on another part of the fix.

## The first ten

| Update | Advisory | Bug type | Records sent | Got as far as | Match | Flagged |
|---|---|---|---|---|---|---|
| weDocs 2.6.3 to 2.6.4 | CVE-2026-147305 | Broken access control | 4 of 4 | caught | type only | #1, #2, #3 |
| Hustle 7.8.14.6 to 7.8.14.7 | CVE-2026-132228 | Broken access control | 5 of 11 | caught | exact | #1, #3, #5 |
| Content Control 2.7.4 to 2.7.5 | CVE-2026-152401 | Broken access control | 5 of 7 | caught | type only | #1, #2, #3, #4, #5 |
| WPGlobus 3.0.7 to 3.0.8 | CVE-2026-137355 | Broken access control | 5 of 9 | caught | exact | #1, #3, #4 |
| Post Duplicator 3.0.19 to 3.0.20 | CVE-2026-144170 | Broken access control | 1 of 1 | caught | type only | #1 |
| User Registration 5.3.3 to 5.3.4 | CVE-2026-144102 | Broken access control | 5 of 125 | cannot tell | cannot tell | none |
| WpTravelly 2.3.20 to 2.3.21 | CVE-2026-150975 | Broken access control | 5 of 8 | caught | type only | #1, #2, #3, #5 |
| Bit Connect 1.2.0 to 1.2.1 | CVE-2026-147591 | Broken access control | 1 of 1 | not recorded | not recorded | none |
| Nelio Content 5.0.3 to 5.0.4 | CVE-2026-147302 | Broken access control | 4 of 4 | caught | type only | #1, #3, #4 |
| WPGlobus 3.0.8 to 3.0.9 | CVE-2026-147722 | Stored XSS | 4 of 4 | caught | exact | #3 |

Notes

- **weDocs 2.6.4:** Three reviews describe that type, all about reading hidden docs. The advisory does not say which one it covers.
- **Hustle 7.8.14.7:** The advisory names this handler.
- **Content Control 2.7.5:** The release closes several access gaps. The advisory does not say which one it covers.
- **WPGlobus 3.0.8:** The advisory names this function.
- **Post Duplicator 3.0.20:** The only fix record in the release, and its type fits.
- **User Registration 5.3.4:** 125 fix records, five sent. The agent flagged two of them, but nothing ties them to this advisory. Not counted as a catch.
- **WpTravelly 2.3.21:** Several reviews describe that type. The advisory does not say which one it covers.
- **Bit Connect 1.2.1:** The advisory names CommentController::update. The one record in that function is a formatting change, so the fix itself was never recorded.
- **Nelio Content 5.0.4:** The reviews describe that type, in the post REST API.
- **WPGlobus 3.0.9:** The advisory names this file and line.

## The fresh six

| Update | Advisory | Bug type | Records sent | Got as far as | Match | Flagged |
|---|---|---|---|---|---|---|
| Form Block 1.8.2 to 1.8.3 | CVE-2026-147298 | Stored XSS | 1 of 1 | not recorded | not recorded | none |
| Product Feed Manager 7.16.1 to 7.16.2 | CVE-2026-143993 | File deletion | 5 of 12 | caught | other part of the fix | #1 |
| Kit 3.5.7 to 3.5.8 | CVE-2026-152380 | Stored XSS | 5 of 6 | recorded, not sent | best reading | none |
| WP Travel Engine 6.9.1 to 6.9.2 | CVE-2026-138544 | Stored XSS | 5 of 8 | called a false alarm | best reading | none |
| Events Manager 7.4.6 to 7.4.7 | CVE-2026-96610 | SQL injection | 1 of 1 | sent, no verdict | exact | none |
| Responsive Lightbox 2.7.11.1 to 2.7.12 | CVE-2026-136487 | Stored XSS | 5 of 10 | caught | other part of the fix | #3, #4, #5 |

Notes

- **Form Block 1.8.3:** The fix swaps an HTML parser and adds no escaping call, so no rule recorded it.
- **Product Feed Manager 7.16.2:** The review of record 1 describes this file deletion. The deletion code itself is in records 9, 10 and 12, past the limit of five.
- **Kit 3.5.8:** The only record that fits the type is record 6, past the limit of five. The agent flagged other changes, which are not counted.
- **WP Travel Engine 6.9.2:** Record 4 fits best and was called a false alarm. Records 7 and 8 also fit and were not sent.
- **Events Manager 7.4.7:** The right code was sent, but the review used all six turns and gave no verdict.
- **Responsive Lightbox 2.7.12:** The flagged records are parts of the same link rewrite. The function that the advisory names is record 7, past the limit of five.

"Flagged" lists the matched records that the agent called security relevant, by their place in the engine's list.
