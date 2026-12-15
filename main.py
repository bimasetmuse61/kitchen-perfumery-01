"""Kitchen perfumery: an inspired-by La Vie Est Belle recipe.

Original beginner blend built only from the fragrance's public notes.
Writes the recipe to /output/entry.txt when that directory exists
(the judging harness), otherwise prints it.
"""

import os

# (layer, [(ingredient, grams), ...]) for a 10.00 g batch at 18% strength.
# All scent ingredients are fragrance oils, except patchouli essential oil
# and the praline accord.
LAYERS = [
    ("Top", [("blackcurrant", 0.12), ("pear", 0.16)]),
    ("Heart", [("iris", 0.24), ("jasmine", 0.20), ("orange blossom", 0.16)]),
    ("Base", [("praline accord", 0.32), ("vanilla", 0.36),
              ("patchouli essential oil", 0.14), ("tonka bean", 0.10)]),
]
ALCOHOL_GRAMS = 8.20

STEPS = [
    "On a 0.01 g scale, weigh base oils into a clean glass bottle, then heart, then top, swirling gently after each layer.",
    "Add the perfumer's alcohol, cap tightly, and shake for 30 seconds.",
    "Macerate 2 weeks in a cool dark cupboard, shaking once a day for the first week; rest 48 hours, then decant into a spray bottle.",
]

SAFETY = (
    "Patch-test first: spray once on your inner elbow, wait 24 hours, "
    "and do not use it if the skin reddens or itches."
)


def build_recipe() -> str:
    total = ALCOHOL_GRAMS + sum(g for _, items in LAYERS for _, g in items)
    assert abs(total - 10.00) < 1e-9, total
    lines = ["Sweet Iris Kitchen Perfume (inspired by La Vie Est Belle), 10 g batch.",
             "Fragrance oils unless noted:"]
    for layer, items in LAYERS:
        parts = ", ".join(f"{name} {grams:.2f} g" for name, grams in items)
        lines.append(f"{layer}: {parts}.")
    lines.append(f"Perfumer's alcohol: {ALCOHOL_GRAMS:.2f} g.")
    lines += [f"{i}. {step}" for i, step in enumerate(STEPS, 1)]
    lines.append(SAFETY)
    return "\n".join(lines)


def main() -> None:
    text = build_recipe()
    assert 1 <= len(text) <= 800, len(text)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
