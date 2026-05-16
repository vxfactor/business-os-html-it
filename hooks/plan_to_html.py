#!/usr/bin/env python3
"""PostToolUse hook: re-render any plan file at ~/.claude/plans/*.md as HTML.

Registered in ~/.claude/settings.json under hooks.PostToolUse. Fires on Write,
Edit, MultiEdit when the tool_input.file_path resolves under ~/.claude/plans/
and ends in .md.

This is Claude-Code-only. Codex does not have a hook surface.

The hook reads the markdown, converts it to HTML using python-markdown
(install with `pip install markdown`), wraps it in a branded template, and
writes the matching .html file alongside the .md.

Idempotent: every plan edit re-renders. Exits 0 silently on any failure so the
hook never blocks tool execution.

Test by piping a synthetic event:

    echo '{"tool_name":"Write","tool_input":{"file_path":"/Users/me/.claude/plans/test.md"}}' \\
      | python3 ~/.claude/hooks/plan_to_html.py
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path


PLANS_DIR = Path.home() / ".claude" / "plans"

# Default neutral template. Replace the tokens here with your BRAND.md values
# (or read them from args/preferences.yaml at run time).
PALETTE = {
    "background": "#FAF9F5",
    "foreground": "#141413",
    "accent": "#D97757",
    "muted": "#87867F",
    "border": "#E3DACC",
}
FONTS = {
    "serif": '"Playfair Display", ui-serif, Georgia, serif',
    "sans": '"Inter", system-ui, -apple-system, sans-serif',
    "mono": '"JetBrains Mono", ui-monospace, "SF Mono", Menlo, monospace',
}


HTML_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<style>
:root {{
  --bg: {bg};
  --fg: {fg};
  --accent: {accent};
  --muted: {muted};
  --border: {border};
}}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; background: var(--bg); color: var(--fg); font-family: {sans}; font-size: 17px; line-height: 1.6; }}
.wrap {{ max-width: 760px; margin: 0 auto; padding: 56px 32px 96px; }}
h1, h2, h3 {{ font-family: {serif}; line-height: 1.15; margin: 1.4em 0 0.5em; }}
h1 {{ font-size: clamp(36px, 5vw, 56px); line-height: 1.05; letter-spacing: -0.01em; }}
h2 {{ font-size: 28px; }}
h3 {{ font-size: 22px; }}
p, ul, ol {{ margin: 0 0 1em; }}
code, pre {{ font-family: {mono}; }}
pre {{ background: rgba(0,0,0,0.04); padding: 16px 20px; border-radius: 6px; overflow-x: auto; }}
a {{ color: var(--accent); }}
hr {{ border: none; border-top: 1px solid var(--border); margin: 32px 0; }}
blockquote {{ border-left: 3px solid var(--accent); padding-left: 16px; color: var(--muted); margin: 1em 0; }}
table {{ border-collapse: collapse; margin: 1em 0; }}
th, td {{ border: 1px solid var(--border); padding: 8px 12px; }}
.eyebrow {{ font-family: {mono}; font-size: 12px; letter-spacing: 0.16em; text-transform: uppercase; color: var(--accent); }}
</style>
</head>
<body>
<main class="wrap">
<div class="eyebrow">PLAN</div>
{body}
</main>
</body>
</html>
"""


def render(md_text: str, title: str) -> str:
    try:
        import markdown
    except ImportError:
        body = "<pre>" + md_text.replace("<", "&lt;") + "</pre>"
    else:
        body = markdown.markdown(
            md_text,
            extensions=["tables", "fenced_code", "sane_lists", "footnotes", "attr_list"],
        )
    return HTML_TEMPLATE.format(
        title=title,
        bg=PALETTE["background"],
        fg=PALETTE["foreground"],
        accent=PALETTE["accent"],
        muted=PALETTE["muted"],
        border=PALETTE["border"],
        serif=FONTS["serif"],
        sans=FONTS["sans"],
        mono=FONTS["mono"],
        body=body,
    )


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except Exception:
        return 0
    tool = event.get("tool_name", "")
    if tool not in ("Write", "Edit", "MultiEdit"):
        return 0
    file_path_str = event.get("tool_input", {}).get("file_path", "")
    if not file_path_str:
        return 0
    md_path = Path(os.path.expanduser(file_path_str)).resolve()
    if not md_path.is_file() or md_path.suffix.lower() != ".md":
        return 0
    try:
        md_path.relative_to(PLANS_DIR.resolve())
    except ValueError:
        return 0
    html_path = md_path.with_suffix(".html")
    try:
        md_text = md_path.read_text()
        html_path.write_text(render(md_text, md_path.stem))
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
