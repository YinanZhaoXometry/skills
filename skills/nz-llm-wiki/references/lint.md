# Linting the wiki

Run after every few batches, at the end of a full ingest, and whenever asked. **Report first; fix only after the human agrees.** Log every lint run in `wiki.log`.

## Automated checks (`scripts/lint_wiki.py`)

```bash
python3 scripts/lint_wiki.py --vault <vault> --raw-prefix raw.<source>
```

Outputs JSON:

- `n_broken` / `broken_links`: wikilinks (outside inline code) whose target note doesn't exist.
- `orphans`: wiki pages with no inbound link from another wiki page (`wiki.index` excluded).
- `concept_not_in_index`: concept pages missing from `wiki.index`.
- `raw_uncited` / `n_raw_uncited`: raw notes no wiki page cites. Target: 0 after a full ingest.
- `bad_frontmatter`: wiki pages not starting with a frontmatter block containing the required fields.
- `by_type`, `concept_pages_by_category`: spot thin categories (≤3 pages).
- `contradiction_callouts`, `dated_callouts`: counts and pages.

## Judgement checks (agent)

- Contradictions between pages that are not yet flagged.
- Stale claims superseded by newer sources.
- Concepts mentioned repeatedly without their own page (e.g. a protocol named on five pages).
- Gaps: thin categories and important missing topics; suggest sources to fill them.
- Summaries that are extractive / not hand-reviewed: count them and offer review.

## Log entry shape

```markdown
## YYYY-MM-DD — lint: <scope> (report only, nothing fixed)
- Pages: N wiki notes (by type ...).
- Broken wikilinks: N. Missing from index: N. Orphans: ...
- Raw coverage: N raw notes, N uncited.
- Contradiction callouts: N across N pages; dated callouts: N.
- Thin categories: ...
- Proposed fixes, awaiting approval: ...
```
