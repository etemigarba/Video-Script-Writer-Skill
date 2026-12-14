# Troubleshooting

## Installation and discovery

### The skill does not appear in the host

1. Confirm the installed path ends in `video-script-writer/SKILL.md`, not in an extra nested folder such as `video-script-writer/video-script-writer/SKILL.md`.
2. Confirm `SKILL.md` begins with `---`, has `name: video-script-writer` and has a non-empty `description`.
3. Confirm the folder sits in the right skills location:
   - Claude Code personal: `~/.claude/skills/video-script-writer/`; project: `.claude/skills/video-script-writer/`.
   - Codex user: `$HOME/.agents/skills/video-script-writer/`; repository: `.agents/skills/video-script-writer/`.
   - Other clients: follow their documented `SKILL.md` folder location.
4. Reload skills or restart the host. Some hosts cache the skill list until restart.

### The repository copy looks different from the archive

`skills/video-script-writer/` must be a byte-identical extraction of `dist/video-script-writer.skill`. If files differ, re-extract from the verified archive and do not edit only one copy. See [Maintenance](maintenance.md).

### Direct `.skill` import fails

The `.skill` file is a ZIP archive, not an installer. Test it:

```bash
python3 -m zipfile -t dist/video-script-writer.skill
```

No output and exit status 0 means the archive is intact. A non-zero exit means the file is corrupt or incomplete; download it again. If your client does not import `.skill` files, extract the archive into a temporary folder and copy the extracted `video-script-writer/` folder into the skills directory as described in [Installation](installation.md).

## Checker problems

### `python3` is not recognised

On Windows, try `python --version` or `py --version`. Python 3 is required for `check_script.py`; the skill was tested with Python 3.12.10. Use the command name that works on your system in every example.

### Running the checker prints text and exits with code 2

When called with no script path (or more than one path), `check_script.py` prints its module docstring and exits 2. That is the designed usage message. Pass exactly one script path:

```bash
python3 skills/video-script-writer/scripts/check_script.py path/to/script.md
```

### The checker prints a Python traceback

The script does not catch file errors. A traceback usually means the path is wrong, the file is unreadable or the file is not valid UTF-8. Check that the path is relative to your current directory, that the file exists and that it is saved as UTF-8. A non-UTF-8 or UTF-8-with-BOM file should be re-saved as plain UTF-8; a BOM can also prevent the first section heading from matching.

### The checker fails even though the script looks complete

Read each bullet after `FAIL:` and match it to the checks below.

| Error text or theme | Cause | Fix |
|---|---|---|
| `Missing section heading` | One of Production Summary, Character Bible, Video Script Table or Assumptions is absent as a Markdown heading | Add the heading; spelling is case-insensitive, words must match |
| `No script table with a 'SCENE NUMBER' header found` | No table row contains `SCENE NUMBER` | Add the seven-column header from `references/column-rules.md` |
| `Table headers do not match` | Header wording, order or count differs | Copy the exact seven headers in order |
| `expected 7 cells, found N` | Literal pipe characters split a cell, or a column is missing | Remove or avoid literal pipe characters inside cell text; check leading and trailing pipes |
| `empty cell` | A cell has no text | Fill all seven cells |
| `placeholder text` | A cell still contains braces, `TBD`, a whole-cell ellipsis or a bracketed ellipsis | Replace with final content; `[CLIENT TO CONFIRM]` is allowed because it is not one of those patterns |
| `SCENE NUMBER does not start with a number` | Scene cell does not begin with digits | Start with the scene number, for example `1 (0:00-0:08)` |
| `dialogue line lacks 'SPEAKER: [tone, energy, emotion]'` | Speaker label is not uppercase, lacks the colon, or is not followed immediately by a bracketed direction | Use the exact `NAME: [tone, energy, emotion] "line"` form; split lines with `<br>`; labels accept uppercase letters, spaces, dots, apostrophes and hyphens only |
| `missing 'Scene N ... Shot:' label` | One of the three shot labels is missing or uses a different scene number | Add `Scene N Establishing Shot:`, `Scene N Main Shot:` and `Scene N Exiting Shot:` |
| `video column must contain exactly three shot prompts` | More or fewer than three `Scene <digits> <word> Shot:` labels | Keep exactly three labelled shots |
| `spoken words exceed Ns scene` | Quoted speech exceeds 2.6 words per second | Shorten speech or lengthen the scene; note the documentation limit is 2.5, stricter than the checker |

