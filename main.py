#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe — Rendang Daging Sapi.

Writes a single concrete Indonesian recipe to /output/entry.txt.
The recipe is a fixed text: one dish, exact amounts, timed steps and
doneness cues a first-time cook can follow. 1000-character cap respected.
"""
import os

RECIPE = """RENDANG DAGING - Ibu Rahma's Bukittinggi Beef Rendang

Ibu Rahma, Bukittinggi, 40 years at the same copper pot: rendang is done only when the coconut milk surrenders its oil.

INGREDIENTS (serves 6): 1 kg beef chuck, 5cm cubes; 500 ml thick coconut milk; 100 g red chillies; 8 shallots; 5 garlic; 3 cm galangal, ginger; 2 cm turmeric; 2 lemongrass, bruised; 3 kaffir lime, 2 turmeric leaves; 1 tbsp tamarind; 1 tsp salt; 1 tsp palm sugar.

METHOD: Pound chillies, shallots, garlic, galangal, ginger, turmeric into bumbu. Simmer beef, bumbu, milk, lemongrass, leaves in a wok, medium heat, 15 min, until the milk boils. Lowest simmer, 2.5 hours, stirring every 10 min. At ~2 hours the milk splits - pecah santan - golden oil beads on the surface; keep going. Last 30 min: sauce thickens to a dark oily paste; beef turns deep mahogany, shreds under a spoon. Stir in tamarind, salt, palm sugar. Rest 10 min. Serve with steamed rice: silk-soft meat, smoky and spicy, galangal and lime leaf in every bite."""


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text.encode("utf-8")) <= 1000, len(text.encode("utf-8"))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)  # no trailing newline: the gate counts the whole file


if __name__ == "__main__":
    main()
