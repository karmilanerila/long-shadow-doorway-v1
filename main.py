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
1-to-140-character gate. This module validates the text (UTF-8,
exactly two lines, no edge whitespace), writes it to entry.txt in
the output folder, and reads it back byte-for-byte. Pure standard
library, no network. Run locally with `python3 -P -s main.py`.
"""

import os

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


def validate(text):
    """Return text unchanged when it passes the two-line gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("entry length outside 1..140 characters")
    lines = text.split("\n")
    if len(lines) != 2:
        raise ValueError("entry must be exactly two lines")
    for line in lines:
        if not line or line != line.strip():
            raise ValueError("each line must be non-blank, unpadded")
    if "\r" in text:
        raise ValueError("entry must use plain newlines")
    text.encode("utf-8")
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
    main()
