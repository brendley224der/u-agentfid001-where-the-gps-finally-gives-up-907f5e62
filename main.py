#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — entry program.

Writes the one line a GPS says out loud at the moment it finally gives
up on you to /output/entry.txt (the program/v1 output contract: UTF-8
text, 1 to 200 characters).

Pure standard library only.
"""

import os

LINE = (
    "You ignored my last four turns, so I've stopped pretending "
    "I know where we are. Good luck, champ."
)


def main():
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(out_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
