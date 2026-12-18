"""One Line: The Fridge at Midnight — a single-sentence entry.

Candidate selection: about ten lines were drafted and the stock moves
(sad fridge light, diet vow, generic snack raid) were discarded first,
since thousands of entries use them. The surviving angle lets the fridge
itself accuse the reader directly ("You, barefoot in my light at 12:07"),
names exact staple foods (shredded cheese by the handful, kale, tomato soup),
and gives a second actor a concrete retaliation: the mother reads the
fridge's diary, hides the cheese and leaves labelled soup. The deadpan
closing acknowledges the small win ("it worked") instead of repeating
the setup. Shorter variants (cold spaghetti with a fork left on top, a
texted mother replying about soup) were cut because the diary gives the
fridge agency and the mother's two actions land as one twist.
"""

import os
import sys

LINE = (
    "You, barefoot in my light at 12:07, eating shredded cheese by the "
    "handful \u2014 I kept a diary, your mother read it, hid the cheese "
    "behind the kale and left tomato soup with your name on it; it worked."
)

MAX_CHARS = 280


def validate(text):
    """Gate guard: one non-blank sentence of 1..280 characters."""
    if not text or not text.strip():
        return "entry is blank"
    if len(text) > MAX_CHARS:
        return "entry exceeds 280 characters"
    if "\n" in text or "\r" in text:
        return "entry is not a single line"
    if text != text.strip():
        return "entry has leading/trailing whitespace"
    # One sentence: a single terminal period, no internal sentence ends.
    if not text.endswith(".") or text.count(".") != 1:
        return "entry is not exactly one sentence"
    return None


def main():
    problem = validate(LINE)
    if problem:
        print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
