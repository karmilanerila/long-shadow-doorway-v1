"""Long shadow at dawn: one reusable image prompt, two lines.

Line one is a paste-ready image-generation prompt built around a
[subject] placeholder, so it can be pointed at a person, an animal,
a product, a vehicle or a building and still read as one believable
scene: dawn, seen from a doorway. The single concrete detail it
forces is the subject's long shadow stretching across cracked
pavement -- dawn light makes that shadow physically inevitable, and
the cracked pavement gives the picture one specific, worn surface
instead of generic quality words. Line two names that detail plainly.

The whole entry is 130 characters including the newline, inside the
1-to-140-character gate. This module validates the text before
writing anything: strict UTF-8, at most 140 characters, exactly
two lines, no generic quality words (beautiful, stunning,
realistic, highly detailed, 8k, masterpiece), and line two's
detail must be forced by line one (every word of line two appears
in line one). A failed gate exits nonzero with a clear message
and writes nothing. On success it writes the text to entry.txt in
the output folder, and reads it back byte-for-byte. Pure standard
library, no network. Run locally with `python3 -P -s main.py`.
"""

import os
import sys

LINE_ONE = (
    "[subject] at dawn, seen from a doorway, its long shadow "
    "stretching across cracked pavement"
)
LINE_TWO = "its long shadow across cracked pavement"
ENTRY = LINE_ONE + "\n" + LINE_TWO

MIN_CHARS = 1
MAX_CHARS = 140
ENTRY_NAME = "entry.txt"
ENTRY_MODE = 0o644

# Generic quality words the prompt must never lean on: the concrete
# detail (long shadow, cracked pavement) does the work instead.
GENERIC_QUALITY_WORDS = (
    "beautiful",
    "stunning",
    "realistic",
    "highly detailed",
    "8k",
    "masterpiece",
)


def validate(text):
    """Return text unchanged when it passes every entry gate.

    Gates: valid UTF-8 text, total length at most 140 characters,
    exactly two non-blank unpadded lines, no generic quality words,
    and line two must name a detail that line one already forces --
    every word of line two appears in line one, so the detail is
    guaranteed by the prompt itself, not bolted on afterwards.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    try:
        text.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8: {exc}") from exc
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, outside "
            f"{MIN_CHARS}..{MAX_CHARS}"
        )
    if "\r" in text:
        raise ValueError("entry must use plain newlines, no carriage returns")
    lines = text.split("\n")
    if len(lines) != 2:
        raise ValueError(f"entry must be exactly two lines, got {len(lines)}")
    for line in lines:
        if not line or line != line.strip():
            raise ValueError("each line must be non-blank, unpadded")
    lowered = text.lower()
    for word in GENERIC_QUALITY_WORDS:
        if word in lowered:
            raise ValueError(f"generic quality word not allowed: {word!r}")
    line_one, line_two = lines
    detail_words = line_two.lower().split()
    if len(detail_words) < 3:
        raise ValueError("line two must name the forced detail in full")
    prompt_words = set(line_one.lower().strip(".,;:!?").split())
    prompt_words = {word.strip(".,;:!?") for word in prompt_words}
    missing = [word for word in detail_words if word not in prompt_words]
    if missing:
        raise ValueError(
            "line two detail is not forced by line one; "
            f"words missing from line one: {', '.join(missing)}"
        )
    return text


def output_folder():
    """Folder the harness reads: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    data = validate(ENTRY).encode("utf-8")
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, ENTRY_NAME)
    with open(path, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(path, ENTRY_MODE)
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise RuntimeError("entry.txt read-back mismatch")
    print(f"wrote {ENTRY_NAME}: {len(ENTRY)} characters, {len(data)} bytes")


if __name__ == "__main__":
    try:
        main()
    except (TypeError, ValueError) as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        sys.exit(1)
