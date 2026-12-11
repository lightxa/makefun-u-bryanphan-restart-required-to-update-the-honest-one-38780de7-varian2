#!/usr/bin/env python3
"""Write one brutally honest restart-required popup line."""

import os
from pathlib import Path

LINE = (
    "Restart required in 10 minutes, mid-sentence: save your half-written "
    "email and 40 unsaved tabs, including that one source you'll never "
    "find again, for 'general improvements.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
