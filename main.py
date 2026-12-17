import os

TEXT = (
    "100g coffee, coarse as sea salt, + 500g cold water. "
    "Stir, lid jar, steep 14h cool; strain twice, never squeeze. "
    "Dilute 1:2 water/milk on ice. "
    "Secret: pinch salt kills bitterness."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
