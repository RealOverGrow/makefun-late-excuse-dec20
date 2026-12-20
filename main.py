#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Gate: /output/entry.txt is UTF-8 text of 1 to 500 characters
(brief: at most 160 characters).
"""
import os

LINE = (
    "Sorry I'm late: I put my keys in the cat's treat jar for safekeeping; "
    "she sat on the lid until I paid three tuna flakes for my release."
)


def main() -> None:
    assert LINE.startswith("Sorry I'm late")
    assert 1 <= len(LINE) <= 160, len(LINE)  # brief cap; gate allows 1-500
    assert len(LINE.encode("utf-8")) <= 140
    assert LINE.isascii()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    assert os.path.isfile(path) and os.path.getsize(path) > 0
    print(LINE)


if __name__ == "__main__":
    main()
