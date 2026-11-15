---
name: nz-ui-ux
description: Run an end-to-end UI/UX pipeline by invoking five installed design skills in a fixed order — impeccable, design-taste-frontend, frontend-design, ui-ux-pro-max, then unslop as the mandatory final pass. Use this whenever the user asks to design, build, redesign, restyle, polish, critique or audit any interface (landing page, company site, dashboard, app screen, component, form, onboarding, empty state), or when they say a UI looks generic, templated, "AI-made" or needs to be un-slopped ("设计一个页面", "重做这个界面", "优化 UI", "去 AI 味", "太丑了"). Do not use for backend-only or non-visual tasks.
---

# UI/UX Pipeline

One interface, five skills, one direction. Run the stages **in this order**, carrying the same artifact and context through all of them. Each stage refines what the previous one produced — never restart from scratch or re-litigate a direction that is already working.

| # | Skill to invoke | Job | Exit criteria |
| --- | --- | --- | --- |
| 1 | `impeccable` | Establish context and direction | `PRODUCT.md` written; target screens and constraints agreed |
| 2 | `design-taste-frontend` | Build the interface | Page builds; its browser checker/gate passes |
| 3 | `frontend-design` | Add a distinctive point of view | Aesthetic pass done with explicit rationale |
| 4 | `ui-ux-pro-max` | Design intelligence and stack specifics | Accessibility, responsive and interaction gaps closed |
| 5 | `unslop` | Final craft pass (mandatory) | No AI tells left; final screen + changelog |

## Stage 1 — impeccable: direction and shared context

Invoke the `impeccable` skill. Use it first so every later stage works from the same brief instead of guessing.

- Run `/impeccable init` at the project root; answer only what cannot be inferred. It writes `PRODUCT.md`.
- If there is already a UI, run `/impeccable critique` and `/impeccable audit` to get a scored baseline before changing anything.
- Run `/impeccable shape` when the UX flow is not settled yet, and `/impeccable document` once the visual system exists (`DESIGN.md`).
- Do not start visual work until `PRODUCT.md` exists.

Exit with: product/audience/job, target screens, constraints, and a baseline list of problems.

## Stage 2 — design-taste-frontend: build the interface

Invoke the `design-taste-frontend` skill (taste-skill). This is the build stage.

- Classify the business (`software`, `gaming`, `tech`, `product`, `service`, `place`) and plan the page screen by screen before writing markup.
- Use its dealt palette, font pairing and hero layout from `assets/starter.html` + `assets/system.css` rather than inventing a parallel system.
- Run its browser checker across `1440`, `1024`, `820`, `768` and `390`; fix every FAIL the gate reports (three rounds maximum), then hand over.

Exit with: a working page in the project's stack, checker results attached.

## Stage 3 — frontend-design: a distinct point of view

Invoke the `frontend-design` skill. Treat it as a design-lead review, not a rebuild.

- Pressure-test the hero: is it the most characteristic thing in the subject's world, or the default big-number-and-gradient?
- Check typography: one family or two clearly distinct ones, a deliberate scale, no templated pairing.
- Ask of every screen: could this belong to any product? If yes, change the specific thing that makes it generic.
- Make targeted edits and record why each one was made.

Exit with: the list of changes, each tied to a principle from the skill.

## Stage 4 — ui-ux-pro-max: design intelligence and stack specifics

Invoke the `ui-ux-pro-max` skill and consult its searchable data instead of relying on memory.

- Pull what the current screen actually needs: UI style, palette, font pairing, UX guideline, icon set, chart type, stack-specific implementation.
- Close gaps in accessibility, responsive behavior, interaction states (hover/focus/active/disabled), loading, error and empty states.
- Stay inside the direction from Stages 1–3; do not let the reference library replace the product's own identity.

Exit with: targeted fixes applied, plus the guidelines/patterns that justified them.

## Stage 5 — unslop: final craft pass (mandatory)

Invoke the `unslop` skill. This is always the last stage — never skip it, never end a UI task without it.

- Fix in this order: spacing → color → icons → copy → type → layout → details → visuals → motion.
- Remove the usual tells: purple gradients, glows, gradient text, emoji labels, "New ✨" badges, glossy blobs, uppercase tracked labels, pulsing elements, uneven spacing.
- Keep the product's content and section order. Every size, color, word and image should become deliberate.
- Put the richness into one or two memorable moments of content, not into the chrome.

Exit with: the final screen, a short before/after changelog, and the answer to "could this belong to any product?" being no.

## Rules

- **Fixed order.** 1 → 2 → 3 → 4 → 5. `unslop` is always last.
- **One artifact.** Every stage edits the same page/component set. Carry `PRODUCT.md`, `DESIGN.md` and the running changelog forward.
- **Don't thrash.** If a later stage disagrees with an earlier direction, fix the specific element; only reopen the direction when the user asks.
- **Missing skill:** stop that stage, tell the user which skill is not installed and its install command (see the repo README's 常用 Skill section), then continue only with their approval.
- **Pure review tasks:** still cover stages 1, 3, 4 and 5 (skip building in Stage 2), and still finish with `unslop`.
- **Verification:** a real browser check at desktop, tablet and phone widths is required before declaring the work done.
