#!/usr/bin/env python3
"""Write the entry for The One Percent Excuse to /output/entry.txt.

A laptop's one-line excuse for dying at one percent battery.
The sealed gate requires UTF-8 text of 1-200 characters.
"""
import os

ENTRY = "One percent left, and I'm spending it on this goodbye instead of your spreadsheet."

def main():
    # No trailing newline: the file holds exactly the one line, as judged.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
