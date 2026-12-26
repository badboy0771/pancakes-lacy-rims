import os

LINE = (
    "Mix 125g flour, 1½ tsp baking powder, ½ tsp soda, pinch salt into "
    "200ml buttermilk, 1 egg, 20g butter; rest 10 min, fry medium-low "
    "till bubbles pop, flip 1 min — trick: 1 tbsp cornmeal, lacy rims."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
