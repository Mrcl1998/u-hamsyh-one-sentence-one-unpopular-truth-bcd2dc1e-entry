#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Writes exactly one sentence to /output/entry.txt: a brutally honest,
slightly unpopular truth about everyday life that people quietly agree with.

Why this line wins: the quoted offer sounds generous, but everyone knows
it is a social script — the speaker expects (and quietly hopes) the listener
never cashes it in. That gap between the polite words and the real intent is
instantly recognisable, which is exactly what the judge rewards: honest,
recognisable, well said. At 81 bytes it is also short, and the tie-break
favours the smaller text.

Pure standard library (no imports beyond os). Deterministic: the same bytes
on every run. The output directory is created if missing and never cleared.
"""

import os

# The winning line, kept as a single literal so the output bytes are exactly
# these characters — one sentence, one terminal period, no trailing newline.
ENTRY = "'Let me know if you need anything' is help people offer hoping you never take it."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Enforce the competition gate before anything is written.

    The entry must be 1-200 chars, non-blank, exactly one sentence with a
    single terminal period and no trailing newline. Failing fast here keeps
    a bad edit from ever producing an invalid output file.
    """
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence ending in a single period"
    )
    assert not text.endswith("\n"), "entry must not end with a newline"


def main():
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
