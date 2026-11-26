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


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
