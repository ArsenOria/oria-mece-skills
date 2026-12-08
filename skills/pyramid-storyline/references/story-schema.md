# Storyline input schema

Pass the fresh JSON result of the MECE tree audit first. An audit with findings yields a blocked report that lists the unresolved checks. The script rechecks the top-level partition in the JSON handoff.

Pass a second UTF-8 JSON file with `schema_version` set to `1`, a one-line `question`, a one-line `answer`, and an ordered `arguments` list. Each argument has a `category` matching a top-level category label exactly, a one-line `point`, and an `evidence` list. Each evidence item has a `case_id`, a one-line `observation`, and a one-line `locator` or a missing locator. A useful locator names the source and page, section, row, or record.

The output starts with the proposed answer and groups observations under arguments in supplied order. It also names uncited, missing, duplicate, or misassigned evidence and missing arguments. Treat a source locator as a pointer for review. Check that the source supports the observation, each argument follows from its evidence, and the answer follows from the set of arguments. [Barbara Minto on logical grouping and order](https://www.mckinsey.com/alumni/news-and-events/global-news/alumni-news/barbara-minto-mece-i-invented-it-so-i-get-to-say-how-to-pronounce-it)
