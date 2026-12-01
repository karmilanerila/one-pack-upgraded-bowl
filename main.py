#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe to /output/entry.txt.
Stdlib only. Respects MAKEFUN_OUTPUT_DIR.
"""

import os
import stat

RECIPE = (
    "MISO-BUTTER CHICKEN NOODLE BOWL — one pack Indomie chicken noodles (85 g).\n"
    "Broth boost: 1 tsp miso (15 g), 10 g butter, 1 tsp soy, 1 tsp chilli crisp, "
    "half a lime.\n"
    "Protein: 80 g chicken thigh. Veg: 50 g spinach, 40 g carrot. Egg: 1 large. "
    "Toppings: 1 tbsp fried shallots, 1 tsp sesame, 1 spring onion, sliced.\n"
    "1. Boil 500 ml water, high, 2 min; stir in miso, butter, soy, chilli crisp, 30 sec.\n"
    "2. Add chicken and noodles, medium-high, 3 min; spinach and carrot in the last 1 min.\n"
    "3. Soft-boil the egg, medium, 6 min; peel and halve.\n"
    "4. Lift noodles into a bowl, add just enough broth, top with egg, shallots, sesame, "
    "spring onion, then lime.\n"
    "Variations: (a) Spicy peanut: peanut butter for miso, plus 1 tsp sriracha. "
    "(b) Mushroom: 80 g mushrooms for chicken, plus 30 g peas.\n"
    "Tips: (1) Cook noodles in the boosted broth, not plain water. (2) Lift them out still "
    "firm; they finish in the hot broth. (3) Keep toppings dry till serving and eat at once, "
    "so nothing goes soggy."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(RECIPE.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
