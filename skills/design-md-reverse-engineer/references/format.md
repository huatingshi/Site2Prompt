# Format Contract

Mirror the output style of `VoltAgent/awesome-design-md` rather than inventing a custom schema.

## Required folder contents

Each site folder contains exactly:

- `DESIGN.md`
- `preview.html`
- `preview-dark.html`

## Required DESIGN.md structure

Keep the document in this exact top-level order:

1. `Visual Theme & Atmosphere`
2. `Color Palette & Roles`
3. `Typography Rules`
4. `Component Stylings`
5. `Layout Principles`
6. `Depth & Elevation`
7. `Do's and Don'ts`
8. `Responsive Behavior`
9. `Agent Prompt Guide`

## Section expectations

### 1. Visual Theme & Atmosphere

- Describe mood, density, design philosophy, contrast strategy, and signature interaction feel.
- Call out distinguishing motifs such as editorial spacing, terminal aesthetics, glassy depth, blueprint grids, or gradient halos.
- Include a `Visual Philosophy` subsection with one high-confidence summary sentence plus one short supporting paragraph.

### 2. Color Palette & Roles

- Use semantic tokens first, brand swatches second.
- Include exact values and functional roles.
- Mention overlays, gradients, borders, focus colors, and status colors if observed.

### 3. Typography Rules

- Name the primary and mono families.
- Include a full hierarchy table with role, font, size, weight, line-height, letter-spacing, and usage notes.
- Include the largest extracted heading size, the primary body size, and the computed scale ratio.
- State explicit line-height tightening and loosening rules.
- Show the source values used in the ratio calculation.
- Mention OpenType features, tabular numbers, uppercase rules, or tracking patterns when relevant.

### 4. Component Stylings

- Cover the common primitives actually seen on the site.
- Include visual treatments for default, hover, active, focus, and disabled states when they exist.
- Prefer concrete measurements and shadow stacks over vague adjectives.
- Buttons and inputs must include border states, radius, focus treatment, and an exclusivity clause describing where the style may and may not be reused.

### 5. Layout Principles

- Document spacing scale, content widths, grid behavior, section rhythm, and radius scale.
- Explain whitespace philosophy, not just raw numbers.
- Include one `Macro Whitespace Rule` and one `Micro Compactness Rule`.
- Cite the spacing values those rules were derived from.

### 6. Depth & Elevation

- Summarize the surface hierarchy and shadow system.
- Use level-based descriptions when helpful.

### 7. Do's and Don'ts

- Provide guardrails another agent can follow.
- Include anti-patterns that would break the visual identity.
- Include at least 5 strict imperative prohibitions such as `Do not...`, `Never...`, or `Avoid...`.

### 8. Responsive Behavior

- Describe breakpoint logic, collapse strategy, touch targets, and mobile content priorities.
- Mention when layouts switch from multi-column to stacked.

### 9. Agent Prompt Guide

- Include quick-reference tokens and reusable prompts.
- Make the prompts directly useful for page generation and component implementation.
- Include 3 to 4 strongly constrained few-shot prompts that can be pasted directly into another AI tool.

## Tone

- Professional
- Concise
- Semantic
- Implementation-friendly
- AI-agent readable

## Evidence rules

- Prefer extracted values.
- If a value is inferred, say so.
- Never say "exact" unless it came from CSS, computed styles, network assets, or a trustworthy extraction tool.
- Cross-check critical title/body/CTA/input/spacing tokens against CSS or computed styles before presenting them as facts.
- Derived rules must cite the source values they were computed from.
