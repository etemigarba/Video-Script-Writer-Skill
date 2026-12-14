# Dependencies and Prerequisites

## Prerequisite matrix

| Category | Requirement | Needed for | Status in this release |
|---|---|---|---|
| Agent runtime | An Agent Skills-compatible host that can load a folder containing `SKILL.md` | Loading and invoking the skill | Required. Claude Code and Codex documentation paths were verified on 2026-12-14; other clients were not individually tested. |
| Python 3 | Python 3 interpreter using only the standard library modules `re` and `sys` | Running `skills/video-script-writer/scripts/check_script.py` | Required only for the checker. Validated on Python 3.12.10 on Windows (`win32`). No `pip install`. |
| Repository files | A local clone or download of this repository | Installing `skills/video-script-writer/` or extracting `dist/video-script-writer.skill` | Required. |
| Network access | HTTPS access to clone or download the repository | Getting the files | Needed for download; not needed for drafting or checking a script after download, unless the chosen host requires network access. |
| Packages, accounts, API keys | None | Drafting and structurally checking a script | Not required. Never store keys or tokens in this repository. |
| Media tools | None | Drafting and structurally checking a script | Not required. No ffmpeg, browser or media SDK is used by the bundled files. |

The skill folder itself is plain Markdown, a fill-in Markdown template and one Python script. The `SKILL.md` file expects a host that can read a pasted or attached brief and return Markdown.

## What is not required

- No Node.js, npm or JavaScript runtime.
- No Python packages beyond the standard library; there is no `requirements.txt` and no virtual environment step.
- No account, licence key, API key or environment variable.
- No database, server, container, browser or media encoder.
- No specific image, video, voice, sound or music generation service. Those tools are chosen by the user for the downstream production step.

## Host and format documentation

These official pages were checked on **2026-12-14** and returned HTTP 200:

- [Claude Code skills documentation](https://code.claude.com/docs/en/skills) — documents personal and project skill folders.
- [Codex skills documentation](https://learn.chatgpt.com/docs/build-skills) — documents repository and user skill folders.
- [Agent Skills overview](https://agentskills.io) — explains the open `SKILL.md` folder format.

Reopen those pages before installing if vendor paths may have changed. This repository was not tested on every Agent Skills client, and direct `.skill` archive import is client-dependent.

## Optional downstream AI tools

`SKILL.md` names example tools the user may choose for generating media from the script. They are **not** dependencies of this repository, are not bundled, and were not tested for this release.

| Script column | Example tools named in `SKILL.md` | Role outside this repository |
|---|---|---|
| Image prompt | Midjourney, Flux | Generate scene keyframes |
| Video prompt | Veo, Kling, Runway, Sora | Generate establishing, main and exiting shots |
| Voiceover and dialogue | ElevenLabs | Generate narration and character voices |
| Sound effects | Not named as specific products | Generate ambience, foley and spot effects |
| Video effects | Not named as specific products | Create transitions, grades, titles and compositing |
| Soundtrack/music | Suno, Udio | Generate the score |

Any provider may be substituted according to the user's access, budget, policies and terms. Check each provider's current documentation, privacy terms, content policies, licence terms and pricing before uploading briefs, brand assets or generated media. Product names, where present, belong to their respective owners and are listed only as examples from the skill.

## Checker specifics

`skills/video-script-writer/scripts/check_script.py`:

- Takes exactly one argument: the path to a Markdown script file.
- Reads the file with the UTF-8 codec and uses only `re` and `sys`.
- Prints a pass or fail report to standard output.
- Exits with status 0 on pass, 1 on check failure and 2 on wrong argument count.
- Does not catch missing-file, permission or decoding exceptions; those surface as tracebacks.
- Makes no network requests, spawns no subprocesses and writes no files.

The checker's speech-rate constant is 2.6 words per second, while `SKILL.md` and `references/column-rules.md` state 2.5. It does not verify total runtime, timecode continuity, shot-duration sums, character-block repetition, visual consistency or music continuity. A green pass therefore does not remove the need for the manual Quality Checklist. See [Architecture and Workflow](architecture.md) and [Troubleshooting](troubleshooting.md).

## Versioning

`SKILL.md` declares only `name` and `description` in its YAML frontmatter. It contains no semantic version field. This repository therefore identifies the release by year and hash:

- Development year: **2026** (see [README](../README.md) for timestamp evidence).
- Archive: `dist/video-script-writer.skill`, SHA-256 `ec4612c13049596239e108a214949cc79a6a605bbbcf89c9b3d7a2fe74ea6ef6`.

No version number is invented here.

## Secrets and licence hygiene

- Do not commit `.env` files, API keys, tokens, passwords, client briefs or personal data.
- The MIT License covers this repository's contents. Optional third-party tools, fonts, music, voices, images and brand assets keep their own terms.
- The skill includes rules against inventing facts and against using real people's names or likenesses, copyrighted characters or third-party trademarks without authorisation. Those instructions do not replace legal review, rights clearance or fact-checking.
- Downstream outputs from AI tools can be inaccurate or may raise copyright, likeness, privacy or platform-policy issues. Review them before publishing.

## Related documentation

- [Installation](installation.md)
- [Usage](usage.md)
- [Architecture and Workflow](architecture.md)
- [Troubleshooting](troubleshooting.md)
- [Security Policy](../SECURITY.md)
