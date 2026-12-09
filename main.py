#!/usr/bin/env python3
"""Write one short DIY recipe for Madam Moiselle perfume to /output/entry.txt.

Deterministic, stdlib only, no network. The recipe is a single line of 278
characters (279 bytes with the trailing newline, inside the 1-280 gate):
an original "inspired by" recreation from the public notes, with ingredients,
a proportion (20% oils), maceration steps and safety notes.
"""

import os

RECIPE = (
    "DIY Madam Moiselle: orange, mandarin, bergamot, orange blossom; "
    "Turkish rose, jasmine, ylang ylang, mimosa; patchouli, white musk, "
    "vanilla, vetiver, tonka, opoponax, 20% oils in perfume alcohol. "
    "Macerate 4 wks, shake daily, filter, rest 48h. "
    "Patch-test; never ingest; no flames."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