### The checker passes, but the script breaks a documented rule

Several rules are not enforced by `check_script.py`. Confirm each of these manually:

- **Speech rate:** the checker allows 2.6 words per second, but the skill says 2.5. For a 10-second scene, 25 words is the documented maximum; 26 words passes the checker wrongly.
- **Total runtime:** add scene lengths and compare with the target runtime. They must be within ±10%. The checker never reads the target.
- **Timecodes:** check that each scene starts where the previous one ended and that no ranges overlap.
- **Shot durations:** parse the three durations in each video cell and confirm they total the scene length.
- **Quotation marks:** the checker counts only straight double-quoted words. Unquoted dialogue counts as zero words; wrap spoken text in straight double quotes and count it yourself.
- **Character blocks:** compare every image and video prompt with the Character Bible; each character present must repeat the full block word for word.
- **Visual bible and score:** confirm palette, lighting, realism, lens look, aspect ratio and grade stay fixed, and that music cues form one continuous score.
- **Scene numbering:** row order is not checked; confirm scene numbers increase by one.
- **Voice direction content:** `[x]` passes syntax; confirm tone, energy and emotion are present and energy uses low, mid-energy, high or rising/falling.

### The checker rejects a script that follows the rules

- **Pipes inside prompts:** table cells are split on every literal pipe. Rephrase to avoid pipe characters.
- **Lowercase or numeric speaker labels:** convert labels to uppercase letters with only spaces, dots, apostrophes or hyphens as allowed punctuation.
- **Missing brackets:** every spoken line needs a bracketed direction immediately after the colon.
- **Placeholders:** braces used for anything, including legitimate-looking template notation, are rejected. Spell the content out.
- **Wrong scene numbers in shot labels:** labels must use the same number that starts the scene cell.

### Runtime or voice-rate ambiguity

When the brief omits runtime, the skill's default is a range (60-90 seconds) while the ±10% target rule assumes one number. Confirm a single target runtime, such as 75 seconds, or explicitly accept the range before planning scenes.

## Dependency and production problems

### External AI tools are unavailable or behave differently

The skill produces text prompts; it does not bundle, call or guarantee any image, video, voice, sound or music generator. If a downstream tool rejects a prompt, shorten it or adjust it for that tool's own limits. Do not commit API keys or credentials to this repository.

### Generated content raises factual, rights or likeness concerns

Do not rely on a structural pass as fact-checking or legal clearance. The skill instructs the model not to invent claims and not to use real people's likenesses, copyrighted characters or third-party trademarks, but outputs require human review. Verify claims, rights, music, fonts, voices, brand assets and platform policies before publishing.

### The request is a prompt rather than a brief

If an attachment lacks a video description, supply the story, subject, message, setting and characters. The skill is instructed to ask and stop rather than invent a story.

## Link and documentation problems

### A link returns 404

Check [`link-verification.md`](link-verification.md) for the date and method used for every link. Replace or remove any link that fails re-verification. Never guess repository names under the author's account. This repository's own GitHub pages are referenced by relative links rather than hard-coded URLs.

### Wiki links do not work in a local Markdown preview

Files under `wiki/` use GitHub wiki link syntax such as `[Usage](Usage)`. Those targets map to `wiki/Usage.md` on GitHub. A local preview may show them as unresolved; the link audit in [Link Verification Report](link-verification.md) checks each mapping.

### A vendor documentation page has moved

Update the external link in README, docs and wiki, re-verify it, and update `docs/link-verification.md`. If no replacement can be verified, remove the hyperlink and cite the resource by name.

## Related documentation

- [Installation](installation.md)
- [Usage](usage.md)
- [Architecture and Workflow](architecture.md)
- [Dependencies and Prerequisites](dependencies.md)
- [Maintenance](maintenance.md)
