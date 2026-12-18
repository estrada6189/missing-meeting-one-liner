"""The Funniest Excuse for Missing a Meeting — make.fun one-liner entry.

Writes one line (a single English sentence of at most 20 words, 1-150
characters) to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt.
"""

import os

LINE = (
    "My neighbor's kid locked me on my own balcony in a towel, and he "
    "charges one cookie per rescue."
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert len(LINE.split()) <= 20, "line must be at most 20 words"
    assert 1 <= len(LINE) <= 150, "line must be 1-150 characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
