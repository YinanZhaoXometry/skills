---
name: nz-dev-workflow-setup
description: Manual-only setup skill (/nz-dev-workflow-setup) to initialize BMAD and Matt Pocock skills, configure repo onboarding docs (AGENTS.md, CONTRIBUTING.md, docs/project-structure.md), and set up a phase-based, worktree-isolated, local-issue-tracked development workflow. Invoke ONLY when explicitly called by the user.
disable-model-invocation: true
---

# Dev Workflow Setup

Configure a repository with single-source-of-truth onboarding documentation, BMAD + Matt Pocock tooling, local markdown issue tracking, and phase-based git worktree isolation.

## When to Use

- **Manual trigger only:** Run ONLY when the user explicitly invokes `/nz-dev-workflow-setup` (never auto-trigger).
- Bootstrapping or refreshing repo onboarding docs, BMAD/Matt Pocock configs, local issue tracking, or worktree workflows.

## Part 1: Tooling Init & Path Overrides

Run these initialization steps when setting up a repo from scratch:

1. **Install & initialize BMAD**:

   ```bash
   npx skills add bmad-code-org/BMAD-METHOD/skills/core-tools --skill '*'
   npx skills add bmad-code-org/BMAD-METHOD/skills/method --skill '*'
   ```

   Then run `bmad setup` in the agent. **Override the default output folder:** configure BMAD to write all artifacts directly into `/docs` (`docs/product/`, `docs/design/`, `docs/architecture/`) — never use `_bmad-output/`.

2. **Install & initialize Matt Pocock skills**:

   ```bash
   npx skills@latest add mattpocock/skills
   ```

   Then run `/setup-matt-pocock-skills` in the agent and configure:

   - **Issue tracker:** Local markdown files under `.scratch/` (do NOT use GitHub Issues).
   - **Domain & architecture docs:** `/docs` (`docs/architecture/`, `docs/product/`).

## Part 2: Onboarding Docs (One Canonical Home per Concern)

Keep each concern in one canonical file. Other files hold only a compact summary and a real relative link (never duplicate content or use `.../` shorthand).

| Concern | Canonical Home | Other Files Keep |
| --- | --- | --- |
| Hard constraints, commands, sandboxes | `AGENTS.md` | Compact bullets + link |
| Reading order, env setup, workflow, gotchas | `CONTRIBUTING.md` | Pointer from `README.md` intro |
| Annotated directory map | `docs/project-structure.md` | Short overview list in `README.md` + link |
| Product, UX, and architecture specs | `docs/product/`, `docs/design/`, `docs/architecture/` | Decision ID references in specs/issues |
| Local specs, epics, and issue tracking | `.scratch/phase-<N>-<slug>/` | Status tracked inline in `epic.md` |

### Setup Procedure

1. **Update `AGENTS.md` via targeted edits:** Verify every claim against the actual repo. Preserve unchanged sections and record authorization or review statuses verbatim (never upgrade "review pending" to "passed"). Add a compact pointer to the dev workflow and `docs/project-structure.md`.
2. **Build `CONTRIBUTING.md` as the process path:** Include planning doc reading order -> copy-pasteable env setup with critical warnings -> actual practiced per-session workflow -> honest current state -> code boundary table -> real gotchas -> AI agent collaboration rules.
3. **Create `docs/project-structure.md` as the directory map:** Write an annotated tree with one "owns/rules" line per directory (include `scripts/`, `migrations/`, and load-bearing ignored directories like `.local/`). Place the **drift rule** at the top (and repeat it in `CONTRIBUTING.md`): *Update this map in the same commit that adds or moves a directory.*
4. **Wire cross-links:** Connect `README.md` intro -> `CONTRIBUTING.md`, `README.md` structure -> `docs/project-structure.md`, `CONTRIBUTING.md` boundary table -> `docs/project-structure.md`, and `AGENTS.md` -> canonical docs.

## Part 3: Hybrid Workflow & Phase/Epic Planning

