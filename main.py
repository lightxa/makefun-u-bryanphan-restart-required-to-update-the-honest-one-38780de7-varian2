"""Honest restart-required popup, assembled from named fragments."""

import os
from pathlib import Path

COUNTDOWN = "Restart required in 10 minutes"
MOMENT = "mid-sentence"

STAKES = (
    "save your half-written email and 40 unsaved tabs",
    "including that one source you'll never find again",
)
REASON = "for 'general improvements.'"


def compose() -> str:
    stakes = ", ".join(STAKES)
    return f"{COUNTDOWN}, {MOMENT}: {stakes}, {REASON}"


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(compose() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
