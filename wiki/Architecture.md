# Architecture

## Design intent

Video Script Writer turns a video brief into a self-contained seven-column production script. Each prompt is written to stand alone in a separate AI tool, characters repeat one reusable description block, and one visual bible fixes palette, lighting, realism, lens look, aspect ratio and grade. The skill writes and checks text; media generation happens in external tools.

## Components

| Component | Role |
|---|---|
| `SKILL.md` | Purpose, role, five inputs, defaults, eight-step workflow, rules, output format, quality checklist and bundle map |
| `references/column-rules.md` | Exact seven headers and required content for each column |
| `references/character-bible-guide.md` | Twelve character attributes, reusable character block, worked example and visual-bible attributes |
| `references/cinematography-glossary.md` | Shot types, angles, movements, lenses, depth of field, lighting, colour temperatures, transitions and pacing |
| `assets/script-template.md` | Fill-in output skeleton |
| `scripts/check_script.py` | Python 3 standard-library structural checker |
| `dist/video-script-writer.skill` | Unchanged distributable ZIP archive with top-level `video-script-writer/` folder |

The six files under `skills/video-script-writer/` are byte-identical to the archive members.

## Workflow

1. Analyse the brief: message, audience, runtime, aspect ratio, tone, setting, brand elements, call to action and characters.
2. Plan runtime: 6-10 seconds per scene, total within ±10% of target, speech about 2.5 words per second.
3. Build the Character Bible: all twelve attributes; collapse attributes 2-10 into one reusable character block.
4. Lock the visual bible: one palette, lighting logic, realism level, lens look, aspect ratio and grade.
5. Structure the story: hook, build-up, turning point or value moment, key message and call to action.
6. Write the script table using the column rules, glossary and template.
7. Verify with `check_script.py` when Python is available, then review the manual Quality Checklist.
8. Deliver Production Summary, Character Bible, Video Script Table and Assumptions. Add a document or spreadsheet for file requests or scripts over about 10 scenes.

## Inputs and stop condition

The video description is required. If it is missing, the skill asks for it and stops rather than inventing a story. Optional inputs default to 60-90 seconds, 16:9, business decision-makers, call to action from the description (or key message), and a brand-neutral photorealistic cinematic look. Every applied default and filled-in detail is listed under Assumptions.

## Seven-column output

| Column | Content |
|---|---|
| 1 | Scene number and timecode range |
| 2 | Narrator voiceover and character monologue/dialogue with speaker and voice direction |
| 3 | One keyframe image prompt |
| 4 | Three labelled video prompts: Establishing, Main, Exiting |
| 5 | Sound-effects prompt with timing, levels and transition |
| 6 | Video-effects prompt with transitions, grade, graphics, text, particles, light and compositing |
| 7 | Soundtrack/music prompt with genre, mood, BPM, key, instruments, dynamics and shape |

## Checker

`check_script.py` uses only `re` and `sys` and was validated on Python 3.12.10. It checks required section headings, exact table headers, seven non-empty cells per row, simple placeholder forms, scene-number prefix, dialogue prefix syntax, three shot labels for the row's scene number, and a quoted-speech rate limit of 2.6 words per second.

### Validation result on this release

Thirteen fixtures were exercised: 9 passed and 4 failed as designed. Missing shot labels, an empty cell and malformed dialogue correctly failed.

### Known limitations

| Limitation | Effect |
|---|---|
| Documentation limits speech to 2.5 words/second; checker uses 2.6 | 26 words in a 10-second scene passes wrongly; 27 fails |
| No runtime total check | Scene lengths can miss the ±10% target and still pass |
| No timecode continuity check | Gaps and overlaps pass |
| No shot-duration check | Missing or non-summing durations pass |
| Quote-only word counting | Unquoted dialogue counts as zero words |
| No Character Bible or visual-bible checks | Missing character blocks and inconsistent visuals pass |
| Default runtime is a range | 60-90 seconds conflicts with one-target ±10% rule |
| Bracket syntax only for voice direction | `[x]` passes without tone, energy or emotion |
| Scene/row order unchecked | Row 1 labelled scene 7 with Scene 7 shots passes |
| Pipe characters split cells; placeholder list is narrow | Some valid cells fail; some placeholders pass |
| Uncaught file errors | Missing or non-UTF-8 file raises a traceback |

These are documented limitations of the unchanged bundle, not patched behaviour.

## Portability

The skill uses the Agent Skills folder layout and does not depend on a specific media tool. Claude Code and Codex documentation paths were verified on 2026-12-14; other clients were not individually tested. Direct `.skill` import is client-dependent. `SKILL.md` declares no semantic version.

## Next steps

- [Installation](Installation)
- [Usage](Usage)
- [Troubleshooting](Troubleshooting)
- [Home](Home)
