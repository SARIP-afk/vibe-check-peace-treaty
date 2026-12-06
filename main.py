import os

LINE = (
    "Our codebase is a peace treaty nobody signed: every weird line is a "
    "border, and deleting one restarts a war nobody remembers."
)


def main():
    # Gate: one line of 1 to 199 characters, no padding.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 199, f"entry is {len(LINE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
