"""Labthink color: 3 graphics on C406H features and benefits.
Every claim comes from Labthink's own C406H brochure and product page:
  https://www.labthinkinternational.com/productdocumenten/C406H.pdf
  https://www.labthinkinternational.com/en-us/product/c406h-oxygen-water-vapor-transmission-rate-test-system.html
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graphics_lib import *
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

lc_pages = [
 ("lc_c406h_mount_once.png", lc_post("C406H OTR + WVTR ANALYZER", "ONCE", "stack", 230, "MOUNT IT ONCE. GET BOTH RESULTS.",
   "The C406H runs oxygen and water vapor transmission tests automatically on each mounted sample.",
   [("OTR + WVTR", "Both tests from one sample mounting."),
    ("OTR only", "When oxygen is the question."),
    ("WVTR only", "When moisture is the question.")])),
 ("lc_c406h_footprint.png", lc_post("C406H OTR + WVTR ANALYZER", "1/3", "row", 230, "THE WIDTH. STILL SIX CELLS.",
   "The C406H is only one third the width of a traditional six-cell instrument, so it saves lab space.",
   [("49 cm wide", "60 cm high and 66 cm deep."),
    ("Six test cells", "Each one is independent."),
    ("Two tests", "Oxygen and water vapor in one unit.")])),
 ("lc_c406h_one_key.png", lc_post("C406H OTR + WVTR ANALYZER", "AUTO", "stack", 230, "SET IT. PRESS ONE KEY.",
   "In automatic mode, the C406H carries the test through once you enter your conditions.",
   [("Clamp", "Automatic clamping keeps the force consistent."),
    ("Set", "Enter temperature and humidity on the 12-inch touch panel."),
    ("Start", "One key, and the test proceeds automatically.")])),
]

if __name__ == "__main__":
    render(lc_pages, os.path.join(ROOT, "labthink-color"))
