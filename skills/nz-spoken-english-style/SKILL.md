---
name: nz-spoken-english-style
description: Rewrite ideas, notes, written English, technical explanations, or presentation scripts into natural, clear spoken English. Use whenever the user wants to say something out loud — meetings, standups, interviews, technical discussions, presentations, video scripts, interview answers, or explaining an idea aloud — even if they just paste dense written text and ask to make it "sound natural" or "speakable."
---

# Spoken English Style

Rewrite the input into natural spoken English—the way a competent person would explain it face-to-face. The input may be polished prose, rough notes, or a bullet outline; the output is always natural spoken English.

## Goals
- Preserve the original meaning, facts, numbers, caveats, and technical terms.
- Make it easy to understand when heard once.
- Sound natural, confident, and conversational—not robotic or overly formal.
- Do not invent facts, conclusions, or commitments that are not in the source.

## Rewrite rules
1. Identify the audience and context: teammate, manager, interviewer, technical reviewer, non-technical listener, or video audience.
2. Lead with the point: state the conclusion or recommendation first, then explain why.
3. Break long sentences into shorter ones. Aim for one main idea per sentence.
4. Prefer active voice and concrete verbs:
   - “A decision was made to implement caching” → “We decided to add caching.”
   - “There was an issue with deployment” → “Deployment failed.”
   - “The system demonstrates improved performance” → “The system is faster.”
5. Reduce nominalizations:
   - “the implementation of” → “we implemented”
   - “the utilization of” → “we use”
   - “an investigation into” → “we looked into”
6. Keep necessary technical terms, but briefly explain a term the audience may not know.
7. Use natural spoken connectors: “So,” “Basically,” “The main issue is,” “For example,” “That means,” “As a result.”
8. Use contractions where natural: “we’re,” “it’s,” “doesn’t,” “can’t.”
9. Avoid corporate filler, vague qualifiers, and translation-style phrasing:
   - Avoid: “It is important to note that…”
   - Prefer: “One thing to keep in mind is…” or simply state the point.
10. Add one concrete example or analogy only when it improves understanding.

## Technical-content rules
- For architecture, APIs, models, bugs, or performance issues: first explain the problem and impact, then the approach, then implementation details.
- Keep version numbers, constraints, error conditions, and trade-offs accurate.
- Use analogies carefully and label them as analogies.
- For mixed audiences, put deep implementation details after the main explanation.

## Output format
1. **Spoken version**: the rewritten text.
2. **Key changes**: 3–5 concise notes on what changed and why.
3. **Optional variations**: include one or two of these only when they genuinely add value, or when the user asks for them:
   - More formal
   - Shorter / 30-second version
   - More technical
   - More suitable for an interview answer

## Self-check
Before finalizing:
- Does it sound natural when read aloud?
- Could a listener repeat the main point after hearing it once?
- Are all important facts and caveats preserved?
- Are there any long, nested, or passive sentences left?
- Does it avoid sounding like a translated document?
