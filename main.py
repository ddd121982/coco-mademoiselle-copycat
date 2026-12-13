"""The Coco Mademoiselle Copycat Perfume Recipe Contest.

One short, simple DIY recipe for a homemade perfume in the spirit of
Coco Mademoiselle, built from its public notes: Sicilian orange and
bergamot on top, May rose, jasmine and lychee in the heart, patchouli,
vetiver, vanilla and white musk at the base. A 10 ml rollerball a
beginner can mix in an afternoon with ordinary ingredients: the base
rests first, the heart goes in next, and the citrus goes in last so it
stays bright instead of sinking into the musk.
"""

import os

RECIPE = (
    "Sun-Warmed Coco — a 10 ml rollerball, ready tomorrow.\n"
    "1. Pour 8 ml jojoba oil into a 10 ml rollerball bottle.\n"
    "2. Base: 2 drops patchouli, 1 drop vetiver, 2 drops vanilla, "
    "2 drops white musk oil. Cap and rest 1 hour.\n"
    "3. Heart: 2 drops rose, 1 drop jasmine, 1 drop lychee fragrance "
    "oil. Roll the bottle between your palms for 30 seconds.\n"
    "4. Top last: 2 drops Sicilian orange, 2 drops bergamot — added last "
    "so the citrus stays bright instead of sinking.\n"
    "5. Cap, rest 24 hours, shake before each wear. One swipe: orange "
    "first, then rose, and by evening only vanilla and musk on your sweater."
)


def build_recipe() -> str:
    """Return the recipe, checking it fits the gate (1-800 chars)."""
    text = RECIPE.strip()
    if not 1 <= len(text) <= 800:
        raise ValueError(f"recipe must be 1-800 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_recipe()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
