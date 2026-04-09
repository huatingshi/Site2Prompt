---
name: design-md-reverse-engineer
description: Reverse-engineer any public website into a VoltAgent/awesome-design-md-style AI execution guide. Use when a user shares a website URL and wants a production-ready `DESIGN.md`, `preview.html`, and `preview-dark.html`, or asks to extract a site's colors, typography, spacing, shadows, component states, responsive rules, hard visual constraints, and AI-agent prompt guidance in Stitch-style format.
---

# Design MD Reverse Engineer

## Overview

Create a website-specific design package that matches the structure and quality bar used in `VoltAgent/awesome-design-md`, but write it as an AI execution guide rather than a loose visual summary.

Before writing output, read [references/format.md](references/format.md) for the exact folder shape and 9-section DESIGN.md contract. Before finishing, read [references/quality-checklist.md](references/quality-checklist.md) and make sure the deliverable clears every check.

## Workflow

### 1. Resolve the target and output folder

- Require one public target URL. If the user did not provide one, ask for it in one short question.
- Default the output location to the current workspace unless the user specifies another path.
- Create a new folder named after the site. Use a clean slug:
  - `https://shopify.com` -> `shopify`
  - `https://polaris.shopify.com` -> `shopify-polaris`
  - `https://www.stripe.com` -> `stripe`
- Inside that folder, create exactly:
  - `DESIGN.md`
  - `preview.html`
  - `preview-dark.html`
- Do not add extra files unless the user explicitly asks for them.

### 2. Extract evidence before writing

- Start with Dembrandt. Run:

```bash
python C:/Users/toyou/.codex/skills/design-md-reverse-engineer/scripts/run_dembrandt.py "<TARGET_URL>" --out "<analysis-folder>"
```

- If Dembrandt is unavailable, fails, or misses key details, continue with browser inspection instead of stopping.
- For browser-based analysis, inspect the live site with Playwright or equivalent browser tooling. Gather computed styles rather than visual guesses whenever possible.
- Inspect more than the homepage. Cover at least:
  - the landing or home page
  - one dense content page
  - one product, dashboard, pricing, docs, or checkout page when available
  - one mobile layout around `390px` wide
- Capture exact values for:
  - colors, opacities, gradients, and overlay colors
  - font families, weights, sizes, line-heights, letter-spacing, text transforms
  - spacing, radius, borders, focus rings, and shadows
  - button, card, input, nav, table, badge, and dropdown states
  - layout widths, breakpoints, grid behavior, and touch targets
- Cross-check all critical tokens for title, body, CTA, input, and spacing against CSS or computed styles before presenting them as facts.
- Derived rules must cite their source values. Examples:
  - heading/body scale ratio must show the extracted heading size and body size used in the calculation
  - macro/micro spacing rules must name the extracted spacing values they were derived from
- Never guess a value and present it as extracted. If a detail is visually inferred rather than directly observed, label it as `inferred`.

### 3. Write `DESIGN.md` in the exact 9-section order

- Use [assets/design-template.md](assets/design-template.md) as the skeleton.
- Keep the top-level structure in this order only:
  1. Visual Theme & Atmosphere
  2. Color Palette & Roles
  3. Typography Rules
  4. Component Stylings
  5. Layout Principles
  6. Depth & Elevation
  7. Do's and Don'ts
  8. Responsive Behavior
  9. Agent Prompt Guide
- Write professionally and concisely. Optimize for Codex, Cursor, Claude, and Stitch to read quickly.
- Use semantic token names such as `background-base`, `surface-raised`, `text-primary`, `border-subtle`, `accent-brand`, `focus-ring`, and `shadow-elevated`.
- Include real extracted values in `HEX`, `RGBA`, `HSLA`, pixel, rem, and shadow-stack form where available.
- Section-specific requirements:
  - `Visual Theme & Atmosphere` must include a `Visual Philosophy` subsection with one high-confidence summary sentence plus one short supporting paragraph.
  - `Typography Rules` must include a full hierarchy table with role, family, size, weight, line-height, letter-spacing, and notes. It must also include the largest heading size, the primary body size, the computed scale ratio, and explicit line-height tightening vs loosening rules.
  - `Component Stylings` must describe states: default, hover, active, focus, and disabled when relevant. Buttons and inputs must include border states, radius, focus treatment, and an exclusivity clause such as “reserve this style for X; do not reuse elsewhere.”
  - `Layout Principles` must include one `Macro Whitespace Rule` and one `Micro Compactness Rule`, each derived from extracted spacing evidence.
  - `Do's and Don'ts` must include at least 5 imperative prohibitions derived from observed evidence. Use direct guardrail language such as `Do not...`, `Never...`, or `Avoid...`.
  - `Agent Prompt Guide` must contain 3 to 4 strongly constrained few-shot prompts that can be pasted directly into Cursor, v0, Codex, or Claude.
- The Agent Prompt Guide must be genuinely reusable. Include:
  - a quick token reference
  - prompts for landing pages, dashboards, pricing sections, forms, nav bars, and cards
  - short warnings about what visual traits to avoid

### 4. Build both preview catalogs

- Use [assets/preview-template-light.html](assets/preview-template-light.html) and [assets/preview-template-dark.html](assets/preview-template-dark.html) as starting points.
- Keep both files self-contained HTML. No framework, build step, or local asset dependency is required.
- Each preview must visualize:
  - key colors and semantic roles
  - typography scale
  - buttons and interactive states
  - cards and surfaces
  - form controls
  - spacing scale
  - elevation and shadow samples
- Do not make `preview-dark.html` a simple invert of the light file. Reflect the site's actual dark surfaces and contrast logic when the site offers them. If the site has no dark mode, create a faithful dark adaptation using the same component language and clearly note that it is an adaptation in the DESIGN.md.

### 5. Finalize and respond

- Write the files to disk first.
- In the final response, include:
  - the absolute output folder path
  - a short summary of the site's signature visual traits
  - any important inferred items that could not be directly verified
- If the user asked for inline file contents, return all three files in separate fenced code blocks after writing them.

## Output rules

- Prefer evidence over flourish.
- Match the VoltAgent repository tone: clear, semantic, implementation-friendly, rich enough for another agent to build from, and strict enough to act as an execution guide.
- Do not claim brand fonts or private tokens unless you actually observed them in network, CSS, or computed styles.
- When exact dark-mode tokens do not exist on the source site, keep the preview useful but distinguish extracted facts from adaptation choices.
- Favor prescriptive language over descriptive language when writing guardrails.

## Resources

- [references/format.md](references/format.md): exact deliverable shape and section contract
- [references/quality-checklist.md](references/quality-checklist.md): pre-flight and finish checklist
- [assets/design-template.md](assets/design-template.md): DESIGN.md starter outline
- [assets/preview-template-light.html](assets/preview-template-light.html): light catalog starter
- [assets/preview-template-dark.html](assets/preview-template-dark.html): dark catalog starter
- [scripts/run_dembrandt.py](scripts/run_dembrandt.py): helper to run Dembrandt and capture artifacts

## Example prompts

- `Use $design-md-reverse-engineer to reverse-engineer https://stripe.com into a new folder in the current workspace and return the file contents inline.`
- `Use $design-md-reverse-engineer on https://polaris.shopify.com and create DESIGN.md, preview.html, and preview-dark.html.`
- `Use $design-md-reverse-engineer to analyze https://vercel.com, write the package locally, and summarize the main design tokens without dumping the full files.`
