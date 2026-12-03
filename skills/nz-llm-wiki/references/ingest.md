# Ingesting sources into the wiki

"Ingest" = read a source, then fold what it says into the wiki: a source summary, new or extended concept pages, cross-links, flags, index and log.

## Principles

- **Organise around ideas, not sources.** A new source usually extends several existing concept pages; one page per source is only the summary.
- **Every claim cites a raw note** inline: `... ([[raw.<source>.<slug>]])`. Attribute opinions ("<author> argues…"); don't state them as fact.
- **Keep original-language terms** next to the translation when the corpus is not in English, e.g. "technical debt (技术债)".
- Short, scannable pages; split when a page covers more than one idea.

## Phase A — pilot (with the human)

Do 2–4 batches of 4–7 high-value related sources by hand. Discuss takeaways, agree on categories, page shapes and callout style. Update `AGENTS.md` with what you agree.

## Phase B — full corpus

1. **Classify** every raw note into a theme (one theme per note) and save it as `themes.json` (`{"<slug>": "<theme>"}`). Read titles/leads; mark humour, announcements and misc explicitly rather than forcing them into a topic.
2. **Plan batches** of one theme (or a few small ones) each, ~20–60 sources. Map each theme to a concept category.
3. **Write one batch module per batch** (see `scripts/templates/batch_template.py`):
   - `CONCEPTS`: new concept pages (name, title, desc, type, sources, body), written by you after reading the sources.
   - `POSTS`: per source, its hub pages, 1–4 key points, and an optional dated note. Sources without an entry get an **extractive** summary (lead + outline) that is labelled "not hand-reviewed".
   - `EXTENDS`: sections to append once to existing pages (marker-guarded).
   - `OVERVIEW`, `PEOPLE`: bullets to add to sections of `wiki.overview` / `wiki.people.*`.
   - `FLAGS`: one-line summary of contradictions and dated claims for the log.
4. **Run** `python3 scripts/run_batches.py --vault <vault> --batches-dir <dir> --source <name> b05_topic b06_topic ...`. It is idempotent and records progress in `progress.json`; re-running skips done work.
5. After each run, read the report (created / refused-because-exists / updated), spot-check a few pages in the vault, then continue.
6. **Finalize**: rewrite `wiki.overview` (top cross-cutting insights, known contradictions consolidated, open questions, next reading), then lint.

## Per-batch output

- `wiki.source.<source>.<slug>` for each source: source link, author/date/URL, theme, hub links, key points or extractive gist, dated note, duplicate note.
- New/extended `wiki.concept.<category>.<topic>` pages with citations.
- Two-way links: concept ↔ source summary ↔ raw; related concepts.
- Regenerated category parents (`wiki.concept.<category>`), source parent (`wiki.source.<source>`) and `wiki.index` (one line per page: `- [[page]] — summary`).
- Progress line in `raw.<source>` ("N batches, X of Y sources ingested; resume with ...").
- One `wiki.log` entry: `## YYYY-MM-DD — ingest: <source> batch N (<label>)` + sources, pages created, pages extended, flags, progress.

## Callouts

Contradiction (put on both pages, cite both sides with dates, say which view wins and why, don't overwrite either):

```markdown
> [!warning] Contradiction — <topic>
> - [[raw.<source>.<a>]] (2012) says ...
> - [[raw.<source>.<b>]] (2014, same author) says ...
>
> **Prefer the 2014 view.** <reason / later evidence>.
```

Dated advice (state what has changed since, with versions/years):

```markdown
> [!note] Dated
> - <claim> was true in <year>; since <version/year> <what changed>.
```

Collect them into `wiki.overview` → "Known contradictions". Expect many dated flags in a long-running blog; they are among the most valuable things the wiki adds over raw text.

## Pitfalls seen in practice

- Translated or guest posts: detect them (keywords like "translated from", "guest post" in the first ~1500 chars) and attribute correctly.
- Near-duplicate raw notes: summarise once.
- Generated navigation pages (index, parents) must be fully regenerated, never hand-edited; say so in their body.
- New categories: add them to `AGENTS.md` when a batch introduces one.
- Do not let one giant run do everything: batch, report, continue.
