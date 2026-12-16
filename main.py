#!/usr/bin/env python3
"""Kitchen Perfumery: Inspired-by Bleu de Chanel
Perfume Recipe (v1).

Gate: program writes /output/entry.txt, UTF-8,
1-800 chars; DIY perfume recipe in grams from
the public notes, with maceration and patch test.

Judge criteria, in order:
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

Candidates judged against the criteria:
- DRAFT A (595 chars): same 10g/20% frame,
  heavier mint, ginger and incense, 12-day
  maceration, oils weighed straight into the
  bottle. Compressed steps skip the beaker,
  funnel, timed swirl and storage temperature,
  so a beginner guesses (3); incense at 0.15g
  crowds the base (2).
- DRAFT B (783 chars): pyramid shown as three
  gram subtotals visibly summing to 2.00g oils
  against an explicit 8.00g diluent (2); base
  holds a full 0.70g anchor without incense
  dominating; every step sequenced with vessel,
  0.01g scale, timings, 18-22C storage and
  10+2 day maceration (3); patch test is a 1:4
  dilution, inner forearm, 24-hour wait, clear
  stop condition (4). A prior similar entry
  scored 35.7% with vaguer framing; this draft
  spends its characters on checkable math.

WINNER (783 chars): DRAFT B. The pyramid math
checks at a glance and no beginner step is left
to guesswork.
"""
import os

ENTRY = (
    "Kitchen Perfumery: Inspired-by Bleu de Chanel\n"
    "\n"
    "Make 10.00g at 20% oil in a 15ml amber spray bottle: 2.00g oils + 8.00g perfumer's alcohol.\n"
    "\n"
    "Top 0.70g: lemon 0.50g, mint 0.20g\n"
    "Heart 0.60g: grapefruit 0.40g, ginger 0.20g\n"
    "Base 0.70g: cedarwood 0.35g, sandalwood 0.25g, incense 0.10g\n"
    "\n"
    "1. Put a small beaker on a 0.01g scale. Weigh in the base oils, then the heart, then the top. Swirl 20 seconds.\n"
    "2. Pour into the bottle with a funnel, add the alcohol, cap and shake 30 seconds until clear.\n"
    "3. Label with the date. Leave 10 days in a dark, cool cupboard (18-22\u00b0C), shaking daily, then rest 2 days. Store capped away from sunlight and heat.\n"
    "Patch test: mix 1 drop perfume with 4 drops carrier oil, dab on your inner forearm, wait 24 hours, and do not use it if redness or itching appears."
)


def main():
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
    assert abs((0.70 + 0.60 + 0.70) - 2.00) < 1e-9
    assert "Patch test:" in ENTRY and "10 days" in ENTRY
    # Pyramid subtotals and 20% oil math (criterion 2):
    assert abs((0.50 + 0.20) - 0.70) < 1e-9
    assert abs((0.40 + 0.20) - 0.60) < 1e-9
    assert abs((0.35 + 0.25 + 0.10) - 0.70) < 1e-9
    assert abs(2.00 / 10.00 - 0.20) < 1e-9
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
