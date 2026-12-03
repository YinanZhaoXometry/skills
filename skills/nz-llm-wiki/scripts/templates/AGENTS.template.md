# AGENTS.md — LLM Wiki schema for this vault

This vault is a personal second brain that follows Andrej Karpathy's **LLM Wiki** pattern (http://llm-wiki.md/). The agent reads sources and compiles them into an interlinked wiki. The human curates the sources and asks the questions.

<!-- If the vault already has a conventions file, say so and which one wins: -->
This file **extends `<path/to/existing/CLAUDE.md>`**, which covers naming, assets and general rules. If the two conflict, that file wins, especially on frontmatter.

## Layers

1. **Raw (`raw.*`)**: immutable sources. The agent may create a raw note during ingest but **never edits it afterwards**.
   - `raw.<source>.<year>.<id>`: <one line: what the source is, author, licence/private-copy note>.
   - `raw.article.<slug>`, `raw.paper.<slug>`, `raw.book.<slug>` for one-off sources.
   - Binary files (PDF, images) go in `assets/` (`assets/<source>/` for an archive) and are linked from the raw note.
2. **Wiki (`wiki.*`)**: compiled knowledge, **owned by the agent**.
   - `wiki.index`: catalogue of every wiki page, by category (generated)
   - `wiki.log`: append-only log of every setup, ingest, query filed and lint
   - `wiki.overview`: big-picture synthesis, known contradictions, open questions, next reading
   - `wiki.concept.<category>.<topic>`: ideas (most pages live here)
   - `wiki.people.<name>`: people
   - `wiki.source.<source>.<slug>`: per-source summary
   - `wiki.comparison.<a>-vs-<b>`, `wiki.synthesis.<topic>`
3. **Schema (this file)**: conventions and workflows. Refine it together with the human as the wiki grows.

## Scope

- Only create or edit notes in `raw.*` and `wiki.*`.
- **Never modify, rename or delete notes outside these namespaces** unless the human asks.
- You may *read* any note, and link to existing notes from wiki pages.
- Do not touch `.obsidian/` or git. Backups are handled by <backup mechanism>.

## Naming

- Flat dot-hierarchy, **no folders**. Every note sits at the vault root.
- Segments are kebab-case English, e.g. `wiki.concept.distributed-systems.consensus-raft.md`.
- Concept categories:
  - `<category-1>`
  - `<category-2>`
- Add a new category only when several pages need it, and record it here and in `wiki.index`.
- A parent note (e.g. `wiki.concept.<category>`) acts as the index for its children.

## Frontmatter

```yaml
---
id: <23-char random lowercase alphanumeric>
title: <Title>
desc: '<one line>'
updated: <epoch ms>
created: <epoch ms>
type: concept | entity | source | source-summary | comparison | synthesis | namespace | index | log
sources: [raw.<source>.<slug>, raw.article.other]   # on raw notes: ['<original url>']
---
```

- `type` and `sources` are the only extra fields, used on `raw.*` and `wiki.*` notes only (see the exception in the vault conventions file).
- Bump `updated` on every edit. Never change `id` or `created`.

## Writing conventions

- Link with wikilinks using the full note name: `[[wiki.concept.<category>.<topic>]]`, `[[raw.<source>.<slug>]]`.
- Organise pages **around ideas, not one page per source**. A new source usually updates several existing pages.
- Every claim traces to a source. Cite inline, e.g. `([[raw.<source>.<slug>]])`.
- Keep original-language terms next to translations.
- Keep pages short and scannable. Split a page once it covers more than one idea.
- Mark opinion explicitly ("<author> argues…") instead of stating it as fact.
- Contradictions: `> [!warning] Contradiction — <topic>` on both pages, citing both sources with dates and saying which view wins. Outdated advice: `> [!note] Dated` with what changed since.

## Workflows

### Ingest
Handle one source, or a small batch (≈5–10 related sources), at a time. For a large archive, work one theme per batch; never all at once.
1. Read the source(s). Create the `raw.*` note(s) if they don't exist yet.
2. Briefly discuss key takeaways with the human if they're present.
3. Create or update `wiki.concept.*` / `wiki.people.*` pages and a `wiki.source.*` summary.
4. Add cross-links in both directions.
5. Flag contradictions and dated claims with callouts; don't silently overwrite.
6. Update `wiki.index` and revise `wiki.overview` if the big picture changed.
7. Append a `wiki.log` entry: date, sources, pages created or updated, flags.

### Query
1. Read `wiki.index` first, then relevant wiki pages; go to `raw.*` only for detail.
2. Answer with citations to the pages and raw notes used.
3. If the wiki can't answer, say so and suggest sources to ingest.
4. Offer to file valuable answers as `wiki.comparison.*` / `wiki.synthesis.*`, then update index and log.

### Lint
Report first; fix after the human agrees. Check contradictions, stale claims, orphans, pages missing from the index, broken links, uncited raw notes, missing concept pages, thin categories. Log the run.

## Scaling
Up to a few hundred pages, `wiki.index` plus parent notes suffice. Beyond that, add local search (ripgrep, SQLite FTS or a local embedding index); the notes stay unchanged.
