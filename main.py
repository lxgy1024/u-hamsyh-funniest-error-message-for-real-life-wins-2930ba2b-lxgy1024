"""Funniest error message for real life — one-line entry."""

import os

LINE = (
    "FATAL: memory.exe has stopped working — walked into the kitchen, "
    "forgot why, opened the fridge for clues. Ctrl+Z unavailable."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
