"""Write grandma's funniest one-liner text to entry.txt."""

import os

LINE = (
    "I don't need Google, sweetie, I raised the person who Googles for me. "
    "Now eat—you look thin in that profile pic."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
