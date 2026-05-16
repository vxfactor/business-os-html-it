# Brand Companion to /html-it

Template companion to `SKILL.md`. Read this **after** `SKILL.md` whenever `/html-it` fires. Survives upstream `git pull` because it is an additive file, not an edit.

Fill the placeholders below with values from your own `BRAND.md` (Section 7 of the course). Once filled, every `/html-it` render in this workspace will use your brand palette and fonts by default.

## When this applies

Default ON for every `/html-it` invocation in this workspace.

Skip only when the user explicitly asks for the stock palette (`use vanilla html-it`, `stock palette`, `throwaway scratch`). Then fall back to `SKILL.md`'s built-in tokens.

## Palette overrides

Replace the `--ivory / --paper / --slate / --clay / --olive` block from `SKILL.md` with these (fill from your `BRAND.md`):

```css
:root {
  --background:      #______;   /* background (was --ivory) */
  --paper:           #FFFFFF;   /* card surface */
  --foreground:      #______;   /* primary text + headings (was --slate) */
  --accent_primary:  #______;   /* accent (was --clay) */
  --accent_hover:    #______;   /* accent hover (was --clay-d) */
  --accent_secondary:#______;   /* secondary accent / highlights (was --olive) */
  --muted:           #______;   /* supporting text */
  --border:          #______;   /* dividers / card borders (was --oat) */
}
```

Where `SKILL.md` references the old token names in body copy (`--clay`, `--slate`, etc.), substitute the new ones above. The visual role is preserved: accent stays accent, only the hex changes.

## Type stack override

Fill from your `BRAND.md` fonts block:

```css
--serif: "____", ui-serif, Georgia, "Times New Roman", serif;   /* H1 + display */
--sans:  "____", system-ui, -apple-system, "Segoe UI", sans-serif; /* body */
--mono:  "____", ui-monospace, "SF Mono", Menlo, Consolas;       /* eyebrow + code + meta */
```

If using Google Fonts, load them in the `<head>` of every render:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=____:wght@400;500;700&family=____:wght@400;500;600&family=____:wght@500&display=swap" rel="stylesheet">
```

Keep all the typographic moves from `SKILL.md` (italic accent on H1 pivot word, mono eyebrow with accent bar, clamp display sizes, line-height 1.06 / 1.55). Only the family names change.

## Voice rules specific to your brand

Inherit the plain English defaults from `SKILL.md`. Add anything else your brand insists on:

- (any banned words specific to your brand)
- (any required tone signals)

## Anti-patterns specific to your brand

Inherit all anti-patterns from `SKILL.md`. Add brand-specific ones:

- (e.g. "never use stock photos of laptops on white backgrounds")
- (e.g. "no neon gradients")

## Level pick reminder

`SKILL.md` rule still applies: announce the level explicitly at the top of the response. When this brand companion is active, also surface that in the announcement so the user knows which palette will render: `Using html-it Level 2 with [Your Brand] brand companion.`
