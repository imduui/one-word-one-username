#!/usr/bin/env python3
"""One word, one username, one reward.

Writes the entrant's own make.fun handle — a single word, nothing
else — to /output/entry.txt for the judge to read.
"""

from pathlib import Path

HANDLE = "m-dwi-bahtiar-golongan-c"
TARGET = Path("/output/entry.txt")


def main() -> int:
    if not HANDLE or any(ch.isspace() for ch in HANDLE):
        raise ValueError("handle must be exactly one word")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(HANDLE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
