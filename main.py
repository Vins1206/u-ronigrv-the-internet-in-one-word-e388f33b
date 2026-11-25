"""The Internet in One Word — entry word: unhinged.

The whole internet in a single word. It makes a reader laugh, then nod:
every corner of it — memes, comment sections, rabbit holes, hot takes —
is unhinged, and no tamer word (information, connection, chaos) is funny.
"""

import os

WORD = "unhinged"


def main():
    # Gate: exactly one word, 1-30 chars, no whitespace, no newline.
    # Written byte-for-byte so the file is just the word itself.
    assert WORD.isalpha() and 1 <= len(WORD) <= 30, "entry must be one word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
