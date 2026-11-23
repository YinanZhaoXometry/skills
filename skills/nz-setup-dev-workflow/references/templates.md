# Setup templates

## Root AGENTS.md

    # AGENTS.md

    ## What this is
    <product one-paragraph>. Stack: <frontend> + <backend>. Repo shape: <mono?>.
    <One line on what is deliberately NOT here (renamed/removed things).>

    ## Repo layout
    <annotated tree — one line of truth per directory; doubles as the
    artifact→home index: every artifact class names its dir here>

    ## Commands
    <exact invocation forms, including traps — e.g. "never invoke <tool> bare in
    non-interactive shells, use <path>">
    <the all-gates recipe>   # keep in sync with CI + this file's gate list

    ## Architecture
    <per-stack bullets; for each cross-cutting concern the ONE seam>

    ## Conventions
    <must-never-breaks, each with enforcement>

    ## State truth
    <key/var — owner file — semantics; lazy-write rules if any>

    ## Gotchas
    - **<symptom>** (<date>): <root cause>. <imperative rule.>

## docs/agents/workflow.md (compact shape)

    # Workflow
    Ownership split (NAMED stage→tool table) + scale ladder (small → straight
    to build; feature → grill→spec→tickets; UI → design doc; project-level →
    full chain + spine)
    ## Artifact homes     — brief → docs/product/brief-{name}/ · UX →
                             docs/design/ (DESIGN.md + EXPERIENCE.md) ·
                             spine → docs/architecture/ (stable IDs) ·
                             ADR → docs/adr/ · glossary → GLOSSARY.md ·
                             tickets → .scratch/  (defaults; mirrors the
                             AGENTS.md layout; audit adjusts per repo)
    ## Tool conventions   — tools are guests: no tool-owned infra dirs (no
                             `_bmad/`); outputs go to the declared homes
    ## Epic lifecycle      — claim → route → grill → slice → worktree → build
                             → gate&merge → distill (one paragraph each)
    ## Worktree discipline — never on main checkout; naming; merge = delete
    ## Cross-session rules — claim=commit; numbers from the board; precise-path
                             adds on the shared checkout

## docs/agents/issue-tracker.md (compact shape)

    # Issue tracker: local markdown
    Location: .scratch/phase-<N>/epic-<NN>-<slug>/
      spec.md · epic.md · issues/NN-<slug>.md (from 01, never a combined file)
    Status: line near top (triage roles; done = completed)
    Blocked by: line (local ticket numbers; unblocked = all done)
    Comments append under ## Comments
    Frontier: open + unblocked + unclaimed, lowest number first

## docs/agents/triage-labels.md

    needs-triage · needs-info · ready-for-agent · ready-for-human · wontfix
    completed work records Status: done

## docs/agents/domain.md (compact shape)

    Before exploring: read GLOSSARY.md (+ docs/adr/ for the area). Use the
    glossary's terms verbatim; flag ADR conflicts explicitly — never silently
    override. Files absent → proceed silently; they are created lazily.

## roadmap.md (board)

    | # | Epic | Scope | Blocks | Status |
    Statuses: planned → claimed <date> → shipped <date> (PR #N)

## Ticket file

    # NN: <imperative title>
    **What to build:** <outcome, verifiable in one review>
    **Blocked by:** NN, NN
    **Bound by:** AD-N, ADR-NNNN
    **Status:** <role | done <date> — <commits>>
    - [ ] verifiable outcome …

## Gotcha entry

    - **<symptom in one line>** (<date>): <root cause>. <rule, imperative.>
