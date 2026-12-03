"""Fridge Raid Breakfast entry: write the recipe to /output/entry.txt.

One Python 3.13 program, standard library only. It takes no input: the
recipe is fixed text, written exactly as drafted, so the output is the
same on every run.
"""

import os

RECIPE = """The Fridge-Raid Golden Skillet

One pan, one hob, ten minutes. Savoury oats, soft eggs and wilted
spinach, finished cool and creamy with yogurt.

Ingredients (1 serving):
- 2 eggs
- 40 g oats
- 100 g Greek yogurt
- 1 slice bread
- 80 g frozen spinach
- 1 tsp butter or oil
- Salt and pepper, to taste
- 1 pinch chilli flakes

Steps:
1. Melt the butter in a pan over medium heat. Add the spinach and cook
for 2 minutes until soft.
2. Stir in the oats and 100 ml water. Cook for 2 minutes, stirring,
until thick and creamy.
3. Push the oats to one side. Crack in the eggs and scramble gently
for 2 minutes.
4. Toast the bread while the eggs cook. Fold the oats and eggs together
and season well.
5. Slide everything onto the toast, spoon the yogurt on top and finish
with chilli flakes.

Protein: about 30 g per serving. One pan to wash, and it costs pennies.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
