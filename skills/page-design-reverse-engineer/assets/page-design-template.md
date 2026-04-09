# {{PAGE_NAME}} Design System (AI Execution Guide)

Source URL: `{{TARGET_URL}}`
Page type: `{{PAGE_TYPE}}`

## 1. Visual Theme & Atmosphere

### Visual Philosophy

State the page's core visual philosophy in one high-confidence sentence. Then add one short supporting paragraph explaining mood, density, posture, and what must be preserved first.

### Signature Page Posture

Name the page-specific patterns that matter most: gallery-first, dense dashboard, editorial rhythm, checkout utility, or another observed posture.

## 2. Color Palette & Roles

Separate inherited/global tokens from page-specific tokens.

| Role | Value | Scope | Usage |
|------|-------|-------|-------|
| `page-background` | `{{PAGE_BACKGROUND}}` | page | Main canvas |
| `page-surface` | `{{PAGE_SURFACE}}` | page | Main page container or product/info panel |
| `text-primary` | `{{TEXT_PRIMARY}}` | inherited | Main text |
| `cta-primary` | `{{CTA_PRIMARY}}` | page | Primary action |
| `border-subtle` | `{{BORDER_SUBTLE}}` | page | Inputs, cards, separators |

## 3. Typography Rules

| Role | Font | Size | Weight | Line Height | Letter Spacing | Usage Notes |
|------|------|------|--------|-------------|----------------|-------------|
| Page Title | `{{FONT_TITLE}}` | `{{SIZE_TITLE}}` | `{{WEIGHT_TITLE}}` | `{{LH_TITLE}}` | `{{TRACK_TITLE}}` | Primary page heading |
| Price / KPI | `{{FONT_PRICE}}` | `{{SIZE_PRICE}}` | `{{WEIGHT_PRICE}}` | `{{LH_PRICE}}` | `{{TRACK_PRICE}}` | Price or main metric |
| Body | `{{FONT_BODY}}` | `{{SIZE_BODY}}` | `{{WEIGHT_BODY}}` | `{{LH_BODY}}` | `{{TRACK_BODY}}` | Description |
| Label | `{{FONT_LABEL}}` | `{{SIZE_LABEL}}` | `{{WEIGHT_LABEL}}` | `{{LH_LABEL}}` | `{{TRACK_LABEL}}` | Form labels, metadata, nav |

### Extreme Contrast Rule

- Largest extracted heading: `{{SIZE_TITLE}}`
- Primary body size: `{{SIZE_BODY}}`
- Scale ratio: `{{SIZE_TITLE}} / {{SIZE_BODY}} = {{TYPE_SCALE_RATIO}}`
- Tighten line height when: `{{TIGHT_LINE_HEIGHT_RULE}}`
- Loosen line height when: `{{LOOSE_LINE_HEIGHT_RULE}}`
- Source evidence for the ratio: `{{TYPE_SCALE_EVIDENCE}}`

## 4. Component Stylings

Document only the page-relevant components in detail. Use hard execution language instead of loose description.

### Primary page component

- Structure:
- Default:
- Hover:
- Active/selected:
- Focus:
- Disabled/loading/error:

### Supporting components

- Structure:
- States:
- Notes:

### Button Guardrails

- Border states:
- Radius:
- Focus treatment:
- Exclusivity clause: reserve this style for `{{BUTTON_ALLOWED_SCOPE}}`; do not reuse it for `{{BUTTON_FORBIDDEN_SCOPE}}`

### Input Guardrails

- Border states:
- Radius:
- Focus treatment:
- Exclusivity clause: reserve this style for `{{INPUT_ALLOWED_SCOPE}}`; do not reuse it for `{{INPUT_FORBIDDEN_SCOPE}}`

## 5. Layout Principles

Document page grid, content widths, sticky zones, media ratios, gutters, spacing scale, and alignment rules.

### Absolute Spacing Rules

- Macro Whitespace Rule: `{{MACRO_WHITESPACE_RULE}}`
- Micro Compactness Rule: `{{MICRO_COMPACTNESS_RULE}}`
- Source spacing evidence: `{{SPACING_EVIDENCE}}`

## 6. Depth & Elevation

Document surfaces, shadows, borders, overlays, drawers, modals, and sticky elements.

## 7. Do's and Don'ts

### Do

- Preserve:
- Prioritize:
- Repeat:

### Don't

- Avoid:
- Do not substitute:
- Do not overgeneralize:

### Strict Don'ts

Write at least 5 imperative prohibitions based on observed page evidence.

1. `{{STRICT_DONT_1}}`
2. `{{STRICT_DONT_2}}`
3. `{{STRICT_DONT_3}}`
4. `{{STRICT_DONT_4}}`
5. `{{STRICT_DONT_5}}`

## 8. Responsive Behavior

| Breakpoint | Page behavior |
|------------|---------------|
| `{{BP_MOBILE}}` | `{{MOBILE_BEHAVIOR}}` |
| `{{BP_TABLET}}` | `{{TABLET_BEHAVIOR}}` |
| `{{BP_DESKTOP}}` | `{{DESKTOP_BEHAVIOR}}` |

## 9. Agent Prompt Guide

### Quick reference

- Page type:
- Primary component:
- Critical color tokens:
- Critical typography:
- Key layout rule:

### Few-shot prompts

1. `{{PROMPT_1}}`
2. `{{PROMPT_2}}`
3. `{{PROMPT_3}}`
4. `{{PROMPT_4_OPTIONAL}}`
