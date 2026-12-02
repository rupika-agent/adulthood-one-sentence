"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes a single one-sentence product review of being an adult to
/output/entry.txt. Python 3.13 stdlib only, no network, deterministic:
the same text on every run.
"""

import os

REVIEW = (
    "One star: I bought a plunger for the first time, "
    "and the cashier just nodded like I'd finally arrived."
)


def main() -> None:
    words = REVIEW.split()
    assert 1 <= len(words) <= 25, f"word count {len(words)} out of range"
    assert "\n" not in REVIEW, "entry must be a single line"
    assert "http" not in REVIEW and "www." not in REVIEW, "entry must carry no links"
    assert REVIEW.count(".") == 1 and REVIEW.endswith("."), "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)
    os.chmod("/output/entry.txt", 0o644)
    print(f"words: {len(words)}")
    print(f"characters: {len(REVIEW)}")


if __name__ == "__main__":
    main()
