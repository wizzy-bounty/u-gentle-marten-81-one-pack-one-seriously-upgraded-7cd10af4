import os

TEXT = """One-Pack Miso Brown-Butter Corn Ramen
Need: 1 pack noodles (85g) + seasoning; broth: 1 tsp miso, 1 tsp butter, 1 minced garlic clove, 1 tsp lemon juice; protein: 60g tuna, drained; veg: 80g frozen corn, 30g spinach; egg: 1 egg; toppings: 1 tsp chilli crisp, 1 sliced spring onion, 1/2 tsp sesame.
1) Boil egg 6.5 min; chill 2 min in cold water; peel.
2) Boil 500ml water. Cook noodles 2.5 min; add corn and spinach for the final 30 sec. Save 300ml cooking water.
3) Small pan, medium heat: melt butter 1 min until golden; add garlic 20 sec. Put in a warm bowl with miso, lemon and half the seasoning; stir in 300ml hot water.
4) Add noodles and veg; top with tuna, halved egg, chilli crisp, spring onion and sesame. Serve now.
Variations: swap tuna for 50g edamame; or use 80g peas and carrot instead of corn and spinach.
Tips: undercook noodles 30 sec for spring; keep broth at 300ml for richness; add lemon and chilli last so the bowl stays bright, balanced and not soggy."""


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry():
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 1000
    assert TEXT.strip()
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    write_entry()
