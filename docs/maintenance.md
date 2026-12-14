# Maintenance

## Source-of-truth files

- `skills/video-script-writer/` is the browsable, byte-identical extraction of the skill.
- `dist/video-script-writer.skill` is the distributable ZIP archive with top-level folder `video-script-writer/`.
- For the initial 2026 release, both match the original source bundle. The archive SHA-256 is `ec4612c13049596239e108a214949cc79a6a605bbbcf89c9b3d7a2fe74ea6ef6` and its size is 11,628 bytes.

If skill content changes intentionally, update the skill source folder, rebuild the archive, re-extract it into `skills/`, and update hashes in the docs, changelog and verification report. Never edit one copy alone. Do not patch the extracted files to hide a known checker limitation; either document the limitation or revise the source bundle and release notes together.

## Validation commands

Run from the repository root with Python 3 as `python3` (or `python` on Windows):

```bash
# ZIP integrity: no output and exit status 0 means valid
python3 -m zipfile -t dist/video-script-writer.skill

# Archive members
python3 -m zipfile -l dist/video-script-writer.skill

# Checker usage: prints usage and exits with status 2 by design
python3 skills/video-script-writer/scripts/check_script.py

# Syntax check without writing bytecode caches
python3 -c "import ast, pathlib; ast.parse(pathlib.Path('skills/video-script-writer/scripts/check_script.py').read_text(encoding='utf-8')); print('syntax OK')"
```

For behavioural checks, create a temporary directory outside the repository and generate two Markdown fixtures:

1. A valid script with all four required section headings, the seven exact table headers, one row with seven non-empty cells, dialogue written as `NARRATOR: [warm, mid-energy, clear] "Short line."`, and the three labels `Scene 1 Establishing Shot:`, `Scene 1 Main Shot:` and `Scene 1 Exiting Shot:`. Expected: exit status 0 and `PASS: 1 scenes, structure verified.`
2. A failing script with one defect at a time, such as a missing Exiting label, an empty cell or a lowercase speaker label. Expected: exit status 1 and a bullet describing each defect.

Remove the temporary directory afterwards. Also test the documented boundary cases: 25, 26 and 27 words in a 10-second scene, a runtime mismatch, a timecode gap, missing shot durations, unquoted dialogue and a missing character block. Their observed results are recorded in [`link-verification.md`](link-verification.md).

## Updating the skill bundle

1. Edit the skill source folder, not the repository copy alone.
2. Confirm `SKILL.md` frontmatter remains valid YAML with `name: video-script-writer` and a non-empty `description`. Add a version field only if the project deliberately adopts one.
3. Re-run the checker fixtures. If checker behaviour changes, update the coverage tables in `README.md`, [`architecture.md`](architecture.md), [`usage.md`](usage.md), [`troubleshooting.md`](troubleshooting.md) and the matching wiki pages.
4. Repackage the archive from the parent directory that contains `video-script-writer/`:

   ```bash
   zip -r video-script-writer.skill video-script-writer
   ```

   On Windows without `zip`, use Python:

   ```bash
   python3 -c "import shutil; shutil.make_archive('video-script-writer', 'zip', root_dir='.', base_dir='video-script-writer'); import pathlib; pathlib.Path('video-script-writer.zip').replace('video-script-writer.skill')"
   ```

   Confirm the rebuilt archive contains directory entries for `video-script-writer/` and its subfolders if you want an exact structural match with the original.
5. Replace `dist/video-script-writer.skill` with the rebuilt archive, clear `skills/video-script-writer/`, extract the new archive into `skills/`, and compare every extracted file byte for byte with the archive members.
6. Record new sizes, SHA-256 hashes, timestamp evidence and validation results in [`CHANGELOG.md`](../CHANGELOG.md), [`link-verification.md`](link-verification.md) and any hash statements in `README.md`.

## Updating documentation and wiki

- `README.md` is the entry point. Keep the GitHub description to at most 350 characters on one line and report its exact `len(description.strip())` count.
- `docs/` holds detailed guides; `wiki/` holds GitHub wiki-ready pages. Update both when behaviour or prerequisites change.
- Wiki pages use GitHub wiki link syntax such as `[Usage](Usage)`, `[Dependencies and Prerequisites](Dependencies-and-Prerequisites)` and `[Home](Home)`. Targets must match files in `wiki/`.
- Do not add guessed author repository URLs. This repository uses relative links for its own files and wiki pages; verify any self-referential GitHub URL live before using it.
- Record every external link and its verification date in [`link-verification.md`](link-verification.md).

## Link verification

For every documentation change:

1. Extract Markdown inline links, images, wiki links and bare URLs from every Markdown file, ignoring fenced code blocks and inline code.
2. Resolve relative links against the linking file's directory and confirm the target exists.
3. Resolve wiki links of the form `[Label](Page-Name)` inside `wiki/` to `wiki/Page-Name.md`.
4. Resolve heading anchors against GitHub-style heading slugs; confirm the target heading exists in the same file or linked file.
5. Check every external URL with an HTTPS `GET` request using a normal browser user agent and redirect following; accept only a final HTTP 200.
6. Check every `https://github.com/etemigarba/...` target through both HTTPS and the GitHub REST API. Reject 404s and unverified pages.
7. Re-run the complete scan after the final edit, including edits to the verification report.

The initial report and counts are in [`link-verification.md`](link-verification.md).

## Publishing the GitHub wiki

The `wiki/` folder is the source for the repository's GitHub wiki. To publish an update:

1. Clone the separate wiki repository (its name ends in `.wiki.git`).
2. Copy the seven Markdown files from `wiki/` into the wiki clone, replacing same-named files.
3. Commit and push using the wiki repository's default branch.
4. Open the wiki Home page and confirm every wiki link, relative anchor and external URL resolves on GitHub.
5. Record the live wiki check in [`link-verification.md`](link-verification.md).

The repository's own wiki URL is deliberately not hard-coded in repository Markdown; the wiki is published from these files and re-verified after each update.

## Release checklist

- [ ] ZIP integrity passes and archive size and SHA-256 are recorded.
- [ ] Extracted files under `skills/video-script-writer/` match archive members byte for byte.
- [ ] Checker fixtures pass and fail as expected; known gaps are still documented.
- [ ] Development-year evidence, license text and copyright line are correct.
- [ ] Repository description is at most 350 characters; exact count recorded.
- [ ] All external, author GitHub, relative, wiki and anchor links are verified.
- [ ] README, docs, wiki and changelog agree on hashes, counts and limitations.
- [ ] No secrets, absolute local paths, unfinished placeholders, `__pycache__` folders or `.pyc` files are present.

## Related documentation

- [Architecture and Workflow](architecture.md)
- [Installation](installation.md)
- [Usage](usage.md)
- [Dependencies and Prerequisites](dependencies.md)
- [Troubleshooting](troubleshooting.md)
- [Link Verification Report](link-verification.md)
