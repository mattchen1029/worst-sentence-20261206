"""The Worst Sentence in a Code Review — make.fun entry.

Writes one line (1-280 characters) to /output/entry.txt: the single
most painful sentence you could hear in a code review, said as the
line itself with no setup or explanation.

The line is a reviewer talking: a PR drowned in comments, and the
kindest one is still a question about whether the code should exist
at all. It is specific (a PR, a comment count), it sounds like
something a person would really say across a desk, and the sting
comes from recognition, not rudeness.
"""

import os

LINE = "I left 23 comments on this PR, and the nicest one is 'did you mean to push this?'"
# 80 characters: comfortably inside the 1-280 character gate.

MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT_NAME = "entry.txt"


def validate_line(line):
    """Check the line satisfies the competition gate: 1-280 chars, one line."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError("line must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(line)))
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def write_entry(line, out_dir):
    validate_line(line)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Round-trip check: what the grader reads must be byte-for-byte the
    # validated line, with no trailing newline or stray whitespace added.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("written entry differs from validated line")
    if written != written.strip():
        raise ValueError("entry has leading or trailing whitespace")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
