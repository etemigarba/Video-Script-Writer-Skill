# Installation

## What to install

Install the folder `skills/video-script-writer/` from the repository. It contains `SKILL.md`, `references/`, `assets/` and `scripts/check_script.py`. The archive `dist/video-script-writer.skill` is the same skill packaged as a ZIP file with a top-level `video-script-writer/` folder.

## Compatibility summary

Official loading locations below were checked on **2026-12-14**.

| Environment | Status | Loading location and invocation |
|---|---|---|
| Claude Code | Documentation verified | Personal: `~/.claude/skills/video-script-writer/`; project: `.claude/skills/video-script-writer/`; invoke `/video-script-writer`. See the [Claude Code skills documentation](https://code.claude.com/docs/en/skills). |
| Codex | Documentation verified | Repository: `.agents/skills/video-script-writer/`; user: `$HOME/.agents/skills/video-script-writer/`; select through the skill picker or mention interface. See the [Codex skills documentation](https://learn.chatgpt.com/docs/build-skills). |
| Other Agent Skills clients | Format-level compatibility; not individually tested | Follow the client's instructions for loading a folder with `SKILL.md`. See [Agent Skills](https://agentskills.io). |
| Direct `.skill` import | Client-dependent; not universally verified | Use only if your client imports `.skill` ZIP bundles; otherwise install the extracted folder. |

The copy commands follow vendor documentation but were not run on a clean host for this release.

## Claude Code

From the repository root:

```bash
# Personal install (macOS, Linux, or Git Bash)
mkdir -p ~/.claude/skills
cp -R skills/video-script-writer ~/.claude/skills/video-script-writer
```

```powershell
# Personal install (Windows PowerShell)
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force "skills\video-script-writer" "$HOME\.claude\skills\video-script-writer"
```

For project scope, copy the folder to `.claude/skills/video-script-writer/` in your project. If the skill does not appear, reload skills or restart the client.

## Codex

Codex documentation lists repository skills in `.agents/skills/` and user skills in `$HOME/.agents/skills/`.

```bash
# User-level install (macOS or Linux)
mkdir -p "$HOME/.agents/skills"
cp -R skills/video-script-writer "$HOME/.agents/skills/video-script-writer"

# Repository-level install
mkdir -p .agents/skills
cp -R skills/video-script-writer .agents/skills/video-script-writer
```

On Windows PowerShell, use `New-Item -ItemType Directory -Force` and `Copy-Item -Recurse -Force` with `$HOME\.agents\skills`. Restart or refresh the client if the skill is not listed.

## Validate the installation

```bash
python3 --version
python3 skills/video-script-writer/scripts/check_script.py
```

Use `python` instead of `python3` where needed. Python 3.12.10 was used for this release's checks. With no argument, the checker prints its usage text and exits with status 2 by design. To run a real check:

```bash
python3 skills/video-script-writer/scripts/check_script.py path/to/script.md
```

Expected pass output: `PASS: N scenes, structure verified.` and exit status 0.

## If direct archive import is needed

Test the archive first:

```bash
python3 -m zipfile -t dist/video-script-writer.skill
```

No output means success. If your client cannot import `.skill` files, extract the archive and copy the extracted `video-script-writer/` folder into your skills directory.

## Next steps

- Read [Dependencies and Prerequisites](Dependencies-and-Prerequisites) before production.
- Learn invocation, inputs and checker commands in [Usage](Usage).
- Return to [Home](Home).
