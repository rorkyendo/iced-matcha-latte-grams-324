"""Iced matcha latte recipe, weighed in grams for a 350 ml glass."""
import os

# Ratio design: 4 g matcha whisked 1:15 in 60 g water, then layered over
# 150 g milk so the tea still reads green and grassy after the ice melts.
TEXT = """Iced Matcha Latte (350 ml glass, 324 g total)
4 g ceremonial matcha, 60 g water at 75°C, 150 g cold whole milk, 10 g honey, 100 g ice.
1. Sift matcha into a bowl, add water, whisk in a fast W motion 20-30 seconds until glossy, finely foamed, clump-free.
2. Stir honey into the cold milk in the glass, add ice, pour matcha slowly over the ice so it layers green on white.
Tip: 75°C at 1:15 matcha-to-water keeps it sweet; boiling water scorches it bitter, cooler leaves it flat."""


def main():
    assert 1 <= len(TEXT) <= 500, len(TEXT)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
