"""Cron Job Confessions: a 140-character one-line excuse."""

from pathlib import Path

ENTRY = (
    "In my defense, 'monthly' never specified which minute, "
    "so I covered all 43,200 and called it thoroughness."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> str:
    """Return the entry unchanged if it satisfies the one-line rules."""
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
