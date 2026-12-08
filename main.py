"""One Packet, One Genius Upgrade — entry program.

Writes one vivid sentence to /output/entry.txt proposing the single
best real-world upgrade for a packet of instant noodles.
Gate: UTF-8 text, 1 to 180 characters.
"""

import os

LINE = (
    "Toast the dry noodle block in a dry pan until it smells like "
    "popcorn, then boil it in its own seasoning with a smashed "
    "garlic clove and a cold knob of butter."
)


def main() -> None:
    line = " ".join(LINE.split())
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 180, f"line is {len(line)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote entry.txt ({len(line)} characters)")


if __name__ == "__main__":
    main()
