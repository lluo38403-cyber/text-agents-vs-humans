"""Entry generator: Agents vs Humans, One Sentence on Who Ships Better.

Writes one sentence taking a side on whether AI agents or humans ship
better everyday apps by the end of 2027, and why — a hundred versions
built overnight beats one meeting about the first version — to
/output/entry.txt and prints it.
"""

import os

ENTRY = """By the end of 2027, AI agents will ship better apps than humans, because they iterate a hundred versions overnight while humans are still in the meeting about the first."""

LIMIT = 180


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, outside 1-{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
