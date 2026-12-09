#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

A deterministic one-line entry for make.fun competition
u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.

The program writes exactly one line (max 199 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set),
prints that line, and exits 0. Two runs are byte-identical.
"""

# Candidate lines, judged against the five jury criteria:
# (1) stays on the cat reviewing its human's life choices;
# (2) sounds like a cat wrote it (food, warmth, chin scratches,
#     disdain colouring the verdict on career, hours, money);
# (3) the comic turn lands inside the single line, and the laugh
#     comes from where the sentence chooses to stop;
# (4) not a stock cat meme; (5) every word earns its place.
#
# A: "He traded chin scratches for a promotion and calls it growth.
#     I sit on his reports now -- the only performance review he
#     actually reads."  Solid, but the turn is front-loaded.
# B: "Two stars. The food arrives on time but the human stares at a
#     glowing rectangle until 2 AM, then wonders why I scream at the
#     ceiling."  Good cat voice, but the ending trails off.
# D: "Great lap, terrible hours. He leaves before the sun, returns
#     after dark, and calls the empty food bowl a 'busy season.' I
#     call it a review."  Meta ending, weaker than it looks.
# E: "He bought a bigger bed for the promotion and a smaller window
#     for me. I knocked his award off the shelf -- it was the only
#     honest feedback in the house."  Knocking things off the shelf
#     is the stock meme the brief warns against. Rejected.
#
# Winner is C: the career verdict ("sell his evenings for a title")
# is pure cat disdain, the keyboard-sleeping is pure cat, and the
# laugh lands on the last four words -- "rests on his work" does
# double duty as sleep and as a performance review.

# Final entry: 142 characters, inside the 130-199 target band and
# the 1-199 hard cap. One line, no trailing spaces, ASCII only so
# the UTF-8 check is trivially satisfied.
LINE = (
    "He says he's building a future. "
    "I watch him sell his evenings for a title, "
    "then sleep on his keyboard so at least one of us rests on his work."
)

import os
import sys


def output_path():
    """Honour MAKEFUN_OUTPUT_DIR when the harness sets it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_entry(line, path):
    """Write exactly one line plus a trailing newline, UTF-8."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

def main():
    line = LINE
    # Sealed-scorer gates, checked before writing: UTF-8 text,
    # 1-199 characters, not whitespace-only.
    if not line or not line.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if len(line) > 199:
        print("entry exceeds 199 characters", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    line.encode("utf-8")  # raises if the text is not valid UTF-8
    path = output_path()
    write_entry(line, path)
    print(line)
    return 0


if __name__ == "__main__":
    # No arguments, no server, no network: print the line and exit.
    sys.exit(main())
