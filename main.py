"""Write the make.fun bounty entry for "The Funniest Excuse You Overslept With"."""

import os

ENTRY = (
    "I woke at six, negotiated with my pillow, and it offered weekends "
    "and no small talk. I signed without reading."
)
MAX_CHARS = 120
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def validate_entry(text):
    """Return text if it meets the bounty rules, otherwise raise ValueError."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters: {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry(path=None):
    """Write the exact entry, with no trailing newline, to path."""
    if path is None:
        path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    text = validate_entry(ENTRY)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
