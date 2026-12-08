#!/usr/bin/env python3
"""Writes the secret-diary line to /output/entry.txt.

Stdlib only. Writes via a temp file in the same directory, then an
atomic os.replace, then chmod 644, so a reader never sees a partial file.
"""

import os
import stat

LINE = (
    "He keeps a folder called FINAL, inside it a folder called "
    "FINAL_v2, inside that a file called FINAL_v2_ACTUALLY_FINAL, "
    "and every time he opens it I am reminded that the man who "
    "cannot finish a document is the same man who fires people "
    "for missing deadlines."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not (1 <= len(LINE) <= 280):
        raise ValueError(f"entry is {len(LINE)} chars, gate requires 1-280")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    tmp_path = os.path.join(OUTPUT_DIR, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
