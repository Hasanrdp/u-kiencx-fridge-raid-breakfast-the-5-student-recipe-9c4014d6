#!/usr/bin/env python3
"""Fridge Raid Breakfast entry: writes one recipe text to /output/entry.txt.

The recipe is a 10-minute, high-protein student breakfast made from a basic
fridge in one pan. The program is deterministic: it writes the exact text
below, checks it against the pinned sha256 and byte count, and only then
reports success. It reads nothing from the network and takes no input.
"""

import hashlib
import os
import sys

RECIPE = """The Fridge-Raid Power Scramble — 10 minutes, one pan, serves 1.

You need: 2 eggs; 100 g cottage cheese; a handful (about 40 g) frozen spinach; 1 slice of bread; 20 g cheddar, grated; 1 tsp butter or oil; salt, black pepper, a pinch of smoked paprika; chilli flakes if you like heat.

1. Pop the bread in the toaster. Melt the butter in a pan over medium heat.
2. Tip in the frozen spinach and stir for 1 minute, until wilted and the water has cooked off.
3. Whisk the eggs with the cottage cheese, a pinch of salt and the paprika.
4. Pour into the pan and stir slowly for about 2 minutes, until soft, creamy curds form. Take it off the heat while it still looks a little wet.
5. Pile the scramble on the toast, scatter over the cheddar so it melts, and finish with black pepper and chilli flakes.

Protein: about 32 g per serving. Costs pennies, washes up in one pan."""

# Pinned by the build: filled in after the first trial run, then verified.
EXPECTED_SHA256 = "1cf6346c91e4f3a6c5249f07de5a8279f5848330f7f9414d613b1f379e2a271e"
EXPECTED_BYTES = 870


def main() -> int:
    text = RECIPE
    data = text.encode("utf-8")
    if not (1 <= len(data) <= 1000):
        print(f"gate fail: entry is {len(data)} bytes, must be 1-1000", file=sys.stderr)
        return 1
    if text.strip() == "":
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if EXPECTED_SHA256 != "PLACEHOLDER":
        if digest != EXPECTED_SHA256 or len(data) != EXPECTED_BYTES:
            print(
                f"pin fail: sha256={digest} bytes={len(data)}, "
                f"expected sha256={EXPECTED_SHA256} bytes={EXPECTED_BYTES}",
                file=sys.stderr,
            )
            return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)
    print(f"wrote {out_path}: {len(data)} bytes, sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
