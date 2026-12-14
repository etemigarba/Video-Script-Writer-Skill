# Changelog

All notable changes to the Video Script Writer repository package are recorded in this file.

## Initial release - 2026-12-14

### Added

- Initial public repository package for the **Video Script Writer** Agent Skill, developed in **2026**.
- Root documentation: `README.md`, `LICENSE`, `CONTRIBUTING.md`, `SECURITY.md` and this changelog, plus `.gitignore` and `.gitattributes` (LF text checkouts and binary handling for `.skill` archives).
- Full documentation set under `docs/`: architecture and workflow, installation, usage, dependencies and prerequisites, troubleshooting, maintenance, and link verification.
- Wiki-ready pages under `wiki/`: Home, Installation, Dependencies and Prerequisites, Usage, Architecture, Troubleshooting and Maintenance.
- Browsable, byte-identical skill folder under `skills/video-script-writer/` containing:
  - `SKILL.md`
  - `references/column-rules.md`
  - `references/character-bible-guide.md`
  - `references/cinematography-glossary.md`
  - `assets/script-template.md`
  - `scripts/check_script.py`
- Distributable archive `dist/video-script-writer.skill`.

### Verified

- `dist/video-script-writer.skill` is byte-identical to the source bundle: 11,628 bytes, SHA-256 `ec4612c13049596239e108a214949cc79a6a605bbbcf89c9b3d7a2fe74ea6ef6`; ZIP integrity passes.
- All six extracted skill files match the archive members byte for byte.
- `check_script.py` ran on Python 3.12.10 against 13 temporary fixtures: 9 passed and 4 failed as intended. A valid script passed; missing shot labels, an empty cell and malformed dialogue failed; runtime, continuity, shot-duration, unquoted-dialogue and speech-rate boundary cases confirmed the checker gaps listed under Known limitations.
- The repository description is 297 characters, within the 350-character limit.
- External links, author repository cross-references, relative links, wiki page links and heading anchors are recorded in [`docs/link-verification.md`](docs/link-verification.md).

### Known limitations

The skill bundle is unchanged from its source, so the following findings from the critical review are documented rather than patched:

- Speech-rate mismatch: documentation limits speech to 2.5 words per second, while `check_script.py` uses 2.6. A 10-second scene with 26 words passes the checker.
- The checker does not sum scene lengths, compare total runtime with a target within ±10%, verify continuous timecodes, or confirm that shot durations add up to scene length.
- Spoken-word counting reads only straight double-quoted text; column rules do not require quotation marks.
- Character Bible repetition, visual-bible consistency, score continuity and other Quality Checklist items remain manual reviews.
- The omitted-runtime default is a 60-90 second range, while the workflow refers to one target runtime within ±10%.
- Dialogue validation checks syntax only and does not enforce the required tone, energy and emotion content.
- Scene numbers are not cross-checked against row order.
- The table parser splits on literal pipe characters and has no escaping rule; placeholder detection is narrow.
- Missing, unreadable or non-UTF-8 files raise an uncaught Python exception.

### Notes

- `SKILL.md` declares no semantic version; this entry records the initial repository release only.
- `Prompt.txt` in the source directory contains accumulated earlier prompts and was treated as provenance only; it is not part of the repository package. It was modified externally during the review, so evidence in the README records its current timestamps.
- No files under `skills/video-script-writer/` or `dist/` were modified during packaging.
- The repository is free and open source under the MIT License. Adoption, editing and refactoring require no explicit permission beyond the license terms.
