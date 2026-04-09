# {{SITE_NAME}} Design System (AI Execution Guide)

## 1. Visual Theme & Atmosphere

### Visual Philosophy

State the site's core visual philosophy in one high-confidence sentence. Then add one short supporting paragraph explaining the atmosphere, contrast posture, density, and what another agent must preserve first.

### Signature Atmosphere

Name the dominant visual cues, interaction posture, and the specific motifs that define the site's feel.

## 2. Color Palette & Roles

### Core semantic roles

| Role | Value | Purpose |
|------|-------|---------|
| `background-base` | `{{BACKGROUND_BASE}}` | Main page canvas |
| `surface-raised` | `{{SURFACE_RAISED}}` | Cards, panels, or modules |
| `text-primary` | `{{TEXT_PRIMARY}}` | Headings and high-emphasis text |
| `text-secondary` | `{{TEXT_SECONDARY}}` | Body copy and supporting text |
| `border-subtle` | `{{BORDER_SUBTLE}}` | Hairlines, outlines, separators |
| `accent-brand` | `{{ACCENT_BRAND}}` | Primary action and brand recognition |
| `focus-ring` | `{{FOCUS_RING}}` | Keyboard focus treatment |

### Expanded palette

Add semantic tokens, exact values, and functional notes for status colors, overlays, gradients, tinted surfaces, and dark-mode surfaces where available.

## 3. Typography Rules

### Font families

- Primary: `{{FONT_PRIMARY}}`
- Monospace: `{{FONT_MONO}}`

### Hierarchy

| Role | Font | Size | Weight | Line Height | Letter Spacing | Usage Notes |
|------|------|------|--------|-------------|----------------|-------------|
| Display Hero | `{{FONT_PRIMARY}}` | `{{SIZE_HERO}}` | `{{WEIGHT_HERO}}` | `{{LH_HERO}}` | `{{TRACK_HERO}}` | Main marketing headline |
| Section Heading | `{{FONT_PRIMARY}}` | `{{SIZE_SECTION}}` | `{{WEIGHT_SECTION}}` | `{{LH_SECTION}}` | `{{TRACK_SECTION}}` | Section titles |
| Body | `{{FONT_PRIMARY}}` | `{{SIZE_BODY}}` | `{{WEIGHT_BODY}}` | `{{LH_BODY}}` | `{{TRACK_BODY}}` | Reading text |
| Caption | `{{FONT_PRIMARY}}` | `{{SIZE_CAPTION}}` | `{{WEIGHT_CAPTION}}` | `{{LH_CAPTION}}` | `{{TRACK_CAPTION}}` | Labels and metadata |
| Code | `{{FONT_MONO}}` | `{{SIZE_CODE}}` | `{{WEIGHT_CODE}}` | `{{LH_CODE}}` | `{{TRACK_CODE}}` | Code and technical labels |

### Extreme Contrast Rule

- Largest extracted heading: `{{SIZE_HERO}}`
- Primary body size: `{{SIZE_BODY}}`
- Scale ratio: `{{SIZE_HERO}} / {{SIZE_BODY}} = {{TYPE_SCALE_RATIO}}`
- Tighten line height when: `{{TIGHT_LINE_HEIGHT_RULE}}`
- Loosen line height when: `{{LOOSE_LINE_HEIGHT_RULE}}`
- Source evidence for the ratio: `{{TYPE_SCALE_EVIDENCE}}`

State any OpenType features, tabular-number rules, uppercase conventions, or size-specific tracking patterns.

## 4. Component Stylings

Document the site's real components and states.

### Buttons

- Default:
- Hover:
- Active:
- Focus:
- Disabled:
- Border states:
- Radius:
- Exclusivity clause: reserve this style for `{{BUTTON_ALLOWED_SCOPE}}`; do not reuse it for `{{BUTTON_FORBIDDEN_SCOPE}}`

### Cards

- Background:
- Border or shadow:
- Radius:
- Hover:

### Inputs

- Default:
- Placeholder:
- Focus:
- Error:
- Disabled:
- Border states:
- Radius:
- Exclusivity clause: reserve this style for `{{INPUT_ALLOWED_SCOPE}}`; do not reuse it for `{{INPUT_FORBIDDEN_SCOPE}}`

### Navigation

- Layout:
- Link treatment:
- Active state:
- Mobile collapse:

Add tables, badges, tabs, dropdowns, or charts if they are characteristic of the site.

## 5. Layout Principles

Document spacing scale, grid system, container widths, section rhythm, radius scale, and whitespace philosophy.

### Absolute Spacing Rules

- Macro Whitespace Rule: `{{MACRO_WHITESPACE_RULE}}`
- Micro Compactness Rule: `{{MICRO_COMPACTNESS_RULE}}`
- Source spacing evidence: `{{SPACING_EVIDENCE}}`

## 6. Depth & Elevation

Describe the surface hierarchy and shadow system. Use explicit shadow stacks and level naming where useful.

## 7. Do's and Don'ts

### Do

- Preserve:
- Emphasize:
- Repeat:

### Don't

- Do not:
- Never:
- Avoid:

### Strict Don'ts

Write at least 5 imperative prohibitions based on observed evidence. Use direct commands, not soft suggestions.

1. `{{STRICT_DONT_1}}`
2. `{{STRICT_DONT_2}}`
3. `{{STRICT_DONT_3}}`
4. `{{STRICT_DONT_4}}`
5. `{{STRICT_DONT_5}}`

## 8. Responsive Behavior

| Breakpoint | Behavior |
|------------|----------|
| `{{BP_SM}}` | `{{SM_BEHAVIOR}}` |
| `{{BP_MD}}` | `{{MD_BEHAVIOR}}` |
| `{{BP_LG}}` | `{{LG_BEHAVIOR}}` |

Include touch targets, mobile navigation strategy, grid collapse rules, and content-priority decisions.

## 9. Agent Prompt Guide

### Quick reference

- Page background:
- Primary text:
- Brand accent:
- Primary shadow:
- Hero typography:

### Few-shot prompts

1. `{{PROMPT_1}}`
2. `{{PROMPT_2}}`
3. `{{PROMPT_3}}`
4. `{{PROMPT_4_OPTIONAL}}`

### Avoid

- Generic SaaS gradients unless the source site really uses them.
- Default system typography if the source site has a distinctive font voice.
- Random card shadows or radii that break the extracted hierarchy.
