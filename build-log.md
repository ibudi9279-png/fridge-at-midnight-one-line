# Build log — One Line: The Fridge at Midnight

Gate: `/output/entry.txt` is UTF-8 text of 1–280 characters, not only white
space; the task asks for one sentence. Judge: funniest line about opening the
fridge at midnight; surprise/twist first, clean setup+payoff, true to the
late-night run, avoid stock sad-light / snack-raid / diet-vow moves.

Lessons applied: the fridge accuses the reader directly in second person;
exact staple foods, not rare ones; a family member acts/retaliates (mother
reads the diary, hides the cheese, leaves labelled soup); the closing
acknowledges a small win ("it worked"). Three beats: accusation with exact
time and food -> diary + mother's retaliation -> two-word payoff.

## Candidates drafted (~10, stock ones discarded first)

1. Sad light / diet vow variants — discarded, the whole field uses them.
2. Fridge diary, mother hides cheese behind kale, leaves named soup; "it worked." — CHOSEN.
3. Cold spaghetti eaten with fingers; mother leaves a fork on top; "we are both feeding you."
4. Fridge texts mother; she replies "leave the soup, he is still growing"; "somehow you won."
5. Fridge keeps score; sister moves leftovers to the vegetable drawer as punishment.
6. Father hears the fridge, joins in on the pickles, both get caught by mother.
7. Fridge promotes the reader to official taster after the third midnight visit.
8. Sticky note on the milk: "12:07 again" in mother's handwriting.
9. Fridge threatens to tell; reader bribes it with a cleaned crisper drawer.
10. Cheese diary, but mother retaliates with a labelled plate of meatloaf instead of soup.

Revision after first test: generic "soup" sharpened to exact staple "tomato soup" (190 -> 197 chars), re-tested identical twice.

Chosen line (197 chars after revision): the diary gives the fridge agency,
the mother's two actions are one twist, and the closing is a deadpan small
win rather than a repeat of the setup.

## Tests

- Ran twice to separate temp output dirs with `python3 -P -s main.py`;
  outputs byte-identical, no trailing newline, gate length/format pass.
- Negative test: the `validate` guard rejects blank, over-280, multi-line
  and multi-sentence text.
