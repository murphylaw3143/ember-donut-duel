# Ember Donut Duel — one complete donut recipe for the make.fun
# bounty "Donut Duel: Recipes Go Head to Head".
#
# Brown-butter vanilla brioche donuts with salted honey glaze:
# exact gram amounts, proofing and frying times and temperatures,
# and a glaze, written so a beginner can cook them tonight.
# The recipe is a fixed string, so both grading runs write the
# same bytes. Python 3 standard library only, no network.
#
# The program creates /output if missing and writes only entry.txt
# inside it. It never removes or recreates the /output directory
# itself, since the grader's /output is a mount point.

import os

RECIPE = (
    "Brown-Butter Vanilla Donuts with Salted Honey Glaze (makes 12)\n"
    "Dough: 500g bread flour, 60g sugar, 7g instant yeast, 8g fine "
    "salt, 2g nutmeg, 240g warm milk (38C), 2 eggs (100g), 60g "
    "butter, 5ml vanilla. Glaze: 200g icing sugar, 40g honey, 45g "
    "milk, 2g flaky salt.\n"
    "1. Brown butter over medium heat 4-5 min until amber, nutty, "
    "speckled; cool 10 min.\n"
    "2. Whisk flour, sugar, yeast, salt, nutmeg. Add milk, eggs, "
    "vanilla, brown butter. Knead 8-10 min until smooth and a "
    "stretched piece lets light through without tearing.\n"
    "3. Cover; rise 60-75 min at 24C until doubled.\n"
    "4. Roll 12mm thick; cut 8cm rings, 3cm holes (reroll scraps "
    "once). Rest on floured parchment 30-40 min until puffy.\n"
    "5. Heat 1.5L neutral oil to 175C in a heavy pot. Fry 3-4 at a "
    "time, 60-75 sec per side, to deep golden with a pale ring; "
    "let oil return to 175C between batches. Drain 2 min.\n"
    "6. Whisk glaze to thick-ribbon consistency. Dip warm donuts, "
    "drip 5 sec, set 10 min. Best within 4 hours."
)

# Sealed gate: UTF-8 text, 1-1000 characters, not only whitespace.
assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
assert RECIPE.strip() == RECIPE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(
        os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8"
    ) as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
