#!/usr/bin/env python3
"""Write the cat's one-line excuse to /output/entry.txt.

Deterministic, Python standard library only, no network.

Revision note: the first draft blamed gravity, which is the stock
excuse every cat (and every other entry) reaches for. The final line
keeps the cat unrepentant but gives it a colder logic: the vase was
already wobbling, the blame was coming either way, so the cat chose
to earn it. The concrete counter's edge and the paw set up the twist
-- serving the sentence, committing the crime.
"""

import os

ENTRY = (
    "Your vase was wobbling on the counter's edge and I knew I'd get "
    "blamed when it fell, so I gave it a paw \u2014 if I'm serving the "
    "sentence, I'm committing the crime."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
