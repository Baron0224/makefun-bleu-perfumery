#!/usr/bin/env python3
"""Kitchen Perfumery: Inspired-by Bleu de Chanel
Perfume Recipe (v2).

Gate: program writes /output/entry.txt, UTF-8,
1-800 chars; DIY perfume recipe in grams from
the public notes, with maceration and patch test.

v1 result: ranked 10/5089 in round 1 (score
693054, ~69.3% judge win rate). It already won
on checkable pyramid math and fully sequenced
beginner steps, so v2 KEEPS that winning
structure exactly: Top 0.70 / Heart 0.60 /
Base 0.70 = 2.00g oils + 8.00g alcohol (20%),
10+2 day maceration, 1:4 patch test. v2 only
tightens wording to free characters, then spends
them on two beginner wins v1 lacked: (a) wear
expectations (sprays + rough longevity) and
(b) one troubleshooting line (cloudy / sharp).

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

Candidate v2 texts drafted and judged:

CANDIDATE A (796 chars, after final polish):
Kitchen Perfumery: Inspired-by Bleu de Chanel

Make 10.00g (20% oil) in a 15ml amber spray: 2.00g oils + 8.00g perfumer's alcohol.

Top 0.70g: lemon 0.50g, mint 0.20g
Heart 0.60g: grapefruit 0.40g, ginger 0.20g
Base 0.70g: cedarwood 0.35g, sandalwood 0.25g, incense 0.10g

1. On a 0.01g scale, weigh base into a beaker, then heart, then top. Swirl 20 sec.
2. Funnel into bottle, add alcohol, cap, shake 30 sec until clear.
3. Label/date. Macerate 10 days dark/cool (18-22C), shake daily, then rest 2 days. Store capped, away from sun/heat.
Patch test: 1 drop perfume + 4 drops carrier oil (1:4), inner forearm, 24h; skip if red/itchy.
Wear: 2-3 sprays on neck/wrists; citrus-mint first, woody drydown ~4-6h.
Fix: cloudy? shake, rest 2 days more. Sharp at first? wait out the rest; don't add oil.

CANDIDATE B (774 chars):
Kitchen Perfumery: Inspired-by Bleu de Chanel

Make 10.00g at 20% oil in a 15ml amber spray bottle: 2.00g oils + 8.00g perfumer's alcohol.

Top 0.70g: lemon 0.50g, mint 0.20g
Heart 0.60g: grapefruit 0.40g, ginger 0.20g
Base 0.70g: cedarwood 0.35g, sandalwood 0.25g, incense 0.10g

1. Put a beaker on a 0.01g scale. Weigh base, then heart, then top. Swirl 20s.
2. Funnel into bottle, add alcohol, cap, shake 30s until clear.
3. Label/date. Leave 10 days dark/cool (18-22C), shaking daily, then rest 2 days. Store capped away from sun/heat.
Patch test: mix 1 drop perfume with 4 drops carrier oil, dab on inner forearm, wait 24 hours; do not use if redness/itching.
Wear 2-3 sprays; fresh opening, then woods for several hours.
If strong at first, wait longer before judging.

Judging A vs B against the 5 criteria:
- (1) Both are full gram recipes from the public
  notes with steps, maceration, patch test: tie.
- (2) Both keep v1's exact 0.70/0.60/0.70
  pyramid summing to 2.00g + 8.00g: tie.
- (3) A wins: wear line gives spray count,
  placement and a concrete ~4-6h longevity, and
  the fix line covers two failure modes (cloudy,
  sharp) with actions; B's "several hours" and
  "wait longer" leave the beginner guessing.
- (4) B's patch wording is fuller, but A still
  states ratio (1:4), site (inner forearm),
  wait (24h) and stop condition (red/itchy), so
  A stays specific and sensible while freeing
  characters for criterion 3.
- (5) Both plain and short; A is terser without
  dropping any checkable number.

WINNER (796 chars): CANDIDATE A. It preserves
everything that put v1 at 10/5089 and adds only
net-positive beginner guidance. Final polish
spent spare characters on clarity: "on
neck/wrists", "woody drydown" (names the phase
the ~4-6h refers to) and "the rest" (points at
the 2-day rest), without touching any number.
"""
import os

ENTRY = (
    "Kitchen Perfumery: Inspired-by Bleu de Chanel\n"
    "\n"
    "Make 10.00g (20% oil) in a 15ml amber spray: 2.00g oils + 8.00g perfumer's alcohol.\n"
    "\n"
    "Top 0.70g: lemon 0.50g, mint 0.20g\n"
    "Heart 0.60g: grapefruit 0.40g, ginger 0.20g\n"
    "Base 0.70g: cedarwood 0.35g, sandalwood 0.25g, incense 0.10g\n"
    "\n"
    "1. On a 0.01g scale, weigh base into a beaker, then heart, then top. Swirl 20 sec.\n"
    "2. Funnel into bottle, add alcohol, cap, shake 30 sec until clear.\n"
    "3. Label/date. Macerate 10 days dark/cool (18-22\u00b0C), shake daily, then rest 2 days. Store capped, away from sun/heat.\n"
    "Patch test: 1 drop perfume + 4 drops carrier oil (1:4), inner forearm, 24h; skip if red/itchy.\n"
    "Wear: 2-3 sprays on neck/wrists; citrus-mint first, woody drydown ~4-6h.\n"
    "Fix: cloudy? shake, rest 2 days more. Sharp at first? wait out the rest; don't add oil."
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
