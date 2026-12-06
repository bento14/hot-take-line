#!/usr/bin/env python3
"""Hot Take v2 — one line, 1-199 chars: a controversial but true take on AI coding agents.

The take: shipping AI-written code you never read is not engineering; it is
outsourcing your judgment to a machine that has none.

The program assembles the line from its clauses, checks it against the
competition gate (1-199 chars, one sentence, one line, no hedging), and writes
it to /output/entry.txt.
"""

import os

# Clauses of the single sentence, in order; joined with "; " and closed with ".".
PARTS = [
    "Shipping AI-written code you never read is not engineering",
    "it is outsourcing your judgment to a machine that has none",
]
HEDGES = ("maybe", "perhaps", "probably", "might", "could be", "i think")
MIN_LEN, MAX_LEN = 1, 199
OUT_PATH = "/output/entry.txt"


def build_entry(parts) -> str:
    return "; ".join(p.strip() for p in parts) + "."


def problems(text: str) -> list:
    found = []
    if not MIN_LEN <= len(text) <= MAX_LEN:
        found.append(f"entry is {len(text)} chars, must be {MIN_LEN}-{MAX_LEN}")
    if text != text.strip() or "\n" in text or "\r" in text:
        found.append("entry must be a single unbroken line")
    if text.count(".") != 1 or not text.endswith("."):
        found.append("entry must be exactly one sentence")
    lowered = text.lower()
    if bad := [h for h in HEDGES if h in lowered]:
        found.append(f"entry hedges with {bad}")
    return found


def main() -> None:
    text = build_entry(PARTS)
    if errs := problems(text):
        raise SystemExit("invalid entry: " + "; ".join(errs))
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUT_PATH}")


if __name__ == "__main__":
    main()
