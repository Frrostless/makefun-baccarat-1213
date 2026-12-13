# final revised
import os

ENTRY = """Baccarat Rouge 540, home-blended: a 20% parfum built from the public notes (saffron, jasmine, amberwood, ambergris, fir balsam, cedar, sugar cane, ambroxan, oakmoss). Original inspired-by formula, not the commercial one.

Materials (perfumery suppliers / Amazon / eBay): ambroxan crystals, ethyl maltol crystals, saffron threads (grocery spice aisle), jasmine absolute or jasmine fragrance oil, hedione, Atlas cedarwood oil, fir balsam absolute, evernyl (oakmoss substitute), dipropylene glycol (DPG), perfumer's alcohol (190-proof Everclear works), a 30 ml amber glass spray bottle, a small scale (0.01 g), pipettes.

Concentrate, by weight (10 g total): ambroxan 3.2 g (32%, the ambergris/amberwood body), ethyl maltol 1.4 g (14%, the sugar-cane cotton-candy glow), hedione 1.6 g (16%, airy jasmine lift), jasmine absolute 0.5 g (5%), saffron tincture 0.8 g (8%; soak 0.2 g threads in 10 ml alcohol for 7 days, strain), Atlas cedarwood 1.2 g (12%), fir balsam 0.6 g (6%), evernyl 0.3 g (3%), DPG 0.4 g (4%, solvent for the crystals).

Order: (1) Warm the DPG in a water bath, dissolve the ethyl maltol, then the ambroxan, stirring until clear. (2) Add cedarwood, fir balsam and evernyl; rest 24 hours. (3) Add hedione, jasmine and saffron tincture last so the top notes stay bright. (4) Dilute: 6 g concentrate + 24 g perfumer's alcohol = 30 g at 20% parfum strength.

Maceration: seal, keep dark at room temperature 3 weeks, shake gently every 2-3 days; the saffron edge rounds off in week two. Chill 24 hours, coffee-filter if hazy, bottle.

Wear/store: 2 sprays on pulse points, never rub; lasts 8-12 hours, projects the first 2. Store upright, cool and dark, away from flame (flammable). Patch-test on the inner elbow for 24 hours first; keep oakmoss-type materials low (evernyl here is already the safer substitute), avoid on broken skin, and stop if irritation appears. Makes one 30 ml bottle for roughly the price of two coffees per refill once you own the crystals."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
