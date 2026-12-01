#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — entry program.

Writes a single one-line, one-star review of Planet Earth to
/output/entry.txt, as the competition's sealed scorer requires:
UTF-8 text, 1 to 159 characters, not only whitespace.
"""

import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 One star. Eight billion neighbours, "
    "every one of them thinks they're the main character, "
    "and the landlord won't evict any of them."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
