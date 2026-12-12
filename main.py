#!/usr/bin/env python3
"""Write one late excuse to entry.txt.

The whole entry is a single dry line: a famous family shortcut,
taken in good faith, that has apparently been swallowing travellers
since 2019. Short enough to retell, odd enough to stick.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — I took my dad's famous shortcut. "
    "He left in 2019. He's also late."
)


def checked(line: str) -> str:
    """Return the excuse unchanged, or refuse anything the gate would."""
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(line) <= 200 or not line.strip():
        raise ValueError("excuse must be 1-200 characters, not only space")
    return line


def main() -> None:
    line = checked(EXCUSE.strip())
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
