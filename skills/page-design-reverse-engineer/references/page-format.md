# Page Design Format

Use the VoltAgent-style 9-section structure, but keep every section scoped to the requested page or page component system.

## Required folder contents

- `DESIGN.md`
- `preview.html`
- `preview-dark.html`

## Required DESIGN.md sections

1. `Visual Theme & Atmosphere`
2. `Color Palette & Roles`
3. `Typography Rules`
4. `Component Stylings`
5. `Layout Principles`
6. `Depth & Elevation`
7. `Do's and Don'ts`
8. `Responsive Behavior`
9. `Agent Prompt Guide`

Keep those 9 top-level sections in that order, but embed the stricter execution-guide content inside them rather than replacing the structure.

## Page-specific emphasis

- Product detail page: gallery, purchase box, title, price, variant selector, quantity, stock messaging, CTAs, accordions, related product cards.
- Product card / collection page: grid, image ratio, card metadata, price, badges, hover image, quick-add, filters, sort, pagination.
- Checkout/cart: fields, validation, payment CTA, totals, order summary, trust cues, loading/disabled states.
- Pricing page: plan cards, feature rows, comparison tables, toggle states, CTA hierarchy.
- Blog/article: hero, metadata, content width, inline media, quote/callout styles, related content cards.
- Dashboard/app page: shell, nav, surfaces, table density, filters, empty/error/loading states, metric cards.

## Mandatory embedded rules

- `Visual Theme & Atmosphere` must include a `Visual Philosophy` subsection with one high-confidence sentence plus one short supporting paragraph.
- `Typography Rules` must include the largest heading size, primary body size, computed scale ratio, and explicit line-height tightening vs loosening rules.
- `Layout Principles` must include one `Macro Whitespace Rule` and one `Micro Compactness Rule`.
- `Component Stylings` must include button and input guardrails covering border states, radius, focus treatment, and an exclusivity clause.
- `Do's and Don'ts` must include at least 5 imperative prohibitions grounded in observed page evidence.
- `Agent Prompt Guide` must include 3 to 4 strongly constrained few-shot prompts.

## Evidence rules

- Use exact values from extraction, computed styles, CSS, or screenshots.
- Label any inferred behavior as inferred.
- Separate global inherited tokens from page-specific tokens.
- If a component state is not visible, inspect CSS. If still unavailable, say it was not observed.
- Cross-check critical title/body/CTA/input/spacing tokens against CSS or computed styles before presenting them as facts.
- For any derived rule, cite the source values used to calculate it.
