import json, math
g=open('/home/claude/gen2.py').read()
exec(g[:g.index('can=f')])  # tpl, colors, L
# retort pouch layers
retort=f'''<svg width="100%" height="100%" style="max-height: 320px" viewBox="0 0 900 320" role="img" aria-label="Three layers of a retort pouch">
<text x="450" y="40" text-anchor="middle" {L} font-weight="700" font-size="24" fill="{S}">OUTSIDE</text>
<rect x="150" y="60" width="600" height="56" rx="6" fill="#2A3B5E" stroke="{W}" stroke-width="4"/>
<text x="450" y="97" text-anchor="middle" {L} font-weight="800" font-size="26" fill="{W}">Polyester (PET)  ·  strength and print</text>
<rect x="150" y="124" width="600" height="40" rx="6" fill="#B9C4D3"/>
<text x="450" y="152" text-anchor="middle" {L} font-weight="800" font-size="24" fill="#111A2C">Aluminum foil  ·  blocks oxygen, light, moisture</text>
<rect x="150" y="172" width="600" height="56" rx="6" fill="#1F2E4D" stroke="{O}" stroke-width="4"/>
<text x="450" y="209" text-anchor="middle" {L} font-weight="800" font-size="26" fill="{O}">Polypropylene  ·  the heat seal</text>
<text x="450" y="266" text-anchor="middle" {L} font-weight="700" font-size="24" fill="{S}">FOOD SIDE</text>
<text x="450" y="310" text-anchor="middle" font-family="JetBrains Mono, monospace" font-weight="700" font-size="20" fill="{S}" letter-spacing="2">A COMMON RETORT POUCH STRUCTURE (SIMPLIFIED)</text>
</svg>'''
# honeycomb
hexes=""
r=46
for row in range(4):
    for col in range(9):
        cx=150+col*r*1.5*1.0+0; cy=50+row*r*math.sqrt(3)+(r*math.sqrt(3)/2 if col%2 else 0)
        pts=" ".join(f"{cx+r*math.cos(math.radians(a)):.1f},{cy+r*math.sin(math.radians(a)):.1f}" for a in range(0,360,60))
        stroke=O if (row,col) in [(1,3),(1,4),(2,4)] else T
        hexes+=f'<polygon points="{pts}" fill="none" stroke="{stroke}" stroke-width="5"/>'
