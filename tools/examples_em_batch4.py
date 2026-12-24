import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graphics_lib import *
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Mason jar: threaded neck + lid + rubber ring
jar = f'''<svg width="100%" height="100%" style="max-height:340px" viewBox="0 0 900 340" role="img" aria-label="A glass jar with a threaded neck, a rubber ring and a screw lid">
<rect x="340" y="20" width="220" height="40" rx="8" fill="#B9C4D3"/>
<rect x="352" y="62" width="196" height="12" rx="4" fill="{O}"/>
<path d="M352 80 L352 140 C300 160 290 190 290 220 L290 300 Q290 325 315 325 L585 325 Q610 325 610 300 L610 220 C610 190 600 160 548 140 L548 80" fill="#1F2E4D" stroke="{W}" stroke-width="6"/>
{''.join(f'<path d="M352 {y} L548 {y+8}" stroke="{S}" stroke-width="5" stroke-linecap="round"/>' for y in [84,102,120])}
<line x1="565" y1="40" x2="630" y2="40" stroke="{S}" stroke-width="2"/>
<text x="640" y="48" {L} font-weight="700" font-size="24" fill="{W}">Metal screw lid</text>
<line x1="555" y1="68" x2="630" y2="100" stroke="{S}" stroke-width="2"/>
<text x="640" y="108" {L} font-weight="700" font-size="24" fill="{O}">Rubber ring (1868)</text>
<line x1="555" y1="112" x2="630" y2="160" stroke="{S}" stroke-width="2"/>
<text x="640" y="168" {L} font-weight="700" font-size="24" fill="{W}">Threaded glass neck</text>
<text x="640" y="196" {L} font-size="20" fill="#C9D3E2">patented 1858</text>
<text x="240" y="230" text-anchor="end" {L} font-weight="700" font-size="24" fill="{T}">Air and</text>
<text x="240" y="258" text-anchor="end" {L} font-weight="700" font-size="24" fill="{T}">water-tight</text>
</svg>'''

# O-ring in a groove, squeezed between two surfaces
oring = f'''<svg width="100%" height="100%" style="max-height:340px" viewBox="0 0 900 340" role="img" aria-label="Cross-section of an O-ring squeezed in a groove between two parts, blocking fluid pressure">
<rect x="120" y="40" width="660" height="90" fill="#2A3B5E" stroke="{W}" stroke-width="4"/>
<path d="M120 150 L380 150 L380 230 L520 230 L520 150 L780 150 L780 280 L120 280 Z" fill="#2A3B5E" stroke="{W}" stroke-width="4"/>
<rect x="120" y="130" width="660" height="20" fill="#111A2C"/>
<ellipse cx="450" cy="180" rx="66" ry="50" fill="{O}"/>
<path d="M180 140 h120" stroke="{T}" stroke-width="5"/><path d="M286 128 l16 12 l-16 12" fill="none" stroke="{T}" stroke-width="5"/>
<text x="140" y="320" {L} font-weight="700" font-size="24" fill="{T}">fluid pressure pushes in</text>
<text x="620" y="320" {L} font-weight="700" font-size="24" fill="{W}">dry side</text>
<text x="450" y="28" text-anchor="middle" {L} font-weight="700" font-size="22" fill="{S}">mating part</text>
<line x1="520" y1="200" x2="620" y2="200" stroke="{S}" stroke-width="2"/>
<text x="630" y="208" {L} font-weight="700" font-size="22" fill="{O}">squeezed O-ring</text>
</svg>'''

em_pages = [
 ("em_mason_jar.png", em_post("A SCREW THREAD", "SEALED THE PANTRY.", jar,
   ("1858", "Mason patents the threaded jar at 26"),
   ("1868", "a rubber ring makes sealing wax unnecessary"),
   "John Landis Mason's 1858 patent covered screw-neck jars meant to be air and water-tight. Source: Smithsonian Magazine.")),
 ("em_o_ring.png", em_post("A RUBBER RING", "IN A SLOT.", oring,
   ("1937", "Christensen files his O-ring patent, age 72"),
   ("$75,000", "lump sum when the U.S. took over the patent"),
   "Squeezed in its groove, the ring deforms and seals against leaks. Source: Engines of Our Ingenuity, University of Houston.")),
]

lc_pages = [
 ("lc_leak_vs_seal.png", lc_post("WHICH TEST DO I NEED?", "2", "row", 300, "LEAK TEST OR SEAL STRENGTH?",
   "A leak test asks: does the package hold? A seal strength test asks: how hard is the seal to pull apart?",
   [("Leak test", "Finds holes and open channels."),
    ("Seal strength", "Measures the force to peel a seal."),
    ("Run both", "A strong seal can still leak.")])),
 ("lc_thickness_first.png", lc_post("TESTING TIP", "1st", "row", 230, "MEASURE THICKNESS FIRST.",
   "Barrier results depend on thickness. A thin spot lets more gas and water vapor through.",
   [("Measure", "Check several points on each sample."),
    ("Record", "Log thickness with every result."),
    ("Compare", "Like for like, film to film.")])),
]

if __name__ == "__main__":
    render(em_pages, os.path.join(ROOT, "engineering-marvels-4"))
    render(lc_pages, os.path.join(ROOT, "labthink-color"))
