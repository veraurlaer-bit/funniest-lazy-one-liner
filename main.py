"""The Funniest Lazy One-Liner — make.fun entry.

Writes a single lazy one-liner to /output/entry.txt.
"""

import os

JOKE = "I hired a personal trainer to exercise for me, but he quit \u2014 he said I wasn't committed enough to his workouts."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
