"""Make Madam Moiselle Perfume — DIY 'inspired by' recipe entry.

Writes one short DIY perfume recipe to /output/entry.txt.

The recipe is an original 'inspired by' recreation built from the
competition's public scent notes (top: orange, mandarin, bergamot,
orange blossom; heart: Turkish rose, jasmine, ylang ylang, mimosa;
base: patchouli, white musk, vanilla, vetiver, tonka, opoponax).
The commercial formula is proprietary and is not claimed here.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
not only white space. This program validates that limit and fails
loudly if the recipe ever drifts outside it.
"""

import os
import sys

RECIPE = (
    "Madam Moiselle inspired-by: top orange3 mandarin3 bergamot2 "
    "orange blossom2; heart Turkish rose3 jasmine2 ylang ylang2 "
    "mimosa1; base patchouli2 white musk1 vanilla1 vetiver1 tonka1 "
    "opoponax1 in 25ml alcohol. Macerate 4wk dark, shake weekly, "
    "filter, rest 2d. Patch-test; flammable."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280

# All 14 public scent notes the competition lists for this perfume.
SCENT_NOTES = (
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka",
    "opoponax",
)


def main() -> int:
    if not (MIN_CHARS <= len(RECIPE) <= MAX_CHARS):
        print(
            "ERROR: recipe is %d characters, outside the %d-%d gate"
            % (len(RECIPE), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    missing = [note for note in SCENT_NOTES if note not in RECIPE]
    if missing:
        print(
            "ERROR: recipe is missing scent note(s): %s" % ", ".join(missing),
            file=sys.stderr,
        )
        return 1
    if not RECIPE.strip():
        print("ERROR: recipe is only white space", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(RECIPE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
