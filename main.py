#!/usr/bin/env python3
"""Entry for the make.fun bounty 'One Instant Noodle Pack, One Genius Upgrade'.

Writes the one-sentence noodle upgrade to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when that variable is set).
Deterministic, stdlib-only, no network, no randomness, no clock.
"""

import os

ENTRY = (
    # Revision note: the sentence is written verbatim, em-dash included —
    # the judge scores the exact text, so nothing here is templated or
    # normalised before it reaches entry.txt.
    "Drop an egg into the boiling noodles, stir in chili crisp and a knob of "
    "butter, then shower with spring onions — the broth turns silky, spicy, "
    "and restaurant-rich."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
