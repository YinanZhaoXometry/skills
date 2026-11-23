---
name: nz-dev-workflow
description: Operating loop of the solo-owner + AI-agent dev workflow — epic lifecycle (claim → grill → tickets → worktree → build → merge → distill), cross-session claim rules for parallel agent sessions on one repo, worktree discipline, one-command gates with anti-drift patterns, and incident distillation into rules. ONLY for repos already onboarded via nz-setup-dev-workflow (docs/agents/workflow.md exists in the repo). Do NOT trigger in repos that haven't been onboarded — use nz-setup-dev-workflow there instead. Not for routine small fixes inside an already-running epic.
---

# Solo-Dev Agent Workflow — operating loop

For repos where one owner and many AI agent sessions build together,
coordinated by committed docs. The artifacts were landed by
`nz-setup-dev-workflow`; this skill runs the day-to-day loop on top of them.

Meta-rule behind everything here:

> **Mechanize over memorize.** A rule that CAN be checked by code must become
> a gate (diff step, CI check, test floor). Prose is only for what code can't see.

## Precondition (run first)

Check that `docs/agents/workflow.md` exists in this repo. If it does NOT, stop
immediately: this repo is not onboarded — tell the user to run
`nz-setup-dev-workflow` first, and do nothing else.

## Precedence

The repo's committed docs (`AGENTS.md`, `docs/agents/*`, ADRs, glossary) are
the authority for THAT repo. This skill is the portable distillation. Where
they disagree, the repo wins in that repo — and the disagreement is itself a
signal to fold the lesson back into this skill (see distillation).

Artifacts are written to their DECLARED HOMES. The repo's AGENTS.md layout
plus its workflow.md artifact→home map name them — the standard homes are
`docs/product/brief-{name}/` (briefs), `docs/design/` (UX docs),
`docs/architecture/` (spine, stable decision IDs), `docs/adr/` (ADRs),
root `GLOSSARY.md`, `.scratch/` (tickets/epics). An artifact whose home is
not declared gets the declaration landed in AGENTS.md first — no home, no
write.

## The three axioms

1. **Coordination state lives in committed files on `main`.** The board, specs,
   decisions, gotchas — all repo files. Worktrees, branch names, and agent
   memory are advisory layers, never authority. *If it is not committed to
   main, it does not exist.*
2. **Every durable decision carries a stable ID.** `AD-N` (spine), `NNNN-slug`
   (ADR), `B1..Bn` (epic decision tables). Tickets and PRs cite the IDs they
   operate under (`Bound by: AD-17`). If your work contradicts a decision,
   surface it explicitly — never silently override.
3. **Gates are code, and CI mirrors them exactly.** One recipe runs EVERY gate
   for EVERY stack, nonzero exit on any failure; CI runs the same sequence in
   the same order. The sequence lives in three places (recipe, CI job,
   AGENTS.md) — a change to one lands with the other two in the same commit.

## Epic lifecycle

**0 · Greenlight & claim.** Owner states the problem in one or two lines —
quote it verbatim in the epic doc. Before allocating a number: `git pull`,
read the newest board, take the next free number. Create
`.scratch/phase-<N>/epic-<NN>-<slug>/epic.md` (status line: `claimed <date>,
worktree <dir>, branch <name>`) and **commit + push to main in the same
session**. The claim IS the commit.

**1 · Route by scale.** Never run the full chain mechanically:

| Work size | Path |
|---|---|
| Small change, one session | No planning — straight to build, code-review after |
| One clear feature, stable requirements | grill → spec → tickets → build |
| Feature with a UI/UX surface | design doc after the brief |
| Large or unstable requirements | PRD step between brief and UX |
| Project-level (~20+ sessions) | full planning chain + architecture spine |

One spec pipeline per feature — never two over the same artifact.

The NAMED tool per stage (which skill plays brief, UX, spine, grill, build)
is the repo's `docs/agents/workflow.md` ownership table — read it there;
this skill's artifact names stay generic on purpose.

**2 · Grill & decide.** Read the existing spine docs / ADRs / glossary for the
area FIRST. Challenge assumptions into a numbered decision table (B1..Bn:
value + rationale). Output: `spec.md` in the epic dir.

**3 · Slice tickets.** Vertical slices as a **task graph**: one file per
ticket at `issues/NN-<slug>.md`, with `Blocked by:` edges, `Bound by:` decision
IDs, and a checklist of verifiable outcomes. Frontier = open tickets whose
blockers are all done; lowest number first. Never pre-file empty shells.

**4 · Worktree.** Implementation always in a dedicated git worktree beside the
repo — never on the main checkout (reserved for the owner's manual testing and
doc/board commits). One worktree + branch per epic (or per ticket for parallel
lanes). Branch naming: `epic/p<N>-<NN>-<slug>` / `p<N>-<NN>/t<NN>-<slug>`.
Each worktree bootstraps from zero; parallel lanes override ports and service
project names so they never collide with the owner's running stack.

