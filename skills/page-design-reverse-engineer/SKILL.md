---
name: page-design-reverse-engineer
description: Reverse-engineer one specific web page, page type, or page-level component set into a focused AI execution guide and preview files. Use when a user provides a URL and asks to analyze a single page such as a product detail page, product card grid, checkout page, pricing page, landing section, blog article, dashboard screen, search results page, or other isolated page experience, especially when they want `DESIGN.md`, `preview.html`, and `preview-dark.html` for that page rather than an entire site design system.
---

# Page Design Reverse Engineer

## Overview

Create a focused design package for one URL, page type, or page-level component system. This skill is the page-specific counterpart to `$design-md-reverse-engineer`: use it when the user wants product-detail-page style, product cards, checkout layout, landing section style, or another single experience rather than whole-site brand extraction. The output should behave like an AI execution guide with hard constraints, not just a descriptive page recap.

Before writing output, read [references/page-format.md](references/page-format.md). Before finishing, read [references/page-quality-checklist.md](references/page-quality-checklist.md).

## Workflow

### 1. Identify the page target and scope

- Require one target URL. If none is provided, ask for it in one short question.
- Infer the page type from the URL and visible content when possible:
  - product detail page
  - product-card grid / collection page
  - cart or checkout page
  - pricing page
  - blog article
  - dashboard/app screen
  - search/results page
  - landing page section
- If the user names a component focus, such as "商品卡详情页", "PDP", "checkout form", or "pricing cards", prioritize that focus even if other page regions are present.
- Default output folder name to `<site-slug>-<page-type-slug>` in the current workspace unless the user gives a folder.

### 2. Extract page-level evidence

- Start with single-page Dembrandt:

```bash
python C:/Users/toyou/.codex/skills/page-design-reverse-engineer/scripts/run_dembrandt_page.py "<TARGET_URL>" --out "<analysis-folder>"
```

- The helper defaults to `--pages 1` so the output stays page-specific.
- If the page needs variants, optionally run the same helper on one or two related URLs and label them as comparators, not primary evidence.
- If Dembrandt fails or misses states, use browser inspection with Playwright or equivalent tools.
- Gather exact computed values for:
  - page canvas and section backgrounds
  - main page-specific components
  - typography for page title, price, metadata, labels, description, and CTA copy
  - image ratios, gallery behavior, card layout, sticky areas, forms, variant pickers, quantity controls, drawers, summaries, and badges as applicable
  - default, hover, active, focus, selected, disabled, loading, sold-out, error, and empty states when visible or inferable from CSS
  - desktop and mobile behavior, especially around `390px`, `768px`, `990px`, and the site's own breakpoints
- Cross-check critical tokens for title, body, CTA, input, and spacing against CSS or computed styles before presenting them as facts.
- For any derived rule, show the source values used to derive it. Examples:
  - heading/body scale ratio must show both source sizes
  - macro/micro spacing rules must cite the extracted spacing values
- Mark any non-observed rule as `inferred`.

### 3. Write a page-focused `DESIGN.md`

- Use [assets/page-design-template.md](assets/page-design-template.md) as the skeleton.
- Preserve the same 9-section order used by VoltAgent-style design docs:
  1. Visual Theme & Atmosphere
  2. Color Palette & Roles
  3. Typography Rules
  4. Component Stylings
  5. Layout Principles
  6. Depth & Elevation
  7. Do's and Don'ts
  8. Responsive Behavior
  9. Agent Prompt Guide
- In each section, focus on the page or component scope, not the whole website.
- Required embedded constraints inside the 9 sections:
  - `Visual Theme & Atmosphere` must include a `Visual Philosophy` subsection with one high-confidence sentence plus one short supporting paragraph.
  - `Typography Rules` must include the largest heading size, primary body size, computed scale ratio, and explicit line-height tightening vs loosening rules.
  - `Component Stylings` must include button and input guardrails covering border states, radius, focus treatment, and an exclusivity clause stating where the style is allowed and where it must not be reused.
  - `Layout Principles` must include one `Macro Whitespace Rule` and one `Micro Compactness Rule`.
  - `Do's and Don'ts` must include at least 5 strict imperative prohibitions derived from observed evidence.
  - `Agent Prompt Guide` must include 3 to 4 strongly constrained few-shot prompts that are directly usable in Cursor, v0, Codex, or Claude.
- For product detail pages, explicitly cover:
  - gallery and image ratio
  - title, vendor, price, sale price, badge, and reviews
  - variant selector, quantity stepper, stock messaging, add-to-cart / buy-now CTA
  - product description and accordions
  - recommendations / product cards
  - mobile stacking and sticky CTA behavior if present
- For collection/product-card pages, explicitly cover:
  - grid columns and gaps
  - product card image ratio
  - title, price, badges, swatches, quick add, hover image, sold-out state
  - filters, sort controls, pagination/load more
- For checkout/cart pages, explicitly cover:
  - form fields, validation, payment sections, order summary, totals, trust signals, disabled/loading states
- For dashboards, explicitly cover:
  - nav shell, metrics, table/list density, filters, chart/card surfaces, empty/error states

### 4. Build `preview.html` and `preview-dark.html`

- Use [assets/page-preview-template.html](assets/page-preview-template.html) as a starting point.
- Keep previews self-contained.
- The preview should look like a page/component catalog, not a whole landing page.
- Include only the component groups relevant to the requested page type.
- If the source has no dark mode, create a careful dark adaptation and state that in `DESIGN.md`.

### 5. Final response

- Write files to disk first.
- Report the absolute output folder path.
- Summarize the page type, the most important extracted traits, and any values that were inferred rather than directly observed.
- If the user asks for inline contents, provide the three files in separate fenced code blocks after writing them.

## Output rules

- Do not broaden page analysis into a whole-site design system unless the user asks.
- Do not hide global brand tokens if they affect the page, but label them as inherited/global.
- Prefer exact computed values. Mark inferred behavior explicitly.
- Page-specific components should be more detailed than generic site sections.
- Favor prescriptive execution language over loose commentary when writing guardrails and prompts.

## Resources

- [references/page-format.md](references/page-format.md): page-level structure and page-type guidance
- [references/page-quality-checklist.md](references/page-quality-checklist.md): finish checklist
- [assets/page-design-template.md](assets/page-design-template.md): DESIGN.md starter
- [assets/page-preview-template.html](assets/page-preview-template.html): self-contained preview starter
- [scripts/run_dembrandt_page.py](scripts/run_dembrandt_page.py): page-scoped Dembrandt helper

## Example prompts

- `Use $page-design-reverse-engineer to analyze this product detail page: https://example.com/products/widget. Focus on gallery, price block, variant picker, add-to-cart, and mobile layout.`
- `Use $page-design-reverse-engineer on https://example.com/collections/storage and focus on product cards, filters, sort controls, and quick-add states.`
- `用 $page-design-reverse-engineer 分析这个商品详情页：https://example.com/products/xxx，放到 E 盘新建文件夹。`
