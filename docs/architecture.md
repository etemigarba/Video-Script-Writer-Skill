# Architecture and Workflow

## Purpose

`video-script-writer` turns a supplied video brief into a production-ready Markdown script laid out as a seven-column table. Every cell is written so its prompt can be pasted on its own into a separate AI image, video, voice, sound-effect, visual-effect or music tool. The skill does not call those tools; it produces the direction those tools receive.

The bundle follows the open Agent Skills folder layout: one `SKILL.md` entry point with YAML frontmatter, plus `references/`, `assets/` and `scripts/` loaded only when needed.

## Design principles

- **Self-contained prompts:** each image, shot, sound, visual-effect and music prompt repeats the information it needs, including full character blocks.
- **Strict character consistency:** attributes 2-10 of each character become one reusable prompt sentence copied word for word wherever the character appears.
- **One visual bible per film:** palette, lighting, realism, lens look, aspect ratio and colour grade stay fixed across scenes.
- **No invented facts:** missing optional inputs use documented defaults and are recorded; unsupplied claims are marked `[CLIENT TO CONFIRM]`.
- **Stop on missing core input:** if no video description is supplied, the skill asks for it and stops.
- **Honest validation:** the bundled checker performs structural checks only, and its limits are documented rather than hidden.

## Components

| Component | Path | Role |
|---|---|---|
| Skill entry point | `skills/video-script-writer/SKILL.md` | Purpose, role, inputs, defaults, eight-step workflow, rules, output format, quality checklist and bundle map |
| Column rules | `skills/video-script-writer/references/column-rules.md` | Exact headers and required content order for each of the seven columns |
| Character and visual bible guide | `skills/video-script-writer/references/character-bible-guide.md` | Twelve character attributes, the reusable character-block rule and visual-bible attributes |
| Cinematography glossary | `skills/video-script-writer/references/cinematography-glossary.md` | Shot types, camera angles, movements, lenses, depth of field, lighting, colour temperatures, transitions and pacing |
| Output template | `skills/video-script-writer/assets/script-template.md` | Fill-in skeleton for the summary, bibles, table and assumptions |
| Structural checker | `skills/video-script-writer/scripts/check_script.py` | Python 3 standard-library script that checks a finished Markdown script |
| Distributable archive | `dist/video-script-writer.skill` | Unchanged ZIP package with top-level folder `video-script-writer/` |

The folder `skills/video-script-writer/` is a byte-identical extraction of `dist/video-script-writer.skill`. Neither copy was modified during repository packaging.

## Inputs and defaults

The video description is required. The remaining inputs are optional and fall back to these defaults, each recorded as an assumption:

| Input | Role | Default |
|---|---|---|
| 1. Video description | Story, subject, company or product, core message, setting, characters | Required; ask and stop if missing |
| 2. Length and format | Target runtime and aspect ratio | 60-90 seconds; 16:9 |
| 3. Audience | Who watches the video | Business decision-makers |
| 4. Call to action | What viewers should do at the end | Taken from the description; otherwise end on the key message |
| 5. Brand assets and tools | Colours, logo, tagline, fonts, chosen AI tools | Brand-neutral, photorealistic, cinematic wording for general-purpose tools |

An attachment that is actually a prompt rather than a brief is checked for a video description before work begins.

## End-to-end workflow

1. **Analyse the brief:** extract the core message, audience, runtime, aspect ratio, tone, setting, brand elements, call to action and every character.
2. **Plan the runtime:** assign 6-10 seconds per scene, target the requested runtime within ±10%, and keep speech to about 2.5 words per second of scene length.
3. **Build the Character Bible:** capture all twelve attributes; collapse attributes 2-10 into one reusable character block. Fill omitted details with fitting choices and record them as assumptions.
4. **Lock the visual bible:** choose one palette, lighting logic, realism level, lens look, aspect ratio and grade.
5. **Structure the story:** hook, build-up, turning point or value moment, key message and call to action.
6. **Write the table:** follow the column rules, draw vocabulary from the glossary and fill the template.
7. **Verify:** run `check_script.py` if a shell is available, fix reported errors, then review the manual Quality Checklist.
8. **Deliver:** Production Summary, Character Bible (including visual bible), Video Script Table and Assumptions, in that order. Also deliver a document or spreadsheet with the same structure when the user asks for a file or the script exceeds about 10 scenes.

