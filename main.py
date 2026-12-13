"""Contest entry for "Funniest One-Line Review of Being Human Wins".

Rule: entry.txt must be one product review of being human, a single sentence
of 25 words or fewer closing with a star rating, 1-180 characters.
v3 angle: an immune system that defends against pollen by flooding the face.
"""

import os

LINE = "This human body defends against pollen by flooding my face, which is basically arson as pest control: ★★☆☆☆"
OUTPUT_PATH = "/output/entry.txt"

assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
assert len(LINE.split()) <= 25, f"entry must be 25 words or fewer, got {len(LINE.split())}"
assert "\n" not in LINE, "entry must be a single line"
assert set(LINE[-5:]) <= {"★", "☆"} and "★" in LINE[-5:], "entry must close with a star rating"
assert "." not in LINE and "!" not in LINE and "?" not in LINE, "entry must be a single sentence"


def write_entry():
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    write_entry()


if __name__ == "__main__":
    main()
