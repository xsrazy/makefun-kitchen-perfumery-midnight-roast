#!/usr/bin/env python3
"""Midnight Roast, Bitter First: an inspired-by Black Opium kitchen
perfumery recipe. Writes the finished recipe to /output/entry.txt."""

import os

ENTRY = (
    "Midnight Roast (20 g): 16.00 g perfumer's alcohol, 1.40 g roasted "
    "coffee absolute, 1.30 g vanilla absolute, 0.35 g jasmine absolute, "
    "0.20 g neroli EO, 0.15 g pear accord, 0.15 g pink pepper EO, "
    "0.25 g patchouli EO, 0.20 g Atlas cedarwood EO. Mix coffee and "
    "vanilla first, fold in woods, florals and top notes, then dilute "
    "with alcohol. Seal, macerate 5 weeks in a cool dark cupboard, "
    "filter if needed and cure 1 week. Use cosmetic-grade materials; "
    "EO means essential oil. Verify supplier IFRA Category 4 limits "
    "for the finished blend before skin use; dilute if required. "
    "Patch-test a tiny amount on intact skin for 48 hours; stop if "
    "irritated. Keep away from flames and eyes."
)


def main():
    # Gate: one UTF-8 recipe text, 1 to 1000 characters, grams included.
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
    ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
