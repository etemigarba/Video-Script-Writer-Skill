# Troubleshooting

## The skill does not load

1. Confirm the path ends in `video-script-writer/SKILL.md`, not a doubly nested folder.
2. Confirm `SKILL.md` starts with `---`, has `name: video-script-writer` and a non-empty `description`.
3. Check the skills directory:
   - Claude Code: `~/.claude/skills/video-script-writer/` or `.claude/skills/video-script-writer/`.
   - Codex: `$HOME/.agents/skills/video-script-writer/` or `.agents/skills/video-script-writer/`.
   - Other clients: see [Installation](Installation).
4. Reload skills or restart the client.

## Direct `.skill` import fails

The `.skill` file is a ZIP archive, not an installer. Test it:

```bash
python3 -m zipfile -t dist/video-script-writer.skill
```

No output and exit status 0 means valid. Otherwise download it again. If your client does not import `.skill` files, extract the archive and install the `video-script-writer/` folder.

## Python checker problems

### `python3` is not found

On Windows, try `python --version`. Python 3 is required; this release was tested with Python 3.12.10.

### The checker prints text and exits with status 2

That is the usage message for a wrong argument count. Pass exactly one path:

```bash
python3 skills/video-script-writer/scripts/check_script.py path/to/script.md
```

### A Python traceback appears

The checker does not catch file errors. Check that the path exists, is readable and is plain UTF-8. Re-save files with a BOM as UTF-8 without BOM. On Windows, use `python` if needed.

### The checker reports errors

| Error theme | Fix |
|---|---|
| Missing section heading | Add Production Summary, Character Bible, Video Script Table and Assumptions as Markdown headings |
| Missing table or wrong headers | Copy the seven exact headers in order from `references/column-rules.md` |
| Expected 7 cells, found N | Remove literal pipe characters inside cells or restore missing columns |
| Empty cell | Fill all seven cells |
| Placeholder text | Remove brace spans, `TBD`, whole-cell ellipsis or bracketed ellipsis; `[CLIENT TO CONFIRM]` is allowed |
| Scene number error | Start the scene cell with digits |
| Dialogue line error | Use `SPEAKER: [direction] "line"`; labels allow uppercase letters, spaces, dots, apostrophes and hyphens only |
| Missing or extra shot labels | Use exactly `Scene N Establishing Shot:`, `Scene N Main Shot:` and `Scene N Exiting Shot:` with the row's scene number |
| Spoken words exceed limit | Shorten quoted speech or lengthen the scene; documentation limit is 2.5 words/second, stricter than the checker's 2.6 |

### The checker passed, but the script breaks a rule

Confirm manually: speech at or below 2.5 words/second; scene totals within ±10% of target; continuous timecodes; shot durations adding up to scene length; straight double quotes around all spoken text; full Character Bible blocks repeated in every image and video prompt; consistent visual bible and continuous score; sequential scene numbers; full tone, energy and emotion directions.

### The checker rejected a valid-looking script

Avoid pipes in cells, use uppercase speaker labels, put a bracketed direction immediately after the colon, use the row's scene number in shot labels, and replace brace notation with final text.

### Runtime is unclear

The omitted-runtime default is 60-90 seconds while the ±10% rule expects one target. Confirm one runtime or explicitly accept a range.

## Dependency and production problems

| Problem | Action |
|---|---|
| External AI tool unavailable or rejects a prompt | The skill only writes text prompts; adjust the prompt for that tool's limits. Never commit API keys. |
| Factual, rights or likeness concern | Review claims, rights, music, fonts, voices and brand assets before publishing. A checker pass is not fact-checking or legal clearance. |
| Attachment is a prompt, not a brief | Supply the video description: story, subject, message, setting and characters. |

## Link or wiki problems

If a link returns 404, remove or replace it and update the link verification report. Never guess author repository URLs. Inside GitHub wiki pages, links such as `[Usage](Usage)` map to `wiki/Usage.md`; local Markdown previews may not resolve them.

## Next steps

- [Installation](Installation)
- [Usage](Usage)
- [Architecture](Architecture)
- [Maintenance](Maintenance)
- [Home](Home)
