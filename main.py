#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence (151 chars, within the 180-char cap)
describing the single best real-world upgrade for instant noodles.
"""

import os

# One upgrade only: a soft jammy egg. No list of additions, no hedging.
ENTRY = (
    "Crack a soft jammy egg over the steaming noodles so its golden yolk "
    "melts into the broth, turning the packet into a rich, silky, "
    "restaurant-grade bowl."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
