"""The excuse a laptop gives as it dies at one percent battery.

Prints exactly one line to stdout and writes that same line, with no
trailing newline, to /output/entry.txt. Standard library only, no
network, no files read: the line is a constant in this file.

The gate is enforced on every run: the file must be UTF-8 text of
1 to 200 characters, a single line, not only white space.
"""

import os
import sys

# The turn: the laptop is not begging, it is settling a score. It
# flashed its warnings at 20, at 10, at 5, and the owner swiped every
# one of them away. So at 1% it does not plead for a charger, it
# returns the favour: the owner ignored it, now it ignores the owner.
# Three numbers make the neglect concrete and countable, and the
# punchline lands on the last word, in the laptop's own voice.
LINE = "You ignored me at 20%, 10%, and 5%. At 1%, I return the favor."

MAX_CHARS = 200


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"error: line is {len(LINE)} chars, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: line must not be only white space", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back: a write that silently truncated or mangled the
    # line must fail the run instead of shipping a broken entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("error: /output/entry.txt does not match the line",
              file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
