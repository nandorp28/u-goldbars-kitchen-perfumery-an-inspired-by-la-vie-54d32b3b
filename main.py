"""Pear Twice: an original La Vie Est Belle-inspired kitchen perfume.

Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
All amounts are grams, weighable on a 0.1 g kitchen scale.
"""

import os

# Public notes only, grouped by layer. Pear is split: half weighed in
# with the base, half with the top, so fruit survives into the drydown.
BASE = {"vanilla": 1.0, "praline": 1.2, "patchouli": 0.5, "tonka bean": 0.5}
HEART = {"jasmine": 0.5, "orange blossom": 0.4, "iris": 0.7}
TOP = {"blackcurrant": 0.6, "pear": 0.6}
ALCOHOL_G = 24.0
PEAR_EARLY_G = 0.3

ENTRY = """Pear Twice: a La Vie Est Belle-inspired spray, from its public notes — not the house formula. Makes 30.0g. Need a 0.1g kitchen scale, 30ml spray bottle, note oils, perfumer's alcohol.
Weigh into the bottle, base first: vanilla 1.0g, praline 1.2g, patchouli 0.5g, tonka bean 0.5g, plus pear 0.3g (half early, for a fruity drydown). Swirl 30s.
Heart: jasmine 0.5g, orange blossom 0.4g, iris 0.7g. Swirl; scale reads 5.1g.
Top: blackcurrant 0.6g, other pear 0.3g, then perfumer's alcohol 24.0g. Total 30.0g, 20% oils. Cap, shake 20s.
Rest dark 7 days, shaking daily; label/date it. On paper: juicy pear-blackcurrant, powdery iris-jasmine, praline-vanilla last. Too sweet? Next time swap 0.2g praline for iris.
Patch-test your inner elbow, wait 24 hours, and don't wear it if that spot reacts."""


def check() -> None:
    oils = sum(BASE.values()) + sum(HEART.values()) + sum(TOP.values())
    assert round(oils, 1) == 6.0, oils
    assert round(oils + ALCOHOL_G, 1) == 30.0
    assert round(oils / 30.0, 2) == 0.20
    assert PEAR_EARLY_G * 2 == TOP["pear"]
    # Every amount is a whole number of 0.1 g scale steps, none tiny.
    for layer in (BASE, HEART, TOP):
        for grams in layer.values():
            assert grams >= 0.3
            assert abs(grams * 10 - round(grams * 10)) < 1e-9
    # All nine public notes appear, each in its own layer's line.
    lines = ENTRY.splitlines()
    for note in BASE:
        assert note in lines[1], note
    for note in HEART:
        assert note in lines[2], note
    assert "blackcurrant" in lines[3] and "pear" in lines[3]
    # The scale checkpoint printed in the recipe is the real running
    # total after base + early pear + heart have been weighed in.
    checkpoint = sum(BASE.values()) + PEAR_EARLY_G + sum(HEART.values())
    assert round(checkpoint, 1) == 5.1
    assert "scale reads 5.1g" in ENTRY
    # Every weighed amount is printed in grams beside its note.
    for layer in (BASE, HEART):
        for note, grams in layer.items():
            assert f"{note} {grams:.1f}g" in ENTRY, note
    assert f"blackcurrant {TOP['blackcurrant']:.1f}g" in ENTRY
    assert f"perfumer's alcohol {ALCOHOL_G:.1f}g" in ENTRY
    # The recipe closes with the patch-test note and nothing after it.
    assert lines[-1].startswith("Patch-test")
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)


def main() -> None:
    check()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
