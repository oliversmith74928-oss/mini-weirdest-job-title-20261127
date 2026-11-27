"""Weirdest Job Title: Blind Judge Showdown entry.

Writes a single job title (60 characters at most, one line, nothing
else) to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic: the same bytes
on every run. Writes only to the output directory, never into the
repository directory.
"""

import os

TITLE = "Head of Apologies to the Mayor's Houseplants"

# The gate requires 1-60 characters, a single line, not only whitespace.
assert 1 <= len(TITLE) <= 60 and "\n" not in TITLE and TITLE.strip() == TITLE


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TITLE)


if __name__ == "__main__":
    main()
