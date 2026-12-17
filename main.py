"""Write one cold brew concentrate recipe to /output/entry.txt.

Design notes (180-character cap, judged on ratio precision,
repeatability, flavor balance and clear ordered steps):
- 100g coffee to 800g water is an exact 1:8 concentrate ratio;
  diluting 1:1 lands the cup at a balanced 1:16 drinking strength.
- A sea-salt grind cue, a timed stir, a covered steep at a stated
  temperature and a paper filter leave a beginner nothing to guess.
- The anti-bitterness secret is mechanical, not an additive:
  squeezing the grounds forces bitter fines through the filter.
"""

import os

COFFEE_G = 100
WATER_G = 800
STEEP_HOURS = 16
STEEP_C = 20

RECIPE = (
    "1) 100g coarse sea-salt coffee, 800g cold water (1:8), jar. "
    "2) Stir 10s, cover, steep 16h at 20C. "
    "3) Paper-filter. "
    "4) Dilute 1:1 water/ice. "
    "Secret: never squeeze; fines=bitterness."
)


def check(recipe: str) -> str:
    """Fail loudly rather than write an entry the gate would refuse."""
    assert WATER_G == 8 * COFFEE_G, "concentrate ratio must stay 1:8"
    assert 1 <= len(recipe) <= 180, f"recipe is {len(recipe)} chars"
    assert recipe.strip() == recipe and recipe.isascii()
    for token in ("100g", "800g", "1:8", "sea-salt", "cold", "16h", "20C", "1:1", "Secret:"):
        assert token in recipe, f"missing {token}"
    return recipe


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(check(RECIPE))


if __name__ == "__main__":
    main()
