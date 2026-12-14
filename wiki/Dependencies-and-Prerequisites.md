# Dependencies and Prerequisites

## Required or commonly needed

| Requirement | Needed for | Notes |
|---|---|---|
| Agent Skills-compatible host | Loading and invoking the skill | Claude Code and Codex documentation paths were verified on 2026-12-14; other clients were not individually tested. |
| Python 3 | Running `check_script.py` only | Standard library only (`re`, `sys`); no `pip install`. Validated with Python 3.12.10 on Windows. |
| Local repository copy | Installing the skill folder or archive | Clone or download the repository. |
| Network access | Downloading the repository; optional external AI tools | Not needed to draft or structurally check a script after download, unless the host itself requires network access. |

No Node.js, npm, ffmpeg, database, server, container, browser or media encoder is required. No account or API key is required for this repository.

Host documentation checked on 2026-12-14:

- [Claude Code skills documentation](https://code.claude.com/docs/en/skills)
- [Codex skills documentation](https://learn.chatgpt.com/docs/build-skills)
- [Agent Skills overview](https://agentskills.io)

Reopen vendor documentation before installing in case paths have changed. Direct `.skill` archive import is client-dependent.

## Optional downstream AI tools

`SKILL.md` names example tools for the downstream media step. They are user-selected, external, not bundled and not tested by this repository.

| Purpose | Examples named in `SKILL.md` |
|---|---|
| Scene images | Midjourney, Flux |
| Scene video shots | Veo, Kling, Runway, Sora |
| Narration and voices | ElevenLabs |
| Soundtrack and music | Suno, Udio |

Sound-effect and video-effect tools are not named as specific products. Check each provider's current terms, privacy policy, content policy, licence and pricing before uploading briefs or brand assets. Product names belong to their respective owners.

## Checker notes

`check_script.py` accepts exactly one script path, reads UTF-8, prints a pass or fail report and exits 0, 1 or 2. It makes no network calls, writes no files and spawns no subprocesses. Missing, unreadable or non-UTF-8 files raise uncaught exceptions.

The checker is structural only. It allows up to 2.6 words per second even though the skill says 2.5, and it does not verify total runtime, timecode continuity, shot-duration sums, character-block repetition, visual-bible consistency or music continuity. Complete the manual Quality Checklist. See [Architecture](Architecture) and [Troubleshooting](Troubleshooting).

## Versioning

`SKILL.md` declares only `name` and `description`; it declares no semantic version. This repository identifies the release by development year **2026** and archive hash `ec4612c13049596239e108a214949cc79a6a605bbbcf89c9b3d7a2fe74ea6ef6`.

## Security and secrets

- Never commit API keys, tokens, passwords, `.env` files, client briefs or personal data.
- MIT covers this repository only; external tools, media, fonts, voices and brand assets keep their own terms.
- Skill instructions against inventing facts or misusing likenesses and trademarks do not replace fact-checking, rights clearance or legal review.
- AI-generated media can be inaccurate or raise copyright, likeness, privacy or platform-policy issues; review outputs before publishing.

## Next steps

- [Installation](Installation)
- [Usage](Usage)
- [Troubleshooting](Troubleshooting)
- [Home](Home)
