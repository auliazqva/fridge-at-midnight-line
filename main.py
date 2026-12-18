#!/usr/bin/env python3
"""
One funny sentence about opening the fridge at midnight.

Workshop (15 fresh candidates, scored /10 each axis:
H=humour, V=voice, S=specificity, C=clarity;
stock fridge jokes -- sad light, snack raid, diet vow -- penalised):

 1. At midnight I open the fridge and whisper "just looking" to
    ingredients that all require cooking, hoping one of them volunteers.
    H9 V9 S8 C10 = 36
 2. I open the fridge at midnight for water and leave eating cold rice
    from the tub, because apparently my thirst has a side hustle.
    H8 V9 S8 C9 = 34
 3. At midnight the fridge offers raw chicken, uncooked rice and a lemon,
    so I eat shredded cheese from the bag like a raccoon with a mortgage.
    H9 V8 S9 C8 = 34  (snack-raid flavour, three-beat list)
 4. I check the fridge a second time at midnight because first I was
    looking for food and now I am looking for a plot twist.
    H7 V7 S5 C9 = 28  (familiar re-checking move)
 5. My fridge at midnight is a cold cupboard of ingredients auditioning
    to become a meal I am too tired to direct.
    H8 V9 S7 C9 = 33
 6. I opened the fridge at midnight and the leftover soup and I made eye
    contact, both pretending we would not do this again in twenty minutes.
    H8 V8 S8 C8 = 32
 7. At midnight I inspect the mustard as if, since 11:58, it may have
    quietly become cake.
    H8 V8 S9 C9 = 34
 8. Opening the fridge at midnight, I negotiate with a half onion wrapped
    in foil like it is the only witness who knows why I am still awake.
    H8 V9 S10 C8 = 35
 9. I open the fridge at midnight, reject everything that needs a pan,
    and promote a slice of cheese to dinner by eating it in the doorway.
    H7 V8 S8 C9 = 32  (snack raid, dressed up)
10. At midnight I stand before the open fridge reading the hot-sauce
    label like the terms and conditions of being awake.
    H7 V8 S9 C8 = 32
11. The fridge at midnight has no leftovers, only evidence that yesterday
    me was an optimist with a shopping list.
    H7 V8 S7 C9 = 31
12. I open the fridge at midnight hoping the pickles have unionised and
    produced a sandwich.
    H7 V7 S8 C8 = 30  (absurd, but needs a beat to parse)
13. At midnight I whisper an apology to the wilting spinach and take the
    cheese it was guarding.
    H7 V8 S9 C9 = 33  (snack raid again)
14. Opening the fridge at midnight is checking whether the pasta I called
    "tomorrow's lunch" three days ago has finally forgiven me.
    H8 V8 S9 C8 = 33
15. At midnight the fridge light judges me.  H4 V4 S3 C9 = 20
    (the stock sad-light joke, penalised hard)

Pairwise playoff (top seeds):
- 1 vs 7: 1 wins -- "volunteers" personifies the whole shelf; 7's
  mustard-to-cake is one prop, 1 is the whole midnight predicament.
- 8 vs 3: 8 wins -- the foil onion is a fresher, quieter image than
  the raccoon, and avoids the snack-raid stock move.
- 5 vs 2: 5 wins -- audition/direct is a cleaner metaphor than the
  side-hustle tag, which explains its own joke.
- 1 vs 5: 1 wins -- whispering "just looking" is a voice you can hear;
  5 is a description, 1 is a scene.
- 8 vs 1 (final): 1 wins -- 8 is the most specific, but "only witness"
  asks for a second of thought; 1 lands instantly, one joke, and the
  last word is the punchline.

Revision of winner:
- Draft: "...to a shelf of ingredients that all require cooking, as if
  one of them might volunteer." ("as if" hedges; "shelf of" is filler.)
- Draft 2: "...to ingredients that all require cooking, hoping one of
  them volunteers." -- hope is the confession, volunteers is the turn,
  but "ingredients" alone is abstract; the scene wants props.
- Final: name the two props everyone actually finds -- raw chicken and
  a half onion in foil -- then widen to "everything else that requires
  cooking", so the volunteer pool is absurdly specific and complete.
"""

import os

LINE = (
    'At midnight I open the fridge and whisper "just looking" to the raw '
    "chicken, half an onion in foil, and everything else that requires "
    "cooking, hoping one of them volunteers."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    assert LINE.count(".") == 1 and LINE.endswith(".")  # one sentence
    assert "midnight" in LINE and "fridge" in LINE
    assert "raw chicken" in LINE and "half an onion in foil" in LINE
    assert len(LINE.split()) <= 32  # one breath, no word wasted
    assert LINE.endswith("volunteers.")  # punchline lands last
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
