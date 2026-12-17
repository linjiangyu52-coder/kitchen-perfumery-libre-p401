"""Kitchen Perfumery: an original Libre-inspired recipe, one 30 g bottle.

Writes the entry to /output/entry.txt (./entry.txt as a local fallback).
Amounts are checked below so the printed grams always add up.
"""

# (note, grams) grouped the way a beginner weighs them: base first.
TOP = [("lavender", 0.8), ("mandarin", 0.6), ("blackcurrant", 0.3), ("petitgrain", 0.3)]
HEART = [("orange blossom", 0.7), ("lavender", 0.6), ("jasmine", 0.5)]
BASE = [("musk", 0.7), ("vanilla", 0.5), ("cedar", 0.4), ("ambergris accord", 0.2)]
ALCOHOL_G = 24.4

def line(label, notes):
    return label + ": " + ", ".join(f"{name} {grams:.1f} g" for name, grams in notes)

def build_recipe() -> str:
    oils = sum(g for _, g in TOP + HEART + BASE)
    assert abs(oils - 5.6) < 1e-9 and abs(oils + ALCOHOL_G - 30.0) < 1e-9
    return "\n".join([
        "Lavender Over Orange Blossom — one 30 g bottle, kitchen scale only",
        "An original inspired-by blend, not the proprietary formula. Use cosmetic-grade oils.",
        line("Top", TOP),
        line("Heart", HEART),
        line("Base", BASE),
        f"Perfumer's alcohol {ALCOHOL_G:.1f} g (oils 5.6 g; total 30.0 g)",
        "1. Weigh base oils into a clean glass bottle, then heart, then top; swirl 10 seconds.",
        "2. Add the alcohol, cap, shake 30 seconds until clear.",
        "3. Macerate capped in a dark, cool cupboard 14 days, shaking daily the first week; rest 2 days before wearing.",
        "Patch test: dab a drop inside your elbow, wait 24 hours, and skip it if skin itches or reddens.",
    ]) + "\n"

def main() -> None:
    text = build_recipe()
    for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla", "cedar", "ambergris"):
        assert note in text, note
    assert 1 <= len(text) <= 800, len(text)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text, end="")
    print(f"({len(text)} characters)")

if __name__ == "__main__":
    main()
