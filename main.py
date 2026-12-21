"""Kitchen perfumery inspired by Good Girl's seven public notes."""

import os
from pathlib import Path

RECIPE = (
    "Good Girl, inspired (kitchen version, ~30 ml): almond oil 2.0 g, "
    "coffee absolute 1.5 g, tuberose absolute 2.5 g, jasmine sambac "
    "absolute 2.0 g, tonka bean absolute 2.0 g, cacao absolute 1.0 g, "
    "vanilla absolute 2.0 g, perfumer's alcohol 17.0 g. Warm the "
    "absolutes in a water bath until pourable, stir into the alcohol, "
    "add almond oil last, shake 1 minute. Macerate in a dark bottle "
    "for 14 days, shaking daily; cure 7 more days before wearing. "
    "Patch-test a drop inside the elbow for 24 hours; skip if it "
    "itches or reddens. Keep away from flames and eyes; inspired-by "
    "only, not the original perfume."
)


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
