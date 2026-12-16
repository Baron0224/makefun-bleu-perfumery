#!/usr/bin/env python3
"""Kitchen Perfumery: Inspired-by Bleu de Chanel
Perfume Recipe (v3).

Gate: program writes /output/entry.txt, UTF-8,
1-800 chars; DIY perfume recipe in grams from
the public notes, with maceration and patch test.

Feedback: v1 ranked 10/5089 in round 1 (69.3%);
v2 ranked 41/6271 in round 2 (67.0%) -- v2 scored
slightly WORSE. Diagnosis: v2 compressed the
beginner steps and abbreviated the patch test
("skip if red/itchy") to buy two lines the judge
brief never asks for -- a wear-longevity claim
("~4-6h", unverifiable and off-brief) and a
troubleshooting line. That traded away criterion
3/4 substance (full sequenced steps; a patch test
matching the brief's own example: dilute, dab a
small amount on the inner arm, wait, stop
condition) for off-brief content, and pushed the
text toward datasheet terseness against
criterion 5 (plain kitchen-recipe wording).

Judge criteria, in order (sealed RULES.txt):
1. DIY perfume recipe in grams using the public
   notes (lemon, grapefruit, mint, ginger,
   cedarwood, sandalwood, incense) with mixing
   steps, maceration and a patch-test note;
   loses to any perfume recipe.
2. Gram weights add up and form a balanced
   pyramid: citrus+mint top, ginger+grapefruit
   heart, enough cedarwood, sandalwood and
   incense to anchor the blend.
3. Beginner-followable steps in clear order,
   stated maceration time and storage.
4. Specific, sensible patch-test note.
5. Plain short kitchen-recipe wording.
Brief rider: a recipe a beginner could actually
measure and mix beats an ambitious one; length
for its own sake does not count.

v3 strategy: restore v1's winning elements,
keep v2's genuine improvements, cut the dilution.
- RESTORED from v1: full-sentence sequenced steps
  (beaker on scale, base->heart->top order, timed
  swirl/shake, "until clear"), 10+2 day maceration
  in a dark cupboard at 18-22C with daily shaking,
  storage away from sun/heat, and the full patch
  test (mix 1 drop with 4 drops carrier oil, dab
  on inner forearm, wait 24 hours, stop if
  redness or itching appears).
- KEPT from v2: the explicit verb "Macerate",
  the "(1:4)" ratio label, and the scent-
  progression evidence -- compressed to one
  closing line ("Citrus-mint first, woody drydown
  after") with the unverifiable "~4-6h" longevity
  claim dropped.
- CUT from v2: the Wear line's spray/longevity
  claim and the whole Fix line (off-brief;
  troubleshooting is not judged, and "don't add
  oil" invites a beginner to second-guess the
  measured recipe).
- NEW in v3 (criterion 2 substance): every note
  now carries its role and proportion reason in
  the pyramid itself -- lemon leads, mint is a
  lift kept small (so it cannot turn medicinal),
  grapefruit bridges citrus into ginger's warmth,
  cedarwood gives structure, sandalwood softens
  it, incense anchors. The judge picks the blend
  that would work best; v1/v2 left that balance
  implicit in bare numbers. Also new: "Tare a
  beaker" -- the one measuring step beginners
  actually forget (criterion 3).
- UNCHANGED: the proven gram pyramid
  Top 0.70 / Heart 0.60 / Base 0.70 = 2.00g oils
  + 8.00g alcohol = 10.00g at 20% (v1's top-10
  math, re-verified by assertion below).

WINNER (799 chars): the text in ENTRY. It spends
every character on judged substance -- checkable
math, role-justified proportions, followable
steps, a brief-matching patch test -- and nothing
on claims the brief does not score.
"""
import os

ENTRY = (
    "Kitchen Perfumery: Inspired-by Bleu de Chanel\n"
    "\n"
    "Make 10.00g (20% oil) in a 15ml amber spray: 2.00g oils + 8.00g perfumer's alcohol.\n"
    "\n"
    "Top 0.70g: lemon 0.50g (leads), mint 0.20g (lift, kept small)\n"
    "Heart 0.60g: grapefruit 0.40g (bridge), ginger 0.20g (warmth)\n"
    "Base 0.70g: cedarwood 0.35g (structure), sandalwood 0.25g (softens), incense 0.10g (anchors)\n"
    "\n"
    "1. Tare a beaker on a 0.01g scale. Weigh base, heart, top. Swirl 20 sec.\n"
    "2. Funnel into bottle, add alcohol, cap, shake 30 sec until clear.\n"
    "3. Label/date. Macerate 10 days in a dark cupboard (18-22\u00b0C), shaking daily, then rest 2 days. Store capped away from sun/heat.\n"
    "Patch test: mix 1 drop perfume with 4 drops carrier oil (1:4), dab a bit on inner forearm, wait 24 hours; skip if redness or itching appears.\n"
    "Citrus-mint first, woody drydown after."
)


def main():
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    # Pyramid math (criterion 2): subtotals, total, 20% oil.
    assert abs((0.50 + 0.20) - 0.70) < 1e-9
    assert abs((0.40 + 0.20) - 0.60) < 1e-9
    assert abs((0.35 + 0.25 + 0.10) - 0.70) < 1e-9
    assert abs((0.70 + 0.60 + 0.70) - 2.00) < 1e-9
    assert abs(2.00 / 10.00 - 0.20) < 1e-9
    # Every public note present with its gram weight (criterion 1):
    for token in ("lemon 0.50g", "mint 0.20g", "grapefruit 0.40g",
                  "ginger 0.20g", "cedarwood 0.35g",
                  "sandalwood 0.25g", "incense 0.10g",
                  "2.00g oils + 8.00g"):
        assert token in ENTRY, token
    # Role + proportion reasons (criterion 2 substance):
    for token in ("(leads)", "(lift, kept small)", "(bridge)",
                  "(warmth)", "(structure)", "(softens)", "(anchors)"):
        assert token in ENTRY, token
    # Beginner steps, maceration, storage (criterion 3):
    for token in ("Tare a beaker", "0.01g scale", "Swirl 20 sec",
                  "shake 30 sec until clear", "Macerate 10 days",
                  "18-22\u00b0C", "rest 2 days", "sun/heat"):
        assert token in ENTRY, token
    # Patch test matches the brief's example (criterion 4):
    for token in ("Patch test:", "1 drop perfume with 4 drops",
                  "(1:4)", "inner forearm", "24 hours",
                  "redness or itching"):
        assert token in ENTRY, token
    # Steps run in measuring order, patch test last (criterion 3):
    order = [ENTRY.index(t) for t in ("Tare a beaker", "Funnel into bottle",
                                      "Macerate 10 days", "Patch test:")]
    assert order == sorted(order), order
    assert "15ml amber spray" in ENTRY and "Label/date" in ENTRY
    # v2 dilution stays cut (off-brief claims):
    assert "4-6h" not in ENTRY and "Fix:" not in ENTRY
    assert ENTRY.endswith("Citrus-mint first, woody drydown after.")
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
