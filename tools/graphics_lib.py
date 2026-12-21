"""Labthink social graphics: two 1080x1080 templates rendered to PNG with headless Chrome.
  lc_post(...)  -> 'Labthink color' (teal #1F5F5B / yellow #EDB82C, big hero word, 3 steps, yellow footer)
  em_post(...)  -> 'Engineering Marvels' (dark navy grid, orange #F5A623 / teal #3CC8B4, simple inline-SVG diagram, 2 fact boxes, source footnote)
Usage: see tools/README.md. Setup once per machine:  cd tools && npm i @fontsource/inter @fontsource/archivo @fontsource/jetbrains-mono && pip install playwright
"""
import html, os
E = html.escape
O="#F5A623"; T="#3CC8B4"; W="#EEF2F7"; S="#9AA8BD"; BOX="#17223A"; LINE="#2C3B58"
L='font-family="Inter, sans-serif"'   # use inside SVG <text> tags in diagrams
HERE=os.path.dirname(os.path.abspath(__file__))

def _fonts():
    F=os.path.join(HERE,"node_modules/@fontsource"); out=""
    for fam,d,ws in [("Archivo","archivo",[400,500,700,800,900]),("Inter","inter",[400,500,700,800,900]),("JetBrains Mono","jetbrains-mono",[500,700])]:
        for w in ws:
            p=f"{F}/{d}/files/{d}-latin-{w}-normal.woff2"
            if os.path.exists(p): out+=f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('file://{p}')}}\n"
    return out

def _page(body, extra_css=""):
    return f"<!doctype html><html><head><meta charset=utf-8><style>{_fonts()}body{{margin:0}}{extra_css}</style></head><body>{body}</body></html>"

def lc_post(pill, hero, layout, hero_size, headline, sub, steps, accent="#EDB82C"):
    """layout 'row' (short hero like 6, 0, 365: hero_size 210-300) or 'stack' (word hero like FREE, C860H: hero_size 230).
    steps = [(title, body)] x3. Keep headline <= ~40 chars, sub <= ~110 chars, step body <= ~40 chars."""
    circ=[("#D9822B","#1A1A1A"),("#EDB82C","#1A1A1A"),("#1A1A1A","#FFFFFF")]
    herodiv=f'<div style="font-family:Archivo;font-weight:900;font-size:{hero_size}px;line-height:.85;letter-spacing:-.04em;color:{accent}">{E(hero)}</div>'
    h1style="margin:0;font-family:Archivo;font-weight:900;font-size:58px;line-height:1.02;color:#fff"
    if layout=="row":
        heroblk=f'<div style="display:flex;align-items:center;gap:36px">{herodiv}<h1 style="{h1style};flex:1">{E(headline)}</h1></div>'
    else:
        heroblk=f'<div style="display:flex;flex-direction:column;gap:18px">{herodiv}<h1 style="{h1style}">{E(headline)}</h1></div>'
    cards="".join(f'''<div style="flex:1;background:#F7F2E6;border-radius:22px;padding:32px 28px;display:flex;flex-direction:column;gap:14px">
<div style="width:54px;height:54px;border-radius:50%;background:{bg};color:{fg};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:26px">{i+1}</div>
<div style="font-family:Archivo;font-weight:800;font-size:31px;line-height:1.1;color:#1A1A1A">{E(t)}</div>
<div style="font-size:22px;line-height:1.35;color:#3A3A3A">{E(b)}</div></div>''' for i,((t,b),(bg,fg)) in enumerate(zip(steps,circ)))
    body=f'''<div style="width:1080px;height:1080px;box-sizing:border-box;background:#1F5F5B;font-family:Archivo;display:flex;flex-direction:column;overflow:hidden">
<div style="flex:1;padding:72px 72px 56px;display:flex;flex-direction:column;gap:34px">
<div style="align-self:flex-start;background:{accent};color:#1A1A1A;font-weight:800;font-size:22px;letter-spacing:.08em;padding:10px 24px;border-radius:999px">{E(pill)}</div>
{heroblk}<p style="margin:0;font-size:29px;line-height:1.4;color:#E4EFEC;max-width:900px">{E(sub)}</p>
<div style="display:flex;gap:20px;margin-top:auto">{cards}</div></div>
<div style="background:{accent};height:120px;padding:0 72px;display:flex;align-items:center;justify-content:space-between">
<div style="font-weight:900;font-size:44px;letter-spacing:-.02em;color:#1A1A1A">Labthink</div>
<div style="font-weight:700;font-size:24px;color:#1A1A1A">USA · Germany · Malaysia · China</div></div></div>'''
    return _page(body)

def em_post(line1, line2, svg, box1, box2, footnote):
    """line1 white + line2 orange headline (each <= ~22 chars). svg = inline <svg width="100%" height="100%" style="max-height:340px" viewBox="0 0 900 340" ...>
    diagram (keep labels inside the viewBox, never overlapping shapes). box1/box2 = (big value, short text). footnote <= ~170 chars, every fact source-checked."""
    def box(h,t): return f'''<div style="flex:1;border:2px solid {LINE};border-radius:16px;background:{BOX};padding:24px 26px;display:flex;flex-direction:column;gap:6px">
<div style="font-family:'JetBrains Mono';font-weight:700;font-size:38px;color:{O}">{E(h)}</div><div style="font-size:22px;line-height:1.35;color:#C9D3E2">{E(t)}</div></div>'''
    css=".g{background-color:#111A2C;background-image:linear-gradient(#1A2640 1px,transparent 1px),linear-gradient(90deg,#1A2640 1px,transparent 1px);background-size:54px 54px}"
    body=f'''<div class="g" style="width:1080px;height:1080px;box-sizing:border-box;padding:76px 80px 60px;font-family:Inter;display:flex;flex-direction:column;gap:30px;overflow:hidden">
<div style="font-family:'JetBrains Mono';font-weight:700;font-size:22px;letter-spacing:.3em;color:{O}">ENGINEERING MARVELS</div>
<h1 style="margin:0;font-weight:800;font-size:70px;line-height:1.04;letter-spacing:-.01em;color:{W}">{E(line1)}<br><span style="color:{O}">{E(line2)}</span></h1>
<div style="flex:1;min-height:0;display:flex;align-items:center;justify-content:center">{svg}</div>
<div style="display:flex;gap:20px">{box(*box1)}{box(*box2)}</div>
<p style="margin:0;font-size:20px;line-height:1.45;color:{S}">{E(footnote)}</p></div>'''
    return _page(body, css)

def render(pages, outdir):
    """pages = [(filename.png, html)]. Renders each at 1080x1080."""
    from playwright.sync_api import sync_playwright
    import shutil, tempfile
    os.makedirs(outdir, exist_ok=True)
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=chrome) if chrome else pw.chromium.launch()
        pg = b.new_page(viewport={"width":1080,"height":1080})
        for name, doc in pages:
            f = os.path.join(tempfile.gettempdir(), "lt_render.html"); open(f,"w").write(doc)
            pg.goto("file://"+f); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(outdir, name))
        b.close()
