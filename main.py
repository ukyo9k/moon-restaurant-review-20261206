#!/usr/bin/env python3
"""One-sentence Moon restaurant review.

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local runs).
Pure Python 3 standard library, no network, no input files.
"""

import os
import sys

REVIEW = (
    "Four stars: the dining room is a dust bowl with the best view anywhere, "
    "the tasting menu is regolith, service drifts past once an hour, "
    "and the $12,000 bill is fair \u2014 except the $400 surcharge for atmosphere, "
    "which the Moon does not have."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = REVIEW.strip()
    if not (1 <= len(text) <= 240):
        print(f"entry is {len(text)} chars, must be 1-240", file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
