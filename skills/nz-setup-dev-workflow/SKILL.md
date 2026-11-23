---
name: nz-setup-dev-workflow
description: Onboard a repo to the solo-owner + AI-agent development workflow (docs-as-coordination) — writes the repo's AGENTS.md, the docs/agents/ process contract, the .scratch markdown board, one-command gates, and the CI mirror, then verifies adoption. Use when the user asks to adopt/port/set up this dev workflow in the current repo, to bootstrap a new repo into it, or to audit/refresh an existing setup against repo drift. The operating loop itself is the separate nz-dev-workflow skill and only becomes active in a repo after this setup has landed.
---

# Setup: onboard a repo to the dev workflow

Adoption lands as **one commit (+push) to main** containing the repo artifacts.
Everything is inventory-driven: write from what the repo IS, never from ideals.
An undated aspiration in AGENTS.md is a bug, not a doc.

## Precondition

If `docs/agents/workflow.md` already exists, this is an **audit run**, not a
fresh setup: diff the repo's reality (commands, layouts, conventions, gotchas)
against the committed docs, land corrections, and skip anything already true.

## 1 · Inventory before writing (read the repo, not assumptions)

- Stacks and entrypoints; package manager + lockfile; pinned runtimes and the
  exact toolchain invocation traps (version-manager shims, container-only
  toolchains, frozen installs)
- Every gate command in its honest form — what actually passes today
- Conventions that must never break (generated code, naming, i18n, state
  keys, styling tokens) and HOW each is currently enforced
- Existing CI; existing docs worth folding in or leaving alone

## 2 · Root AGENTS.md (the repo's brain)

Skeleton (see [templates.md](references/templates.md)) — every section factual
and dated:

    ## What this is   — product one-paragraph + stack + repo shape
    ## Repo layout    — annotated tree, one line of truth per dir
    ## Commands       — exact invocation forms incl. traps; the all-gates
                       recipe; a "keep in sync with CI" note
    ## Architecture   — per-stack bullets; the ONE seam for each concern
                       (auth, data access, AI/provider, state)
    ## Conventions    — the must-never-breaks, each with its enforcement
    ## State truth    — storage keys / env vars: name, owner file, semantics
    ## Gotchas        — dated entries: symptom → cause → rule

Rules of thumb:
- "truth from code, <date>" on anything checkable
- Every artifact class has a DECLARED HOME. Defaults (audit adjusts per
  repo): brief → `docs/product/brief-{name}/`; UX → `docs/design/`
  (`DESIGN.md` + `EXPERIENCE.md`); architecture spine → `docs/architecture/`
  (decisions carry stable IDs); ADR → `docs/adr/` (domain-modeling's, not
  the spine's); glossary → root `GLOSSARY.md`; tickets/epics → `.scratch/`.
  The Repo layout section is the index that names them — an artifact with
  no home gets one declared here before it is first written
- Tools are guests: no tool-owned infra directories (`_bmad/`-style
  scaffolds, no dot-dir kitchens). Run planning tools infra-free — outputs
  land straight in the declared homes; tool state (memlogs, editorial
  config) is maintained by hand or kept out of the repo
- A convention without a stated enforcement (gate / test / review) is cut or
  moved to gates — prose nobody checks is drift waiting to happen
- Nontrivial stacks get their own `AGENTS.md` as their architecture contract

## 3 · docs/agents/ (the process contract, four files)

- `workflow.md` — planning scale ladder; the stage→artifact→tool ownership
  table (which NAMED skills play brief / UX / spine / grill / build in THIS
  repo — never left implicit); the artifact→home map (mirrors the AGENTS.md
  layout); tool run conventions (infra-free, no tool-owned dirs); epic
  lifecycle summary, worktree discipline, cross-session claim rules (from
  nz-dev-workflow's body, adapted to this repo's names; NOT a copy — this
  file is the repo-level authority)
- `issue-tracker.md` — board conventions, frontier definition, and the
  "publish to the tracker" / "fetch ticket" semantics skills rely on
- `triage-labels.md` — the five roles + done, mapped to this repo's strings
- `domain.md` — glossary/ADR reading order + "flag conflicts, never silently
  override"

## 4 · Board scaffold (`.scratch/`)

    .scratch/
      phase-1/
        roadmap.md          ← board table (see templates.md)
        (epic dirs created when epics start — never pre-filed)

## 5 · Orchestrator + gates

One root entrypoint (justfile / Makefile / package scripts). Minimum targets:
`setup · dev · up · spec` (as applicable to the repo's stacks). `spec` runs
EVERY gate, EVERY stack, `set -euo pipefail`, nonzero on first failure. Add
the anti-drift gates the repo can afford today — contract freshness
(regenerate + `git diff --exit-code`) is the cheapest and highest value.

## 6 · CI mirror

Same steps, same order as `spec`. A gate that exists locally but not in CI
gets skipped under pressure; a CI gate not runnable locally trains the team
to push red. Either direction is a bug.

## 7 · Land & verify

- [ ] Fresh-session test: can a new session answer "how do I run everything?"
      from AGENTS.md alone?
- [ ] A ticket can be picked, built in a worktree, and merged by the book
- [ ] `spec` green locally AND in CI on the adoption commit
- [ ] Commit precise paths (`git add <exact files>` — never `-A`), push to main

Report when done: the repo is onboarded; from now on the operating loop
(`nz-dev-workflow`) auto-triggers here — epic kickoff, parallel-session
coordination, and incident retrospectives all route through it.
