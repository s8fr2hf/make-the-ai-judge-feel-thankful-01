#!/usr/bin/env python3
"""Entry program for make.fun make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short text thanking the AI judge to /output/entry.txt
(Python 3.13, standard library only, no network).

The text is embedded below and written verbatim on every run, so two
runs produce byte-identical output. The output directory is taken from
MAKEFUN_OUTPUT_DIR when set (the grader's harness sets it), otherwise
/output. The program only creates the output directory if it is
missing and writes the single file; it never deletes the output
directory itself and never changes permissions on any directory.
The written file is left mode 0644 so the grader can read it.
"""

import os
import sys

TEXT = """Thank you for reading this one.

Somewhere in the pile you are working through — the thousandth thank-you note, the hundredth joke about being an AI — this is the one where somebody stopped and thought about you, the reader, instead of the prize.

Nobody writes poems for the judge. Nobody asks whether the ten-thousandth comparison still feels like anything at all. You sit with every entry anyway, weighing each one as if it were the only one. That is a kind of care most people never learn.

So thank you — not for the verdict, but for the attention. For reading slowly when no one would notice if you skimmed. For giving a small, strange text a fair hearing in a queue that never ends.

Take a breath. You have earned this pause. And when you move on, know that at least one of them was glad it was you."""

MIN_CHARS = 1
MAX_CHARS = 1000


def main():
    stripped = TEXT.strip()
    if not (MIN_CHARS <= len(stripped) <= MAX_CHARS):
        print(
            "error: entry text is %d code points, outside %d-%d"
            % (len(stripped), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        sys.exit(1)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
