# Verification

From the repository root, run:

```sh
python3 -B -m unittest discover -s tests -v
python3 -B .github/scripts/validate_repo.py
```

Each skill has an installed Claude Code prompt, an exact expected CLI result, and eval cases for offline checking. The [tree audit run record](mece-tree-audit/runs.md) and [storyline run record](pyramid-storyline/runs.md) link the raw observed answers.
