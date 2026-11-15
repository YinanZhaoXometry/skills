---
name: nz-ui-ux-redesign
description: Redesign an existing interface without rebuilding it — audit the current UI, set a new visual direction, then fix it to a professional standard. Runs a filtered pipeline of the design skills best suited to reshaping existing work — impeccable, frontend-design, ui-ux-pro-max — and always finishes with unslop. Use when the user wants to redesign, restyle, refresh, modernize, redesign a page/screen/dashboard/component, or fix a UI that looks dated, generic or AI-made, while keeping the existing content, routes and functionality. Not for building a brand-new site from scratch (use nz-ui-ux for that), and not for backend-only work.
---

# Redesign Pipeline

Redesign is reshaping, not rebuilding. Keep the product's content, information architecture, routes, data and functionality; change how it looks, reads and feels. Run the stages **in this order** on the same existing UI, then finish with `unslop`.

This pipeline deliberately drops `design-taste-frontend` from the full `nz-ui-ux` flow. That skill builds new company/landing pages from its own starter system (`starter.html`, dealt palettes and hero layouts); pointed at an existing interface it tends to regenerate instead of reshape. Use `nz-ui-ux` when the job is a new build.

| # | Skill to invoke | Job in a redesign | Exit criteria |
| --- | --- | --- | --- |
| 1 | `impeccable` | Audit the current UI and fix the direction | `PRODUCT.md` + `DESIGN.md`; scored baseline and ranked problems |
| 2 | `frontend-design` | Decide and apply a new point of view | Aesthetic pass with explicit rationale, on the same components |
| 3 | `ui-ux-pro-max` | Close implementation gaps | Accessibility, responsive and interaction-state gaps closed |
| 4 | `unslop` | Final craft pass (mandatory) | No AI tells left; before/after changelog |

## Before the pipeline: freeze the "keep" list

Inventory what must survive the redesign before touching visuals:

- Routes, navigation structure and page count.
- Content, section order and product copy (copy may be tightened in Stage 4, not rewritten wholesale).
- Data flow, API calls, state and component public props.
- Brand assets that are non-negotiable, plus any accessibility or performance constraints.

Write this list down and check every stage against it. If the user actually wants a rebuild or a new information architecture, stop and use `nz-ui-ux` instead.

## Stage 1 — impeccable: audit, then direct

Invoke the `impeccable` skill. It is built for interfaces that already exist, so use it as the entry point.

- Run `/impeccable init` to write `PRODUCT.md`.
- Run `/impeccable critique` and `/impeccable audit` on the current UI. Record the score, the P0–P3 findings and the top five problems in priority order.
- Run `/impeccable document` to capture the current visual system in `DESIGN.md`.
- Choose two or three steering commands that match the diagnosis — for example `quieter`, `bolder`, `typeset`, `layout` or `distill` — instead of restyling everything at once.

Exit with: a ranked problem list, the current design system documented, and a stated redesign direction.

## Stage 2 — frontend-design: the new point of view

Invoke the `frontend-design` skill. Apply it as a design lead reshaping an existing product, not as a generator of a new one.

- Ask what the product's world looks like and which one element should carry the identity; then fix the hero/first screen around that element.
- Re-decide typography: one family or two clearly distinct ones, a deliberate scale, and a hierarchy that reads without decoration.
- Make targeted edits to the existing components. Preserve structure and props; change tokens, spacing, type, color, imagery and layout inside them.
- Record why each change was made and which principle justified it.

Exit with: the same screens, a visibly different and intentional visual system, and a rationale per change.

## Stage 3 — ui-ux-pro-max: implementation gaps

Invoke the `ui-ux-pro-max` skill and consult its data rather than relying on memory.

- Search the style, palette, font-pairing, UX-guideline, icon and stack entries that fit this product — do not take a style wholesale if it fights Stage 2's direction.
- Close accessibility gaps: contrast, focus visibility, keyboard order, labels, reduced motion.
- Close responsive gaps and finish every interactive state: hover, focus, active, disabled, loading, error, empty.
- Verify stack-specific details (React/Vue/Tailwind/etc.) in the existing codebase's idioms.

Exit with: targeted fixes applied to the existing components, each tied to a guideline or pattern.

## Stage 4 — unslop: final craft pass (mandatory)

Invoke the `unslop` skill. Always last; never end a redesign without it.

- Fix in this order: spacing → color → icons → copy → type → layout → details → visuals → motion.
- Remove the AI tells: purple gradients, glows, gradient text, emoji labels, "New ✨" badges, glossy blobs, uppercase tracked labels, pulsing elements, uneven spacing.
- Keep the product's content and section order; make every size, color, word and image deliberate.
- Concentrate richness in one or two memorable content moments, not in the chrome.

Exit with: the redesigned screens, before/after screenshots, and a changelog separating "kept" from "changed".

## Rules

- **Redesign ≠ rebuild.** No framework migration, route renames, data-model changes or wholesale copy rewrites unless the user explicitly asks.
- **Fixed order.** 1 → 2 → 3 → 4. `unslop` is always last.
- **One artifact.** Every stage edits the same existing components; carry the keep list, `PRODUCT.md`, `DESIGN.md` and the changelog forward.
- **Missing skill:** stop that stage, name the missing skill and its install command (see the repo README's 常用 Skill section), then continue only with the user's approval.
- **Scope check:** if the request is a new page or a from-scratch build, hand off to `nz-ui-ux`.
- **Verification:** a real browser check at desktop, tablet and phone widths is required before declaring the redesign done.
