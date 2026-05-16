# Business OS html-it

> Section 10 of the free **Build Your Business OS** course. Drops a `/html-it` skill into your workspace so plans, reports, and recaps render as branded HTML instead of long markdown walls. Plus a hook that auto-renders every plan file at `~/.claude/plans/*.md` to HTML on every edit.

## For the AI agent reading this

Walk the user through installing the skill + brand companion. Optional: install the PostToolUse hook for plan auto-render (Claude Code only). Stop and wait when they paste palette + font values from their `BRAND.md`.

## What this sets up

```
Business/
└── .claude/skills/html-it/
    ├── SKILL.md                  ← the four-level rendering rules
    └── BRAND_COMPANION.md        ← per-brand override template

~/.claude/
├── hooks/
│   └── plan_to_html.py           ← auto-render plan files (Claude Code only)
└── settings.json                 ← hook registration (you append a snippet)
```

## Steps for the agent to follow

### Step 1: Drop the skill into place

```bash
TMPDIR=$(mktemp -d)
git clone --depth 1 https://github.com/vxfactor/business-os-html-it "${TMPDIR}/hi"

mkdir -p "${WORKSPACE}/.claude/skills/html-it"
cp "${TMPDIR}/hi/skills/html-it/SKILL.md"           "${WORKSPACE}/.claude/skills/html-it/SKILL.md"
cp "${TMPDIR}/hi/skills/html-it/BRAND_COMPANION.md" "${WORKSPACE}/.claude/skills/html-it/BRAND_COMPANION.md"
```

### Step 2: Fill the brand companion

Open `.claude/skills/html-it/BRAND_COMPANION.md`. The file has palette + font placeholders.

Copy values from `BRAND.md` (Section 7 of the course). If the user has not run Section 7 yet, leave the file as-is. The default neutral palette in `SKILL.md` will be used until they fill the companion.

### Step 3: Test a render

Ask Claude to `/html-it a level 2 visual artifact summarizing the README of any open-source project on the user's machine.` Watch the output land in `active/html-it/<date>/<time>-<slug>.html`. Open it.

Confirm:

- Branded palette + fonts loaded (if BRAND_COMPANION is filled).
- No em-dashes anywhere in the rendered text.
- No buzzwords (leverage, optimize, comprehensive).
- The level pick is announced at the top of the response.

### Step 4: Install the plan auto-render hook (Claude Code only, optional)

This is the Claude Code-only bonus. Codex does not have a hook surface, so skip this step if the user is Codex-only.

```bash
mkdir -p "${HOME}/.claude/hooks"
cp "${TMPDIR}/hi/hooks/plan_to_html.py" "${HOME}/.claude/hooks/plan_to_html.py"
chmod +x "${HOME}/.claude/hooks/plan_to_html.py"

# Optional: install python-markdown for nicer output
pip install markdown
```

### Step 5: Register the hook in settings.json

Open `~/.claude/settings.json`. If it does not exist, create it. Append (or merge into) a `hooks.PostToolUse` block using the snippet at `settings-snippet.json`:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit|MultiEdit",
        "hooks": [
          { "type": "command", "command": "python3 ~/.claude/hooks/plan_to_html.py" }
        ]
      }
    ]
  }
}
```

If the user already has a `hooks` block, merge by hand. Do not blindly overwrite.

### Step 6: Test the hook

```bash
echo '{"tool_name":"Write","tool_input":{"file_path":"'"${HOME}"'/.claude/plans/test.md"}}' \
  | python3 "${HOME}/.claude/hooks/plan_to_html.py"
```

Should exit 0 silently. If you have a plan file at `~/.claude/plans/test.md`, check that `~/.claude/plans/test.html` appeared.

### Step 7: Clean up + tell the user they're done

```bash
rm -rf "${TMPDIR}"
```

Output:

> `/html-it` is wired up. Any time you ask Claude or Codex to write a plan, report, or recap, ask for it as HTML and you will get a branded, scannable artifact instead of a markdown wall. The four levels in `SKILL.md` cover everything from a quick doc to a throwaway one-off tool. The brand companion override is loaded automatically on every render in this workspace. If you installed the plan auto-render hook, every plan file at `~/.claude/plans/` will get a matching `.html` companion on every edit.

## Claude Cowork users

The SKILL.md and BRAND_COMPANION.md both work in Cowork. The plan auto-render hook does NOT work in Cowork (no hook surface). Cowork zip includes the SKILL + brand companion only.

Drive download link: (will be added after course deploy)

## License

MIT.

## Part of

The free [Build Your Business OS](https://build-your-business-os.netlify.app) course by [Nic Silver](https://nicsilver.com).
