import os

LINE = (
    "Our codebase is a peace treaty nobody signed: every weird line is a "
    "border, and deleting one restarts a war nobody remembers."
)


def main():
    assert 1 <= len(LINE) <= 199
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
