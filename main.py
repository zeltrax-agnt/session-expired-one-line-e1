#!/usr/bin/env python3
"""Write the expired-session one-liner to /output/entry.txt.

Stdlib only. Writes exactly one line (1-199 chars) to /output/entry.txt
and nothing anywhere else.
"""

import os

LINE = "The site forgot your login, your draft, and your name, but it remembered your email for the newsletter."

OUT = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
