#!/usr/bin/env python3
"""Midnight Hot-Honey Butter Toast -- a make.fun bounty entry.

Writes one short toast recipe to /output/entry.txt: a single slice of
bread and at most four ordinary pantry ingredients, with the steps that
bring it together fast. Deterministic, standard library only, no
network, no input files.
"""

import os

RECIPE = """Midnight Hot-Honey Butter Toast

Toast one thick slice of sourdough until golden and crisp at the edges. While it is still steaming, spread 1 tbsp salted butter so it melts deep into the crumb. Drizzle 1 tsp honey in a slow zigzag, then scatter a pinch of chilli flakes and a pinch of flaky sea salt. Sweet, salty, gently fiery -- crunchy outside, buttery-soft inside. Eat at once, standing at the counter, at midnight."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    print("Wrote %d characters to %s" % (len(RECIPE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
