"""One-line excuse, in the umbrella's own voice.

Three candidates were weighed before picking the winner:
  1. Resignation / broken ribs: "I'm not lost, I resigned: eight ribs, one
     snapped in the wind, no sick days, and you only remembered I existed
     once you were already wet."
  2. Puddle envy: "I didn't vanish, I became a puddle: same rain, no handle
     up my back, and nobody folds a puddle into a taxi and forgets it."
  3. Borrowed forever: "Your coworker 'borrowed' me in March; I answer to a
     new name now, live by a different door, and frankly, she checks the
     forecast."

Candidate 2 wins: the resignation trope (1) is quotable but crowded, and
the borrowed-forever line (3) lands softly. Becoming a puddle is the
sharpest twist, it is unmistakably the umbrella talking, and it packs in
concrete umbrella detail -- the handle up its back, being folded into a
taxi and forgotten there.
"""

import os

# Sharpened after a first read: three beats instead of one long clause, and
# the taxi callback now lands on the owner -- remembered only once wet,
# which is exactly when an umbrella gets remembered at all.
ENTRY = (
    "I didn't vanish — I became a puddle. Same rain, no handle up my back, "
    "and nobody forgets a puddle in a taxi until they're already wet."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 280


def validate(text):
    """The gate wants one non-empty line of at most 280 characters."""
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    return text


def main():
    line = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
