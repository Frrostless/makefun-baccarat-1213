# v2 revised
import os

ENTRY = """Baccarat Rouge 540 at home, beginner drops version (10 ml bottle). Inspired by the public notes only: saffron and jasmine over amberwood and ambergris, on fir balsam, cedar, sugar cane, ambroxan and oakmoss.

You need: ambroxan solution 10% in DPG (buy pre-diluted, it saves a scale), ethyl maltol 10% solution, jasmine fragrance oil, saffron fragrance oil or a pinch of saffron threads steeped in vodka for a week, cedarwood essential oil, fir needle/balsam essential oil, oakmoss fragrance oil, perfumer's alcohol or 190-proof Everclear, a 10 ml glass spray bottle, disposable pipettes. All from Amazon, Etsy perfumery shops, or a craft store.

Drops (about 20 drops = 1 ml): ambroxan 10% 60 drops, ethyl maltol 10% 30 drops, jasmine oil 12 drops, saffron tincture 16 drops, cedarwood 20 drops, fir balsam 10 drops, oakmoss oil 6 drops. That is roughly 7.7 ml of scent blend; top the bottle to 10 ml with alcohol for about a 15-18% eau de parfum strength once you count the pre-dilutions honestly — strong but wearable, two sprays maximum.

Order matters: base first (ambroxan, ethyl maltol, cedar, fir, oakmoss), swirl, wait a day; heart and top second (jasmine, saffron); alcohol last, slowly, down the side of the bottle.

Macerate 2 weeks in a dark cupboard, shake daily for the first week. It smells sharp and medicinal on day one and like warm amber sugar by day fourteen — do not judge it early.

Apply to wrists and the sides of the neck; store away from sunlight and heat. Flammable: keep from candles and stoves. Patch-test 24 hours before first wear, keep off broken skin, and if the oakmoss oil itches, remake without it — the ambroxan carries the base on its own."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
