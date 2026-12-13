#!/usr/bin/env python3
"""Golden Hour Mademoiselle — a DIY perfume recipe in the spirit of
Coco Mademoiselle, for make.fun's copycat perfume recipe contest.

Writes one short, simple recipe to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set, for local runs).
The recipe is a fixed text: the entry is deterministic, so every run
produces the same bytes.
"""

import os
import sys

RECIPE = """Golden Hour Mademoiselle - a sunny inspired-by blend to mix in an afternoon.

You need: a 10 ml glass spray bottle, perfumer's alcohol (plain vodka works), and these oils: sweet orange, bergamot, rose, jasmine, lychee fragrance oil, patchouli, vetiver, vanilla, white musk fragrance oil.

1. Pour 10 ml alcohol into the bottle.
2. Base first: 2 drops patchouli, 2 vetiver, 3 vanilla, 2 white musk. Swirl gently.
3. Heart next: 3 drops rose, 3 jasmine, 2 lychee.
4. Top last - the twist: 4 drops sweet orange, 3 bergamot, added last so the citrus stays bright instead of sinking.
5. Cap, shake gently, rest overnight. Spray on your wrist and wait a minute: Sicilian orange and bergamot open first, then May rose, jasmine and lychee, settling into patchouli, vetiver, vanilla and soft white musk."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
