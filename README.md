<p align="center">
  <a href="https://www.oria.one/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Oria" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Oria - MECE Claude Skills</h1>

<p align="center">Audit a MECE category tree and build a source-linked Pyramid Principle storyline with open-source Claude skills from <a href="https://www.oria.one/">Oria</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-oria-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.oria.one/"><img alt="Oria" src="https://img.shields.io/badge/Oria-1e54cc"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="Claude finds one overlap and one gap in eight synthetic library registration cases. An illustrative Oria slide shows a proposed answer and three supporting arguments."></p>

| Capability | Without <a href="https://www.oria.one/">Oria</a> | With <a href="https://www.oria.one/">Oria</a> |
| --- | :---: | :---: |
| Flag overlapping and unassigned case IDs in a supplied category tree | ✅ | ✅ |
| Build an answer-first storyline with case-level source locators | ✅ | ✅ |
| Preview a designed deck through the Oria connector for Claude or ChatGPT | ❌ | ✅ |
| Export an editable PowerPoint file through the Oria connector | ❌ | ✅ |
| Redesign one slide at a time with the Oria desktop PowerPoint add-in | ❌ | ✅ |

Use the local skills to audit case assignments and organize the reviewed evidence. Use the separately installed Oria connector to design slides from your storyline and export an editable PowerPoint file. [Connect Oria](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt)

**Without the skill.** List the cases in scope, compare sibling assignments against the parent list, and organize the checked evidence under an answer and its supporting arguments.

**Subscription.** The local scripts are free under MIT. Oria Starter is $19 a month with 60 tokens, Professional is $59 with 200 tokens, and Team is $399 with 1,200 shared tokens for up to 50 accounts. Prices exclude VAT. The 7-day Starter and Professional trial requires a payment method.

**Connected source.** The local skills read JSON and generate reports on your machine. Install the Oria connector or PowerPoint add-in separately for slide design.

## Overview

Two offline Claude skills help you make a classification checkable and turn reviewed findings into a presentation storyline. Each includes a Python 3.9+ standard-library script, a synthetic example, and exact-output evals.

- [MECE tree audit](skills/mece-tree-audit/SKILL.md) checks sibling categories for overlap, missing cases, unknown IDs, and duplicate labels or assignments.
- [Pyramid Principle storyline](skills/pyramid-storyline/SKILL.md) groups source observations under ordered arguments and a proposed answer, then reports any gaps or conflicts in the evidence.

