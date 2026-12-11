"""Write an inspired-by Baccarat Rouge 540 home recipe to /output/entry.txt.

Gate: 1 to 1000 characters. The brief wants materials and where to find
them, proportions, blending order, dilution, maceration, application
and storage, as an original blend from the public notes (saffron,
jasmine, amberwood, ambergris, fir balsam, cedar, sugar cane,
ambroxan, oakmoss), never a copy of the commercial formula.
"""

import os

TEXT = (
    "Inspired-by, not the commercial formula. Buy small vials from a "
    "perfume-supply shop: ambroxan (the ambergris note), an amberwood "
    "accord, saffron accord, "
    "jasmine absolute 10%, fir balsam, cedarwood, oakmoss 10%, ethyl "
    "maltol (the sugar-cane sweetness), DPG and perfumer's alcohol. "
    "Concentrate, by drops: ambroxan 30, amberwood accord 25, cedarwood "
    "8, ethyl maltol 10% in DPG 10, fir balsam 5, oakmoss 3, saffron 8, "
    "jasmine 6. Add base first, then the amber heart, saffron and "
    "jasmine last; swirl and rest 48 hours. Dilute 2 ml concentrate "
    "into 8 ml perfumer's alcohol (20%, extrait strength). Macerate "
    "sealed and dark for 3 weeks, shaking weekly, until the "
    "saffron-jasmine sparkle settles into warm amber. Apply two sprays "
    "to pulse points and never rub; patch-test first. Store cool and "
    "dark. Expect a sweet amber cloud, not a clone."
)


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
