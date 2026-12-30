import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graphics_lib import *
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Echo 1: an aluminized Mylar balloon that bounced radio signals between ground stations
echo = f'''<svg width="100%" height="100%" style="max-height:340px" viewBox="0 0 900 340" role="img" aria-label="A large reflective balloon in orbit bouncing a radio signal from one ground station to another">
<defs><radialGradient id="sph" cx="38%" cy="35%" r="70%"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".45" stop-color="#B9C4D3"/><stop offset="1" stop-color="#4A5A78"/></radialGradient></defs>
<circle cx="450" cy="92" r="70" fill="url(#sph)"/>
<path d="M60 330 Q450 270 840 330" fill="none" stroke="{S}" stroke-width="4"/>
<line x1="150" y1="300" x2="398" y2="140" stroke="{T}" stroke-width="4" stroke-dasharray="12 9"/>
<line x1="502" y1="140" x2="750" y2="300" stroke="{O}" stroke-width="4" stroke-dasharray="12 9"/>
<rect x="132" y="296" width="36" height="22" rx="4" fill="{W}"/>
<rect x="732" y="296" width="36" height="22" rx="4" fill="{W}"/>
<text x="40" y="200" {L} font-weight="700" font-size="24" fill="{T}">Signal sent up</text>
<text x="660" y="200" {L} font-weight="700" font-size="24" fill="{O}">Bounced back down</text>
<text x="545" y="70" {L} font-size="22" fill="{W}">Aluminized film</text>
<text x="545" y="98" {L} font-size="22" fill="#C9D3E2">acts as a mirror</text>
</svg>'''

em_pages = [
 ("em_echo_satellite.png", em_post("A SATELLITE", "MADE OF FILM.", echo,
   ("1960", "Echo 1 launches on 12 August"),
   ("100 ft", "balloon of aluminized Mylar film"),
   "Echo 1 was a passive satellite: radio signals from one ground station bounced off its mirror-like film to another. Sources: NASA; Smithsonian National Air and Space Museum.")),
]

lc_pages = [
 ("lc_otr_or_wvtr.png", lc_post("WHICH TEST DO I NEED?", "?", "row", 300, "OTR OR WVTR?",
   "OTR tells you how much oxygen gets through your material. WVTR tells you how much water vapor does.",
   [("Oxygen is the risk", "Goes stale or oxidizes? Start with OTR."),
    ("Moisture is the risk", "Goes soft or clumps? Start with WVTR."),
    ("Both matter", "Many packages need both numbers.")])),
]

if __name__ == "__main__":
    render(em_pages, os.path.join(ROOT, "engineering-marvels-4"))
    render(lc_pages, os.path.join(ROOT, "labthink-color"))