Use a defined case universe and give every split one classification criterion. Review that criterion with the people who make the categorization decisions. [Barbara Minto on MECE and the Pyramid Principle](https://www.mckinsey.com/alumni/news-and-events/global-news/alumni-news/barbara-minto-mece-i-invented-it-so-i-get-to-say-how-to-pronounce-it)

## Quick start

### Check a category tree and build the storyline

Run these commands from the repository root with Python 3.9 or newer.

```sh
python3 skills/mece-tree-audit/scripts/audit_tree.py examples/draft-tree.json
python3 skills/mece-tree-audit/scripts/audit_tree.py examples/corrected-tree.json --format json > corrected-audit.json
python3 skills/pyramid-storyline/scripts/build_story.py corrected-audit.json examples/storyline.json
```

The synthetic pilot has eight cases. The draft assigns L03 twice and omits L08. The reviewed assignments have three Eligibility, three Account setup, and two Confirmation cases. The proposed storyline links each observation to its log row. [Draft audit](examples/draft-audit.md) · [Storyline report](examples/storyline.md) · [Source log](examples/registration-log.md)

### Run the installed audit

After installing the plugin, open Claude Code with the [example inputs](examples/README.md) in the working folder.

> Use mece-tree-audit on draft-tree.json. Show the overlap and the missing case.

> Use pyramid-storyline on corrected-audit.json and storyline.json. Show the answer, arguments, and sources.

Review each proposed change before revising the tree or sharing the storyline. [Installed Claude Code run records](tests/README.md)

## Install

### Install from an extracted copy

Download or clone this repository. Add the extracted folder as a marketplace and install the plugin. The two example prompts were verified in Claude Code 2.1.316 using an isolated local plugin load.

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install oria-mece@oria-mece-skills
```

### Install from GitHub

Enter these commands at the Claude Code prompt to install both skills from this repository.

```text
/plugin marketplace add ArsenOria/oria-mece-skills
/plugin install oria-mece@oria-mece-skills
```

**Portable skill package.** For a client that accepts individual skills, zip one folder under `skills/` with the repository's LICENSE and NOTICE. Keep each `SKILL.md`, `scripts/`, and `references/` together. The commands require Python 3.9 or newer.

<details>
<summary>Update the skills</summary>

Refresh the marketplace after downloading changes and rerun the quick start to check that the examples match the installed version.

```sh
claude plugin marketplace update oria-mece-skills
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [MECE tree audit](skills/mece-tree-audit/SKILL.md) | Which cases in this issue tree overlap or lack an assignment? | Scoped Markdown report or reusable JSON audit with named case IDs and split locations. |
| [Pyramid Principle storyline](skills/pyramid-storyline/SKILL.md) | Organize the proposed answer and evidence under these audited categories. | Answer, ordered arguments, source locators, and unresolved evidence gaps in Markdown. |

## What to export

| Task | Report or file |
| --- | --- |
| Audit a classification | [Category tree and case universe (JSON)](examples/draft-tree.json) |
| Use reviewed categories | [Fresh category audit (JSON)](examples/corrected-audit.json) |
| Build a Pyramid Principle storyline | [Question, answer, arguments and evidence (JSON)](examples/storyline.json) |

Keep the case lists and labels aligned with the reviewed classification. Give each observation a case ID and a locator specific enough to find the source again.

## On your own or with <a href="https://www.oria.one/">Oria</a>

**Local files.** Audit the draft locally, fix the assignments and generate a fresh JSON audit. Use it with the supplied arguments and case evidence to build the storyline.

**Oria connector.** Install the official Oria connector in Claude or ChatGPT and share the reviewed storyline and relevant sources. Check the preview and request editable PowerPoint export. To redesign a slide in an existing deck, use the separate desktop PowerPoint add-in. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

### Connect <a href="https://www.oria.one/">Oria</a>

1. Install the official connector for your chat client or install the PowerPoint add-in. [Claude](https://www.oria.one/docs/connect/claude) · [ChatGPT](https://www.oria.one/docs/connect/chatgpt) · [PowerPoint](https://www.oria.one/docs/connect/powerpoint)
2. Sign in with an eligible Oria account. Check the plan and token balance before requesting designs. [Billing and usage](https://www.oria.one/docs/billing/overview)
3. Share the relevant reviewed storyline and sources. Check the preview and request editable PowerPoint export through the connector.

## Trust

The bundled scripts read the named JSON files locally and make no network calls. The registration pilot and evidence are synthetic. Share material you are authorized to send when you use Oria’s hosted workflow. Oria says Starter may retain presentation content for history and reuse. It documents different retention terms for Professional, Team, and Enterprise. [Oria data storage](https://www.oria.one/docs/security/data-storage)

See the [security policy](.github/SECURITY.md).

## Limits

The tree audit covers enumerated case IDs and explicit assignments. Conceptual overlap, universe completeness, and the suitability of individual assignments require review. The storyline organizes the supplied claims and locators. Review source accuracy and how the evidence supports each argument before presenting. [Audit scope](skills/mece-tree-audit/references/tree-schema.md) · [Storyline input](skills/pyramid-storyline/references/story-schema.md)

The Oria PowerPoint web add-in inserts the selected design as a picture. Use a supported Microsoft 365 desktop version to work with editable elements in PowerPoint. The separately installed Claude and ChatGPT connectors can export an editable PowerPoint file. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

## FAQ

<details>
<summary>What does MECE stand for?</summary>

MECE means mutually exclusive and collectively exhaustive. At one split in a category tree, each case should have one category and every case in scope should have an assignment. The scope determines what complete coverage means. [Barbara Minto on MECE](https://www.mckinsey.com/alumni/news-and-events/global-news/alumni-news/barbara-minto-mece-i-invented-it-so-i-get-to-say-how-to-pronounce-it)

</details>

<details>
<summary>How do I audit nested categories?</summary>

Give the parent an explicit list of case IDs and put its subcategories in `children`. The audit checks those siblings against the parent’s in-scope cases and flags assignments outside that scope. [Category tree schema](skills/mece-tree-audit/references/tree-schema.md)

</details>

<details>
<summary>How should I resolve overlapping case assignments?</summary>

Review the source record and the classification criterion. Where the intended split is by primary cause, assign the case using that criterion. In the example, L03 stays in Eligibility because the address check caused the block before account creation. [Synthetic source log](examples/registration-log.md)

</details>

<details>
<summary>How does the Pyramid Principle use MECE categories?</summary>

Lead with the proposed answer, then organize supporting arguments around the reviewed categories. Use an order that suits the decision and cite the source of each observation. Check that the argument grouping and order support the answer. [Barbara Minto on logical grouping and order](https://www.mckinsey.com/alumni/news-and-events/global-news/alumni-news/barbara-minto-mece-i-invented-it-so-i-get-to-say-how-to-pronounce-it)

</details>

<details>
<summary>How can I turn the reviewed storyline into PowerPoint slides?</summary>

Share the question, answer, ordered arguments, and relevant sources through the official Oria connector in Claude or ChatGPT to preview designs and request editable export. The separate desktop PowerPoint add-in can redesign existing slides. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

</details>

## Sponsor <a href="https://www.oria.one/">Oria</a>

Use or share the skills under MIT, or open an issue with synthetic inputs if you find a problem. For hosted slide design and PowerPoint export, see [Oria](https://www.oria.one/).

## Contributing

Include a small synthetic tree or storyline file, the relevant scope and evidence, and the expected and observed behavior. Run the [offline tests](tests/README.md) before opening a pull request.

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://www.oria.one/">Oria</a> repositories

- [Oria Consulting Slides Claude Skills](https://github.com/ArsenOria/oria-consulting-slides-skills) — Review slide structure and action titles after preparing the storyline.
- [Consulting Strategy Problem Solving](https://github.com/aapersh/consulting-strategy-problem-solving) — Explore related methods for structuring strategy problems.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://www.oria.one/">Oria</a> · <a href="https://www.oria.one/docs">Help Center</a></p>
