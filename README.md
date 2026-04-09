# Site2Prompt
Reverse-engineer any website into an unbreakable Design System Execution Guide for AI coding agents.

## Included skills

### `design-md-reverse-engineer`

Whole-site reverse engineering skill for turning a public website into:

- `DESIGN.md`
- `preview.html`
- `preview-dark.html`

This version is hardened as an AI execution guide. It keeps the VoltAgent-style 9-section structure, but now enforces:

- `Visual Philosophy`
- strict negative guardrails
- heading/body scale-ratio extraction
- macro vs micro spacing rules
- component exclusivity clauses
- stronger few-shot prompts for downstream AI tools

Path: `skills/design-md-reverse-engineer`

### `page-design-reverse-engineer`

Single-page reverse engineering skill for focused analysis of:

- product detail pages
- product-card grids
- pricing pages
- checkout flows
- dashboard screens
- other page-level UI systems

This version follows the same hardened execution-guide approach, but scopes the output to one page or page type.

Path: `skills/page-design-reverse-engineer`

## Notes

- Both skills include Dembrandt helper scripts.
- Both skills separate extracted facts from `inferred` guidance.
- Both skills are optimized for Codex, Cursor, Claude, and similar AI coding/design agents.
