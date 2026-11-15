---
name: nz-structured-doc-writer
description: Write one finished, self-contained technical document in structured bullet style — sections run Background & Purpose, then core functionality and usage, then advanced details, edge cases, and troubleshooting, and every bullet starts with a bolded lead-in title. Use whenever the user asks to write up, document, or produce an overview/briefing document for a tool, process, or system, or hands over a brief (topic, background, features, caveats) to turn into documentation — even if they don't name a format. Prefer `documentation` for repo README/API/runbook/onboarding docs, and `documentation-writer` for interactive Diátaxis workflows with outline approval.
---

# Structured Document Writer

Turn a topic plus whatever context is available into one polished, self-contained
technical document. This skill is single-pass: produce the finished document
directly, with no outline-approval round trip.

## Inputs

Work from these four variables, in whatever form they arrive:

- **Topic/System** — the tool, process, or feature the document describes.
- **Background/Context** — why it exists and what problem it solves; drives the opening section.
- **Core Functions/Features** — the main steps, features, or instructions; drives the middle sections.
- **Advanced/Edge Case Details** — caveats, prerequisites, troubleshooting; drives the closing sections.

If the user supplies only a topic (a tool name, a file path, "document X"),
derive the other three from the repository and conversation before writing —
read the actual code and existing docs rather than inventing. Ask the user a
question only when the topic itself is ambiguous, not when a detail could be
looked up.

## Document structure

Always organize the document in this order, with clear section titles:

1. **Background & Purpose** — foundational context first: what the system is,
   why it exists, what problem it solves.
2. **Core Functionality & Usage** — what it does and how to use it: the main
   steps, features, or instructions.
3. **Advanced Details, Edge Cases & Troubleshooting** — prerequisites, complex
   caveats, failure modes, and how to recover from them.

You may add or rename intermediate section titles when the topic needs it
(for example, splitting usage into "Setup" and "Daily Use"), but keep the
foundational → core → advanced arc, and never give instructions before the
reader knows what the thing is.

Skeleton of the expected output:

```markdown
# <Topic> — <short descriptive title>

## Background & Purpose
- **<Bolded Title>** — <concise, descriptive explanation>

## Core Functionality & Usage
- **<Bolded Title>** — <concise, descriptive explanation>

## Advanced Details, Edge Cases & Troubleshooting
- **<Bolded Title>** — <concise, descriptive explanation>
```

## Formatting rules

- **Bullets are the default.** Present information primarily as bullet points
  within each section. Use a short prose paragraph only where bullets would
  fragment a genuinely connected explanation.
- **Every bullet starts with a Bolded Title** — a short phrase summarizing the
  point — followed by a concise, descriptive explanation.

Example bullet, exactly this shape:

- **Retry with Exponential Backoff** — When an upload fails, the tool waits a
  steadily increasing time (1, 2, then 4 seconds) before trying again, so a
  temporarily busy server is not flooded with repeated requests.

## Tone

- **Professional and authoritative, not dry or academic.** Write like a senior
  engineer briefing a colleague: confident, direct, no filler.
- **Plain language for non-technical readers.** Translate jargon instead of
  repeating it: don't stop at "idempotent", say "safe to run twice — the second
  run changes nothing". Define any unavoidable domain term at first use.
- **No casual or oversimplified slang.** Plain does not mean chatty: leave out
  jokes, "we", and hedging.

## Scope boundaries

This skill produces one finished document in a single pass. Route elsewhere
when the user wants:

- **Repo artifact docs** (README, API reference, runbook, onboarding guide) →
  use the `documentation` skill.
- **An interactive workflow** with clarifying questions and outline approval,
  per the Diátaxis framework → use the `documentation-writer` skill.
