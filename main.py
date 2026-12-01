#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence -- the apology a housecat gives after
knocking a full cup of coffee onto a keyboard, with no genuine
regret anywhere in it -- to /output/entry.txt.
"""
import os

LINE = "I'm sorry I batted the mug during your frantic clacking, but those keys were making tiny clicky threats and I had to neutralize the noisy little villains."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # The gate accepts 1-200 UTF-8 characters; refuse to emit an invalid line.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit("entry line fails the 1-200 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
