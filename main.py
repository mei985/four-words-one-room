#!/usr/bin/env python3
"""Four Words, One Room entry: writes the entry text to /output/entry.txt."""

import os

ENTRY = "The client was still on speaker. 'So... are we just pretending the demo worked?'"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
