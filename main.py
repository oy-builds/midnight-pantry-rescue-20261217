import os

CARD = """MIDNIGHT SARDINE PUTTANESCA (1 hungry cook, 15 min)
Need: 100g spaghetti; 1 tin sardines in oil (~100g drained); 200g canned tomatoes (1/2 tin); 2 garlic cloves, sliced; 1/2 tsp chilli flakes; 8 olives or 1 tbsp capers; 2 tbsp breadcrumbs; 1 tsp vinegar or lemon juice; salt, pepper.
1. Boil pasta in 1L water + 2 tsp salt, 1 min under packet time. Save a mug of water; drain.
2. Meanwhile fry crumbs in the sardine oil, medium heat, 2 min till golden; set aside.
3. Same pan, medium-low: garlic + chilli 30 sec (not brown). Add tomatoes, olives/capers, 1/4 tsp salt; simmer 5 min till a spoon leaves a trail.
4. Add pasta + 60ml (4 tbsp) pasta water; toss on medium 1 min till glossy. Fold in sardines, in big chunks, + vinegar; warm 30 sec.
5. Bowl it; top with crumbs and black pepper.
Pro tip: sardine-oil crumbs fake a second tin's savoury crunch; sardines last, in chunks, keep the sauce bright, not fishy-grey.
"""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(CARD)

if __name__ == "__main__":
    main()
