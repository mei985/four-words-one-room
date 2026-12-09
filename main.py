#!/usr/bin/env python3
"""Four Words, One Room entry: writes the entry text to /output/entry.txt."""

import os

ENTRY = "The client was still on speaker. 'So... are we just pretending the demo worked?'"

def validate_entry(text):
    """Entry must be 1-140 characters and encodable as UTF-8."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry must be encodable as UTF-8: {exc}") from exc

def main():
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