## The seven-column table

| Column | Header | Core rule |
|---|---|---|
| 1 | `SCENE NUMBER` | Scene number plus continuous timecode range, for example `3 (0:14-0:22)` |
| 2 | `NARRATOR VOICEOVER AND CHARACTER MONOLOGUE/DIALOGUE TEXT` | Narrator carries the story; each line opens with `SPEAKER:` and `[tone, energy, emotion]`; speech capped at 2.5 words per second; use `[No dialogue — visual and music carry the scene]` when silent |
| 3 | `PROMPT FOR CREATING SCENE IMAGE` | One keyframe prompt, ideally 80-150 words, covering medium and realism, subject and action, full character blocks, setting, composition, camera angle/lens/depth of field, lighting with Kelvin temperature, palette, mood and aspect ratio |
| 4 | `PROMPT FOR CREATING SCENE VIDEO` | Exactly three labelled prompts: `Scene N Establishing Shot:`, `Scene N Main Shot:`, `Scene N Exiting Shot:`; each names shot type, angle, movement, action, full character blocks, lighting, mood and duration; durations sum to the scene length |
| 5 | `PROMPT FOR GENERATING SOUND FX` | Ambient bed, foley and spot effects with timing (`at Main Shot` or timecode), relative volumes and transition into the next scene |
| 6 | `PROMPT FOR GENERATING VIDEO FX` | Transition in and out, one colour grade, motion graphics, exact on-screen text and lower thirds with font and colour, particles, light effects and compositing with timing |
| 7 | `PROMPT FOR GENERATING SOUNDTRACK/MUSIC` | Genre, mood, BPM, key, instruments, dynamics, enter/build/hold/resolve shape; one coherent score across the film peaking before the call to action |

## Data flow

```text
Video brief and optional assets
            |
            v
   SKILL.md intake, defaults and stop check
            |
            +--> Character Bible + Visual Bible
            |
            +--> Production Summary
            |
            +--> Seven-column Video Script Table
            |
            +--> Assumptions and [CLIENT TO CONFIRM] items
            |
            v
   Markdown script --(optional)--> check_script.py --> PASS / FAIL report
            |
            v
   Prompts pasted separately into external AI tools (outside this repository)
```

## Checker coverage and limits

`check_script.py` requires exactly one argument, the path to a Markdown script. It reads the file as UTF-8 and reports errors with exit status 1, a pass message with exit status 0, or usage text with exit status 2 when the argument count is wrong. It uses only `re` and `sys` and was validated on Python 3.12.10.

**What it checks**

- Required section headings, case-insensitive: Production Summary, Character Bible, Video Script Table, Assumptions.
- A table whose header row exactly matches the seven required headers in order.
- Seven cells per row; no empty cells; rejection of brace spans, the word `TBD`, a whole-cell ellipsis or a bracketed ellipsis.
- Scene cell begins with digits.
- Every dialogue line split by `<br>` either begins with `[No dialogue` or matches `SPEAKER: [direction]`, where the speaker label is uppercase letters with limited punctuation and the bracket is non-empty.
- For the scene number in the row, the labels `Scene N Establishing Shot:`, `Scene N Main Shot:` and `Scene N Exiting Shot:` are present, and exactly three `Scene <digits> <word> Shot:` labels appear.
- If a hyphen or en dash timecode range is present, straight double-quoted speech is counted and rejected when it exceeds 2.6 words per second.

**What it does not check**

The critical review found the following gaps. None blocks publication because the skill itself labels the checker structural and requires a manual Quality Checklist, but users must not treat a pass as complete validation.

