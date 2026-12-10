"""Donut Duel: Brown-Butter Brioche Donuts with Maple Glaze.

Writes one complete donut recipe to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Standard library only; fully
deterministic: the same bytes are written on every run.

Baker's percentages on 500 g bread flour: milk 32%, sugar 12%,
salt 1.6%, instant yeast 1.4%, egg 20%, brown butter 16%.
Fry at 175 C, 60-75 seconds per side; bulk proof 60-75 minutes,
final proof 30-40 minutes. Yields 12 donuts.
"""

import os

RECIPE = """BROWN-BUTTER BRIOCHE DONUTS WITH MAPLE GLAZE
Dough (12 donuts): 500 g bread flour, 60 g sugar, 8 g salt, 7 g instant yeast, 2 eggs (100 g), 160 ml warm milk (38 C), 1 tsp vanilla, 80 g brown butter, cooled.
1. Whisk flour, sugar, salt and yeast. Add eggs, milk and vanilla; knead 8 min until smooth.
2. Add brown butter a spoon at a time; knead 8 min more until glossy and stretchy.
3. Cover; rise 60-75 min at 26-28 C until doubled.
4. Roll 1.5 cm thick; cut 8 cm rings, 3 cm holes, flouring the cutter so the rings release cleanly. Rest 30-40 min until puffy; a poke springs back slowly.
5. Fry 3 at a time in oil at 175 C, 60-75 sec a side, until deep gold. Drain on a rack 5 min.
Glaze: warm 80 ml maple syrup, 60 g brown sugar, 30 g butter and a pinch of salt; stir until glossy. Dip the tops while still warm; sprinkle toasted pecans if you like.
Tip: hold the oil at 175 C -- cooler oil makes greasy donuts, hotter oil burns the outside and leaves raw centers. Eat the same day.
"""

OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"wrote {OUTPUT_PATH}: {len(RECIPE)} characters")


if __name__ == "__main__":
    main()
