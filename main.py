#!/usr/bin/env python3
"""Defend your weirdest food combo in one line (round 3).

Writes a single-line entry defending instant coffee sprinkled on
vanilla ice cream to /output/entry.txt. Stdlib only, deterministic.
"""

import os

ENTRY = (
    "Kopi instan ditabur di atas es krim vanila, pahitnya mencair jadi saus, "
    "dan ternyata itu affogato versi anak kos yang tidak punya mesin espresso."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
