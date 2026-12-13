# v5 revised
import os

ENTRY = """Baccarat Rouge 540 by the calendar: a staged home recipe from the public notes (saffron, jasmine, amberwood, ambergris, fir balsam, cedar, sugar cane, ambroxan, oakmoss). Original inspired-by formula; the staging is the trick most home blends skip.

Materials: ambroxan crystals, ethyl maltol, hedione, jasmine absolute, saffron threads, Atlas cedarwood oil, fir balsam absolute, evernyl (oakmoss substitute), DPG, perfumer's alcohol, 30 ml amber bottle, 0.01 g scale, pipettes — perfumery shops or Amazon.

Day 0, the base: warm 0.5 g DPG, dissolve 1.3 g ethyl maltol (sugar cane) and 3.1 g ambroxan (ambergris/amberwood); stir in 1.2 g cedarwood, 0.6 g fir balsam, 0.3 g evernyl. Seal. This amber block needs a full week alone or the cedar shouts.
Day 7, the heart: add 1.7 g hedione and 0.5 g jasmine absolute; the blend turns from woody to luminous. Rest 3 days.
Day 10, the top: add 0.8 g saffron tincture (0.2 g threads steeped 7 days in 10 ml alcohol, strained). Saffron added early goes medicinal; added now it stays a bright, leathery sparkle.
Day 14, dilution: 6 g concentrate + 24 g perfumer's alcohol = 30 ml at 20%.
Days 14-28, maceration: dark cupboard, shake every few days; chill and coffee-filter on day 28 if hazy.

Wear 2 sprays on pulse points; expect 8-12 hours with a sugary amber trail. Store upright, cool, dark, away from flame. Patch-test 24 hours first, avoid broken skin, stop if it irritates. Total concentrate 10 g; the staged version costs the same as a one-day mix and smells a tier closer."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
