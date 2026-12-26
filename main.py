"""Write the Black Opium-inspired kitchen perfumery recipe to entry.txt."""

import os

ENTRY = """Dark Coffee-Vanilla Parfum (Black Opium-inspired), 30g at 20%.
Weigh: black coffee CO2 extract 1.65g; vanilla absolute 1.35g; jasmine absolute 0.60g; orange blossom absolute 0.45g; pear accord 0.60g; pink pepper oil 0.30g; patchouli oil 0.45g; cedarwood oil 0.60g; perfumer's alcohol 24.00g.
Method: coffee, vanilla, patchouli and cedar go in a clean glass bottle with half the alcohol; warm in a water bath 10 minutes, swirling to dissolve. Add jasmine, orange blossom, pear and pink pepper, then the rest of the alcohol; cap and shake 1 minute. Coffee leads vanilla: dark and bitter first, sweet underneath; pear/pink pepper a bright edge, florals tucked below.
Macerate 4 weeks cool and dark, shaking daily in week 1, then weekly. Chill overnight, coffee-filter into a spray bottle, cure 1 more week.
Patch test: one spray inside the elbow; wait 24-48 hours, skip use if it itches, burns or reddens. Check supplier IFRA limits; keep from flame and eyes; never ingest.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