honey=f'''<svg width="100%" height="100%" style="max-height: 380px" viewBox="90 0 720 380" role="img" aria-label="A honeycomb of hexagons">{hexes}</svg>'''
# popcorn susceptor
waves="".join(f'<path d="M{x} 40 q12 -14 24 0 t24 0 t24 0 t24 0" fill="none" stroke="{T}" stroke-width="4" transform="rotate(90 {x+48} 40) translate(0 {0})"/>' for x in [])
pop=f'''<svg width="100%" height="100%" style="max-height: 330px" viewBox="0 0 900 330" role="img" aria-label="Microwave popcorn bag with a metallized patch at the bottom">
<rect x="300" y="40" width="300" height="230" rx="10" fill="#1F2E4D" stroke="{W}" stroke-width="5"/>
<line x1="450" y1="40" x2="450" y2="270" stroke="{LINE}" stroke-width="3" stroke-dasharray="8 8"/>
<rect x="340" y="200" width="220" height="50" rx="6" fill="#B9C4D3"/>
<circle cx="380" cy="175" r="16" fill="{W}"/><circle cx="420" cy="182" r="14" fill="{W}"/><circle cx="470" cy="178" r="17" fill="{W}"/><circle cx="520" cy="182" r="14" fill="{W}"/>
{''.join(f'<path d="M{x} 300 q10 -10 0 -20 q-10 -10 0 -20" fill="none" stroke="{O}" stroke-width="4"/>' for x in [380,420,460,500,540])}
<line x1="605" y1="225" x2="660" y2="225" stroke="{S}" stroke-width="2"/>
<text x="670" y="220" {L} font-weight="700" font-size="24" fill="{W}">Susceptor</text>
<text x="670" y="248" {L} font-size="20" fill="#C9D3E2">metallized film patch</text>
<text x="250" y="90" text-anchor="end" {L} font-weight="700" font-size="24" fill="{T}">Microwaves</text>
<text x="250" y="118" text-anchor="end" {L} font-size="20" fill="#C9D3E2">heat the patch</text>
<path d="M150 150 q12 -14 24 0 t24 0 t24 0 t24 0 t24 0" fill="none" stroke="{T}" stroke-width="4"/>
<path d="M150 185 q12 -14 24 0 t24 0 t24 0 t24 0 t24 0" fill="none" stroke="{T}" stroke-width="4"/>
</svg>'''
# contact lens
o2="".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{T}"/>' for x,y in [(330,70),(420,60),(510,72),(600,66),(370,150),(470,150),(560,148)])
lens=f'''<svg width="100%" height="100%" style="max-height: 330px" viewBox="0 0 900 330" role="img" aria-label="Oxygen passing through a contact lens to the cornea">
{o2}
<path d="M220 300 Q450 20 680 300" fill="none" stroke="{O}" stroke-width="12" stroke-linecap="round"/>
<path d="M200 320 Q450 60 700 320" fill="none" stroke="{W}" stroke-width="6"/>
{''.join(f'<path d="M{x} 120 v40" stroke="{T}" stroke-width="3" stroke-dasharray="5 6"/>' for x in [370,470,560])}
<text x="700" y="80" {L} font-weight="700" font-size="24" fill="{T}">O₂ from the air</text>
<text x="700" y="200" {L} font-weight="700" font-size="24" fill="{O}">Lens</text>
<text x="700" y="290" {L} font-weight="700" font-size="24" fill="{W}">Cornea</text>
<text x="20" y="90" {L} font-size="20" fill="#C9D3E2" opacity="0"> </text>
</svg>'''
# Gore-Tex
pores="".join(f'<rect x="{x}" y="160" width="10" height="30" fill="#111A2C"/>' for x in range(150,760,40))
gore=f'''<svg width="100%" height="100%" style="max-height: 340px" viewBox="0 0 900 340" role="img" aria-label="A membrane blocks raindrops but lets water vapor pass">
<path d="M300 20 q-34 50 -34 76 a34 34 0 0 0 68 0 q0 -26 -34 -76 z" fill="#2A3B5E" stroke="{T}" stroke-width="5"/>
<path d="M300 120 v28" stroke="{S}" stroke-width="3"/><path d="M286 132 l14 16 l14 -16" fill="none" stroke="{S}" stroke-width="3"/>
<rect x="130" y="160" width="640" height="30" fill="{O}"/>
{pores}
{''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{W}"/>' for x,y in [(580,120),(620,90),(660,130),(600,230),(650,250),(700,225),(560,265)])}
<path d="M640 270 v-40 M640 150 v-50" stroke="{W}" stroke-width="3" stroke-dasharray="5 6"/>
<text x="350" y="60" {L} font-weight="700" font-size="24" fill="{T}">Rain stays out</text>
<text x="720" y="70" {L} font-weight="700" font-size="24" fill="{W}">Vapor gets out</text>
<text x="130" y="240" {L} font-weight="700" font-size="24" fill="{O}">Membrane</text>
<text x="130" y="300" {L} font-weight="700" font-size="22" fill="{S}">YOU (warm and sweaty)</text>
</svg>'''
# golf ball
dimples="".join(f'<circle cx="{620+dx}" cy="{170+dy}" r="7" fill="none" stroke="{S}" stroke-width="2"/>' for i,dy in enumerate(range(-54,55,18)) for dx in range(-60+(10 if i%2 else 0),61,20) if dx*dx+dy*dy<57*57)
golf=f'''<svg width="100%" height="100%" style="max-height: 340px" viewBox="0 0 900 340" role="img" aria-label="A smooth ball leaves a wide wake; a dimpled ball leaves a narrow one">
<circle cx="230" cy="170" r="70" fill="#1F2E4D" stroke="{W}" stroke-width="5"/>
<path d="M230 100 C330 100 420 40 470 30 M230 240 C330 240 420 300 470 310" fill="none" stroke="{O}" stroke-width="4" stroke-dasharray="10 8"/>
<text x="230" y="300" text-anchor="middle" {L} font-weight="700" font-size="24" fill="{W}">Smooth</text>
<text x="230" y="326" text-anchor="middle" {L} font-size="20" fill="#C9D3E2">wide wake, more drag</text>
<circle cx="620" cy="170" r="70" fill="#1F2E4D" stroke="{W}" stroke-width="5"/>
{dimples}
<path d="M680 130 C740 140 790 150 840 152 M680 210 C740 200 790 190 840 188" fill="none" stroke="{T}" stroke-width="4" stroke-dasharray="10 8"/>
<text x="620" y="300" text-anchor="middle" {L} font-weight="700" font-size="24" fill="{W}">Dimpled</text>
<text x="620" y="326" text-anchor="middle" {L} font-size="20" fill="#C9D3E2">narrow wake, less drag</text>
</svg>'''
M=[("EM-Retort-Pouch.dc.html","Retort pouch","THIS POUCH GOES IN","A PRESSURE COOKER.",retort,("121 °C","sterilized after it is sealed"),("3 layers","each one doing a different job"),"Sealed pouches are heated to about 116–121 °C under pressure. This pouch made the US military's MRE possible in 1980."),
("EM-Honeycomb.dc.html","Honeycomb","BEES SOLVED THIS","BEFORE ENGINEERS DID.",honey,("Hexagons","tile a surface with the least wall"),("Panels","light and stiff in aircraft floors"),"Honeycomb cores sandwiched between thin skins are used in aircraft, rail cars and doors to save weight."),
("EM-Popcorn-Bag.dc.html","Popcorn bag","THE SILVER PATCH","THAT POPS THE CORN.",pop,("Susceptor","a thin metallized film"),("Hot spot","browns and crisps what touches it"),"The patch is aluminum-metallized PET. It soaks up microwaves and gets hot enough to brown, which steam alone can't do."),
("EM-Contact-Lens.dc.html","Contact lens","YOUR EYES BREATHE","THROUGH CONTACTS.",lens,("No blood","the cornea takes oxygen from the air"),("O₂ permeable","modern lenses let oxygen pass through"),"Oxygen permeability is one of the key specs of a contact lens material. Permeation matters well beyond packaging."),
("EM-Breathable-Jacket.dc.html","Breathable jacket","WATERPROOF","AND STILL BREATHABLE.",gore,("Pores","far too small for a raindrop"),("Vapor","small enough to escape"),"Bob Gore stretched PTFE into a porous membrane in 1969. A fabric's breathability is its water vapor transmission rate."),
("EM-Golf-Ball.dc.html","Golf ball","DIMPLES MAKE A","GOLF BALL FLY FARTHER.",golf,("Dimples","stir up a thin layer of air"),("Less drag","the air hugs the ball longer"),"Turbulent air near the surface clings to the ball, shrinking the low-pressure wake behind it.")]
for m in M: tpl(*m)
c=json.load(open("project/canvas.json"))
for i,m in enumerate(M):
    c["boards"][m[0]]={"x":(i%3)*1160,"y":6900+(i//3)*1200,"w":1080,"h":1080,"title":"Engineering Marvels: "+m[1]}
    if m[0] not in c["order"]: c["order"].append(m[0])
c["notes"]["t4"]={"x":0,"y":6600,"text":"Engineering Marvels, batch 2","kind":"title1","maxW":3400}
json.dump(c,open("project/canvas.json","w"),indent=1)
