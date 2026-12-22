import os

LINE = "Golden Hour Pear (inspired by J'adore's pear, jasmine, rose and musk): in a 30 ml amber bottle add 18 ml perfumer's alcohol, then 12 drops pear accord, 8 drops jasmine absolute (diluted 10%), 6 drops Damask rose, 4 drops ylang-ylang, 3 drops magnolia, 2 drops vanilla and 4 drops white musk. Swirl gently, never shake. Rest 48 hours, add 2 ml distilled water, then macerate 2 weeks in a cool dark cupboard, swirling daily. Patch-test on your inner wrist and wait 24 hours before wearing; stop if it itches. Spray on pulse points, not clothes."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Why this line:
# Recipe mirrors J'adore's public pyramid: pear top, jasmine/rose/ylang heart, vanilla-musk base
# Drops and ml amounts, mixing order, 48-hour rest plus 2-week maceration, and a patch-test note, all inside 900 characters.
