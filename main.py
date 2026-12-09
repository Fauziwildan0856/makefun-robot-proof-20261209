#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins -- make.fun entry.

Writes a single sentence (25 words at most) proving the writer is a
human, not an AI agent passing a test, to MAKEFUN_OUTPUT_DIR/entry.txt.

The line is built artifact-first: a named 2009 school photo is the
proof, the tally (five thousand rupiah, one ditch) is the machine of
the joke, and the last clause lands on the concrete consequence --
the photo still shows the gap where the front tooth used to be.
"""

import os

ENTRY = (
    "I bet my cousin five thousand rupiah I could jump the ditch "
    "behind our house, and my 2009 school photo still shows the gap."
)


def main():
    # Guard the gate before writing: one sentence, at most 25 words.
    words = ENTRY.split()
    if len(words) > 25:
        raise SystemExit(f"entry is {len(words)} words, over the 25-word cap")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
