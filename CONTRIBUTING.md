# Contributing to Video Script Writer

Thank you for improving Video Script Writer. Contributions are welcome under the terms of the [MIT License](LICENSE): you may adopt, edit and refactor the work without asking for explicit permission. By contributing, you agree that your contribution is provided under the same license.

## Before you start

- Read [`README.md`](README.md) and [`skills/video-script-writer/SKILL.md`](skills/video-script-writer/SKILL.md).
- Check existing issues and pull requests before opening a new one, so you do not duplicate work.
- Keep changes focused. Report unrelated defects separately instead of folding them into another change.
- Never include API keys, tokens, personal data or machine-specific absolute paths.
- Follow the project's [Code of Conduct expectations](#code-of-conduct-expectations) in all project spaces.

## Code of Conduct expectations

Be respectful, specific and evidence-based. Critique ideas and files, not people. Do not post private client briefs, personal data or material you lack the right to share. Maintainers may edit or remove contributions that violate these expectations.

## Repository layout and source-of-truth rule

- `skills/video-script-writer/` is the browsable, byte-identical extraction of `dist/video-script-writer.skill`.
- `dist/video-script-writer.skill` is the unchanged source archive for this initial release. Its SHA-256 is `ec4612c13049596239e108a214949cc79a6a605bbbcf89c9b3d7a2fe74ea6ef6`.
- Do not edit only one copy. If you intentionally change skill content, update the skill source, rebuild `dist/video-script-writer.skill` so its root entry is `video-script-writer/`, extract it into `skills/`, and confirm every extracted file matches the archive byte for byte.
- Documentation-only fixes do not require changing the skill bundle. Known checker limitations are documented rather than silently patched; changing checker behaviour is a skill revision and must update the bundle, hashes, tests, docs, wiki and changelog together.
- Do not modify `LICENSE` to add restrictions. The standard MIT text and the line `Copyright (c) 2026 Prof. Etemi Joshua Garba` must remain intact.

## Validation checklist

Run these from the repository root with Python 3 available as `python3` (or `python` on Windows where `python3` is not installed):

```bash
# Archive integrity: no output and exit status 0 means the ZIP is valid
python3 -m zipfile -t dist/video-script-writer.skill

# List archive members
python3 -m zipfile -l dist/video-script-writer.skill

# Checker usage: prints usage text and exits with status 2 by design
python3 skills/video-script-writer/scripts/check_script.py

# Checker on a real script: replace with a path to your Markdown script
python3 skills/video-script-writer/scripts/check_script.py path/to/script.md

# Syntax check without leaving bytecode caches behind
python3 -c "import ast, pathlib; ast.parse(pathlib.Path('skills/video-script-writer/scripts/check_script.py').read_text(encoding='utf-8')); print('syntax OK')"
```

Then verify:

- Archive integrity and hashes: `dist/video-script-writer.skill` must have SHA-256 `ec4612c13049596239e108a214949cc79a6a605bbbcf89c9b3d7a2fe74ea6ef6` unless you are intentionally releasing a new bundle, and every file under `skills/video-script-writer/` must match its archive member byte for byte.
- Checker behaviour: exercise a valid script and failing scripts in a temporary directory, then remove the temporary files. Confirm expected exit codes 0 and 1.
- Description length: the quoted description in `README.md` must remain at most 350 characters including spaces, on one line, in plain text. Report the exact count.
- Documentation links: every relative link and heading anchor resolves; every link inside `wiki/` that uses bare page syntax such as `[Usage](Usage)` maps to `wiki/<Page>.md`; every external URL returns a valid final HTTP 200 response.
- Author cross-references: every `https://github.com/etemigarba/...` URL must pass both a live HTTPS request and the GitHub REST API check. Never add a guessed or 404 URL. This repository uses relative links for its own files and wiki pages; verify any self-referential GitHub URL live before using it.
- Cleanliness: no generated `__pycache__/` directories, `.pyc` files, temporary scripts, absolute local paths, secrets or unfinished placeholder markers are staged.

If behaviour, prerequisites, links or limitations change, update [`docs/`](docs/architecture.md), the matching [`wiki/`](wiki/Home.md) pages, [`CHANGELOG.md`](CHANGELOG.md) and [`docs/link-verification.md`](docs/link-verification.md).

## Pull requests

A useful pull request:

- Explains the problem and the change.
- Lists every validation command run and its actual result.
- Calls out any change to the skill archive, hashes, documented limitations, prerequisites or links.
- Keeps unrelated formatting churn out of the diff.

## Reporting defects

Use the repository's issue tracker for reproducible bugs and documentation fixes. For security issues, follow [`SECURITY.md`](SECURITY.md) instead of opening a public issue with exploit details.
