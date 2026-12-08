---
name: pyramid-storyline
description: Build a Pyramid Principle storyline for a presentation or memo from audited MECE categories, ordered arguments, observations, and source locators.
---

# Pyramid Principle storyline

Use this skill when someone wants a clear answer supported by ordered arguments and traceable evidence from a reviewed classification.

Ask for the JSON result of the MECE tree audit, the audience question, the proposed answer, and one argument per relevant top-level category. Use the user's intended argument order. For each supplied observation, keep its case ID and source locator. Never invent an observation or locator.

Follow the [storyline input schema](references/story-schema.md). Run the bundled `scripts/build_story.py` with the JSON audit first and the storyline JSON second, using Python 3.9 or newer. Preserve the output format the user requests. A blocked report calls for a corrected audit. Review any missing or misassigned evidence with the user before treating the storyline as ready.
