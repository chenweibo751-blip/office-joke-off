#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Writes one original office-life joke -- a single sentence of 1-199
characters -- to ``entry.txt`` inside the output directory.

The output directory comes from the ``MAKEFUN_OUTPUT_DIR`` environment
variable, falling back to ``/output``. The input directory (unused: this
entry needs no input data) comes from ``MAKEFUN_INPUT_DIR``, falling
back to ``/input``. Nothing is hard-coded to a fixed path.

The output directory itself is never chmodded: on the grader it is a
root-owned mount point, so chmodding it fails. Only the file this
program creates gets an explicit mode.
"""

import os

# The entry: one sentence, 143 characters, no trailing newline.
# Setup: a manager who measures productivity by mouse movement.
# Twist: the mouse gets taped to the office cat, and the "productivity"
# that follows makes the narrator the team's top performer.
JOKE = (
    "My manager tracks my mouse movements to measure productivity, "
    "so I taped my mouse to the office cat, and now I'm the top "
    "performer on the team."
)
MAX_CHARS = 199


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir  # This entry reads no input data.

    line = JOKE
    if not (1 <= len(line) <= MAX_CHARS):
        raise SystemExit(
            f"joke is {len(line)} characters, outside 1-{MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("joke must be a single line")
    if line != line.strip() or not line.strip():
        raise SystemExit("joke must not be blank or padded with whitespace")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("joke must be exactly one sentence")

    os.umask(0o022)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != line:
            raise SystemExit("written entry does not round-trip byte-exactly")
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
