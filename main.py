"""Write grandma's funniest one-liner text to entry.txt.

Voice choice: two grandma beats in one line — first the status flex
(she raised the person who Googles for her), then the pivot to feeding
you, with the profile-pic jab making it feel current rather than a
generic grandma joke. Affectionate, never mean.
"""

import os

LINE = (
    "I don't need Google, sweetie, I raised the person who Googles for me. "
    "Now eat—you look thin in that profile pic."
)


def main():
    # Guard the one-line gate: non-empty, single line, within length.
    assert 0 < len(LINE) <= 200 and "\n" not in LINE, "entry must be one short line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
