# Installation

## What you are installing

Install the folder `skills/video-script-writer/` from this repository. It contains:

```text
video-script-writer/
├── SKILL.md
├── references/
│   ├── character-bible-guide.md
│   ├── cinematography-glossary.md
│   └── column-rules.md
├── assets/
│   └── script-template.md
└── scripts/
    └── check_script.py
```

The archive `dist/video-script-writer.skill` is the same skill packaged as a ZIP file with the top-level folder `video-script-writer/`. The extracted folder and the archive are byte-identical.

## Supported environments and verification status

Official loading locations below were checked against vendor documentation on **2026-12-14**. The documentation pages returned HTTP 200; the copy commands follow those pages but were not executed on a clean host during this release.

| Environment | Status | Loading location and invocation |
|---|---|---|
| Claude Code | Documentation verified | Personal: `~/.claude/skills/video-script-writer/`; project: `.claude/skills/video-script-writer/`; invoke `/video-script-writer` in a slash-command client. See [Claude Code skills documentation](https://code.claude.com/docs/en/skills). |
| Codex | Documentation verified | Repository: `.agents/skills/video-script-writer/`; user: `$HOME/.agents/skills/video-script-writer/`; select with the skill picker (`/skills`) or a `$` mention as described in the [Codex skills documentation](https://learn.chatgpt.com/docs/build-skills). |
| Other Agent Skills clients | Format-level compatibility; not individually tested | Follow the client's instructions for loading a folder containing `SKILL.md`. See the [Agent Skills overview](https://agentskills.io). |
| Direct `.skill` import | Client-dependent; not universally verified | Use only if your client explicitly imports `.skill` ZIP bundles; otherwise extract the archive and install the folder. |

## Prerequisites

- An Agent Skills-compatible host that can load `SKILL.md` from a skills directory or project folder.
- Python 3 for `check_script.py` only. It uses the standard library (`re`, `sys`), so no `pip install` is required. This release was tested with Python 3.12.10 on Windows.
- No Node.js, npm, ffmpeg, API keys, accounts or network access are needed to draft or structurally check a script once the repository is on disk.
- A downloaded or cloned copy of this repository. The install commands below assume you are at the repository root and have the `skills/` folder present.

## Install for Claude Code

### Personal install (macOS, Linux or Git Bash)

```bash
mkdir -p ~/.claude/skills
cp -R skills/video-script-writer ~/.claude/skills/video-script-writer
```

### Personal install (Windows PowerShell)

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force "skills\video-script-writer" "$HOME\.claude\skills\video-script-writer"
```

### Project-scoped install

From the repository root on macOS, Linux or Git Bash:

```bash
mkdir -p .claude/skills
cp -R skills/video-script-writer .claude/skills/video-script-writer
```

In PowerShell, replace the destination with `.claude\skills\video-script-writer`. Reload skills or restart the client if the skill does not appear. Invoke `/video-script-writer` followed by the brief in a host that supports slash-command invocation.

## Install for Codex

Codex documentation lists repository skills under `.agents/skills/` and user skills under `$HOME/.agents/skills/`.

```bash
# User-level install (macOS or Linux)
mkdir -p "$HOME/.agents/skills"
cp -R skills/video-script-writer "$HOME/.agents/skills/video-script-writer"

# Repository-level install
mkdir -p .agents/skills
cp -R skills/video-script-writer .agents/skills/video-script-writer
```

In PowerShell, use `New-Item -ItemType Directory -Force "$HOME\.agents\skills"` and `Copy-Item -Recurse -Force "skills\video-script-writer" "$HOME\.agents\skills\video-script-writer"`. Select the skill through the client's skill picker or mention interface, then send the brief.

## Install for another Agent Skills client

Use the client's documented skill directory or import flow for a folder containing `SKILL.md`. The skill has no tool-specific dependencies beyond reading input and writing Markdown. If the client supports project-scoped folders, copy `skills/video-script-writer/` into its project skill location. If the client only imports archives, try `dist/video-script-writer.skill`; if it rejects the archive, install the extracted folder instead.

## Using the packaged `.skill` archive

The `.skill` file is a ZIP archive, not an installer. Check and inspect it with Python 3:

```bash
# Integrity check: no output and exit status 0 means success
python3 -m zipfile -t dist/video-script-writer.skill

# List archive members
python3 -m zipfile -l dist/video-script-writer.skill
```

To extract it manually from the repository root:

```bash
python3 -m zipfile -e dist/video-script-writer.skill skills/
```

That command writes `skills/video-script-writer/` and its six files. On Windows, use `python` if `python3` is unavailable.

## Verify the installation

Check Python and confirm the checker starts:

```bash
python3 --version
python3 skills/video-script-writer/scripts/check_script.py
```

The second command prints the checker's usage docstring and exits with status 2 because no script path was supplied. That is expected and confirms Python can read the script. To run a real check, pass a Markdown script path:

```bash
python3 skills/video-script-writer/scripts/check_script.py path/to/script.md
```

A valid script prints `PASS: N scenes, structure verified.` and exits 0. See [Usage](usage.md) for the input format and checker limits. If you want to syntax-check the script without creating `__pycache__` files, run:

```bash
python3 -c "import ast, pathlib; ast.parse(pathlib.Path('skills/video-script-writer/scripts/check_script.py').read_text(encoding='utf-8')); print('syntax OK')"
```

## Updating or removing the skill

- **Update:** replace the installed `video-script-writer/` folder with the new repository copy, then reload or restart the host. Compare `SKILL.md` and the archive hash with the release notes in [`CHANGELOG.md`](../CHANGELOG.md).
- **Remove:** delete the installed `video-script-writer/` folder from the host's skills directory. No package manager, registry entries or background services are created by this repository.

## Troubleshooting

If the skill does not appear, confirm the folder name and that `SKILL.md` sits directly inside it, not one level deeper. If the archive test fails, download `dist/video-script-writer.skill` again. Full fixes are in [Troubleshooting](troubleshooting.md).

## Related documentation

- [Usage](usage.md)
- [Dependencies and Prerequisites](dependencies.md)
- [Troubleshooting](troubleshooting.md)
- [Architecture and Workflow](architecture.md)
- [Maintenance](maintenance.md)
