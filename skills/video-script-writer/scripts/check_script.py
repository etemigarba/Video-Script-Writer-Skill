#!/usr/bin/env python3
"""Run structural checks on a video script produced by the video-script-writer skill.

Usage: python check_script.py <script.md>
Exits with status 0 when every check passes and status 1 when any check fails.
"""
import re
import sys

HEADERS = [
    "SCENE NUMBER",
    "NARRATOR VOICEOVER AND CHARACTER MONOLOGUE/DIALOGUE TEXT",
    "PROMPT FOR CREATING SCENE IMAGE",
    "PROMPT FOR CREATING SCENE VIDEO",
    "PROMPT FOR GENERATING SOUND FX",
    "PROMPT FOR GENERATING VIDEO FX",
    "PROMPT FOR GENERATING SOUNDTRACK/MUSIC",
]
SECTIONS = ["Production Summary", "Character Bible", "Video Script Table", "Assumptions"]
PLACEHOLDERS = re.compile(r"\{[^}]*\}|\bTBD\b|^\s*(…|\.\.\.)\s*$|\[…\]", re.IGNORECASE)
WORDS_PER_SECOND = 2.6


def split_row(line):
    cells = line.strip().strip("|").split("|")
    return [c.strip() for c in cells]


def main(path):
    text = open(path, encoding="utf-8").read()
    errors = []

    for s in SECTIONS:
        if not re.search(rf"^#+\s*{re.escape(s)}", text, re.MULTILINE | re.IGNORECASE):
            errors.append(f"Missing section heading: {s}")

    lines = text.splitlines()
    header_idx = next((i for i, l in enumerate(lines)
                       if l.strip().startswith("|") and "SCENE NUMBER" in l), None)
    if header_idx is None:
        errors.append("No script table with a 'SCENE NUMBER' header found.")
        report(errors)
        return

    header = split_row(lines[header_idx])
    if header != HEADERS:
        errors.append(f"Table headers do not match the required seven columns in order. Found: {header}")

    rows = []
    for l in lines[header_idx + 2:]:
        if not l.strip().startswith("|"):
            break
        rows.append(split_row(l))
    if not rows:
        errors.append("Script table has no scene rows.")

    for n, cells in enumerate(rows, 1):
        tag = f"Row {n}"
        if len(cells) != 7:
            errors.append(f"{tag}: expected 7 cells, found {len(cells)}.")
            continue
        for h, c in zip(HEADERS, cells):
            if not c:
                errors.append(f"{tag}: empty cell in '{h}'.")
            elif PLACEHOLDERS.search(c):
                errors.append(f"{tag}: placeholder text in '{h}'.")

        m = re.match(r"(\d+)", cells[0])
        scene = m.group(1) if m else None
        if not scene:
            errors.append(f"{tag}: SCENE NUMBER does not start with a number.")

        # Voice direction on every spoken line
        dialogue = [d.strip() for d in re.split(r"<br\s*/?>", cells[1]) if d.strip()]
        for d in dialogue:
            if d.startswith("[No dialogue"):
                continue
            if not re.match(r"^[A-Z][A-Z .'\-]*:\s*\[[^\]]+\]", d):
                errors.append(f"{tag}: dialogue line lacks 'SPEAKER: [tone, energy, emotion]' -> {d[:60]}")

        # Three named shots
        if scene:
            for shot in ("Establishing", "Main", "Exiting"):
                if not re.search(rf"Scene {scene} {shot} Shot:", cells[3]):
                    errors.append(f"{tag}: missing 'Scene {scene} {shot} Shot:' label.")
            if len(re.findall(r"Scene \d+ \w+ Shot:", cells[3])) != 3:
                errors.append(f"{tag}: video column must contain exactly three shot prompts.")

        # Voiceover length vs timecode
        t = re.search(r"(\d+):(\d{2})\s*[–-]\s*(\d+):(\d{2})", cells[0])
        if t:
            secs = (int(t[3]) * 60 + int(t[4])) - (int(t[1]) * 60 + int(t[2]))
            spoken = " ".join(re.findall(r'"([^"]*)"', cells[1]))
            words = len(spoken.split())
            if secs > 0 and words > secs * WORDS_PER_SECOND:
                errors.append(f"{tag}: {words} spoken words exceed {secs}s scene (max ~{int(secs * WORDS_PER_SECOND)}).")

    report(errors, len(rows))


def report(errors, scenes=0):
    if errors:
        print("FAIL:")
        for e in errors:
            print(f" - {e}")
        sys.exit(1)
    print(f"PASS: {scenes} scenes, structure verified.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1])
