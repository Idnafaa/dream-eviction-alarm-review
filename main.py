"""One-line alarm clock review, written to the entry file.

The joke is a landlord eviction played at maximum volume: five
stars for a clock that throws the dreams out and leaves the pillow
paying for the damage. Short, specific, and every word earns its
place under the 140-character cap.
"""

import os

CAP = 140

REVIEW = (
    "Five stars: it evicted my dreams at full volume, "
    "and my pillow is still paying the late fee."
)


def checked_line():
    line = REVIEW.strip()
    assert "\n" not in line, "review must stay on one line"
    assert 1 <= len(line) <= CAP, f"{len(line)} chars breaks the cap"
    return line


def output_path():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.environ.get(name)
        if folder:
            return os.path.join(folder, "entry.txt")
    return "/output/entry.txt"


def main():
    target = output_path()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(checked_line() + "\n")


if __name__ == "__main__":
    main()
