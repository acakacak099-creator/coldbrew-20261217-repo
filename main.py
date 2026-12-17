import os

ENTRY = (
    "Stir 100g coarse coffee (breadcrumb) into 800g cool water in jar; lid, steep 16h. "
    "Paper-strain, never squeeze grounds. Dilute 1:1 water/milk, chill. "
    "Secret: squeezing = bitterness."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
