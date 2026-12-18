"""One line: the funniest excuse for being late to work (<=160 chars).

Written as an App Store description for the excuse app itself: core benefit
and numbers first, a scannable feature list, the funniest excuse as the
payoff, and a download invite with a twist to close. Picked from 24
candidates by pairwise scoring (see dev notes, not shipped).
"""

import os

ENTRY = (
    "LateAgain: 400 boss-proof excuses in 3 taps, alibi photos, zero repeats "
    "— 'My goldfish filed for divorce and took the car.' "
    "Download free, arrive innocent!"
)

assert 1 <= len(ENTRY) <= 160, len(ENTRY)
assert "\n" not in ENTRY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