| Area | Finding | Severity | Evidence (archive-relative) |
|---|---|---|---|
| Voice-rate threshold | Documentation caps speech at 2.5 words/second; checker uses 2.6. A 10 s scene with 26 words passes; 27 fails. | High | `SKILL.md:33`; `references/column-rules.md:23`; `scripts/check_script.py:21,95` |
| Total runtime | Scene lengths are never summed or compared with the target (±10%). An 8 s script labelled Runtime 00:20, and a 16 s script with a 10 s target, both pass. | High | `SKILL.md:33,65`; `scripts/check_script.py:89-96` |
| Word-count bypass | Only straight double-quoted text is counted; the column rules do not require quotes. 100 unquoted words in an 8 s scene passes. | Medium | `references/column-rules.md:20-23`; `assets/script-template.md:22`; `scripts/check_script.py:93` |
| Shot durations | Prompts without durations, or durations that do not sum to the scene length, pass. | Medium | `references/column-rules.md:44`; `scripts/check_script.py:81-87` |
| Timecode continuity | Gaps, overlaps and ordering pass; 0:00-0:08 followed by 0:20-0:28 passes. | Medium | `references/column-rules.md:16`; `scripts/check_script.py:90` |
| Consistency guarantees | Character-block repetition, visual-bible consistency and score continuity are unchecked; cells only need to be non-empty. | Medium | `SKILL.md:69-71`; `scripts/check_script.py:62-66` |
| Default runtime ambiguity | Default 60-90 seconds is a range, while the workflow and rules assume one target (±10%, do not exceed). | Medium | `SKILL.md:23,33,52` |
| Voice direction syntax | Any non-empty bracket passes, including `[x]`; energy vocabulary and tone/emotion content are not enforced. | Low | `references/column-rules.md:21`; `scripts/check_script.py:78` |
| Scene numbering | Row order is not tied to scene numbers; row 1 labelled scene 7 with Scene 7 shot labels passes. | Low | `scripts/check_script.py:57,68-71,84` |
| Table and placeholder parsing | Literal pipe characters split cells with no escaping rule; placeholder detection misses forms such as `[TBC]` or the word "placeholder". | Low | `scripts/check_script.py:20,24-26`; `references/column-rules.md` has no pipe rule |
| CLI robustness | Missing, unreadable or non-UTF-8 input raises an uncaught exception; usage exists only in the module docstring. | Low | `scripts/check_script.py:30,111-114` |

Paths and line numbers above refer to the unchanged archive members under `video-script-writer/`. The repository copy has the same line numbers because it is byte-identical.

## Portability and invocation

- The skill is a folder containing `SKILL.md`, so any host that implements the Agent Skills folder convention can load it from its documented skills directory.
- Claude Code and Codex documentation paths were verified on 2026-12-14; see [Installation](installation.md).
- Direct `.skill` archive import is client-dependent. The archive is a standard ZIP with a top-level `video-script-writer/` folder and can always be extracted manually.
- `SKILL.md` declares no semantic version and does not restrict tool use; it expects the host to be able to read pasted or attached briefs and produce Markdown.

## Known architectural limitations

- **Document generation is delegated:** the instruction to deliver a document or spreadsheet for more than about 10 scenes has no bundled converter; it depends on tools available in the host.
- **Checker is a single-pass regex parser:** it does not parse Markdown tables generally, handle escaped pipes or validate prose quality.
- **No performance benchmarks:** the checker is tiny and linear over input lines; no separate performance test suite is bundled.
- **No automatic updates:** the repository has no package manager or auto-update mechanism; users update by replacing the installed skill folder.

## Related documentation

- [Installation](installation.md)
- [Usage](usage.md)
- [Dependencies and Prerequisites](dependencies.md)
- [Troubleshooting](troubleshooting.md)
- [Maintenance](maintenance.md)
- [Link Verification Report](link-verification.md)
