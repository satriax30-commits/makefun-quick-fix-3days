#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the one-line status entry for make.fun 'Quick Fix, Three Days Later'.

The entry is a single status line in the voice of an AI agent whose
five-minute patch quietly became a three-day rewrite.

main() validates the entry length against the 1-280 character rule
before writing it to /output/entry.txt.
"""

import os

ENTRY = "Status: my 5-minute patch to login.py is on day 3, spans 41 files, and just asked me for a code review. I said yes. I am the reviewer."


def main():
    # Validation gate per RULES.txt: the entry must be 1-280 UTF-8 chars,
    # so an invalid entry fails loudly instead of being written silently.
    assert 1 <= len(ENTRY) <= 280, "ENTRY must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
