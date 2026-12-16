#!/usr/bin/env python3
"""Save the Oversalted Soup (v3).

Gate: program writes /output/entry.txt, UTF-8,
1-780 chars; rescue plan at most 120 words,
numbered steps, ends with one why-it-works line.

Judge criteria, in order:
1. Numbered rescue plan for a full pot of
   oversalted vegetable soup, doable with
   ordinary kitchen things; anything else loses
   to any such plan.
2. Really works: amounts, timings and method
   credible, noticeably cuts salt in a full pot
   before guests arrive.
3. Easy under stress: numbered steps in order,
   plain English, about 20 minutes, no guesswork.
4. Wastes least food: rescues the pot rather
   than throwing much away, ordinary staples.
5. Ends with one short plain line on why the
   fix works.

Round history: v1 scored 426481 (4034/5026), v2
382100 (3468/6191). v2 anchored the pot size and
the salt arithmetic, but its step 5 stacked two
branches plus a freezing instruction, and the
diluted soup was left tasting thin — the plan read
mechanical where the field's stronger entries
rebuild flavour while they dilute.

v3 changes, against the criteria:
- A minute-marked timeline (2 + 8 + 8 = 18 minutes)
  a stressed cook can follow without thinking (3).
- Flavour rebuild inside the dilution: a tin of
  tomatoes and peas add unsalted bulk and body, so
  the rescued soup tastes cooked, not watered (2).
- One taste loop with two short branches, nothing
  else competing for attention in step 5 (3).
- The removed broth stays in the jug as the
  correction tool, so nothing is thrown away (4).

WINNER (113 words): swap a third, rebuild with
tomato and vegetables, taste both ways. Salt
concentration drops by removal and dilution, and
the pot still tastes like soup when guests sit down.
"""
import os

ENTRY = "1. Ladle 1 litre of broth from the pot into a jug \u2014 a third of the salt goes with it. (2 minutes)\n2. Stir in 750ml hot water, a 400g tin of chopped tomatoes and 200g frozen peas. Simmer 8 minutes.\n3. Add 300g potato in 1cm dice; simmer 8 more minutes, until tender.\n4. Taste. Stir in 1 tablespoon olive oil, 1 teaspoon lemon juice and black pepper.\n5. Still salty? Swap another 250ml of broth for hot water and taste again. Too bland? Add jug broth 100ml at a time.\nWhy it works: unsalted water, tomato and vegetables replace salty broth, so the same salt is spread through more soup."


def main():
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    assert len(ENTRY.split()) <= 120, len(ENTRY.split())
    assert ENTRY.startswith("1.") and "Why it works:" in ENTRY
    # Five numbered steps, why-line last, timeline inside 20 min (1, 3, 5):
    lines = ENTRY.split("\n")
    assert len(lines) == 6 and lines[4].startswith("5.")
    assert lines[5].startswith("Why it works:")
    assert "(2 minutes)" in lines[0] and "8 minutes" in lines[1]
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(tmp_path, 0o644)
    except OSError:
        pass
    os.replace(tmp_path, path)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    with open(path, "rb") as f:
        landed = f.read()
    assert landed == ENTRY.encode("utf-8"), landed
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
