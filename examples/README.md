# Synthetic registration pilot

The [source log](registration-log.md) lists all eight cases in the synthetic pilot and documents the classification decision for L03 and L08.

Run the examples from the repository root with Python 3.9 or newer.

```sh
python3 skills/mece-tree-audit/scripts/audit_tree.py examples/draft-tree.json
python3 skills/mece-tree-audit/scripts/audit_tree.py examples/corrected-tree.json --format json > corrected-audit.json
python3 skills/pyramid-storyline/scripts/build_story.py corrected-audit.json examples/storyline.json
```

The [draft audit](draft-audit.md) finds one overlapping case and one unassigned case. The [corrected tree](corrected-tree.json) resolves the assignments and produces the checked-in [audit JSON](corrected-audit.json). The [storyline input](storyline.json) supplies an answer, three ordered arguments, and the source locators. The [storyline report](storyline.md) shows the argument tree with supporting observations and scope.
