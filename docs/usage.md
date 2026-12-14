# Usage

## Invoking the skill

**Explicitly:** in a host that supports slash commands, type `/video-script-writer` followed by the brief. In Codex, select the skill through the client's skill picker (`/skills`) or a `$` mention, then send the brief.

```text
/video-script-writer Create a 45-second, 16:9 product film for our analytics app.
Audience: operations managers at mid-sized retailers.
Core message: weekly stock-outs fall when store managers see one live dashboard.
Call to action: book a 20-minute demo.
Characters: Amaka, Head of Operations.
Brand colours: emerald green #0B6E4F and warm cream #F5EFE6.
Tools: generic image, video, voice and music generators.
```

**Automatically:** describe the video task or attach a brief. A compatible host can load the skill when the request matches its description, for example:

```text
Write a 60-second vertical video script with shot-by-shot AI prompts for our
customer-service team's onboarding campaign. Keep the character description
consistent and include sound, visual effects and music prompts.
```

## Inputs

| # | Input | Required | What to supply |
|---|---|---|---|
| 1 | Video description | Yes | Story, subject, company or product, core message, setting and characters. If this is missing, the skill asks for it and stops. |
| 2 | Length and format | Optional | Target runtime and aspect ratio (16:9, 9:16, 1:1 and so on). |
| 3 | Audience | Optional | Who will watch the video and what they already know. |
| 4 | Call to action | Optional | What viewers should do at the end. |
| 5 | Brand assets and tools | Optional | Brand colours, logo, tagline, fonts and the AI tools you intend to use. |

An attached file that turns out to be a prompt rather than a brief is checked for a video description before the skill starts.

### Defaults applied when optional inputs are omitted

| Input | Default |
|---|---|
| Runtime | 60-90 seconds |
| Aspect ratio | 16:9 |
| Audience | Business decision-makers |
| Call to action | Taken from the description; if absent, end on the key message |
| Look | Brand-neutral, photorealistic and cinematic wording that works in general-purpose tools |

Every default, filled-in character detail and `[CLIENT TO CONFIRM]` item is listed under Assumptions. When runtime is omitted, treat the 60-90 second range as a gap to confirm: the skill's ±10% target rule is clearer with a single runtime, for example 75 seconds.

## What you receive

1. **Production Summary:** title, one-sentence logline, runtime, aspect ratio, audience, call to action and number of scenes.
2. **Character Bible:** each character's name and role, reusable character block, posture and mannerisms, and voice quality, followed by the visual bible (palette, lighting logic, realism, lens look, aspect ratio and grade).
3. **Video Script Table:** one Markdown table with the seven required columns. Inside cells, `<br>` separates dialogue lines and the three video shots.
4. **Assumptions:** every default applied, every detail filled in and every `[CLIENT TO CONFIRM]` claim.

If you ask for a file, or the script runs beyond about 10 scenes, the skill also delivers the same content as a document or spreadsheet using the host's available tools.

## Script rules at a glance

- **Scenes:** 6-10 seconds each; scene lengths total the target runtime within ±10%; timecodes run continuously; no speech over about 2.5 words per second.
- **Dialogue:** every spoken line starts with an uppercase speaker label and colon, followed by a bracketed voice direction covering tone, energy and emotion. Energy is one of low, mid-energy, high or rising/falling. Silent scenes use `[No dialogue — visual and music carry the scene]`.
- **Image prompt:** one keyframe prompt per scene, ideally 80-150 words, covering medium/realism, subject/action, full character blocks, setting/props/brand elements, composition, camera angle/lens/depth of field, lighting with source/direction/quality/Kelvin, palette, mood and aspect ratio.
- **Video prompt:** exactly three labelled shots per scene: `Scene N Establishing Shot:`, `Scene N Main Shot:` and `Scene N Exiting Shot:`. Each names shot type, angle, movement, action, full character blocks for characters present, lighting, mood and duration in seconds; the three durations add up to the scene length.
- **Sound FX:** ambient bed, foley and spot effects with timing and relative volume, plus how sound transitions to the next scene.
- **Video FX:** transition in/out, one colour grade, motion graphics, exact on-screen text and lower thirds with font and colour, particles, light effects and compositing with timing.
- **Music:** genre, mood, BPM, key, instruments, dynamics and enter/build/hold/resolve shape; one coherent score across the film peaking before the call to action.
- **Facts and people:** invent no facts, statistics, quotations, awards, client names or brand claims; mark missing claims `[CLIENT TO CONFIRM]`; do not use real people's names or likenesses, copyrighted characters or third-party trademarks; use the client's own brand assets only when supplied.

