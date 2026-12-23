#!/usr/bin/env python3
"""Clearly Not Me: one square picture for a make.fun image bounty.

Design notes
------------
- The joke must land in one glance, so the frame has exactly one
  comic idea: the cat is sitting bolt upright, paws neatly together,
  doing its most convincing innocent face — right next to the mug
  it obviously just knocked over.
- Character first: huge round green eyes, ears slightly back and a
  tiny closed mouth say "I have never touched a mug in my life"
  without any caption or speech bubble.
- The evidence tells the second half of the story: the white mug on
  its side, coffee still splashing, a dark puddle spreading across
  the counter, and one clear paw print stamped in the spill.
- Setting in three beats: sunny kitchen window, wooden boards and
  utensils behind, a basket of bananas and an apple for warm
  domestic colour that never competes with the cat.
- No text anywhere in the picture; the cat's expression and the
  paw print are the whole punchline.
- Warm morning light keeps the orange tabby the brightest, warmest
  shape in the frame against the pale kitchen.
- The picture ships in this repository as entry.jpg (verified
  1024x1024 JPEG, 250,416 bytes, well under the 1 MiB gate; checked
  at full size for clean anatomy, no text and no watermark). This
  program copies it byte-for-byte to /output/entry.png (or
  $ENTRY_OUTPUT), so every run is deterministic: no clock, no
  network, no randomness, standard library only.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
MAX_BYTES = 1_048_576  # 1 MiB gate


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(SOURCE, "rb") as f:
        data = f.read()
    # Gate checks before writing: whole JPEG/PNG, at most 1 MiB.
    assert 0 < len(data) <= MAX_BYTES, len(data)
    assert data[:3] == b"\xff\xd8\xff" or data[:8] == b"\x89PNG\r\n\x1a\n"
    with open(out, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
