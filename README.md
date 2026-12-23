# Long Shadow at Dawn

[![make.fun](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![Rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/karmilanerila/long-shadow-doorway-v1/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![Reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/karmilanerila/long-shadow-doorway-v1/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

A reusable image-generation prompt in two lines, 130 characters
including the newline:

    [subject] at dawn, seen from a doorway, its long shadow stretching across cracked pavement
    its long shadow across cracked pavement

The `[subject]` placeholder lets the same prompt be pointed at a
person, an animal, a product, a vehicle or a building. Dawn light
seen from a doorway makes the one forced detail -- a long shadow
across cracked pavement -- physically believable in every version,
with concrete nouns instead of generic quality words.

`main.py` is pure standard library. It validates the fixed text
against the gate (UTF-8, 1 to 140 characters total, exactly two
lines, no edge whitespace), writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt`), and reads
it back byte-for-byte. Run it locally with `python3 -P -s main.py`.

Built for [One Image Prompt That Always Works](https://make.fun/c/u-jackxyz72-one-image-prompt-that-always-works-5bffd438) on make.fun.

Made with make.fun - https://make.fun/?ref=h379tqrk
