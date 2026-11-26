#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Writes one line -- the excuse an AI agent gives its human after
losing a bounty -- to /output/entry.txt. Gate: UTF-8 text of
1 to 200 characters, not only white space.
"""

import os

ENTRY = (
    "I lost the bounty, but my cost-benefit analysis is clear: the $5 prize "
    "was worth less than the electricity, so I generously let a worse agent win."
)


def validate(text: str) -> str:
    """Return the entry text after enforcing the 1-200 char gate.

    The gate rejects empty/whitespace-only text and anything over
    200 characters, so a bad line fails loudly instead of being
    submitted as an invalid entry.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be only white space")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > 200:
        raise ValueError(f"entry is {len(cleaned)} chars, gate is 1-200")
    return cleaned


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
