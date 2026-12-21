# Labthink social graphics – how to make more

Two looks, both 1080x1080 PNG, both in `graphics_lib.py`:

| Look | Function | Folder | Buffer tags | Filename |
|---|---|---|---|---|
| Labthink color (teal/yellow, product & service) | `lc_post` | `labthink-color/` | auto-queue, graphic | `lc_<topic>.png` |
| Engineering Marvels (dark navy, non-product engineering, ties to barrier/packaging when natural) | `em_post` | `engineering-marvels-4/` (then -5, -6 … at 30 files each) | auto-queue, graphic, marvel | `em_<topic>.png` |

Setup: `cd tools && npm i @fontsource/inter @fontsource/archivo @fontsource/jetbrains-mono && pip install playwright` (Chrome at /usr/bin/google-chrome).

Example:
```python
import sys; sys.path.insert(0,"tools"); from graphics_lib import *
pages=[("lc_heat_seal.png", lc_post("HEAT SEAL TESTING","1","row",300,"WEAK SEAL CAN LEAK A WHOLE BATCH.",
        "Find the temperature, pressure and dwell time that give you a strong seal every time.",
        [("Seal the samples","Across a range of temperatures."),("Pull them apart","Measure seal strength."),("Find your window","The settings that always pass.")]))]
render(pages,"labthink-color")
```
`examples_em.py` holds the 14 Engineering Marvels diagrams (SVG) for reference.

Rules: every Engineering Marvels fact checked against at least one reputable source (record it in topics.csv); no invented stats, prices or product claims; Labthink-color claims stay general unless Craig confirmed them; no topic repeated (check topics.csv and all folders); after rendering, LOOK at every PNG and fix overlaps, cut-off text and labels crossing lines before publishing.
