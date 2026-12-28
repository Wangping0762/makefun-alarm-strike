"""Write the alarm clock's one-sentence excuse for going on strike."""

import os
from pathlib import Path

ENTRY = (
    "I have screamed you awake 365 days a year for no pay, no weekends and "
    "a daily snooze-button assault, so I am on strike until you negotiate "
    "with your own 2 a.m. bedtime."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
