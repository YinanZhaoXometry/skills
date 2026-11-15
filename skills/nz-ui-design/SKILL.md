---
name: nz-ui-design
description: Guide UI/UX design implementation. Use when building user interfaces, designing component systems, implementing responsive layouts, creating accessible UIs, or applying design principles to frontend code.
when_to_use: When the user asks about UI design, visual design, layout, styling, responsive design, accessibility, design systems, color schemes, typography, spacing, animations, or component visual patterns.
---

# UI Design Implementation Guide

## Design Principles

### Visual Hierarchy
1. **Size** — Larger elements draw attention first
2. **Color/Contrast** — High contrast = high importance
3. **Position** — Top-left (LTR) gets seen first
4. **Whitespace** — Isolation creates emphasis

### Gestalt Principles in UI
- **Proximity** — Related items close together
- **Similarity** — Consistent styling for similar elements
- **Continuation** — Visual flow guides the eye
- **Closure** — Users complete partial shapes mentally

## Spacing System

### Use a Consistent Scale (4px or 8px base)
```
4px  — Tight (icon padding)
8px  — Small (inline spacing)
12px — Medium (card padding)
16px — Default (section spacing)
24px — Large (section gaps)
32px — XL (page sections)
48px — 2XL (major sections)
64px — 3XL (hero sections)
```

### Spacing Rules
- Related elements: tighter spacing
- Unrelated elements: more whitespace
- Consistent vertical rhythm
- Use CSS custom properties for the scale

## Typography

### Type Scale (modular, ratio ~1.25)
```
xs:   12px / 16px line-height — captions, labels
sm:   14px / 20px — secondary text
base: 16px / 24px — body text
lg:   18px / 28px — lead text
xl:   20px / 28px — subheadings
2xl:  24px / 32px — section headings
3xl:  30px / 36px — page headings
4xl:  36px / 40px — hero text
```

### Typography Rules
- Max 2-3 font families (usually 1 is enough)
- Line height: 1.5-1.75 for body, 1.1-1.3 for headings
- Max line length: 60-75 characters for readability
- Font weight: 400 (body), 500 (emphasis), 600-700 (headings)

## Color System

### Semantic Color Structure
```css
:root {
  /* Base palette */
  --color-primary-50: oklch(97% 0.01 250);
  --color-primary-500: oklch(55% 0.2 250);
  --color-primary-900: oklch(25% 0.15 250);

  /* Semantic tokens */
  --color-bg: var(--color-gray-50);
  --color-surface: white;
  --color-text: var(--color-gray-900);
  --color-text-muted: var(--color-gray-500);
  --color-border: var(--color-gray-200);

  /* Interactive states */
  --color-action: var(--color-primary-500);
  --color-action-hover: var(--color-primary-600);
  --color-action-active: var(--color-primary-700);

  /* Feedback */
  --color-success: oklch(60% 0.18 145);
  --color-warning: oklch(75% 0.15 75);
  --color-error: oklch(55% 0.2 25);
  --color-info: oklch(60% 0.15 240);
}
```

### Color Contrast Requirements (WCAG)
- **Normal text**: 4.5:1 minimum
- **Large text** (18px+ bold or 24px+): 3:1 minimum
- **UI components**: 3:1 against adjacent colors

## Component Patterns

### Button Hierarchy
```
Primary    — High contrast, filled, for main CTAs
Secondary  — Medium contrast, outlined, for secondary actions
Tertiary   — Low contrast, text-only, for links/less important
Ghost      — Transparent bg, hover reveals, for toolbars
Destructive — Red tones, for dangerous actions (with confirmation)
```

### Form Design
- Labels always visible (not just placeholders)
- Inline validation with clear error messages
- Group related fields
- Logical tab order
- Clear primary/secondary actions
- Disable submit while processing

### Card Pattern
```
┌─────────────────────────┐
│ [Image/Media]           │
│                         │
│ Title                   │
│ Description (2-3 lines) │
│                         │
│ [Action] [Action]       │
└─────────────────────────┘
```

### Empty States
- Illustration or icon
- Clear message explaining the empty state
- Call-to-action to resolve it
- Never show a blank screen

## Responsive Design

### Breakpoints (Mobile-first)
```css
/* Mobile: default (< 640px) */
/* Tablet: sm (≥ 640px) */
/* Desktop: md (≥ 768px) */
/* Large: lg (≥ 1024px) */
/* XL: xl (≥ 1280px) */
```

### Responsive Patterns
- **Stack → Grid**: Single column → multi-column
- **Hide → Show**: Collapse navigation, reveal on desktop
- **Full → Contained**: Edge-to-edge mobile → contained desktop
- **Vertical → Horizontal**: Stack vertically on mobile

### Container Queries (Modern Approach)
```css
@container (min-width: 400px) {
  .card { display: grid; grid-template-columns: 200px 1fr; }
}
```

## Animation & Motion

### Timing Functions
```
ease-out   — Entering elements (fast start, slow end)
ease-in    — Exiting elements (slow start, fast end)
ease-in-out — Moving elements
spring     — Playful/bouncy interactions
```

### Duration Guidelines
```
100-150ms — Micro-interactions (hover, toggle)
200-300ms — Small transitions (dropdown, tooltip)
300-500ms — Medium transitions (modal, page)
500ms+    — Large transitions (complex choreography)
```

### Animation Principles
- Purposeful: Guide attention, show relationships
- Fast: Don't make users wait
- Natural: Follow physical world expectations
- Consistent: Same action → same animation

## Accessibility (a11y)

### Must-Have Checklist
- [ ] All images have meaningful `alt` text
- [ ] Interactive elements keyboard-accessible
- [ ] Focus visible on all interactive elements
- [ ] Color is not the only way to convey information
- [ ] Form inputs have associated labels
- [ ] ARIA landmarks for page structure
- [ ] Skip navigation link
- [ ] Sufficient color contrast
- [ ] Text resizable up to 200% without breaking
- [ ] Reduced motion preference respected

### Focus Management
```css
/* Visible focus ring */
:focus-visible {
  outline: 2px solid var(--color-action);
  outline-offset: 2px;
}

/* Respect reduced motion */
@media (prefers-reduced-motion: reduce) {
  * { animation-duration: 0.01ms !important; }
}
```

## Dark Mode Strategy

### Implementation
```css
/* Use CSS custom properties */
:root {
  --bg: white;
  --text: #1a1a1a;
}

@media (prefers-color-scheme: dark) {
  :root {
    --bg: #1a1a1a;
    --text: #e5e5e5;
  }
}
```

### Dark Mode Rules
- Don't use pure black (#000), use dark gray
- Reduce contrast slightly (lighter text, darker bg)
- Desaturate bright colors
- Test with actual dark mode, not just invert

## Design Review Checklist

When reviewing UI implementation:

- [ ] Consistent spacing using the design system scale
- [ ] Typography follows the type scale
- [ ] Colors use semantic tokens, not hardcoded values
- [ ] Interactive states (hover, focus, active, disabled) all handled
- [ ] Responsive at all breakpoints
- [ ] Accessible (keyboard nav, screen reader, contrast)
- [ ] Loading states for async operations
- [ ] Error states with clear messages
- [ ] Empty states with guidance
- [ ] Consistent component patterns across the app
