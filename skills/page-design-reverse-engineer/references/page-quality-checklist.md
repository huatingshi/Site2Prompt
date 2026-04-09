# Page Quality Checklist

## Evidence

- The primary URL was analyzed as the main source.
- Single-page extraction was attempted with Dembrandt or a fallback was documented.
- Mobile behavior was checked.
- Component state evidence is included where visible or available from CSS.
- Inferred items are labeled.

## DESIGN.md

- The exact 9-section order is present.
- The page type is named near the top.
- Global tokens are separated from page-specific tokens.
- Page-critical components have detailed measurements and state notes.
- Typography includes the largest heading size, primary body size, and a numerically correct scale ratio.
- Typography includes explicit line-height tightening and loosening rules.
- Layout includes one macro whitespace rule and one micro compactness rule with cited source spacing values.
- Buttons and inputs include border/radius/focus guardrails plus exclusivity clauses.
- The document contains at least 5 strict imperative prohibitions.
- Responsive behavior describes the page's actual stacking/collapse behavior.
- Agent prompts are tailored to the page type, not generic site recreation.
- Agent prompts include 3 to 4 strongly constrained few-shot prompts.
- Inferred items are labeled.

## Preview files

- `preview.html` is self-contained.
- `preview-dark.html` is self-contained.
- The previews demonstrate the selected page type's main component groups.
- The previews avoid broad whole-site catalogs unless necessary for the page.
