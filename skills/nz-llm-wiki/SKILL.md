---
name: nz-llm-wiki
description: Build, extend, query or lint an LLM-maintained wiki ("second brain", Karpathy's LLM Wiki pattern) from a corpus of documents or blog posts inside an Obsidian/markdown vault. Use when the user wants to import a blog, archive, papers or notes as immutable raw sources, ingest them in batches into interlinked concept and source-summary pages, add a schema file (AGENTS.md), index and log, run a wiki lint, or expose the wiki to Obsidian, CLI agents or a RAG app such as Cherry Studio. Triggers - second brain, LLM wiki, ingest this blog/archive into my vault, knowledge base from posts, wiki lint.
---

# LLM Wiki (second brain)

The agent compiles a corpus into an interlinked markdown wiki once, then keeps it current. Queries read the compiled wiki first instead of re-reading raw text every time. Pattern: Andrej Karpathy's LLM Wiki (<http://llm-wiki.md/>).

## The three layers

| Layer | Namespace (flat, example) | Owner | Rule |
|---|---|---|---|
| Raw sources | `raw.<source>.<slug>` | human curates, agent imports | **Immutable** after import. Never edit. |
| Wiki | `wiki.*` | agent | Pages organised around ideas, every claim cited to raw notes |
| Schema | `AGENTS.md` at the vault root (+ a one-line `CLAUDE.md` pointer) | both | Conventions and workflows; refine as the wiki grows |

Wiki page kinds: `wiki.index` (catalogue, read first), `wiki.log` (append-only), `wiki.overview` (big picture, known contradictions, open questions), `wiki.concept.<category>.<topic>` (most pages), `wiki.people.<name>`, `wiki.source.<source>.<slug>` (per-source summary), `wiki.comparison.<a>-vs-<b>`, `wiki.synthesis.<topic>`. A parent note such as `wiki.concept.<category>` lists its children.

## Workflow

0. **Survey the vault before writing anything.** Read the vault's existing conventions file(s) (`CLAUDE.md`, `AGENTS.md`, README) and a few existing notes. Find the naming scheme (folders vs flat dot-names), the frontmatter fields, the assets folder, and how the vault is backed up. See [adapting to an existing vault](references/existing-vault.md).
1. **Scaffold.** Create `AGENTS.md` from [the schema template](scripts/templates/AGENTS.template.md), a `CLAUDE.md` pointer, and the seed notes `raw`, `raw.<source>`, `wiki`, `wiki.index`, `wiki.log`, `wiki.overview`. Log a `setup` entry.
2. **Import raw sources** with [the import guide](references/import.md) and `scripts/import_markdown_archive.py`. Prefer an existing markdown archive over scraping. Keep attribution, rewrite internal links to wikilinks, localise images, fix artifacts, dedupe. Never overwrite.
3. **Ingest in themed batches** with [the ingest guide](references/ingest.md): classify sources into themes, then per batch write concept pages, one source summary per source, cross-links, contradiction/dated callouts, then regenerate the index and category parents, update progress and append one log entry. Start with 2–4 small hand-done batches with the human, then scale with `scripts/run_batches.py`.
4. **Lint** after every few batches and at the end with `scripts/lint_wiki.py`, following [the lint guide](references/lint.md). Report first; fix only after the human agrees.
5. **Query**: read `wiki.index`, then the relevant pages, then raw notes only for detail. Cite pages. Offer to file valuable answers as `wiki.comparison.*` / `wiki.synthesis.*`.
6. **Consumption (optional)**: Obsidian, a CLI agent started in the vault folder, or a RAG app. See [consumption options](references/consumption.md).

## Bundled scripts (python3 / bash, no dependencies)

Run each with `--help` first. Paths are relative to this skill's directory; keep per-corpus work files (themes, batches, progress) outside the vault and outside this skill.

| Script | Purpose |
|---|---|
| `scripts/import_markdown_archive.py` | Archive → `raw.<source>.<year>.<id>` notes: URL-index matching, attribution, wikilinks, assets, never overwrites, `--dry-run` |
| `scripts/fix_cf_email.py` | One-off cleanup of Cloudflare `[email protected]` artifacts, code-aware, `--dry-run` |
| `scripts/run_batches.py` + `scripts/wiki_lib.py` | Idempotent, resumable themed batches: concepts, source summaries, extends, index, category parents, progress, log |
| `scripts/templates/batch_template.py` | Shape of one batch module the agent writes after reading the sources |
| `scripts/templates/AGENTS.template.md` | Schema file to adapt for the vault |
| `scripts/lint_wiki.py` | Report-only lint as JSON |
| `scripts/sync_rag_folders.sh` | Mirror `wiki.*` (and raw prefixes) into folders for a RAG app |

## Non-negotiable safety rules

- **Additive only.** Create and edit notes only in `raw.*` and `wiki.*`. Never rename, move or delete the user's other notes, `.obsidian/`, or git state.
- **Raw is write-once.** Import with exclusive-create (`open(path, 'x')`); refuse to overwrite. Artifact fixes on raw notes are one-off, approved, logged scripts.
- **Respect the vault's frontmatter rules.** If extra fields (e.g. `type`, `sources`) are needed, ask, then add an explicit, scoped exception to the vault's conventions file. Never add fields silently.
- **Back up and rehearse.** Before any bulk write: confirm the vault is committed or copied, run the script with `--dry-run` or against a copy, show counts and samples, then run for real.
- **Do not commit or push the vault yourself** unless asked. Instead, verify the user's backup is actually running (e.g. Obsidian Git auto-push only fires while Obsidian is open; check the remote's last commit date) and tell them if it isn't.
- **Copyright.** Keep the attribution/licence line on every raw note, keep private mirrors private, and say so in `raw.<source>`.
- Long runs: make every step idempotent (create-if-missing, marker-guarded appends, log-header dedupe) and record finished batches in a progress file so a crash can resume.

## Reporting

After each batch or lint, report: sources ingested and remaining, pages created/updated, contradictions and dated claims flagged, lint numbers (broken links, orphans, uncited raw notes, bad frontmatter), and what is extractive or not hand-reviewed. Do not claim hand review of summaries that were generated mechanically.
