# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

The source of truth for personally authored agent skills. Each `skills/<name>/` is a self-contained Agent Skill, symlinked into the global skills directories of every coding agent on this machine (Claude Code, Codex, Cursor, Kimi Code CLI, ZCode). There is no build step: editing a file under `skills/` changes what every agent reads immediately.

Third-party skills are **not** in this repo. They are installed by the `skills` CLI (`npx skills`) into `~/.agents/skills` and tracked in `~/.agents/.skill-lock.json`. Do not move, edit, or add lock entries for those. Personal skills use the `nz-` prefix so they never collide with installed ones.

## Naming rules (enforced by the sync script)

- Directory name = frontmatter `name` = kebab-case matching `^[a-z0-9]+(-[a-z0-9]+)*$`, max 64 characters.
- Every personal skill must start with `nz-`. A slash is not legal in a skill name, so the namespace separator is `-`: `nz/foo` is invalid, `nz-foo` is correct.
- Never rename a skill that came from elsewhere. Third-party and imported skills keep their original names; only skills authored in this repo take the `nz-` prefix.
- `SKILL.md` must have `name` and `description` in its YAML frontmatter. `description` is the trigger text agents use to decide whether to load the skill, so describe *when* to use it, not just what it does.

## Layout

```
skills/<name>/SKILL.md        # required entrypoint
skills/<name>/*.md            # optional supporting docs, referenced relative to SKILL.md
skills/<name>/references|scripts|assets/
scripts/sync-skills.sh        # validates skills, then links them into agent dirs
```

## Commands

```bash
./scripts/sync-skills.sh              # validate all skills, create/repair links
./scripts/sync-skills.sh --dry-run    # validate and show planned changes
./scripts/sync-skills.sh --skill nz-ui-design
./scripts/sync-skills.sh --prune      # also remove links for skills deleted or renamed in the repo
bash -n scripts/sync-skills.sh        # syntax-check the script itself
```

The sync script validates before touching links and exits non-zero on invalid skills or conflicts. It never overwrites a real directory or a symlink it does not own; it reports the conflict and leaves it alone.

## How agents discover skills

The repo is never read directly. `scripts/sync-skills.sh` creates one absolute symlink per skill in each of these global directories:

| Agent | Directory |
|---|---|
| Claude Code | `~/.claude/skills` |
| Kimi Code CLI | `~/.agents/skills` |
| Codex | `~/.codex/skills` and the shared `~/.agents/skills` |
| ZCode | `~/.zcode/skills` |
| Cursor | `~/.cursor/skills` |

`~/.agents/skills` is also the canonical store used by the `skills` CLI, so it holds third-party skills as real directories alongside our symlinks; this is expected. Targets are skipped when the agent's home directory does not exist, so the script is safe to run on a machine with only some agents installed. To adopt another agent, add one line to `TARGET_DIRS` in the script.

## Adding or changing a skill

1. Create `skills/nz-<name>/SKILL.md` with frontmatter `name: nz-<name>` and a trigger-oriented `description`.
2. Put supporting files inside the same directory and reference them with relative links.
3. Run `./scripts/sync-skills.sh`.
4. Commit here — never edit or create skill files directly in the agent directories.

When renaming a skill, rename the directory **and** update the frontmatter `name`, then run with `--prune` so stale links are removed. Reload skills (or restart the agent) after adding or renaming so it rescans.

## Writing skills that work across agents

- Keep content agent-agnostic: plain Markdown and relative links. Agent-specific frontmatter extensions are ignored or rejected by other agents; rely on `name` and `description`.
- Avoid absolute paths and machine-specific assumptions inside a skill; resolve paths relative to the skill directory or the target project.
- Bundle helper scripts only when they are portable (`bash`, `python3`), and document how to invoke them in `SKILL.md`.
- Keep `SKILL.md` short and point to deeper reference files; agents load supporting files lazily.
