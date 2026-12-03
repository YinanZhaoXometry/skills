# Using the wiki

## Obsidian (browse)

Open the vault; start at `wiki.index` or `wiki.overview`, follow links, use graph view and backlinks. Raw notes show the original text with attribution.

## CLI agent in the vault folder (ask, keeps the wiki current)

Start Claude Code / Codex / similar **in the vault root**. They read `CLAUDE.md` → `AGENTS.md` and follow the Query workflow (index first, cite pages, offer to file answers). This is the only option that also ingests and lints. Obsidian plugins with chat over the vault (e.g. Copilot for Obsidian, Smart Connections) are a lighter middle ground.

## RAG app (ask, no agent in the loop), e.g. Cherry Studio

- RAG apps chunk files, embed chunks, and retrieve a few chunks per question for a chat model. They usually **copy** imported files and do **not** auto-refresh.
- Mirror only the wiki (and optionally raw) into dedicated folders with `scripts/sync_rag_folders.sh`, add each folder as a separate knowledge base, and re-index after each sync. An optional launchd/cron job can run the sync periodically; re-indexing in the app is still manual.
- Embeddings can be local (a built-in or Ollama embedding model): indexing stays on the machine. The chat model needs a provider (cloud API key or local model); only the retrieved chunks and the question are sent.
- Agent/assistant prompt: "Answer from the Second Brain Wiki knowledge base first; use the raw knowledge base only for quotes or details; cite note names; say when the wiki has no answer." Give the assistant read-only knowledge search, not knowledge management.

### Why the wiki beats raw-only retrieval

- **Cross-document questions**: retrieval returns a few chunks; the answer may be spread over a dozen sources. Concept pages already synthesise them with citations.
- **Precision**: raw posts are long and mixed (code, jokes, digressions); summaries are dense with consistent terms, so chunks match better.
- **Things raw text cannot show**: contradiction and dated-advice callouts stop the model from presenting old advice as current.
- Keep raw too, for quotes and details. If only one knowledge base fits, keep the wiki.

## Scaling

Up to a few hundred pages (≈100 sources / 400K words), `wiki.index` plus category parents are enough; no retrieval system is needed. Beyond that, add local search (ripgrep, SQLite FTS, or a small local embedding index) and search before opening pages. The notes stay unchanged.
