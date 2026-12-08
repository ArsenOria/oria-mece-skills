# Category tree schema

Supply a UTF-8 JSON object with `schema_version` set to `1`, a one-line `scope`, the root `case_ids` list, and a `categories` list. IDs are case-sensitive and use letters, digits, dot, underscore or hyphen. Start each ID with a letter or digit.

A category has a one-line `label`, `case_ids` assigned to that category, and an optional `children` list of categories with the same shape. A missing or empty `children` list marks a leaf. Define one classification criterion per split. At a nested split, the expected cases are the parent category’s in-scope assignments.

| Check | Meaning |
| --- | --- |
| Overlap | Two or more siblings contain the same case ID. |
| Unassigned | The split omits a case in its scope. |
| Outside parent | A child contains a known case assigned outside its inherited scope. |
| Unknown | An assignment uses an ID absent from the root universe. |
| Duplicate assignment or universe | The same ID occurs more than once in one list. |
| Duplicate label | Labels repeat within a sibling group, ignoring case. |

The default output is Markdown. Add `--format json` for the scope, listed IDs, top-level assignments, and findings from every split. Exit status 2 means the input could not be read or has an invalid shape. A valid input with findings still generates a report.

Use the audit to review explicit assignments. Decide with the reviewer whether the case universe fits the question, whether category definitions have conceptual overlap, and whether the assigned category reflects each case. [Barbara Minto on MECE and the Pyramid Principle](https://www.mckinsey.com/alumni/news-and-events/global-news/alumni-news/barbara-minto-mece-i-invented-it-so-i-get-to-say-how-to-pronounce-it)
