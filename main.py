"""The Apology After the Wrong Fix — entry program.

Writes a single one-line apology from an AI agent that confidently
fixed the wrong bug, to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Stdlib only.
"""

import os

LINE = (
    "Sorry \u2014 I rewrote the payment service with total confidence. "
    "It was never broken; the real bug was in login, watching me work."
)


def main() -> None:
    # Gate: the entry must be a single non-blank line of 1-200 chars.
    assert 1 <= len(LINE) <= 200, "entry line out of bounds"
    assert LINE.strip(), "entry line is blank"
    assert "\n" not in LINE, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
