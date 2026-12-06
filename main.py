#!/usr/bin/env python3
"""Hot Take — one line, 1-199 chars: a controversial but true take on AI coding agents.

Writes the take to /output/entry.txt.
"""

import os

ENTRY = (
    "AI coding agents did not make bad programmers good; they made good "
    "programmers faster and bad programmers dangerous at a speed no code "
    "review can catch."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
