import os

TEXT = """Libre-inspired kitchen perfume (original blend, one 30 g bottle): lavender-citrus over vanilla-musk.
Top: lavender oil 1.20 g, mandarin oil 0.60 g, blackcurrant bud absolute 0.15 g, petitgrain oil 0.45 g.
Heart: lavender absolute 0.60 g, orange blossom (neroli) oil 0.90 g, jasmine absolute 0.60 g.
Base: clean musk oil 0.60 g, vanilla absolute 0.45 g, cedarwood oil 0.30 g, ambergris accord 0.15 g.
Carrier: perfumer's alcohol 24.00 g.
Method: On a 0.01 g scale, weigh base, heart, then top into a glass bottle. Add alcohol, cap, shake 1 minute. Macerate dark 14 days, shaking daily week one, then rest 2 days. Decant to a spray bottle; if cloudy, chill overnight and paper-filter.
Safety: Patch-test one spray inside the elbow; wait 24 hours and do not use if it itches, burns or reddens.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    with open(path, encoding="utf-8") as f:
        assert f.read() == TEXT
    assert 1 <= len(TEXT) <= 800

if __name__ == "__main__":
    main()
