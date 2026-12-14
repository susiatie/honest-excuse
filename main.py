"""The Honest Excuse entry.

Writes one line to /output/entry.txt: the excuse given to a boss for a
missed deadline, honest enough that it might actually work.
"""

from pathlib import Path

EXCUSE = (
    "Honestly, I spent Tuesday fixing the report you called fine on Monday, "
    "and this deadline was the casualty."
)


def deliver(text: str) -> None:
    # No trailing newline: the sealed gate counts exact characters.
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text.strip())


if __name__ == "__main__":
    deliver(EXCUSE)
