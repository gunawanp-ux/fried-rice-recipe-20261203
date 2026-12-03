#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun one-liner entry.

Writes the complete fried rice recipe (exact sauce amounts, protein, veg,
egg, aromatics, timed steps, heat levels, two variations) to
/output/entry.txt, enforcing the competition gate (max 1000 characters).
"""

import os

LINE = """THE SERIOUSLY UPGRADED FRIED RICE (serves 2, 15 minutes)
Sauce: 2 tbsp soy sauce, 1 tbsp oyster sauce, 1 tsp sesame oil, 1 tsp sugar, pinch of white pepper \u2014 whisk together.
You need: 3 cups cold day-old rice, 2 eggs, 150g diced chicken or prawns, 1 cup mixed veg (peas, carrot, corn), 3 garlic cloves, 2 spring onions, 2 tbsp oil.
1. Heat wok on high until smoking, add oil. 2. Fry garlic 20 seconds, add protein, cook 2 minutes. 3. Push aside, scramble eggs 30 seconds. 4. Add rice, press and toss 2 minutes until grains separate. 5. Pour sauce around the edges, toss 1 minute. 6. Stir in veg, cook 1 minute, top with spring onions.
Variations: swap chicken for kimchi + gochujang for spicy; add a fried egg and chilli crisp on top for breakfast-style."""

MAX_CHARS = 1000

def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"recipe is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    assert LINE.strip(), "recipe must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the round-trip: what the judge will read must be exactly the recipe.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt content differs from LINE"
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")

if __name__ == "__main__":
    main()
