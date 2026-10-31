# Runs

One line per test run, newest first. Date, fixture, what happened, the author's verdict. Test runs (`--test <fixture>`) read from `fixtures/` and write only to `<scratchpad>/kit-kill-ai-speak/`.

Fixtures:
- `product-update`: one paragraph announcing a feature, packed with the short-form patterns (cliché opener, "it's not X, it's Y", robotic transitions, telegram fragments, abstract metaphors, polished modifier, self-deflation, "Thoughts?" closer).
- `how-to-guide`: a short how-to with the structural patterns (staged second-person opening, a run of same-shape sentences, a compressed metaphor sentence, over-parallel bullets, stacked parallels at the end).

- YYYY-MM-DD, fixture, what happened in one line, verdict:
- 2026-10-31, how-to-guide, 11 flags covering patterns 1, 2, 4, 5, 6, 7, 8, 9 and 10 plus the three questions; the revision kept every step and claim, broke the four same-shape step sentences into two longer ones, folded the three bullets into one sentence and replaced the closing parallels with one sentence; "buy-in" was caught as business-speak though no pattern names it, verdict:
- 2026-10-31, product-update, 12 flags covering patterns 1, 2, 3, 4 (opener and closer), 5, 10, 11 and 12; the revision cut the modifier, the self-deflation and "Thoughts?", and left a [bracketed placeholder] where "unlock potential" hid a missing concrete benefit, since fixes may not add content; "single source of truth" was caught though PATTERNS.md doesn't list it, and the three questions all failed with nothing to fix without new content, verdict:
