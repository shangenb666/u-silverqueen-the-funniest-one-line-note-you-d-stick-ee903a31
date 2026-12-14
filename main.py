"""Funniest one-line note for the bathroom mirror.

Craft: warmth in a real parent's voice (packed lunch, shoes by the
door), ending on a concrete already-true detail -- the toothpaste on
the sleeve has beaten the kid to school.
"""

import os

# Mirror-note length: 118 characters, 120 UTF-8 bytes.
ENTRY = (
    "Morning, superstar — lunch is packed, shoes by the door, and "
    "the toothpaste on your sleeve already beat you to school."
)


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
