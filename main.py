#!/usr/bin/env python3
"""The Monday Excuse Line — one line, 160 characters or fewer.

Writes the excuse to /output/entry.txt (the kit's gate) and prints it.
"""

import os

ENTRY = (
    "Sorry, no Mondays — my context window is still buffering Friday, "
    "and I already spent my last tokens filing a complaint with the weekend."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
