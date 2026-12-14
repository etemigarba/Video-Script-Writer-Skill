# Video Script Writer Wiki

Welcome to the wiki for **Video Script Writer**, an Agent Skill that turns a video brief into an enterprise-grade, cinematic seven-column production script with a consistent Character Bible and a Python structural checker.

The skill writes the script and prompts; it does not generate images, video, voice, sound or music. Every prompt is written to stand alone when pasted into a separate AI tool.

## Wiki pages

- [Installation](Installation) - install the skill folder for Claude Code, Codex or another Agent Skills client, and verify the bundle.
- [Dependencies and Prerequisites](Dependencies-and-Prerequisites) - required host and Python 3, optional downstream AI tools, versioning and secrets rules.
- [Usage](Usage) - explicit and automatic invocation, inputs, defaults, outputs, examples and checker commands.
- [Architecture](Architecture) - components, workflow, seven-column table, checker coverage and limitations.
- [Troubleshooting](Troubleshooting) - installation, archive, checker and link problems with fixes.
- [Maintenance](Maintenance) - source-of-truth copies, validation, repackaging, link checks and wiki publication.

## At a glance

| Item | Value |
|---|---|
| Skill name | `video-script-writer` |
| Format | Agent Skills folder: `SKILL.md` plus `references/`, `assets/`, `scripts/` |
| Script layout | One table with seven columns and three labelled video shots per scene |
| Core inputs | Video description required; runtime, aspect ratio, audience, call to action, brand assets and tools optional |
| Checker | `check_script.py`: Python 3 standard library only; structural checks, not a complete validator |
| Archive | `dist/video-script-writer.skill`, 11,628 bytes, SHA-256 `ec4612c13049596239e108a214949cc79a6a605bbbcf89c9b3d7a2fe74ea6ef6` |
| Development year | 2026 |
| License | MIT - Copyright (c) 2026 Prof. Etemi Joshua Garba |
| Author | Prof. Etemi Joshua Garba |

## Quick start

1. Copy the repository's `skills/video-script-writer/` folder into your agent's skills directory. See [Installation](Installation).
2. Confirm Python 3 is available and run the checker usage check:

   ```bash
   python3 skills/video-script-writer/scripts/check_script.py
   ```

   It prints usage text and exits with status 2 by design. Use `python` on Windows where `python3` is unavailable.
3. Invoke `/video-script-writer` with a brief in a slash-command host, or describe your video task and let a compatible host load the skill automatically. See [Usage](Usage).

## Important notes

- The video description is required; the skill is instructed to ask for it and stop rather than invent a story.
- Python 3 is required only for `check_script.py`. No packages, accounts, API keys or media tools are required to draft or structurally check a script.
- The checker allows speech up to 2.6 words per second while the skill documentation says 2.5. It also does not verify total runtime, continuous timecodes, shot-duration sums or Character Bible repetition. Complete the manual Quality Checklist. See [Architecture](Architecture) and [Troubleshooting](Troubleshooting).
- Examples of downstream tools in `SKILL.md` are optional, external and not tested or bundled by this repository.
- `SKILL.md` declares no semantic version.

## Related verified repositories

- [Video-Creation-Manager-Skill](https://github.com/etemigarba/Video-Creation-Manager-Skill) - orchestrates installed video-creation skills.
- [Etemi-Prompt-Enhancer-Skill](https://github.com/etemigarba/Etemi-Prompt-Enhancer-Skill) - turns rough instructions into six-part prompts.
- [etemi-create-skill-skill](https://github.com/etemigarba/etemi-create-skill-skill) - converts prompts and workflows into installable Agent Skills.
- [Agentic-Engineering-Skills](https://github.com/etemigarba/Agentic-Engineering-Skills) - technology-agnostic engineering skills across the software lifecycle.
- [Loop-Engineer-Skill](https://github.com/etemigarba/Loop-Engineer-Skill) - bounded, self-correcting agent task loops.

Author profile: [Prof. Etemi Joshua Garba](https://github.com/etemigarba).

## License

This project is free and open source under the MIT License. Adoption, editing and refactoring require no explicit permission beyond the license terms.
