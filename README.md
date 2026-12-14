# Video Script Writer

**An Agent Skill that turns a video brief into an enterprise-grade, cinematic seven-column production script with a reusable Character Bible and a Python structural checker.**

## GitHub repository description

> Agent skill that turns a video brief into an enterprise-grade, cinematic seven-column script table: voiceover/dialogue, image, three-shot video, sound FX, video FX and music prompts, with a consistent Character Bible, documented assumptions, and a Python structural checker for Agent Skills hosts.

This description is 297 characters, within GitHub's 350-character repository description limit.

## Overview and problem solved

Writing a production-ready video script for AI-assisted production means producing more than narration. Each scene needs a keyframe prompt, three separate video-shot prompts, sound-effects direction, video-effects direction and music direction, while every character must look and sound the same in every prompt. Generic scripts leave those details vague, drop character consistency between scenes, or invent claims the brief never supplied.

**Video Script Writer** packages that work as an Agent Skill. It reads a video brief, locks a Character Bible and a visual bible, plans the runtime, and writes a single seven-column table in which every prompt is self-contained enough to paste into a separate AI tool. It records defaults as assumptions, marks unsupplied claims `[CLIENT TO CONFIRM]`, and asks for the video description rather than inventing a story when the brief is missing.

The skill writes and checks the script; it does not generate images, video, voice, sound or music. Those outputs depend on the external tools a user chooses.

## Key features

- **Seven-column script table:** scene number and timecode; narrator voiceover and character dialogue; image prompt; three-shot video prompt; sound FX prompt; video FX prompt; soundtrack/music prompt.
- **Exactly three labelled shots per scene:** `Scene N Establishing Shot:`, `Scene N Main Shot:` and `Scene N Exiting Shot:`.
- **Consistent characters:** a reusable Character Bible block is pasted word for word into every image and video prompt in which the character appears, with posture, mannerisms and voice kept in the Character Bible.
- **One visual bible per film:** palette, lighting logic, realism level, lens look, aspect ratio and colour grade.
- **Explicit assumptions:** missing optional inputs are filled from documented defaults and recorded; unsupplied facts are never invented.
- **Structural checker:** a Python 3 standard-library script, `check_script.py`, checks sections, table headers, row shape, empty cells, obvious placeholders, dialogue direction format, shot labels and one speech-rate rule.
- **Portable package:** the open Agent Skills folder layout (`SKILL.md`, `references/`, `assets/`, `scripts/`) plus an unchanged distributable `.skill` archive.
- **Free and open:** MIT License, with adoption, editing and refactoring permitted without further explicit permission.

## How the skill works

| Step | What the skill does |
|---|---|
| 1. Analyse the brief | Identifies the core message, audience, runtime, aspect ratio, tone, setting, brand elements, call to action and every character. If the video description is missing, it asks for it and stops. |
| 2. Plan the runtime | Assigns each scene 6–10 seconds, targets the requested runtime within ±10%, and limits speech to about 2.5 spoken words per second of scene length. |
| 3. Build the Character Bible | Records name, role, age range, ethnicity and skin tone, height and build, face, hair, eyes, fashion style, exact outfit, accessories, footwear, posture, mannerisms and voice quality; condenses attributes 2–10 into one reusable character block. |
| 4. Lock the visual bible | Fixes the colour palette, lighting logic, realism level, lens look, aspect ratio and colour grade for the whole film. |
| 5. Structure the story | Opens with a hook, builds up, reaches a turning point or value moment, and closes on the key message and call to action. |
| 6. Write the script table | Applies the seven column rules, the cinematography glossary and the output template. |
| 7. Verify | Runs `check_script.py` where Python is available, fixes reported errors, then reviews the manual quality checklist. |
| 8. Deliver | Returns Production Summary, Character Bible, Video Script Table and Assumptions, in that order. |

### Inputs and defaults

The video description is required. The other four inputs use the defaults below when omitted, and every default applied is listed under Assumptions.

| Input | Default when omitted |
|---|---|
| Length and format | Runtime 60–90 seconds; aspect ratio 16:9 |
| Audience | Business decision-makers |
| Call to action | Taken from the description; if none is supplied, end on the key message |
| Brand assets and tools | Brand-neutral, photorealistic, cinematic wording that works in general-purpose tools |

