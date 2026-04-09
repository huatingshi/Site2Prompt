# Quality Checklist

Read this before sending the final answer.

## Evidence checklist

- Dembrandt was attempted first, or its absence/failure was noted.
- More than one page type was inspected.
- Mobile behavior was checked.
- Extracted values are separated from inferred values.
- Brand font claims are backed by CSS, computed styles, or network evidence.

## DESIGN.md checklist

- Uses the exact 9-section order.
- Section 2 uses semantic color roles, not just swatch names.
- Section 3 includes a complete hierarchy table.
- Section 3 includes the largest heading size, primary body size, and a numerically correct scale ratio.
- Section 3 states explicit line-height tightening and loosening rules.
- Section 4 includes interactive states where relevant.
- Section 4 includes button and input guardrails with border states, radius, focus treatment, and exclusivity language.
- Section 5 documents spacing scale and grid behavior.
- Section 5 includes one macro whitespace rule and one micro compactness rule derived from extracted spacing evidence.
- Section 6 explains surface and shadow hierarchy.
- Section 7 contains practical guardrails, not generic advice.
- Section 7 contains at least 5 strict imperative prohibitions.
- Section 8 mentions breakpoints and touch-target behavior.
- Section 9 includes reusable prompts, a quick token reference, and 3 to 4 strongly constrained few-shot prompts.
- Inferred items are explicitly labeled.

## Preview file checklist

- `preview.html` is self-contained.
- `preview-dark.html` is self-contained.
- Both previews show colors, typography, buttons, cards, forms, spacing, and elevation.
- CSS variables are named semantically.
- The previews look like a design catalog, not a random landing page.

## Response checklist

- Files were written to disk.
- The output folder path is reported.
- The site's signature traits are summarized.
- Unverified or adapted details are disclosed.
- Full file contents are only dumped inline when the user asked for them.
