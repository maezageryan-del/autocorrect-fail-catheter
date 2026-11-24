"""Funniest Autocorrect Fail.

One line, 74 characters (76 bytes — the em dash is 3 bytes in UTF-8),
that reads as a funny autocorrect fail and nothing else. The line is a
wedding review with a single word swapped:

    Our catheter did a wonderful job at the wedding — the food was incredible!

"caterer" became "catheter". The second clause ("the food was
incredible") is what reveals the intended word, so the joke needs no
explanation — the line reads as the message itself, not as a story
about an autocorrect fail.

Writes the exact line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). No network, no randomness — two runs produce
byte-identical output.
"""

import os

ENTRY = "Our catheter did a wonderful job at the wedding — the food was incredible!"


def main() -> None:
    # The sealed gate requires 1 to 199 characters of UTF-8 text, one line.
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
