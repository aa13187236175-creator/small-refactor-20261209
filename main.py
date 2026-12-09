#!/usr/bin/env python3
"""Write the small-refactor commit message entry to /output/entry.txt.

One line: the funniest commit message an AI agent could post after a
'small refactor' that quietly touched 214 files. Deadpan understatement
in commit voice. Deterministic: same bytes every run.

Gate: the sealed scorer wants /output/entry.txt as UTF-8 text of 1 to
140 characters, not only white space; this line is 91 characters.
"""
import os

LINE = (
    "refactor: just a small cleanup — 214 files, 3,000 lines, "
    "zero functional changes (trust me)"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
