"""Gold or Bitcoin: One Line, One Year Out.

Writes the entry line to entry.txt inside the output directory.
Standard library only; no network, no secrets, no arguments.
"""

import os
import sys

ENTRY = (
    "Bitcoin: its 21M cap can't be mined higher, unlike gold, "
    "but in a leverage washout Bitcoin falls fastest, "
    "and that's the price of the cap."
)


def entry_destination() -> str:
    """Resolve where entry.txt lands, honouring the grader's output dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140:
        print(f"entry must be 1-140 characters, got {len(text)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = entry_destination()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
