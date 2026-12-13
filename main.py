# v4 revised
import os

ENTRY = """Baccarat Rouge 540, the careful home recipe: same public-note architecture (saffron, jasmine, amberwood, ambergris, fir balsam, cedar, sugar cane, ambroxan, oakmoss), built to be faithful and skin-sensible. Original inspired-by blend.

Buy: ambroxan, ethyl maltol, hedione, jasmine absolute (or a jasmine base), safraleine or saffron tincture (0.2 g threads in 10 ml alcohol, 7 days), Virginia cedarwood oil, fir balsam absolute, evernyl instead of raw oakmoss absolute, DPG, perfumer's alcohol, 30 ml amber spray bottle, 0.01 g scale. Perfumery suppliers and Amazon stock all of it.

Concentrate (10 g): ambroxan 3.0 g (30%), ethyl maltol 1.2 g (12% — above this it turns to burnt sugar on skin), hedione 1.8 g (18%), jasmine 0.4 g (4%), saffron tincture 0.7 g (7%), cedarwood 1.3 g (13%), fir balsam 0.5 g (5%), evernyl 0.2 g (2%, deliberately under typical oakmoss limits), DPG 0.9 g (9%) to keep crystals dissolved.

Method: dissolve ethyl maltol then ambroxan in warmed DPG; add cedar, fir, evernyl; rest 24 h; add hedione, jasmine, saffron; dilute 5.4 g concentrate into 24.6 g alcohol for an 18% parfum in a 30 ml bottle — the strength where the amber reads expensive instead of loud.

Macerate 4 weeks dark, shake twice a week; filter cold if needed. Safety, plainly: flammable, keep from flame; patch-test 24 h; not for broken skin, children, or anyone pregnant without medical advice; if you are sensitive to mossy materials, drop evernyl to 0.1 g and add the difference as cedar. Store cool, dark, upright; use within 18 months. Two sprays, pulse points, no rubbing — the drydown at hour six is the part people ask about."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
