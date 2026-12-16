#!/usr/bin/env python3
"""Save the Oversalted Soup (v1).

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

Candidates judged against the criteria:
- PLAN A (rice absorption): stir in 150g rice +
  750ml hot water, simmer 12 minutes, finish
  with oil and acid. Dilutes only as fast as
  rice absorbs, turns the soup starchy, risks
  overflowing a full pot, and offers no
  correction if it overshoots (2, 3).
- PLAN B (remove-and-replace): ladle out 1 litre
  of broth (about a third of the salt in a full
  pot leaves with it), restore volume with
  500ml hot water + 300g potato + 200g peas,
  then a taste-and-adjust loop using the
  reserved broth 100ml at a time. Acid and oil
  only balance flavour after real dilution, so
  the plan never relies on the potato myth (2).
  Total about 15 minutes (3); leftover broth is
  frozen, not thrown away (4).
- PLAN C (split-pot rebuild): cook a fresh
  unsalted base and merge. Works, but needs a
  second pot, more time and more washing up
  under stress (3, 4).

WINNER (98 words, 531 chars): PLAN B. It attacks
salt concentration directly and makes the result
controllable instead of a guess, inside the
20-minute window.
"""
import os

ENTRY = (
    "1. Ladle out 1 litre (4 cups) broth into a jug; keep it. (1 minute)\n"
    "2. Add 300g potato in 1cm dice and 500ml hot water; simmer 9 minutes.\n"
    "3. Add 200g frozen peas; simmer 3 more minutes. Taste.\n"
    "4. Stir in 1 tablespoon olive oil, 1 teaspoon lemon juice or vinegar, and black pepper. Taste again.\n"
    "5. If bland, add reserved broth 100ml at a time; if still salty, ladle out 250ml and replace with hot water. Freeze leftover broth.\n"
    "Why it works: replacing salty broth with unsalted vegetables and water lowers the salt in every spoonful."
)


def main():
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    assert len(ENTRY.split()) <= 120, len(ENTRY.split())
    assert ENTRY.startswith("1.") and "Why it works:" in ENTRY
    # Five numbered steps, why-line last, timed inside 20 min (1, 3, 5):
    lines = ENTRY.split("\n")
    assert len(lines) == 6 and lines[4].startswith("5.")
    assert lines[5].startswith("Why it works:")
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
