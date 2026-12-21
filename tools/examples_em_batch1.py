import json
O="#F5A623"; T="#3CC8B4"; W="#EEF2F7"; S="#9AA8BD"; BOX="#17223A"; LINE="#2C3B58"
def tpl(fn,title,l1,l2,svg,b1,b2,foot):
    def box(h,t): return f'''<div style="flex: 1; border: 2px solid {LINE}; border-radius: 16px; background: {BOX}; padding: 24px 26px; display: flex; flex-direction: column; gap: 6px">
<div style="font-family: 'JetBrains Mono', monospace; font-weight: 700; font-size: 38px; color: {O}">{h}</div>
<div style="font-size: 22px; line-height: 1.35; color: #C9D3E2">{t}</div></div>'''
    doc=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Engineering Marvels: {title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700;800;900&amp;family=JetBrains+Mono:wght@500;700&amp;display=swap">
<style>
body{{margin:0}}
a{{color:{O}}}a:hover{{color:{W}}}
.em-grid{{background-color:#111A2C;background-image:linear-gradient(#1A2640 1px,transparent 1px),linear-gradient(90deg,#1A2640 1px,transparent 1px);background-size:54px 54px}}
</style>
</helmet>
<div class="em-grid" style="width: 1080px; height: 1080px; box-sizing: border-box; padding: 76px 80px 60px; font-family: 'Inter', sans-serif; display: flex; flex-direction: column; gap: 30px; overflow: hidden">
<div style="font-family: 'JetBrains Mono', monospace; font-weight: 700; font-size: 22px; letter-spacing: 0.3em; color: {O}">ENGINEERING MARVELS</div>
<h1 style="margin: 0; font-weight: 800; font-size: 70px; line-height: 1.04; letter-spacing: -0.01em; color: {W}">{l1}<br><span style="color: {O}">{l2}</span></h1>
<div style="flex: 1; min-height: 0; display: flex; align-items: center; justify-content: center">
{svg}
</div>
<div style="display: flex; flex-direction: row; gap: 20px">
{box(*b1)}
{box(*b2)}
</div>
<p style="margin: 0; font-size: 20px; line-height: 1.45; color: {S}">{foot}</p>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1080}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
    open(f"project/{fn}","w").write(doc)

L=f'font-family="Inter, sans-serif"'
can=f'''<svg width="100%" height="100%" style="max-height: 330px" viewBox="0 0 900 330" role="img" aria-label="Timeline: tin can patented 1810, can opener patented 1858">
<line x1="150" y1="230" x2="750" y2="230" stroke="{LINE}" stroke-width="4"/>
<line x1="150" y1="230" x2="750" y2="230" stroke="{T}" stroke-width="4" stroke-dasharray="10 12"/>
<rect x="100" y="70" width="100" height="120" rx="6" fill="#1F2E4D" stroke="{W}" stroke-width="5"/>
<ellipse cx="150" cy="70" rx="50" ry="13" fill="#2A3B5E" stroke="{W}" stroke-width="5"/>
<line x1="100" y1="110" x2="200" y2="110" stroke="{S}" stroke-width="3"/><line x1="100" y1="150" x2="200" y2="150" stroke="{S}" stroke-width="3"/>
<circle cx="150" cy="230" r="12" fill="{O}"/>
<text x="150" y="292" text-anchor="middle" {L} font-weight="800" font-size="40" fill="{O}">1810</text>
<text x="150" y="322" text-anchor="middle" {L} font-size="20" fill="#C9D3E2">tin can patented</text>
<path d="M700 140 L780 95 M700 140 a22 22 0 1 0 -1 0" fill="none" stroke="{W}" stroke-width="6" stroke-linecap="round"/>
<path d="M780 95 l-10 26 l22 -14 z" fill="{W}"/>
<circle cx="750" cy="230" r="12" fill="{O}"/>
<text x="750" y="292" text-anchor="middle" {L} font-weight="800" font-size="40" fill="{O}">1858</text>
<text x="750" y="322" text-anchor="middle" {L} font-size="20" fill="#C9D3E2">can opener patented</text>
<text x="450" y="210" text-anchor="middle" {L} font-weight="700" font-size="26" fill="{T}">48 years of hammers and chisels</text>
</svg>'''
dots=lambda cx: "".join(f'<circle cx="{cx+dx}" cy="{cy}" r="7" fill="{T}"/>' for dx,cy in [(-150,120),(-170,190),(-140,250),(155,100),(175,170),(150,240),(190,300)])
balloon=f'''<svg width="100%" height="100%" style="max-height: 340px" viewBox="0 0 900 340" role="img" aria-label="Latex balloon leaking helium through its wall next to a foil balloon holding it in">
<ellipse cx="240" cy="160" rx="110" ry="130" fill="#1F2E4D" stroke="{W}" stroke-width="5" stroke-dasharray="14 9"/>
<path d="M240 290 l-12 18 h24 z" fill="{W}"/><path d="M240 308 q14 6 0 12" fill="none" stroke="{S}" stroke-width="3"/>
{dots(240)}
<text x="240" y="168" text-anchor="middle" {L} font-weight="800" font-size="34" fill="{W}">Latex</text>
<path d="M650 40 C720 40 770 90 770 150 C770 220 700 270 650 300 C600 270 530 220 530 150 C530 90 580 40 650 40 Z" fill="#2A3B5E" stroke="{O}" stroke-width="6"/>
<path d="M650 300 l-12 16 h24 z" fill="{O}"/><path d="M650 316 q14 4 0 8" fill="none" stroke="{S}" stroke-width="3"/>
<circle cx="620" cy="130" r="7" fill="{T}"/><circle cx="680" cy="120" r="7" fill="{T}"/><circle cx="650" cy="180" r="7" fill="{T}"/><circle cx="700" cy="190" r="7" fill="{T}"/><circle cx="605" cy="200" r="7" fill="{T}"/>
<text x="650" y="240" text-anchor="middle" {L} font-weight="800" font-size="24" fill="{W}">Metallized</text>
<text x="240" y="336" text-anchor="middle" {L} font-weight="700" font-size="20" fill="{T}">helium escapes</text><text x="650" y="336" text-anchor="middle" {L} font-weight="700" font-size="20" fill="{T}">helium stays in</text>
</svg>'''
corr=f'''<svg width="100%" height="100%" style="max-height: 300px" viewBox="0 0 900 300" role="img" aria-label="Cross-section of corrugated board: wavy flute between two flat liners">
<rect x="60" y="70" width="780" height="10" fill="{W}"/>
<rect x="60" y="210" width="780" height="10" fill="{W}"/>
<path d="M60 205 {' '.join(f'Q{60+i*65+32} {75 if i%2==0 else 215} {60+(i+1)*65} 145' if False else '' for i in range(0))}" fill="none"/>
<path d="M60 205 {' '.join(f'C{60+i*78+20} {205 if i%2==0 else 85} {60+i*78+58} {85 if i%2==0 else 205} {60+(i+1)*78} {85 if i%2==0 else 205}' for i in range(10))}" fill="none" stroke="{O}" stroke-width="7"/>
<path d="M450 20 v40" stroke="{T}" stroke-width="5"/><path d="M438 46 l12 16 l12 -16" fill="none" stroke="{T}" stroke-width="5"/>
<text x="470" y="40" {L} font-weight="700" font-size="22" fill="{T}">load</text>
<text x="60" y="262" {L} font-size="20" fill="#C9D3E2">liner</text>
<text x="60" y="56" {L} font-size="20" fill="#C9D3E2">liner</text>
<text x="845" y="150" text-anchor="end" {L} font-size="20" fill="{O}"></text>
<text x="450" y="290" text-anchor="middle" {L} font-family="JetBrains Mono, monospace" font-weight="700" font-size="20" fill="{S}" letter-spacing="2">CROSS-SECTION OF CORRUGATED BOARD</text>
</svg>'''
flask=f'''<svg width="100%" height="100%" style="max-height: 340px" viewBox="0 0 900 340" role="img" aria-label="Cross-section of a vacuum flask: inner and outer silvered walls with a vacuum gap">
<rect x="330" y="20" width="240" height="310" rx="40" fill="#1F2E4D" stroke="{W}" stroke-width="6"/>
<rect x="365" y="55" width="170" height="245" rx="26" fill="#111A2C" stroke="{T}" stroke-width="6"/>
<rect x="385" y="120" width="130" height="160" rx="16" fill="{O}" opacity="0.9"/>
<text x="450" y="210" text-anchor="middle" {L} font-weight="800" font-size="26" fill="#111A2C">HOT</text>
<line x1="575" y1="80" x2="640" y2="80" stroke="{S}" stroke-width="2"/>
<text x="650" y="76" {L} font-weight="700" font-size="24" fill="{T}">Vacuum gap</text>
<text x="650" y="104" {L} font-size="20" fill="#C9D3E2">no air to carry heat</text>
<line x1="325" y1="250" x2="255" y2="250" stroke="{S}" stroke-width="2"/>
<text x="245" y="246" text-anchor="end" {L} font-weight="700" font-size="24" fill="{O}">Silvered glass</text>
<text x="245" y="274" text-anchor="end" {L} font-size="20" fill="#C9D3E2">bounces heat back in</text>
</svg>'''
M=[("EM-Tin-Can.dc.html","Tin can","THE CAN CAME 48 YEARS","BEFORE ITS OPENER.",can,("Hammer","the label said: use a chisel and hammer"),("Thinner steel","later cans made openers practical"),"Peter Durand patented the tin can in 1810. Ezra Warner patented a can opener in 1858."),
("EM-Foil-Balloon.dc.html","Foil balloon","WHY FOIL BALLOONS","OUTLAST LATEX.",balloon,("Latex","helium slips through the rubber in hours"),("Metallized","film holds helium for days or weeks"),"Helium atoms are tiny. A metallized film is a far better gas barrier than stretched rubber, the same reason barrier films protect food."),
("EM-Corrugated.dc.html","Corrugated board","A WAVE OF PAPER","CARRIES THE LOAD.",corr,("Flutes","work like a row of arches"),("Liners","lock the arches in place"),"Albert Jones patented corrugated paper in 1871 to wrap glass bottles. Oliver Long added a liner on both sides in 1874."),
("EM-Vacuum-Flask.dc.html","Vacuum flask","NOTHING KEEPS","YOUR COFFEE HOT.",flask,("Vacuum","stops conduction and convection"),("Silver","reflects radiant heat back in"),"James Dewar invented the vacuum flask in 1892 to store liquefied gases. It works just as well for hot coffee.")]
for m in M: tpl(*m)
c=json.load(open("project/canvas.json"))
for i,m in enumerate(M):
    c["boards"][m[0]]={"x":i*1160,"y":2700,"w":1080,"h":1080,"title":"Engineering Marvels: "+m[1]}
    c["order"].append(m[0]) if m[0] not in c["order"] else None
c["notes"]["t2"]={"x":0,"y":2400,"text":"Engineering Marvels, dark style","kind":"title1","maxW":4560}
json.dump(c,open("project/canvas.json","w"),indent=1)
