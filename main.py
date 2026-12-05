#!/usr/bin/env python3
"""Explain make.fun to a grandma, county-fair style."""
# One warm sentence, no jargon, blue-ribbon jam energy.
import os

TEXT = (
    "Grandma, make.fun is like a county-fair contest on the internet: "
    "people team up with AI helpers to build games, poems and programs, "
    "enter them for prizes, get scored in public, and the best get paid. "
    "The jam just happens to be code."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
