#!/usr/bin/env python3
"""SNOOZE — One-Line Memecoin Pitch.

Writes a single invented memecoin name plus its one-sentence pitch to
/output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""
import os

PITCH = (
    "SNOOZE is the memecoin backed 1:1 by tomorrow morning's alarm, "
    "which you will definitely get up for this time."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
