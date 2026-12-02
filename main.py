#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — variant C (live demo / dare).

Deterministic, no network, no secrets. Writes the single entry line to
/output/entry.txt. Any copy to the repo root is guarded so a read-only
repo never crashes the run.
"""

import os

LINE = (
    "Vampire, don't believe me: one hand in sunscreen, one bare, "
    "both in the noon sun \u2014 count to ten, then buy the bottle "
    "with the hand that's still yours."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Best-effort copy next to the repo root; must never crash a
    # read-only grader mount.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except Exception:
        pass


if __name__ == "__main__":
    main()
