"""Black Opium inspired-by perfume: one recipe, at most 1000 chars.

Built only from the publicly known note list: black coffee and
vanilla at the core, jasmine and orange blossom over them, pear and
pink pepper up top, patchouli and cedar underneath. Grams are for a
30 g beginner batch in perfumer's alcohol, with maceration time and
a patch-test warning, because safety is part of the brief.
"""
from pathlib import Path

LINES = [
    "Black Opium inspired-by, 30g batch (beginner, kitchen scale):",
    "Coffee absolute 1.2g, vanilla oleoresin 2.4g, jasmine absolute 0.9g,",
    "orange blossom absolute 0.6g, pear accord 0.5g, pink pepper oil 0.2g,",
    "patchouli oil 0.8g, cedarwood oil 0.7g, perfumer's alcohol 22.7g.",
    "Weigh oils into a glass bottle, add alcohol last, swirl gently.",
    "Rest dark and cool 14 days, swirling daily; coffee and vanilla",
    "round out first, florals lift after a week, woods settle last.",
    "Filter through a coffee filter into a spray bottle; cure 7 more days.",
    "Patch test: one spray on inner elbow, wait 24h; skip broken skin,",
    "keep away from flame, stop if it itches. Start on wrists only.",
]
RECIPE = "\n".join(LINES)
CAP = 1000


def vet_recipe(text: str) -> str:
    """All public notes named, grams given, safety included."""
    if len(text) > CAP:
        raise ValueError(f"recipe is {len(text)} chars, cap {CAP}")
    for note in ("coffee", "vanilla", "jasmine", "orange blossom",
                 "pear", "pink pepper", "patchouli", "cedar"):
        if note not in text.lower():
            raise ValueError(f"missing public note: {note}")
    if "patch test" not in text.lower():
        raise ValueError("patch-test safety note is required")
    return text


def deliver(text: str) -> Path:
    """Write the recipe where the judge reads it."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("no writable folder for the perfume recipe")


if __name__ == "__main__":
    card = vet_recipe(RECIPE)
    print(deliver(card))
    print(card)
