import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graphics_lib import *
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Teflon: a TFE gas cylinder that gave no gas but weighed the same
ptfe = f'''<svg width="100%" height="100%" style="max-height:340px" viewBox="0 0 900 340" role="img" aria-label="A gas cylinder cut open to show white powder inside instead of gas">
<rect x="160" y="20" width="50" height="34" rx="6" fill="#B9C4D3"/>
<rect x="150" y="50" width="70" height="14" rx="4" fill="{S}"/>
<rect x="110" y="64" width="150" height="256" rx="40" fill="#1F2E4D" stroke="{W}" stroke-width="6"/>
<path d="M116 250 Q150 232 185 248 Q220 262 254 246 L254 280 Q254 314 220 314 L150 314 Q116 314 116 280 Z" fill="{W}"/>
<text x="290" y="74" {L} font-weight="700" font-size="24" fill="{W}">Valve opened: no gas came out</text>
<text x="290" y="140" {L} font-weight="700" font-size="24" fill="{W}">Cylinder weighed the same</text>
<line x1="262" y1="270" x2="400" y2="270" stroke="{S}" stroke-width="2"/>
<text x="410" y="262" {L} font-weight="700" font-size="24" fill="{O}">White powder inside:</text>
<text x="410" y="292" {L} font-weight="700" font-size="24" fill="{O}">the gas had polymerized</text>
<text x="290" y="200" {L} font-size="22" fill="{T}">Very low friction. Almost nothing sticks.</text>
</svg>'''

# Polyethylene: high-pressure vessel, waxy solid
pe = f'''<svg width="100%" height="100%" style="max-height:340px" viewBox="0 0 900 340" role="img" aria-label="A high-pressure reaction vessel with a waxy white solid at the bottom">
<rect x="130" y="30" width="200" height="290" rx="22" fill="#1F2E4D" stroke="{W}" stroke-width="6"/>
<rect x="150" y="260" width="160" height="44" rx="10" fill="{W}"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{T}"/><circle cx="{x+20}" cy="{y}" r="9" fill="{T}"/><line x1="{x}" y1="{y}" x2="{x+20}" y2="{y}" stroke="{T}" stroke-width="5"/>' for x,y in [(165,80),(245,110),(180,160),(255,200),(170,225)])}
<text x="370" y="70" {L} font-weight="700" font-size="24" fill="{T}">Ethylene gas</text>
<line x1="320" y1="62" x2="362" y2="62" stroke="{S}" stroke-width="2"/>
<text x="370" y="140" {L} font-weight="700" font-size="24" fill="{W}">1,900 atmospheres, 170°C</text>
<line x1="318" y1="282" x2="362" y2="282" stroke="{S}" stroke-width="2"/>
<text x="370" y="276" {L} font-weight="700" font-size="24" fill="{O}">A mystery waxy solid:</text>
<text x="370" y="306" {L} font-weight="700" font-size="24" fill="{O}">polyethylene</text>
<text x="370" y="200" {L} font-size="22" fill="#C9D3E2">Found 27 March 1933</text>
</svg>'''

em_pages = [
 ("em_teflon_cylinder.png", em_post("AN EMPTY CYLINDER", "THAT WASN'T EMPTY.", ptfe,
   ("1938", "a stored TFE gas cylinder gives no gas"),
   ("PTFE", "the white powder became Teflon"),
   "Roy Plunkett, DuPont Jackson Laboratory. Its first use: corrosion-resistant parts for the Manhattan Project. Source: Science History Institute.")),
 ("em_polyethylene_1933.png", em_post("AN UNEXPECTED RESULT", "GAVE US POLYETHYLENE.", pe,
   ("1933", "Gibson and Fawcett find a waxy solid at ICI"),
   ("1939", "full-scale production begins"),
   "Early demand came from its electrical insulation and moisture resistance. Source: The Chemical Engineer (IChemE).")),
]

lc_pages = [
 ("lc_condition_samples.png", lc_post("TESTING TIP", "RH", "row", 260, "CONDITION SAMPLES FIRST.",
   "Temperature and humidity change barrier and strength results. Let samples settle before you test.",
   [("Set conditions", "Match the temperature and humidity your method calls for."),
    ("Let them settle", "Give samples time to adjust."),
    ("Record it", "Log conditions with every result.")])),
 ("lc_test_several.png", lc_post("TESTING TIP", "1", "row", 300, "ONE SAMPLE IS NOT A RESULT.",
   "Films vary across a roll. Test several specimens and look at the spread, not just the average.",
   [("Cut several", "From different spots on the roll."),
    ("Test each", "Same method, same conditions."),
    ("Read the spread", "A wide spread means a variable film.")])),
]

if __name__ == "__main__":
    render(em_pages, os.path.join(ROOT, "engineering-marvels-4"))
    render(lc_pages, os.path.join(ROOT, "labthink-color"))
