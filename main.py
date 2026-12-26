"""One line from a suitcase right after the trip.

The grievance is specific: three emergency outfits that never left the
bag, one hoodie worn all trip, and souvenirs hauled home for free.
"""

import os

LINE = (
    "You packed three 'just in case' outfits, never wore them, "
    "lived in one hoodie, and I hauled your souvenirs home "
    "like unpaid overtime."
)


def check(line):
    """The brief allows one UTF-8 line of 1-160 characters."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, limit is 160")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-empty line")
    return line


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(check(LINE) + "\n")


if __name__ == "__main__":
    main()
