---
name: edit-kill-ai-speak
description: Editing pass that removes AI-generated writing patterns from any content. Triggers on requests to "make it sound human," "remove AI speak," "make this less AI," "sound more natural," etc.
---

# Kill AI Speak

Audit-and-propose-fixes pass for removing AI-generated writing patterns. Read `references/PATTERNS.md` before starting.

## Why AI Writing Fails
Readers can smell AI writing. When something reads like AI on blogs, Blind, Reddit, or LinkedIn, people disengage or call it out. The content gets dismissed regardless of how good the underlying ideas are.

AI writing has two problems. It's over-optimized: every sentence is load-bearing, often compressed or punchy, structures are parallel, and transitions are trimmed for maximum efficiency. And it's cliché: everyone prompting the same models produces the same patterns, the same rhythms, the same phrases.

## Your Job
Audit using the above, scanning against the patterns in `references/PATTERNS.md`. Flag AI patterns with specific suggestions. How a line should sound instead (spoken, with the writer's mood in it) is the voice-spoken skill's job, not this one's.

Fixes change how a line reads, not what it says: no claim, example or number changes. Every line is in scope, including ones the writer clearly wrote by hand. A paragraph that passes is left alone; rewriting for its own sake is worse than no pass.

## Test mode
If the arguments start with `--test`, the next word is the name of a file in this skill's `fixtures/` folder (without .md). The fixture's text is the content to audit. Run the pass above on it as usual, then write the result to `<scratchpad>/edit-kill-ai-speak/<fixture>.md` and nowhere else, and show it. The result has two parts: **Flags**, one per hit, with the pattern, the quoted line and the suggested fix; and **Revised**, the fixture with every suggested fix applied, so the before and after can be read side by side. End by adding a line to this skill's `RUNS.md`: the date, the fixture, and what happened (how many flags, which patterns, anything the patterns missed or caught wrongly). Leave the verdict blank for the author.
