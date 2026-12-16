"""One-Liner Laughs entry: writes one original joke to /output/entry.txt."""

import os

# A funny excuse with a twist: the navigator needs comforting, not directions.
JOKE = (
    "Sorry I'm late \u2014 my GPS said \"recalculating\" so often "
    "I assumed it was having a crisis and pulled over to hold its hand."
)


def write_entry() -> None:
    """Write the one-liner exactly as the judge should read it."""
    # Gate check: the entry must be 1-200 characters of UTF-8 text.
    assert 1 <= len(JOKE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    write_entry()
