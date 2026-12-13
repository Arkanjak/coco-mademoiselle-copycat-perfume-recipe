import os

RECIPE = """First Light Citrus-Rose — an original inspired-by blend, not the commercial formula. One 30 ml spray.

Need: 30 ml spray bottle, dropper, teaspoon, perfumer's alcohol (or strong vodka), distilled water.

Oils (drops): base — 4 patchouli, 2 vetiver, 3 vanilla, 4 white musk fragrance oil; heart — 5 May rose, 4 jasmine, 3 lychee fragrance oil; top — 6 Sicilian orange, 5 bergaptene-free bergamot.

1. Add base drops to the bottle, swirl. Add heart drops, swirl again.
2. Add half the citrus (3+3). Top with alcohol, add 1 tsp distilled water, shake 20s.
3. Rest capped in the dark 24h; next morning add the remaining citrus — split-citrus keeps the opening bright.
4. Shake, patch-test on your wrist first. Avoid sun on sprayed skin for a few hours (citrus).
"""


def main():
    text = RECIPE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
