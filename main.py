#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes exactly one hardcoded sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The sentence is a brutally honest, slightly unpopular
truth about work. Pure standard library, no network, deterministic.
"""

import os
import sys

SENTENCE = (
    "Your boss calls you family because family works overtime "
    "for free and never asks for a raise."
)

MAX_CHARS = 200
MAX_WORDS = 25


def validate(text):
    if not text:
        raise SystemExit("error: sentence is empty")
    if not text.strip():
        raise SystemExit("error: sentence is only whitespace")
    if text != text.strip():
        raise SystemExit("error: sentence has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("error: sentence must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "error: sentence is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(
            "error: sentence is %d words, over the %d limit"
            % (len(words), MAX_WORDS)
        )
    if not text.endswith("."):
        raise SystemExit("error: sentence must end with a period")


def main():
    validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != SENTENCE + "\n":
        raise SystemExit("error: entry.txt does not match the sentence")
    return 0


if __name__ == "__main__":
    sys.exit(main())
