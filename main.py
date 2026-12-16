"""Kitchen Perfumery: a Bleu de Chanel-inspired DIY perfume recipe.

Writes the recipe to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
Gate: UTF-8 text, 1-800 characters.
"""

import os

RECIPE = """Blue Hour — a Bleu-inspired kitchen perfume (50 g bottle)

Weigh on a 0.1 g scale, in this order:
Base: cedarwood 2.4 g, sandalwood 1.9 g, incense 1.2 g
Heart: grapefruit 1.8 g, ginger 0.7 g
Top: steam-distilled lemon 1.6 g, mint 0.4 g
That is 10.0 g of oils. Stir in a glass jar, cap, and rest 24 hours so the woods marry first.

Add 40.0 g perfumer's alcohol (or 190-proof vodka), shake, funnel into a dark glass spray bottle, and label the date. Macerate 3-4 weeks in a cool, dark cupboard, shaking daily the first week, then weekly; citrus softens, dry woods come forward.

Patch test: dab a little on your inner forearm, wait 24 hours, wear only if no redness or itch. Keep off broken skin and eyes, and out of strong sun for 12 hours after spraying.
"""


def main() -> None:
    assert 1 <= len(RECIPE) <= 800  # the gate's character cap
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
