# Maintenance

## Keep the two skill copies identical

- `skills/video-script-writer/` is the browsable copy.
- `dist/video-script-writer.skill` is the ZIP archive with top-level folder `video-script-writer/`.
- For the initial 2026 release both are unchanged from the source bundle. Archive size is 11,628 bytes and SHA-256 is `ec4612c13049596239e108a214949cc79a6a605bbbcf89c9b3d7a2fe74ea6ef6`.

If skill content changes intentionally, update the skill source, rebuild the archive, re-extract into `skills/`, and update hashes in the docs, changelog and verification report. Never edit one copy alone. Do not patch the extracted files to hide a known checker limitation.

## Validation commands

```bash
# Archive integrity: no output means valid
python3 -m zipfile -t dist/video-script-writer.skill

# Archive contents
python3 -m zipfile -l dist/video-script-writer.skill

# Checker usage: exit status 2 by design
python3 skills/video-script-writer/scripts/check_script.py

# Syntax check without writing bytecode caches
python3 -c "import ast, pathlib; ast.parse(pathlib.Path('skills/video-script-writer/scripts/check_script.py').read_text(encoding='utf-8')); print('syntax OK')"
```

For behavioural testing, create a temporary directory outside the repository. Build one valid Markdown fixture with the four section headings, seven exact headers, one seven-cell row, valid dialogue and three scene-labelled shots; expect exit status 0. Build failing variants (missing Exiting label, empty cell, lowercase speaker, 27 words in 10 seconds); expect exit status 1. Remove the temporary directory afterwards.

Also verify the boundary cases recorded in the repository verification report: 25, 26 and 27 words in a 10-second scene, runtime mismatch, timecode gap, missing shot durations, unquoted speech and missing character block.

## Repackaging

From a parent directory containing `video-script-writer/`:

```bash
zip -r video-script-writer.skill video-script-writer
```

With Python on Windows or Unix:

```bash
python3 -c "import shutil; shutil.make_archive('video-script-writer', 'zip', root_dir='.', base_dir='video-script-writer'); import pathlib; pathlib.Path('video-script-writer.zip').replace('video-script-writer.skill')"
```

Then replace `dist/video-script-writer.skill`, clear `skills/video-script-writer/`, extract the new archive into `skills/`, confirm archive integrity, compare every extracted file byte for byte with its archive member, and record new hashes and dates in the changelog and verification report. Keep directory entries if an exact structural match with the original archive matters.

## Update documentation and wiki

When behaviour, prerequisites or links change, update the repository `README.md`, the `docs/` pages and the matching pages in `wiki/`. Keep the GitHub repository description at most 350 characters on one line in plain text and report its exact length.

Wiki pages use GitHub wiki link syntax such as `[Usage](Usage)`, `[Dependencies and Prerequisites](Dependencies-and-Prerequisites)` and `[Home](Home)`. Targets must match files in `wiki/`.

## Check links

For every documentation change:

1. Extract Markdown links, images, wiki links and bare URLs from every Markdown file, ignoring fenced code and inline code.
2. Resolve relative links against the linking file's directory.
3. Resolve wiki links inside `wiki/` to `wiki/<Page>.md`.
4. Resolve heading anchors against GitHub-style heading slugs.
5. Check external URLs with HTTPS GET, a browser user agent and redirect following; accept only final HTTP 200.
6. Check every `https://github.com/etemigarba/...` URL through HTTPS and the GitHub REST API; reject 404s.
7. Never link to unverified GitHub pages, issues or releases. Never guess author repository names. Repository self-references use relative links.
8. Re-run the complete scan after the final edit, including edits to the verification report.

## Publish wiki pages from the repository

The `wiki/` folder is the source for the GitHub wiki. To publish an update:

1. Clone the separate wiki repository (its name ends in `.wiki.git`).
2. Replace its Markdown files with the seven files from `wiki/`.
3. Commit and push.
4. Open the wiki Home page and verify all wiki, anchor and external links.
5. Record the live check in the repository link verification report.

The repository's own wiki URL is deliberately not hard-coded in repository Markdown; the wiki is published from these files and re-verified after each update.

## Release checklist

- [ ] ZIP integrity and archive size/SHA-256 verified.
- [ ] Extracted files match archive members byte for byte.
- [ ] Checker fixtures pass and fail as expected; known gaps documented.
- [ ] Development-year evidence, MIT text and copyright line correct.
- [ ] Description at most 350 characters; exact count reported.
- [ ] All links verified and report updated.
- [ ] README, docs, wiki and changelog agree.
- [ ] No secrets, absolute local paths, placeholders, `__pycache__` or `.pyc` files.

## Next steps

- [Architecture](Architecture)
- [Troubleshooting](Troubleshooting)
- [Home](Home)
