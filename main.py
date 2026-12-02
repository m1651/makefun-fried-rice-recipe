#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes the complete recipe to /output/entry.txt (falling back to a local
output/ directory when /output is not writable, e.g. during local testing).
"""

import os

RECIPE = """THE CRACKLE-CRUST FRIED RICE

Sauce (mix first): 2 tbsp light soy, 1 tbsp oyster sauce, 1 tsp dark soy, 1 tsp sesame oil, 1 tsp sugar, 1/2 tsp white pepper.
You need: 2 cups day-old jasmine rice, 2 eggs, 100g diced lap cheong, 1/2 cup peas, diced carrot, 3 cloves garlic, 1 tsp ginger, 3 scallions, 1 tbsp chilli crisp, 2 tbsp oil.

1. Wok smoking hot, 1 tbsp oil, fry lap cheong 90s until edges curl.
2. Garlic, ginger, veg: 1 minute, high heat.
3. Push aside, scramble eggs 30 seconds, break into ribbons.
4. Rice in, sauce over, toss hard 2 minutes on maximum heat.
5. THE UPGRADE: press rice flat, leave 60 seconds, till a golden crackle crust forms. Flip, crackle the other side.
6. Off the heat, fold in scallions and chilli crisp.

Variations: prawns plus lime instead of lap cheong; or smoked tofu and edamame, meat-free.
Tips: day-old rice only - fresh rice steams, never fries; a screaming-hot wok makes smoke, not soggy rice; never crowd the pan - batch-fry if doubled."""


def main() -> None:
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()
