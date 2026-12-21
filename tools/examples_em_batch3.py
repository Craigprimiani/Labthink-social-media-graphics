import json
g=open('/home/claude/gen2.py').read()
exec(g[:g.index('can=f')])
egg=f'''<svg width="100%" height="100%" style="max-height: 340px" viewBox="0 0 900 340" role="img" aria-label="An egg with pores letting oxygen in and carbon dioxide out">
<path d="M450 20 C540 20 590 130 590 200 C590 280 525 325 450 325 C375 325 310 280 310 200 C310 130 360 20 450 20 Z" fill="#1F2E4D" stroke="{W}" stroke-width="6" stroke-dasharray="3 9" stroke-linecap="round"/>
<ellipse cx="450" cy="215" rx="62" ry="58" fill="{O}" opacity="0.9"/>
<path d="M200 120 h80" stroke="{T}" stroke-width="5"/><path d="M266 106 l16 14 l-16 14" fill="none" stroke="{T}" stroke-width="5"/>
<text x="190" y="112" text-anchor="end" {L} font-weight="700" font-size="26" fill="{T}">O₂ in</text>
<path d="M620 250 h80" stroke="{S}" stroke-width="5"/><path d="M686 236 l16 14 l-16 14" fill="none" stroke="{S}" stroke-width="5"/>
<text x="715" y="242" {L} font-weight="700" font-size="26" fill="{W}">CO₂ and</text><text x="715" y="272" {L} font-weight="700" font-size="26" fill="{W}">moisture out</text>
<text x="620" y="70" {L} font-weight="700" font-size="22" fill="{S}">pores in the shell</text>
<line x1="615" y1="78" x2="565" y2="110" stroke="{S}" stroke-width="2"/>
</svg>'''
gel=f'''<svg width="100%" height="100%" style="max-height: 340px" viewBox="0 0 900 340" role="img" aria-label="A silica gel bead full of tiny pores holding water molecules">
<circle cx="380" cy="170" r="150" fill="#1F2E4D" stroke="{W}" stroke-width="6"/>
<path d="M260 120 C320 150 300 210 360 220 S440 160 500 200 M300 260 C340 230 400 280 440 250 M330 80 C360 120 420 90 450 130 S480 230 520 250 M270 190 C300 180 330 150 380 160" fill="none" stroke="{LINE}" stroke-width="10" stroke-linecap="round"/>
{''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="{T}"/>' for x,y in [(300,140),(360,218),(420,180),(500,200),(340,245),(440,250),(360,98),(450,130),(510,245),(300,190)])}
{''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="{T}" opacity="0.5"/>' for x,y in [(600,90),(640,140),(620,230),(680,190),(660,280)])}
<text x="610" y="50" {L} font-weight="700" font-size="24" fill="{T}">water vapor</text>
<text x="610" y="78" {L} font-size="20" fill="#C9D3E2">sticks to the pore walls</text>
<text x="380" y="30" text-anchor="middle" font-family="JetBrains Mono, monospace" font-weight="700" font-size="18" fill="{S}" letter-spacing="2" opacity="0"> </text>
</svg>'''
o2=f'''<svg width="100%" height="100%" style="max-height: 330px" viewBox="0 0 900 330" role="img" aria-label="Sealed bag with an oxygen absorber sachet pulling oxygen out of the air inside">
<rect x="180" y="30" width="540" height="270" rx="18" fill="#1F2E4D" stroke="{W}" stroke-width="6"/>
<rect x="520" y="170" width="150" height="100" rx="10" fill="#2A3B5E" stroke="{O}" stroke-width="5"/>
<text x="595" y="215" text-anchor="middle" {L} font-weight="800" font-size="26" fill="{O}">Fe</text>
<text x="595" y="248" text-anchor="middle" {L} font-size="18" fill="#C9D3E2">iron powder</text>
{''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{T}"/>' for x,y in [(260,90),(330,150),(400,90),(300,230),(420,200),(480,120)])}
<path d="M430 200 C470 200 490 210 510 215 M490 125 C520 140 545 150 560 165" fill="none" stroke="{T}" stroke-width="3" stroke-dasharray="6 6"/>
<rect x="230" y="250" width="240" height="30" rx="8" fill="{S}" opacity="0.35"/>
<text x="350" y="271" text-anchor="middle" {L} font-weight="700" font-size="18" fill="{W}">food</text>
<text x="200" y="20" {L} font-weight="700" font-size="22" fill="{T}">O₂ left in the bag</text>
</svg>'''
blanket=f'''<svg width="100%" height="100%" style="max-height: 330px" viewBox="0 0 900 330" role="img" aria-label="Heat radiating from a body and reflecting back off a thin metallized sheet">
<path d="M560 30 L620 300" stroke="#B9C4D3" stroke-width="10" stroke-linecap="round"/>
<circle cx="280" cy="165" r="70" fill="{O}" opacity="0.9"/>
<text x="280" y="174" text-anchor="middle" {L} font-weight="800" font-size="26" fill="#111A2C">BODY</text>
{''.join(f'<path d="M365 {y} q20 -12 40 0 t40 0 t40 0 t40 0" fill="none" stroke="{O}" stroke-width="4"/><path d="M523 {y} l14 0" stroke="{O}" stroke-width="4"/>' for y in [110,165,220])}
{''.join(f'<path d="M520 {y+18} q-20 12 -40 0 t-40 0 t-40 0" fill="none" stroke="{T}" stroke-width="4" stroke-dasharray="8 6"/>' for y in [110,165,220])}
<text x="650" y="120" {L} font-weight="700" font-size="24" fill="{W}">Metallized PET</text>
<text x="650" y="148" {L} font-size="20" fill="#C9D3E2">a film thinner than paper</text>
<text x="430" y="300" text-anchor="middle" {L} font-weight="700" font-size="22" fill="{T}">heat bounces back</text>
</svg>'''
M=[("EM-Eggshell.dc.html","Eggshell","AN EGG IS A","BREATHABLE PACKAGE.",egg,("~7,000","tiny pores in a chicken eggshell"),("Bloom","a coating that helps keep bacteria out"),"Most of the pores are at the wide end. Oxygen moves in, carbon dioxide and moisture move out, all through the shell."),
("EM-Silica-Gel.dc.html","Silica gel","THAT LITTLE PACKET","IS ALMOST ALL SURFACE.",gel,("~800 m²","of surface in one gram"),("Up to 40%","of its own weight in water"),"Silica gel doesn't soak water up like a sponge. Water vapor sticks to the walls of billions of nanometer-size pores."),
("EM-Oxygen-Absorber.dc.html","Oxygen absorber","THIS PACKET RUSTS","SO YOUR FOOD DOESN'T.",o2,("Iron + salt","oxidize and grab the oxygen"),("< 0.01%","oxygen left in the package"),"It only works if the package keeps new oxygen from getting back in. The absorber and the barrier film work as a team."),
("EM-Space-Blanket.dc.html","Space blanket","NASA'S SHINY FILM","IN YOUR FIRST-AID KIT.",blanket,("1964","developed at NASA Marshall"),("Up to 97%","of radiated heat reflected"),"A space blanket is a PET film coated with a very thin layer of aluminum, the same idea as a metallized packaging film.")]
for m in M: tpl(*m)
c=json.load(open("project/canvas.json"))
for i,m in enumerate(M):
    c["boards"][m[0]]={"x":i*1160,"y":9700,"w":1080,"h":1080,"title":"Engineering Marvels: "+m[1]}
    if m[0] not in c["order"]: c["order"].append(m[0])
c["notes"]["t5"]={"x":0,"y":9400,"text":"Engineering Marvels, batch 3","kind":"title1","maxW":4560}
json.dump(c,open("project/canvas.json","w"),indent=1)
