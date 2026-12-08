"""Viral AI One-Line Jokes — entry program.

Writes a single original one-line joke as plain text to
/output/entry.txt (one line, at most 280 characters).
Standard library only; no network, no randomness, no file reads:
the output is fully deterministic.
"""

import os

JOKE = (
    "My fitness tracker congratulated me on 10,000 steps, all of them "
    "pacing between the fridge and the couch while I decided what to eat."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # One line, one joke: strip, gate, then write with a single trailing
    # newline so the file is exactly the joke plus its line ending.
    text = JOKE.strip()
    if not text or len(text) > 280 or "\n" in text:
        raise ValueError("entry must be one line of 1-280 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
