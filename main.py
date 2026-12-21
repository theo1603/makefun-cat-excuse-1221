#!/usr/bin/env python3
"""Write the cat's one-line excuse to /output/entry.txt.

Deterministic, Python standard library only, no network.

Revision note: the first draft blamed gravity, which is the stock
excuse every cat (and every other entry) reaches for. The revised
line keeps the cat unrepentant but gives it a colder logic: the vase
was already wobbling, the blame was coming either way, so the cat
chose to earn it. "We both knew" makes the cat accuse the owner
back, and "helped it down" is the cat's euphemism for the shove.
The twist then gets its own sentence instead of trailing after a
dash, so the punch lands on its own: if the cat is serving the
sentence, it might as well commit the crime.
"""

import os

ENTRY = (
    "That vase was already wobbling on the counter's edge, and we "
    "both knew I'd take the blame when it fell, so I helped it down "
    "with one paw. If I'm serving the sentence, I might as well "
    "commit the crime."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
