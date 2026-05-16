---
name: html-it
description: Produce HTML output instead of markdown for any agent task. Four levels: Static Doc, Visual Artifact, Two-Way Interactive, Throwaway Tool. Based on Thariq Shihipar's "Unreasonable Effectiveness of HTML" framework. Triggers on "/html-it", "html-it", "html this", "render as html".
business-tier: critical
domain: output
portability: client-safe
allowed-tools: Read, Write, Edit, Bash
---

# /html-it. HTML output skill.

**Stop reaching for markdown.** When asked to produce a doc, plan, report, review, design, prototype, dashboard, or editor, render it as HTML instead. Higher information density, easier to read, easier to share, and at levels 3 and 4 it is interactive.

This skill encodes the four levels of HTML output, the patterns that work at each level, and the rules that keep agent-generated HTML from looking AI-slop.

> Framework and use-case taxonomy from Thariq Shihipar of the Anthropic Claude Code team. Original article: https://x.com/trq212/status/2052809885763747935. Examples gallery: https://thariqs.github.io/html-effectiveness/.

## When to reach for HTML over markdown

Markdown stays the default. HTML wins when any of these are true:

- The output is over ~100 lines (markdown stops getting read).
- It needs charts, tables, SVG diagrams, side-by-sides, or spatial layout.
- It needs to be shared (HTML is a link; markdown is an attachment).
- The reader will manipulate it (sliders, toggles, drags, picks).
- It synthesizes data from multiple sources (filesystem, MCPs, git, browser).
- It will exist for one use and then be thrown away.

Markdown stays better for: tiny notes, commit messages, README first-pass, things that need to round-trip through git diffs.

## The four levels

Each level is a strict superset of the last in capability and effort. Most agent output stops at Level 1. The unlock is recognizing when you should be at 3 or 4.

### Level 1: Static Doc

HTML as a better markdown. One-way, read-only. Replaces a long .md file with something readable.

Use cases: specs, research reports, explainers, weekly status, plans, summaries.

Defining moves:

- Headings, sections, intro / TL;DR up top.
- Body text with serif typography (looks like a magazine, not a wiki).
- Pull-quotes, callouts, footnotes.
- Mobile responsive.
- Sticky table of contents for anything over 1500 words.

### Level 2: Visual Artifact

HTML adds visual density. Still read-only. Information that text cannot convey lands here.

Use cases: design systems, slide decks, flowcharts, dashboards (snapshot view), comparison tables, SVG illustrations, before/after pairs.

Defining moves:

- SVG for diagrams (never ASCII art, never PNG when SVG works).
- Tables for any comparison or matrix.
- Spatial layout (grids, side-by-sides, columns).
- Inline charts (SVG bar / line / donut, no charting library).
- Color as data (severity badges, diff annotations, heatmaps).

### Level 3: Two-Way Interactive

HTML the reader can manipulate. Sliders, toggles, drags, inline edits. The export pattern is mandatory: every Level 3 artifact ends with a button that turns the manipulated state back into a prompt or structured output.

Use cases: design tuning, parameter sweeps, A/B option pickers, prompt iteration with live preview, draft review with inline comments.

Defining moves:

- Sliders, toggles, dropdowns, draggable cards.
- Live preview that re-renders on input.
- Export button at the end (`Copy as prompt` / `Copy as JSON` / `Copy as markdown`).
- State stays in the DOM, no backend.

### Level 4: Throwaway Tool

A purpose-built mini-app for one task. Looks like a real product but exists for this one piece of data. Always ends with an export back to Claude.

Use cases: triage boards, feature-flag editors, dataset curation, annotation tools, config editors with validation.

Defining moves:

- Multi-panel layout (toolbar / sidebar / canvas / inspector).
- Domain-specific UI (kanban columns, diff view, editable table).
- Validation inline.
- Keyboard shortcuts.
- Export button is the unlock. Without it the level collapses to a useless toy.
- Throwaway aesthetic. No build step, no framework, single file.

## Default design tokens

Use the warm print-mag palette below as the baseline. Override per brand via `BRAND_COMPANION.md` (see Section 7 of the course).

```css
:root {
  --ivory:  #FAF9F5;   /* background */
  --paper:  #FFFFFF;   /* card surface */
  --slate:  #141413;   /* body text */
  --clay:   #D97757;   /* accent (warm orange) */
  --clay-d: #B85C3E;   /* accent hover */
  --oat:    #E3DACC;   /* underline / subtle dividers */
  --olive:  #788C5D;   /* positive / success */
}
```

```css
--serif: ui-serif, Georgia, "Times New Roman", serif;   /* H1 + display */
--sans:  system-ui, -apple-system, "Segoe UI", sans-serif; /* body */
--mono:  ui-monospace, "SF Mono", Menlo, Consolas;       /* eyebrow + code + meta */
```

Typographic moves that elevate immediately:

- `font-size: clamp(38px, 5.4vw, 62px)` for H1.
- Italic accent on the key word in a serif H1.
- Eyebrow label above titles (small mono, uppercase, 0.08-0.12em letter-spacing, with a 24px accent bar before it).
- `letter-spacing: -0.018em` on display sizes.
- `line-height: 1.06` on display, `1.55` on body.

## Voice

Plain English by default. Lead with the payoff. Short sentences. Concrete nouns. No buzzwords (leverage, optimize, comprehensive, strategic, innovative, synergy). No em-dashes (use periods, commas, colons, parentheses). No apologetic micro-copy.

## Output location

Save to `active/html-it/<YYYY-MM-DD>/<HHMM>-<slug>.html`. Create the date dir if it does not exist. Open the file after writing:

```bash
# macOS
open "active/html-it/<YYYY-MM-DD>/<HHMM>-<slug>.html"

# Linux
xdg-open "active/html-it/<YYYY-MM-DD>/<HHMM>-<slug>.html"
```

Then print the path back to the user as a clickable markdown link.

## Anti-patterns

- Gradients on everything. Pick one accent color, use it sparingly.
- Glassmorphism on docs. Reads as 2022 dribbble, not 2026 magazine.
- Spinners for static content. The page is already loaded.
- "Generated by AI" footers. Nobody wants that.
- AI clip-art icons inserted between every section.

## Level pick announcement

At the top of every response, announce which level you are using and why. Example: `Using html-it Level 2 (Visual Artifact) because the output is a comparison matrix.`

If a brand companion file is loaded (`BRAND_COMPANION.md`), say so on the announcement: `Using html-it Level 2 with [Your Brand] brand companion.`