### Ownership & Scale-Based Path

- **BMAD** owns product vision, UX, and architecture spine (saved in `/docs`).
- **Matt Pocock skills** own assumption stress-testing, specs, vertical-slice issues, TDD, and review.

| Scope | Workflow Path |
| --- | --- |
| **Small bug / 1-session fix** | Worktree -> `/diagnose` (if bug) -> `/tdd` -> `/implement` -> `/code-review` -> merge & cleanup |
| **Feature / single Phase** | `bmad-product-brief` -> (`bmad-ux` if UI) -> `bmad-architecture` -> `/grill-with-docs` -> `/to-spec` -> `/to-issues` -> `/tdd` -> `/code-review` |
| **New product / multi-Phase** | Full pipeline including `bmad-prd` before UX and architecture |

### Phase -> Epic -> Local Issue Hierarchy

Manage development in **Phases**. **Epics live under each Phase, and each Phase restarts Epic numbering from 1.** Store all planning and tracking locally in `.scratch/` (no GitHub Issues):

```text
.scratch/
└── phase-1-<slug>/
    ├── epic-1-<slug>/
    │   ├── spec.md                     # Complete user stories & technical spec
    │   ├── epic.md                     # Slice table, parallel groups & status overview
    │   └── issues/
    │       ├── 01-domain-core.md       # Status tracked inline (e.g., ✅ done / ⬜ todo)
    │       └── 02-local-store.md
    └── epic-2-<slug>/                  # Next epic in Phase 1
```

- **Parallel Planning Rule:** When planning a Phase, check module boundaries in `docs/architecture/ARCHITECTURE-SPINE.md`. Explicitly mark independent Epics or vertical-slice Issues in `epic.md` as **parallelizable** when code boundaries do not conflict, and serialize dependent slices.

## Part 4: Git Worktree Lifecycle (Phases & Bugfixes)

Never implement directly on `main`. Every **Phase** and every **bugfix** must run in a standalone `git worktree`:

1. **Create worktree before coding:**
   - For a Phase: `git worktree add ../<repo>-phase-<N> -b phase/<N>-<slug>`
   - For a bugfix: `git worktree add ../<repo>-fix-<slug> -b fix/<slug>`
   - *(Optional parallel tracks)*: If executing independent Epics/Issues in parallel within a Phase, branch/worktree off `phase/<N>-<slug>` and merge back into the Phase branch first.
2. **Implement & review:** Run `/tdd` -> `/implement` -> `/code-review` inside the worktree.
3. **Merge & remove worktree:** After merging into `main`, immediately clean up:

   ```bash
   git worktree remove ../<repo>-phase-<N>
   git branch -d phase/<N>-<slug>
   ```

### Repo Instruction Snippet

Add this directive to `AGENTS.md` (and `CONTRIBUTING.md` under AI agent rules):

> Store all BMAD outputs in `/docs` (`docs/product/`, `docs/design/`, `docs/architecture/`) — never `_bmad-output/`. Track specs, epics, and issues locally under `.scratch/phase-<N>-<slug>/epic-<M>-<slug>/` (no GitHub Issues), restarting Epic numbering at 1 per Phase and parallelizing independent slices when architecture boundaries allow. Develop every Phase and every bugfix in a standalone `git worktree`, then remove the worktree and branch after merging to `main`.

## Gotchas

- **No `_bmad-output/` or GitHub Issues:** Keep all design docs in `/docs` and all execution tickets in local `.scratch/` markdown files.
- **Avoid workflow duplication:** Do not run both `bmad-prd` / `bmad-create-epics-and-stories` and Matt's `/to-spec` / `/to-issues` for the same scope unless explicitly syncing artifacts.
- **Preserve decision IDs:** Carry architecture decision IDs from `docs/architecture/` into local `spec.md` and `issues/` files.
- **Always clean up worktrees:** Never leave stale worktrees around once a Phase or bugfix is merged into `main`.