## Repository structure

```text
.
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
├── SECURITY.md
├── .gitignore
├── .gitattributes                     # LF text checkouts; binary handling for .skill archives
├── docs/                              # Detailed documentation and link-verification report
├── wiki/                              # Wiki-ready Markdown pages
├── skills/
│   └── video-script-writer/           # Browsable, byte-identical skill folder
│       ├── SKILL.md
│       ├── references/
│       ├── assets/
│       └── scripts/check_script.py
└── dist/
    └── video-script-writer.skill      # Original distributable archive, unchanged
```

Start with [`skills/video-script-writer/SKILL.md`](skills/video-script-writer/SKILL.md) for the operational instructions and [`docs/architecture.md`](docs/architecture.md) for a guided explanation.

## Quick start and installation

### 1. Get the files

Clone or download this repository and work from the repository root. The installable skill is the folder `skills/video-script-writer/`; `dist/video-script-writer.skill` is the packaged archive.

### 2. Install the skill folder

**Claude Code** loads personal skills from `~/.claude/skills/<skill-name>/` and project skills from `.claude/skills/<skill-name>/` (paths checked against the [Claude Code skills documentation](https://code.claude.com/docs/en/skills) on 2026-12-14).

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

For a project-scoped install, copy `skills/video-script-writer/` to `.claude/skills/video-script-writer/` inside your project.

**Codex** discovers repository skills under `.agents/skills/` and user skills under `$HOME/.agents/skills/` (checked against the [Codex skills documentation](https://learn.chatgpt.com/docs/build-skills) on 2026-12-14). Copy `skills/video-script-writer` to one of those locations, for example:

```bash
mkdir -p "$HOME/.agents/skills"
cp -R skills/video-script-writer "$HOME/.agents/skills/video-script-writer"
```

**Other Agent Skills clients:** follow the client's instructions for loading a folder that contains `SKILL.md` (see the [Agent Skills overview](https://agentskills.io) and [`docs/installation.md`](docs/installation.md)). Direct import of a `.skill` file is client-dependent; if your client does not import it, install the extracted folder.

### 3. Check the local tools

```bash
python3 --version
python3 skills/video-script-writer/scripts/check_script.py
```

Use `python` instead of `python3` on Windows systems where only `python` is available. Python 3.12.10 was used for this release's checks. Running `check_script.py` with no script argument prints its usage text and exits with status 2 by design; see [Running the checker](#running-the-checker) below for real runs. These install commands follow vendor documentation but were not executed against a clean host for this release.

### 4. Invoke the skill

- **Explicitly:** in a host that supports slash commands, type `/video-script-writer` followed by your brief. In Codex, select the skill with `/skills` or a `$` mention using the client interface, then send the brief.
- **Automatically:** paste a video brief or describe the script you need. A compatible host can load the skill from its description when the request asks for a video script, shot list, storyboard prompts or AI video production prompts.

## Prerequisites and dependencies summary

| Category | Requirement |
|---|---|
| Agent runtime | An Agent Skills-compatible host that loads a folder containing `SKILL.md`. Installation paths for Claude Code and Codex were checked in vendor documentation on 2026-12-14; other clients were not individually tested. |
| Python 3 (checker only) | Python 3 using only the standard library (`re`, `sys`). No `pip install` is needed. Validated with Python 3.12.10 on Windows. The skill can still draft scripts without the checker, but the structural check cannot run. |
| Packages, accounts, keys | None required for drafting or structurally checking a script. |
| Media tools and network | None required to write or check the Markdown script. Optional downstream AI tools named in the brief are separate services with their own accounts, terms and costs. |
| Optional downstream AI tools | Image, video, voice, sound-effect, visual-effect and music generators are chosen by the user. The skill lists examples such as Midjourney, Flux, Veo, Kling, Runway, Sora, ElevenLabs, Suno and Udio; none is bundled, tested, endorsed or required by this repository. |

The full prerequisite matrix and caveats are in [`docs/dependencies.md`](docs/dependencies.md).

## Usage examples

### Explicit request

```text
/video-script-writer Create a 45-second, 16:9 product film for our analytics app.
Audience: operations managers at mid-sized retailers.
Core message: weekly stock-outs fall when store managers see one live dashboard.
Call to action: book a 20-minute demo.
Characters: Amaka, Head of Operations.
Brand colours: emerald green #0B6E4F and warm cream #F5EFE6. No logo or fonts supplied.
Tools: generic image, video, voice and music generators.
```

### Automatic request

```text
Write a 60-second vertical video script with shot-by-shot AI prompts for our
customer-service team's onboarding campaign. Include a consistent character
bible and the music, sound and visual effects prompts.
```

### What you receive

1. **Production Summary:** title, logline, runtime, aspect ratio, audience, call to action and scene count.
2. **Character Bible:** one block per character, followed by the visual bible.
3. **Video Script Table:** one Markdown table with the seven required columns.
4. **Assumptions:** every applied default, filled-in detail and `[CLIENT TO CONFIRM]` item.

For a requested file or a script longer than about 10 scenes, the skill also delivers a document or spreadsheet with the same structure.

### Running the checker

```bash
python3 skills/video-script-writer/scripts/check_script.py path/to/script.md
```

On success the script prints one line such as `PASS: 6 scenes, structure verified.` and exits with status 0. On failure it prints `FAIL:` followed by one bullet per error and exits with status 1. A missing or unreadable file raises a Python traceback; wrong argument counts print the usage text and exit with status 2.

The checker is deliberately described as a **structural** check, not a complete validator. It verifies the four required section headings, the seven table headers in order, seven non-empty cells per row, obvious placeholder forms, dialogue line prefixes, three shot labels using the row's scene number, and a per-scene speech-rate limit. Its limits are documented under [Compatibility and limitations](#compatibility-and-limitations) and in [`docs/architecture.md`](docs/architecture.md).

## Development year

**Development year: 2026.**

Evidence from the source files (local time, UTC+01:00):

- `Prompt.txt` was created on 2026-12-14 at 15:57:29 and last modified on 2026-12-14 at 18:22:23.
- `video-script-writer.skill` was created on 2026-12-14 at 16:30:01 and modified at 16:30:02.
- Every ZIP entry under `video-script-writer/` carries a timestamp on 2026-12-14 between 16:27:06 and 16:27:52. ZIP timestamps are timezone-naive and have two-second resolution; they fall inside the same local creation window.

The MIT copyright year is 2026. See [`CHANGELOG.md`](CHANGELOG.md) for the release record.

## Compatibility and limitations

- **Skill format:** `SKILL.md` with YAML frontmatter (`name` and `description`) plus `references/`, `assets/` and `scripts/`; this matches the open Agent Skills folder layout.
- **Verified documentation, untested install commands:** Claude Code and Codex documentation pages were checked live on 2026-12-14. Installation commands in this README follow those pages but were not run on a clean host in this release. Other clients were not individually tested.
- **`.skill` archive import:** `dist/video-script-writer.skill` is a valid ZIP archive with a top-level `video-script-writer/` folder. Direct import of `.skill` files is client-dependent and is not claimed as a universal install method.
- **Structural checker, not a proofreader:** a passing run does not prove that the story matches the brief, that claims are supplied, or that every cell is high quality.
- **Speech-rate mismatch:** the skill documentation limits speech to 2.5 words per second, while `check_script.py` uses 2.6. A 10-second scene with 26 spoken words passes the checker even though it exceeds the documented limit; 27 words fails.
- **Unchecked runtime rules:** the checker does not sum scene lengths, compare them with the target runtime (±10%), verify continuous timecodes, or confirm that the three shot durations add up to the scene length.
- **Quote-dependent word count:** spoken words are counted only inside straight double quotation marks. Dialogue written without quotation marks is not counted, although the template shows quoted lines.
- **Manual consistency review:** Character Bible repetition, visual-bible consistency, music continuity, respectful casting, claim verification and the rest of the Quality Checklist must be reviewed by a person or by instructions outside the checker.
- **Ambiguous default runtime:** the omitted-runtime default is a range (60–90 seconds), while the workflow refers to one target runtime within ±10%. Confirm the intended target in the brief.
- **No semantic version:** `SKILL.md` declares no version field, so none is claimed for the skill.
- **No bundled media generation:** AI image, video, voice, sound and music tools are external; their availability, output quality, licences, privacy terms and costs are outside this repository's control.

## Documentation and wiki

- **Documentation:**
  - [Architecture and workflow](docs/architecture.md)
  - [Installation](docs/installation.md)
  - [Usage](docs/usage.md)
  - [Dependencies and prerequisites](docs/dependencies.md)
  - [Troubleshooting](docs/troubleshooting.md)
  - [Maintenance](docs/maintenance.md)
  - [Link verification report](docs/link-verification.md)
- **Wiki source pages:** start at [`wiki/Home.md`](wiki/Home.md)
  - [Installation](wiki/Installation.md)
  - [Dependencies and Prerequisites](wiki/Dependencies-and-Prerequisites.md)
  - [Usage](wiki/Usage.md)
  - [Architecture](wiki/Architecture.md)
  - [Troubleshooting](wiki/Troubleshooting.md)
  - [Maintenance](wiki/Maintenance.md)

The `wiki/` files are the source pages for the repository's GitHub wiki. See [`docs/maintenance.md`](docs/maintenance.md) for the update and publication steps.

## Related repositories

Other verified public repositories by the author, [Prof. Etemi Joshua Garba](https://github.com/etemigarba):

- [Video-Creation-Manager-Skill](https://github.com/etemigarba/Video-Creation-Manager-Skill) — orchestrates installed video-creation skills, including script, production and delivery stages.
- [Etemi-Prompt-Enhancer-Skill](https://github.com/etemigarba/Etemi-Prompt-Enhancer-Skill) — turns rough instructions into six-part prompts with roles, context, tasks, pitfalls, formats and a closing question.
- [etemi-create-skill-skill](https://github.com/etemigarba/etemi-create-skill-skill) — converts prompts and workflows into installable Agent Skills.
- [Agentic-Engineering-Skills](https://github.com/etemigarba/Agentic-Engineering-Skills) — technology-agnostic engineering skills across the software lifecycle.
- [Loop-Engineer-Skill](https://github.com/etemigarba/Loop-Engineer-Skill) — bounded, self-correcting agent task loops with verification and retry budgets.

Every external URL in this repository is listed and verified in [`docs/link-verification.md`](docs/link-verification.md). Repository self-references use relative links; no link points to an unverified page or 404 URL.

## Contributing

Contributions are welcome. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) for the source-of-truth rule, validation checklist and link-verification expectations. In short:

1. Keep `skills/video-script-writer/` byte-identical to `dist/video-script-writer.skill` unless you are intentionally repackaging a new skill version.
2. Do not edit the skill bundle to hide a known limitation; document the limitation or change the source bundle deliberately and record the new hashes.
3. Run the archive, checker, description-length and link checks before opening a pull request.

## License

Released under the [MIT License](LICENSE).

```text
Copyright (c) 2026 Prof. Etemi Joshua Garba
```

The repository is free and open source. Adoption, editing and refactoring require no explicit permission beyond the MIT License. You may use, copy, modify, merge, publish, distribute, sublicense and sell copies of the work, provided the copyright and permission notice are included in all copies or substantial portions of the software.

## Verification status

Verified on **2026-12-14**:

- `dist/video-script-writer.skill` is byte-identical to the source bundle; SHA-256 `ec4612c13049596239e108a214949cc79a6a605bbbcf89c9b3d7a2fe74ea6ef6`; ZIP integrity passes.
- All six extracted files under `skills/video-script-writer/` match their archive entries byte for byte.
- `check_script.py` was exercised with 13 temporary fixtures on Python 3.12.10: 9 passed and 4 failed as designed. The tests confirmed the strengths and the checker gaps listed above.
- The repository description is 297 characters; the MIT License text and copyright line were checked.
- Link results, counts and the excluded self-repository URL are recorded in [`docs/link-verification.md`](docs/link-verification.md).
- Neither `dist/video-script-writer.skill` nor any file under `skills/video-script-writer/` was modified during repository packaging.