**5 · Build through the frontier.** Fresh-context implementer per ticket
(subagent where available; background for concurrency). TDD. **Sparse context
pointers**: point at spec/tickets/notes/commits by path — never paraphrase
their content into the prompt. Contract ritual: when an interface contract
changes, the committed contract artifact and its generated consumers land in
the SAME change. Conventions that must never break are enforced as gates,
not by asking agents to remember.

**6 · Gate & merge.** Run the full gates recipe. Green → PR → merge to main.
Merge VERIFIED → delete the worktree and branch, local + remote; alive only
for an explicit owner-stated reason. Update ticket `Status: done <date> —
<commits>`, update epic doc + board row, commit to main.

**7 · Distill.** Close every epic by paying lessons forward (below). An
undistilled incident will be re-paid by a future session.

**Default build shape (proven):** one integration branch per spec; each ticket
gets its own worktree off it; a merger merges each finished ticket back; when
the frontier empties, code-review runs on the integration branch and fixes
land in one final fresh implementer; all ticket worktrees cleaned up at the end.

## Cross-session rules (parallel agents on one repo)

Committed repo files on `main` are the only coordination state every session,
tool, and human can see. Hence:

1. **A claim is a commit to main.** Opening a phase/epic, allocating numbers,
   landing specs or board rows ends with commit + push in the SAME session.
2. **Numbers come from the board, not branch names.** `git pull`, read the
   newest board table, THEN take a number. Branch names are labels, not claims.
3. **Precise-path adds on the shared main checkout.** `git add <exact paths>`
   — never `-A` or `.` — because the checkout is shared and a broad add
   publishes whatever uncommitted files other sessions left behind. Foreign
   uncommitted WIP: leave it (or stash → pull → pop the union back); never
   commit, delete, or overwrite it.

## Gates & anti-drift patterns

- **The one recipe.** Every gate, every stack, `set -euo pipefail`, nonzero on
  first failure; in lockstep with CI and AGENTS.md.
- **Contract freshness.** Regenerate the committed contract artifact and
  `git diff --exit-code` it — drift fails loudly at gate time.
- **Golden-vector anti-drift.** Critical pure logic pinned by committed
  fixtures; the gate regenerates from source and diffs. Diff
  stamp-insensitively when fixtures carry advisory metadata — strip it from
  BOTH sides first.
- **Coverage floors.** Enforced in the runner config — a red floor is a red
  run, not an aspiration in a doc.
- **Deterministic e2e.** Self-isolating tests, no live external services (stub
  provider pattern), and the harness ALWAYS restores what it mutated
  (trap/restore on exit).

## Incident distillation (the polishing loop)

Trigger: any incident ≥ ~15 min, any wrong assumption a session had to unwind,
any flaky-red chase, any owner correction. Distill while fresh:

    Symptom → Root cause → The rule → Where the rule lives → How to apply

Homes, in order of preference:
1. **A gate** — if compliance is machine-checkable, write the check, not prose.
2. **AGENTS.md Gotchas** — dated repo facts: symptom → cause → rule.
3. **The repo's `docs/agents/workflow.md`** — process lessons specific to the repo.
4. **This skill** — universal process lessons, so every OTHER onboarded repo
   inherits them too. This is how the workflow itself gets polished.
5. **Agent memory** — tool-specific lessons that belong to neither the repo
   nor the skill.

Dated provenance on every rule (`owner ruling <date>`, `incident <date>`).

## Communication norms

- Fresh context per implementer; background execution for concurrency.
- Sparse pointers over copies: spec path, ticket path, notes path, commit
  range. The reader reads; the prompt doesn't paraphrase.
- Exploration output saved OUTSIDE the repo (shared scratch dir) so
  implementers implement instead of re-explore.
- Review on the integration branch, not per-ticket; fixes in one fresh
  implementer.

## Standing owner rules

Maintain a dated list of standing rulings in the repo's docs (e.g. "decide-all:
agents decide and record assumptions when the owner is silent", wording bans,
naming bans). Every session inherits them from committed files — never from
one agent's memory alone.

## Tooling map (optional, not required)

Artifacts matter more than tools. Proven per stage: BMAD planning skills
(brief/PRD/UX/spine) · grill → to-spec → to-tickets · tdd / implement(-spec) /
code-review · domain-modeling (glossary + ADRs, lazily). The named mapping
for THIS repo is its `docs/agents/workflow.md` ownership table — it wins.

Tools are guests: they land no infra directory of their own (no `_bmad/`-
style scaffolds, no dot-dir kitchens). Planning tools run infra-free —
outputs go straight to the declared homes; tool state (memlogs, editorial
config) is maintained by hand or kept out of the repo.
