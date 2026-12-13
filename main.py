"""Writes the perfume recipe entry to /output/entry.txt (deterministic)."""
import os

TEXT = (
    "Mademoiselle at Dawn (10 ml, about 18% strength)\n"
    "You need: a 10 ml glass spray bottle, perfumer's alcohol, a pipette.\n"
    "Base first, into the bottle: 6 drops patchouli, 2 vetiver, 3 vanilla, "
    "4 white musk oil. Swirl 10 seconds.\n"
    "Heart: 5 drops rose, 3 jasmine, 4 lychee fragrance oil. Swirl again.\n"
    "Top last, so it stays bright: 6 drops Sicilian orange, 5 bergamot.\n"
    "Fill to 10 ml with perfumer's alcohol, cap, invert 10 times.\n"
    "Rest 48 hours in a dark cupboard, shaking once a day; wear from day 3. "
    "Two sprays last a workday. Patch-test first; keep off eyes.\n"
    "The trick: building base-to-top in the bottle, with lychee bridging "
    "rose to citrus, gives the polished patchouli-rose glow without the "
    "syrupy sweetness or a month of maceration."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
