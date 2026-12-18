import os

ENTRY = (
    "Stir 100g coarse sea-salt grounds + 1g salt (tames bitterness) "
    "into 800g cold water in a jar; cover, steep 14h on counter. "
    "Strain, never squeeze. Dilute 1:1 with water or milk."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
