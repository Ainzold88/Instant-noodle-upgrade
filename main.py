# One-sentence entry (max 180 chars) for the instant-noodle upgrade bounty:
# the single best upgrade is egg + chili crisp + butter + spring onions.
"""Entry for the make.fun bounty 'One Instant Noodle Pack, One Genius Upgrade'.

Writes the one-sentence noodle upgrade to /output/entry.txt.
"""

import os

ENTRY = (
    "Drop an egg into the boiling noodles, stir in chili crisp and a knob of "
    "butter, then shower with spring onions — the broth turns silky, spicy, "
    "and restaurant-rich."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
