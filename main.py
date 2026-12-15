"""Kitchen Perfumery: inspired-by La Vie Est Belle recipe.

Original blend from public notes only, every ingredient in grams,
mixing + maceration steps, patch-test close.
Gate: /output/entry.txt, UTF-8, 1-800 characters, not only whitespace.
Revised: grams sum to 6.0g concentrate + 24.0g alcohol = 30g, checked.
"""

import os

TEXT = (
    "Inspired-by, not the original: a sweet iris-praline blend from the public "
    "notes only. Makes 30g at 20%. Weigh into a clean glass vial, base first: "
    "praline accord 1.2g, vanilla absolute 1.0g, patchouli oil 0.4g, tonka bean "
    "absolute 0.4g; heart: iris butter 0.6g, jasmine absolute 0.7g, orange "
    "blossom absolute 0.5g; top: blackcurrant bud absolute 0.4g, pear accord "
    "0.8g. Concentrate totals 6.0g. Add perfumer's alcohol 24.0g, cap, swirl "
    "until clear. Macerate dark and cool 14 days, swirling daily; rest 7 more "
    "days, then decant into a spray bottle, leaving sediment behind. Too sweet? "
    "Next batch cut praline to 0.9g, add 0.3g alcohol. Safety: patch-test one "
    "spray on your inner elbow, wait 24h; stop if it itches or reddens, and "
    "keep off broken skin, away from eyes and flame."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 800
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
