import os

# Kitchen perfumery: almond, coffee, tuberose, tonka in grams. One line, at most 1000 characters.
LINE = "Good Girl, inspired (kitchen version, ~30 ml): almond oil 2.0 g, coffee absolute 1.5 g, tuberose absolute 2.5 g, jasmine sambac absolute 2.0 g, tonka bean absolute 2.0 g, cacao absolute 1.0 g, vanilla absolute 2.0 g, perfumer's alcohol 17.0 g. Warm the absolutes in a water bath until pourable, stir into the alcohol, add almond oil last, shake 1 minute. Macerate in a dark bottle for 14 days, shaking daily; cure 7 more days before wearing. Patch-test a drop inside the elbow for 24 hours; skip if it itches or reddens. Keep away from flames and eyes; inspired-by only, not the original perfume."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
