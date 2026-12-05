#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes a single one-liner, in the rice cooker's own voice, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to ``/output/entry.txt``).

The line is fixed and deterministic: the same text on every run.
"""

import os

LINE = (
    "Six years, same pot, same wrong finger measuring the water, "
    "and you still blame me when the rice comes out dry."
)

# Sealed gate: entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space. Refuse to write anything that would fail it.
if not (1 <= len(LINE) <= 140) or not LINE.strip():
    raise ValueError("entry line fails the 1-140 character gate")


def main() -> None:
    """Write the chosen one-liner to ``entry.txt`` in the output dir."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