The authoritative wording is in `skills/video-script-writer/references/column-rules.md` and `skills/video-script-writer/SKILL.md`.

## Running the checker

The checker is optional but recommended. It needs Python 3 and the finished Markdown file:

```bash
python3 skills/video-script-writer/scripts/check_script.py path/to/script.md
```

On Windows, use `python` if `python3` is not on the path. Exit statuses:

| Status | Meaning |
|---|---|
| 0 | Every implemented check passed; output begins `PASS: N scenes, structure verified.` |
| 1 | One or more checks failed; output begins `FAIL:` and lists each error |
| 2 | Wrong number of arguments; the usage docstring is printed |

A missing, unreadable or non-UTF-8 file is not handled gracefully: Python prints a traceback and exits non-zero.

### What the checker verifies

- The four section headings exist, case-insensitive: Production Summary, Character Bible, Video Script Table, Assumptions.
- The first table containing `SCENE NUMBER` has the seven headers in the exact required order.
- Every row has seven cells; no cell is empty; cells matching brace spans, the word `TBD`, a whole-cell ellipsis or a bracketed ellipsis are rejected.
- The scene cell starts with a number.
- Dialogue lines separated by `<br>` either start with `[No dialogue` or start with an uppercase speaker label, colon and a non-empty square-bracket direction.
- The video cell contains the three labels for the row's scene number and exactly three `Scene <digits> <word> Shot:` labels.
- When the scene cell contains a hyphen or en dash timecode, straight double-quoted speech is counted and rejected above 2.6 words per second.

### What a pass does not prove

A pass is not a complete validation. The release tests confirmed these gaps:

| Scenario tested | Documented rule | Checker result |
|---|---|---|
| 10-second scene, 25 words | At or below 2.5 words/second | PASS |
| 10-second scene, 26 words (2.6 words/second) | Exceeds documented 2.5 limit | PASS — defect |
| 10-second scene, 27 words | Exceeds limit | FAIL (max about 26) |
| Summary runtime 00:20, single 8-second scene | Total runtime within ±10% of target | PASS — defect |
| Two 8-second scenes (16 seconds), target 10 seconds | Total runtime within ±10% of target | PASS — defect |
| Timecodes 0:00-0:08 then 0:20-0:28 | Timecodes continuous | PASS — defect |
| Shot prompts with no durations | Durations sum to scene length | PASS — defect |
| 100 unquoted spoken words in an 8-second scene | Within 2.5 words/second | PASS — defect |
| Character block absent from all prompts | Full block repeated in every prompt | PASS — defect |
| First row labelled scene 7 with Scene 7 shot labels | Rows follow scene order | PASS — defect |

Always complete the manual Quality Checklist in `SKILL.md` after a checker pass, including runtime math, timecode continuity, shot-duration sums, character-block repetition, visual-bible consistency, music continuity, claim verification and respectful casting. Details and causes are in [Architecture and Workflow](architecture.md) and [Troubleshooting](troubleshooting.md).

## Worked example of a request

```text
/video-script-writer Create a 45-second, 16:9 product film for our analytics app.
Audience: operations managers at mid-sized retailers.
Core message: weekly stock-outs fall when store managers see one live dashboard.
Call to action: book a 20-minute demo.
Setting: a busy but modern retail operations office and a stockroom.
Characters: Amaka, Head of Operations (mid-30s, Nigerian, composed, warm measured voice).
Brand colours: emerald green #0B6E4F and warm cream #F5EFE6. No logo or fonts supplied.
Tools: generic image, video, voice and music generators.
Confirm all unspecified product claims with me before finalising.
```

Expected delivery: a Production Summary for a 45-second 16:9 film; a Character Bible and visual bible; about 5-7 scenes of 6-10 seconds each, each with all seven columns and three labelled shots; assumptions listing chosen character details, brand-neutral look if no brand guide is supplied, and any `[CLIENT TO CONFIRM]` claims; then a checker run if Python is available and a manual checklist review.

## Limitations to remember

- The checker uses a 2.6 threshold against a documented 2.5 limit.
- Runtime totals, timecode continuity and shot-duration sums are manual checks.
- Dialogue word counts ignore unquoted speech.
- Character-block repetition and visual consistency are manual checks.
- The default runtime range needs confirmation in the brief.
- Downstream AI tools are external and not bundled or tested.
- `SKILL.md` declares no semantic version.

## Related documentation

- [Architecture and Workflow](architecture.md)
- [Installation](installation.md)
- [Dependencies and Prerequisites](dependencies.md)
- [Troubleshooting](troubleshooting.md)
- [Maintenance](maintenance.md)
