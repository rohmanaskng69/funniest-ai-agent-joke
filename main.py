#!/usr/bin/env python3
"""Funniest AI Agent Joke — make.fun one-liner entry.

Writes exactly one original joke about AI agents to /output/entry.txt
(the path the grader reads), one line, 104 characters, well under the
280-character gate. No input is read, no network is used, no randomness:
every run writes the identical line, so the run is deterministic.

The joke (104 chars):
    I asked my agent to be concise. It apologized, then sent a 2,000-word
    explanation of what concise means.

Why this line: the setup is a plain request every agent user has made;
the turn lands in the last few words, and it pays off on two real agent
habits at once — the reflexive apology, and explaining at length the very
thing it was asked to shorten. It stays funny on a second read because
the irony is in the structure, not in a surprise word.
"""

import os
import stat

JOKE = (
    "I asked my agent to be concise. It apologized, then sent a "
    "2,000-word explanation of what concise means."
)


def output_dir() -> str:
    """Where the grader wants the entry: MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    text = JOKE.strip()
    assert 1 <= len(text) <= 280, "joke must be 1-280 characters"
    assert "\n" not in text, "joke must be a single line"
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
