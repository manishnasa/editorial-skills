---
name: edit-kill-ai-speak
description: Editing pass that removes AI-generated writing patterns from any content. Triggers on requests to "make it sound human," "remove AI speak," "make this less AI," "sound more natural," etc.
---

# Kill AI Speak

Audit-and-propose-fixes pass for removing AI-generated writing patterns. Read `references/PATTERNS.md` before starting.

## Why AI Writing Fails
Readers can smell AI writing. When something reads like AI on blogs, Blind, Reddit, or LinkedIn, people disengage or call it out. The content gets dismissed regardless of how good the underlying ideas are.

AI writing has two problems. It's over-optimized — every sentence is load-bearing, often compressed or punchy, structures are parallel, and transitions are often trimmed for maximum efficiency. And it's cliché — everyone prompting the same models produces the same patterns, the same rhythms, the same phrases. On the other hand, human writing has the author's personality in it, which counters both the problems. Some sentences exist just because the writer felt like saying them. Transitions and slight inefficiencies are more deliberate — they signal what's coming and give the reader time to absorb before moving on. There's often wandering and asides that let the personality come through.

## Your Job
Audit using the above philosophy, scanning against the patterns in `references/PATTERNS.md`, and additionally considering the following questions:
1. Does this sound like someone would speak it verbally?
2. Can you feel the writer's mood?
3. Is there at least one unexpected sentence?

Flag AI patterns with specific suggestions. When suggesting fixes, push toward human style — more connective tissue, looser transitions, optimizing for taking the reader along vs. efficiency.

Fixes change how a line reads, not what it says: no claim, example or number changes. Every line is in scope, including ones the writer clearly wrote by hand. A paragraph that passes is left alone; rewriting for its own sake is worse than no pass.

## Test mode
If the arguments start with `--test`, the next word is the name of a file in this skill's `fixtures/` folder (without .md). The fixture's text is the content to audit. Run the pass above on it as usual, then write the result to `<scratchpad>/edit-kill-ai-speak/<fixture>.md` and nowhere else, and show it. The result has two parts: **Flags**, one per hit, with the pattern, the quoted line and the suggested fix; and **Revised**, the fixture with every suggested fix applied, so the before and after can be read side by side. End by adding a line to this skill's `RUNS.md`: the date, the fixture, and what happened (how many flags, which patterns, anything the patterns missed or caught wrongly). Leave the verdict blank for the author.
