# editorial-skills

General-purpose writing skills for AI assistants. Each one is a single prompt in a `SKILL.md`, in the [Agent Skills](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) folder format, so it works with Claude (claude.ai, Claude Code, the API) and can be pasted into any other model as a plain prompt.

None of them depend on a particular voice, product or setup. Give them your text and they work.

## The skills

**Everyday (`edit-`)**: run on any paragraph.

- **[edit-crisp](edit-crisp/SKILL.md)**: makes text crisp. By default it tightens your text and keeps every detail and nuance. Say "rewrite" and it treats what you wrote as direction and rewrites it freely, so it reads natural and direct.
- **[edit-kill-ai-speak](edit-kill-ai-speak/SKILL.md)**: finds the patterns that make text sound machine-written (fake compression, "it's not X, it's Y", stock phrases, em-dash overuse, sentences all the same length and more) and fixes those lines without changing what they say. The full list is in [PATTERNS.md](edit-kill-ai-speak/references/PATTERNS.md).

**Whole-draft passes (also `edit-`)**: heavier passes on a whole draft, for when you're reviewing a piece.

- **[edit-reader-review](edit-reader-review/SKILL.md)**: give it a draft and one line on who it's for. Three readers built from that line (as described, the same reader on a bad day, and a peer somewhere else) read it once and say in plain words where they disagreed, got bored, stopped believing or felt talked down to. On request it then revises the draft against what they said.
- **[edit-point-and-fluff](edit-point-and-fluff/SKILL.md)**: goes section by section, works out what each one is for, and cuts or moves whatever doesn't serve that point: run-ups, restatements, detours, empty sign-offs.

**Creative (`creative-`)**: for stories, not drafts.

- **[creative-logline](creative-logline/SKILL.md)**: writes, reviews, improves and ranks loglines, the one-sentence pitch for a film, show or novel, using the tests from Blake Snyder's *Save the Cat!* (irony, a picture, audience and cost, a title) plus a hero, an opponent and a goal. It says honestly whether the line would sell the story cold, and whether the story sells on its premise or its execution. Worked examples are in [examples.md](creative-logline/references/examples.md).

## Install

**Claude Code:** link the folder into `~/.claude/skills/`. Edits here are live in your next session.

    ln -s "$PWD/edit-crisp" ~/.claude/skills/edit-crisp

**claude.ai (web and mobile):** zip a skill and upload it under Settings > Capabilities > Skills. claude.ai also syncs uploaded skills into Claude Code, as `anthropic-skills:<name>`, so if you've linked a skill too you'll see both; the linked one is always current, and the uploaded one is as of your last upload.

    python scripts/zip_skill.py edit-crisp      # writes dist/edit-crisp.zip

**Claude API:** upload the same zip with `scripts/skill_uploader.py` (needs `ANTHROPIC_API_KEY` in a `.env` here, plus `pip install anthropic python-dotenv`):

    python scripts/skill_uploader.py create --zip dist/edit-crisp.zip --title "Crisp"

**Any other model:** paste the body of `SKILL.md` (everything under the frontmatter) as a system prompt or before your text.

## What's in a skill folder

- `SKILL.md`: the frontmatter (`name`, plus a `description` holding the phrases that trigger it) and the prompt.
- `references/` (optional): longer material the prompt points to.
- `fixtures/`: sample inputs to test the prompt on. Every skill has a test mode (`--test <fixture>`) that runs on one of these.
- `RUNS.md`: one line per test run, with what came out.

The zip script leaves out `fixtures/` and `RUNS.md`, which are only for testing, and checks the frontmatter before it writes anything.
