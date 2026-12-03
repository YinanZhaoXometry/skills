# Adapting to an existing vault

Most users already have a vault with its own rules. The wiki must fit in without disturbing anything.

## Survey checklist

- Conventions files: `CLAUDE.md`, `AGENTS.md`, `README`, possibly one level up (a parent folder may hold the real rules). Note which file wins on conflict.
- Naming: folders, or flat dot-hierarchy (Dendron style, `a.b.c.md` at the vault root)? Kebab-case? Language of slugs?
- Frontmatter: exact fields, id format (e.g. 23-char random lowercase alphanumeric), timestamp format (e.g. epoch ms `updated`/`created`), quoting style.
- Assets: where binaries live (e.g. `assets/`), how they are linked (absolute `/assets/...` or relative).
- Backup: git repo? Obsidian Git plugin settings (`.obsidian/plugins/obsidian-git/data.json`: `autoSaveInterval`, `autoPushInterval`)? When was the last commit on the remote?
- Size: number of notes and assets, so you know what "bulk" means and whether a copy is cheap.

## Namespaces

- Use the vault's own style. In a flat vault use `raw.<source>.<slug>` and `wiki.<kind>.<...>`; in a folder vault use `raw/<source>/` and `wiki/`.
- Keep slugs stable and derived from the source (e.g. `raw.<source>.<year>.<article-id>`), not from titles that may change. Put the human title in `title`.
- Ask the human to choose between options (flat namespaces vs folders vs a separate vault) when it is not obvious; show one example name for each.

## Frontmatter exception

The wiki benefits from two extra fields:

```yaml
type: concept | entity | source | source-summary | comparison | synthesis | namespace | index | log
sources: [raw.<source>.<slug>, ...]   # on wiki notes; on raw notes: the original URL
```

If the vault forbids extra fields, do **not** add them silently. Ask; if approved, append a scoped exception to the governing conventions file, e.g.:

> ## Exception: second brain (raw.* / wiki.*)
> Notes in the `raw.*` and `wiki.*` namespaces (see `AGENTS.md`) may also use `type` (...) and `sources` (...). The no-extra-fields rule still applies to every other namespace.

Then mirror the same rule in the wiki's `AGENTS.md` and state which file wins on conflict.

## Scope rules to write into AGENTS.md

- Only create or edit notes in `raw.*` and `wiki.*`; read anything; link to existing notes freely.
- Never modify, rename or delete notes outside those namespaces unless the human asks.
- Do not touch `.obsidian/` or git.
