---
name: mece-tree-audit
description: Audit a MECE category tree or issue tree for overlapping case assignments, unassigned cases, unknown case IDs, and duplicate labels within a stated universe.
---

# MECE tree audit

Use this skill when someone supplies a category tree and wants to check whether its listed case assignments overlap or leave gaps.

Identify the universe of cases, the intended scope, and the basis for separating siblings. Ask for the case list if it is missing. For a prose-only tree, explain which boundaries need a human decision before assigning IDs.

Follow the [category tree schema](references/tree-schema.md). Run the bundled `scripts/audit_tree.py` with the supplied JSON path, using Python 3.9 or newer. Return the Markdown report unless the user asks for JSON. For a machine-readable handoff, add `--format json` and preserve the tool output.

Show where each overlap, duplicate, or gap occurs. Keep the scope visible. Ask the user to confirm category changes and rerun the audit before using the corrected categories downstream.
