# Runs

One line per test run, newest first. Date, fixture and mode, what happened, the author's verdict. Test runs (`--test <fixture> [rewrite]`) write only to `<scratchpad>/kit-crisp/`.

Fixtures:
- `rough-paragraph`: a rambling work update with several points, a hedge that matters and an implied ask. Meant for both modes (Testing Case 2): tighten should keep every point and the hedge; rewrite should restructure it.
- `short-phrases`: three one-line phrases doing different jobs (credibility, urgency, rapport), one with an unsourced claim. Mainly for rewrite mode's job-of-each-phrase and placeholder rule.

- YYYY-MM-DD, fixture (mode), what happened in one line, verdict:
- 2026-10-31, Case 2 (#37), a new rough paragraph (vendor migration slipping on SSO review, not a fixture) run through both modes by the orchestrator: tighten kept all eight points (about a week, unexpected SSO findings, the 'overcautious' opinion, legal sign-off, export done and tested, only auth left, two days from identity, 18th vs 11th) in 59 words from 115; rewrite led with the date, split it into three short blocks, turned the help into a direct question and dropped the 'overcautious' aside; both matched Case 2's expected result, verdict:
- 2026-10-31, short-phrases (rewrite), each phrase rewritten for its job: the credibility line became "I've spent [N years] doing [this work], and [one concrete result that proves it]" (unsourced claim turned into placeholders, nothing invented), the urgency line became a direct ask with a [date], the rapport line cut to two short sentences; 28 words from 51, no explanation given, verdict:
- 2026-10-31, rough-paragraph (rewrite), restructured into four short blocks (status, blocker, deadline condition, support note), dropped "probably" in favour of "only if", and added a direct ask to a [Finance contact] placeholder to serve the urgency; 74 words from 144, verdict:
- 2026-10-31, rough-paragraph (tighten), one paragraph, 86 words from 144; kept 70%, behind plan, the annual-plan custom pricing cause, the "probably" hedge, the Wednesday finance sign-off and no reply yet, the expected-not-a-bug invoice note and the duplicate-charge escalation; cut "so basically", "honestly", "just so people are aware", verdict:
