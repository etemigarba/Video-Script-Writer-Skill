# Usage

## Invoking the skill

**Explicitly:** in a slash-command host, type `/video-script-writer` followed by the brief. In Codex, select the skill through the skill picker (`/skills`) or a `$` mention, then send the brief.

```text
/video-script-writer Create a 45-second, 16:9 product film for our analytics app.
Audience: operations managers at mid-sized retailers.
Core message: weekly stock-outs fall when store managers see one live dashboard.
Call to action: book a 20-minute demo.
Characters: Amaka, Head of Operations.
Brand colours: emerald green #0B6E4F and warm cream #F5EFE6.
Tools: generic image, video, voice and music generators.
```

**Automatically:** describe the video task or paste a brief. A compatible host can load the skill from its description when the request asks for a video script, shot list, storyboard prompts or AI video production prompts.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Video description | Yes | Story, subject, company or product, core message, setting and characters. If missing, the skill asks and stops. |
| Length and format | Optional | Defaults to 60-90 seconds and 16:9. |
| Audience | Optional | Defaults to business decision-makers. |
| Call to action | Optional | Taken from the description, or end on the key message. |
| Brand assets and tools | Optional | Colours, logo, tagline, fonts and chosen AI tools. Defaults to brand-neutral, photorealistic, cinematic wording. |

Defaults and filled-in details are recorded under Assumptions. If runtime is omitted, confirm one target runtime because the 60-90 second default is a range while the workflow refers to one target within ±10%.

## What you receive

1. **Production Summary:** title, logline, runtime, aspect ratio, audience, call to action and scene count.
2. **Character Bible:** reusable character blocks, posture and mannerisms, voice quality, and the visual bible.
3. **Video Script Table:** seven columns covering scene/timecode, voiceover and dialogue, image prompt, three-shot video prompt, sound FX, video FX and soundtrack/music.
4. **Assumptions:** applied defaults, filled-in details and `[CLIENT TO CONFIRM]` items.

If you request a file, or the script exceeds about 10 scenes, the skill also delivers a document or spreadsheet with the same structure using the host's tools.

## Table rules

- Scenes last 6-10 seconds; total length is within ±10% of the target runtime; timecodes are continuous.
- Every spoken line begins with an uppercase speaker label and `[tone, energy, emotion]`. Energy is low, mid-energy, high or rising/falling.
- Each scene has one keyframe image prompt, ideally 80-150 words, with full character blocks and visual-bible details.
- Each scene has exactly three labelled video prompts: `Scene N Establishing Shot:`, `Scene N Main Shot:` and `Scene N Exiting Shot:`. Their durations add up to the scene length.
- Sound FX covers ambience, foley, spot effects, timing, relative volume and transition to the next scene.
- Video FX covers transitions, one colour grade, motion graphics, on-screen text, particles, light effects and compositing.
- Music covers genre, mood, BPM, key, instruments, dynamics and enters/builds/holds/resolves; one coherent score runs through the film.
- No facts, statistics, quotations, awards, client names or brand claims are invented; missing claims are marked `[CLIENT TO CONFIRM]`.
- The full character block is repeated word for word in every image and video prompt where the character appears.

## Checker commands

```bash
# Usage text (exit status 2 by design)
python3 skills/video-script-writer/scripts/check_script.py

# Check a finished script
python3 skills/video-script-writer/scripts/check_script.py path/to/script.md
```

Use `python` where `python3` is unavailable. A valid fixture prints `PASS: 1 scenes, structure verified.` and exits 0. Failures print `FAIL:` with bullet errors and exit 1.

### Checker results observed in release testing

| Case | Result |
|---|---|
| Valid 8-second fixture, 4 quoted words | PASS |
| 10-second scene, 25 words | PASS |
| 10-second scene, 26 words (2.6 words/second) | PASS, although documentation limit is 2.5 |
| 10-second scene, 27 words | FAIL (max about 26) |
| Summary runtime 00:20 with one 8-second scene | PASS, runtime total unchecked |
| Timecode gap 0:00-0:08 to 0:20-0:28 | PASS, continuity unchecked |
| 100 unquoted words in an 8-second scene | PASS, quote-only counting |
| Shot prompts without durations | PASS, shot-duration sum unchecked |
| Missing Exiting label | FAIL |
| Empty sound FX cell | FAIL |
| First row labelled scene 7 with Scene 7 shots | PASS, row order unchecked |
| Two 8-second scenes against 10-second target | PASS, runtime total unchecked |
| Lowercase speaker label | FAIL |

A pass does not replace the manual Quality Checklist. Check runtime, continuity, shot durations, quoted speech, character-block repetition, visual consistency, music continuity, scene ordering and voice-direction content yourself. See [Architecture](Architecture) and [Troubleshooting](Troubleshooting).

## Limitations

- Checker threshold 2.6 versus documented 2.5.
- No automated total-runtime, continuity, shot-duration or Character Bible checks.
- Unquoted dialogue escapes word counting.
- Default runtime is a range.
- Optional AI tools are external and not tested.
- No semantic version is declared in `SKILL.md`.

## Next steps

- [Architecture](Architecture)
- [Dependencies and Prerequisites](Dependencies-and-Prerequisites)
- [Troubleshooting](Troubleshooting)
- [Home](Home)
