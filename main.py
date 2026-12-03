#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Writes exactly one sentence to /output/entry.txt: a brutally honest,
slightly unpopular truth about everyday life that people quietly agree with.

Pure standard library (no imports at all). Deterministic: the same bytes on
every run. The output directory is created if missing and never cleared.
"""

import os

ENTRY = "'Let me know if you need anything' is help people offer hoping you never take it."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
