"""Regenerates the animated SVGs in assets/. Run: python build.py"""
import math, random
from html import escape as e
from pathlib import Path

OUT = Path(__file__).parent / "assets"
BG, PANEL, FG, TEXT, MUTED = "#020617", "#0b1022", "#f2f4fb", "#cfd6ea", "#98a1bd"
BLUE, SUN, ORANGE, SAND, TEAL = "#8fd0ff", "#ffb547", "#ff8361", "#e9c47c", "#4fd6d0"
FONT = "font-family:'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

def save(name, w, h, label, css, body):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{e(label)}">'
        f"<style>text{{{FONT}}}{css}{STILL}</style>{body}</svg>\n", encoding="utf-8")

def t(x, y, s, size, fill=TEXT, weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" {extra}>{e(s)}</text>'

def stars(w, h, n, seed):
    r = random.Random(seed)
    return "".join(
        f'<circle class="star" cx="{r.uniform(8,w-8):.0f}" cy="{r.uniform(8,h-8):.0f}" r="{r.choice([.6,.9,1.3])}" '
        f'fill="#fff" style="animation-delay:-{r.uniform(0,5):.1f}s"/>' for _ in range(n))

STAR_CSS = ".star{opacity:.55;animation:tw 5s ease-in-out infinite}@keyframes tw{50%{opacity:.12}}"

def hero(name, w, h, sx, sy, k, tx, ty, size):
    roles = ["Software Developer Intern", "Machine learning researcher", "Full-stack web developer", "Debater and event host"]
    css = STAR_CSS + (
        ".orb{animation:spin linear infinite}@keyframes spin{to{transform:rotate(360deg)}}"
        ".role{opacity:0;animation:role 14s infinite}.role:first-of-type{opacity:1}"
        "@keyframes role{0%{opacity:0;transform:translateY(8px)}3%,22%{opacity:1;transform:none}25%,100%{opacity:0;transform:translateY(-8px)}}"
        ".glow{animation:gl 6s ease-in-out infinite;transform-origin:0 0}@keyframes gl{50%{transform:scale(1.12)}}"
        ".shoot{opacity:0;animation:sh 9s 2s linear infinite}@keyframes sh{0%{opacity:0;transform:none}2%{opacity:.9}10%,100%{opacity:0;transform:translate(-240px,110px)}}")
    b = (f'<defs><radialGradient id="s"><stop offset="0" stop-color="#fff3cf"/><stop offset=".45" stop-color="{SUN}"/><stop offset="1" stop-color="#ff7a2f"/></radialGradient>'
         f'<radialGradient id="g"><stop offset="0" stop-color="{SUN}" stop-opacity=".45"/><stop offset="1" stop-color="{SUN}" stop-opacity="0"/></radialGradient>'
         f'<clipPath id="c"><rect width="{w}" height="{h}" rx="16"/></clipPath></defs><g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{BG}"/>')
    b += stars(w, h, 70, 7)
    b += f'<path class="shoot" d="M{w*.72:.0f} 24l46-21" stroke="#fff" stroke-width="1.5" stroke-linecap="round"/>'
    b += f'<g transform="translate({sx} {sy}) scale({k})"><circle class="glow" r="72" fill="url(#g)"/><circle r="25" fill="url(#s)"/>'
    for r, pr, col, dur, start in [(46,5,"#c3cce0",9,40),(70,8,BLUE,16,200),(97,7,ORANGE,25,310),(126,11,SAND,40,120)]:
        a = math.radians(start); x, y = r*math.cos(a), r*math.sin(a)
        ring = f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="19" ry="5" fill="none" stroke="{SAND}" stroke-opacity=".7" stroke-width="1.6"/>' if r == 126 else ""
        b += (f'<circle r="{r}" fill="none" stroke="#8fa3d8" stroke-opacity=".22"/>'
              f'<g class="orb" style="animation-duration:{dur}s"><circle cx="{x:.1f}" cy="{y:.1f}" r="{pr}" fill="{col}"/>{ring}</g>')
    b += "</g>" + t(tx, ty, "Hritikesh Pandey", size, FG, 700, 'letter-spacing="-.8"')
    b += "<g>" + "".join(t(tx, ty+36, s, 21, SUN, 600, f'class="role" style="animation-delay:{i*3.5-.6:.1f}s"') for i, s in enumerate(roles)) + "</g>"
    b += t(tx, ty+76, "I turn ideas into software", 18) + t(tx, ty+101, "people actually use.", 18)
    b += t(tx, ty+136, "Mumbai, India", 15, MUTED) + "</g>"
    save(name, w, h, "Hritikesh Pandey, software developer and machine learning researcher from Mumbai", css, b)

def numbers(name, w, h, cols):
    items = [("3","live web apps",BLUE),("2","published papers",SAND),("16","awards and podiums",ORANGE),("30","certificates",TEAL)]
    css = ".n{animation:up .8s ease-out both}@keyframes up{from{transform:translateY(-14px)}}.l{animation:gr 4s ease-in-out infinite alternate}@keyframes gr{from{transform:scaleX(.35)}}"
    b = f'<rect width="{w}" height="{h}" rx="16" fill="{PANEL}"/>'
    cw = w/cols
    for i, (n, lab, c) in enumerate(items):
        x, y = cw*(i % cols)+26, 100*(i//cols)
        b += f'<g transform="translate({x:.0f} {y})"><g class="n" style="animation-delay:{i*.15}s">{t(0,54,n,38,c,700)}{t(0,78,lab,15)}</g><rect class="l" y="90" width="60" height="3" rx="1.5" fill="{c}" style="animation-delay:-{i}s"/></g>'
    save(name, w, h, "3 live web apps, 2 published papers, 16 awards and podiums, 30 certificates", css, b)

def card(name, title, kind, lines, stat, stat_label, tech, col, css, art):
    b = (f'<defs><clipPath id="a"><rect x="282" y="20" width="108" height="92" rx="10"/></clipPath></defs>'
         f'<rect x=".5" y=".5" width="409" height="239" rx="16" fill="{PANEL}" stroke="{col}" stroke-opacity=".45"/>'
         f'<g clip-path="url(#a)"><rect x="282" y="20" width="108" height="92" fill="{BG}"/><g transform="translate(282 20)">{art}</g></g>')
    b += t(22, 44, kind, 13, col, 600) + t(22, 74, title, 20 if len(title) > 20 else 23, FG, 700)
    b += t(22, 106, stat, 21, col, 700) + t(22+len(stat)*12+8, 106, stat_label, 13.5, MUTED)
    b += "".join(t(22, 144+i*21, s, 15) for i, s in enumerate(lines)) + t(22, 218, tech, 13, MUTED)
    save(name, 410, 240, f"{title}: {' '.join(lines)} {stat} {stat_label}. {tech}", css, b)

def cards():
    art = "".join(f'<rect class="b" x="{14+i*17}" y="{84-hh}" width="11" height="{hh}" rx="2" fill="{BLUE}" fill-opacity="{.45+i*.1:.2f}" style="animation-delay:-{i*.5}s"/>' for i, hh in enumerate([24,38,31,52,66]))
    card("sentinel.svg","Sentinel IFM","Client work, in production",["Company website and the admin console its","office runs on, in English, Hindi and Marathi."],"10","admin modules","React · TypeScript · PostgreSQL · Vercel",BLUE,
         ".b{transform-box:fill-box;transform-origin:bottom;animation:b 3s ease-in-out infinite alternate}@keyframes b{from{transform:scaleY(.45)}}",art)
    art = "".join(f'<rect x="14" y="{14+i*12}" width="{ww}" height="5" rx="2.5" fill="#5b6685"/>' for i, ww in enumerate([80,64,76,52,80,60]))
    art += "".join(f'<rect class="h" x="14" y="{14+i*12}" width="{ww}" height="5" rx="2.5" fill="{ORANGE}" style="animation-delay:{d}s"/>' for i, ww, d in [(1,64,.9),(4,80,2.2)])
    art += f'<rect class="s" width="108" height="2" fill="{SUN}"/>'
    card("plagcheck.svg","plagcheck","Open-source tool",["Finds copied text, code and images, then","links every match back to its source."],"0.964","F1 on a public corpus","Python · JavaScript · Computer vision · OCR",ORANGE,
         ".s{animation:s 5s linear infinite}@keyframes s{from{transform:translateY(4px)}to{transform:translateY(90px)}}.h{animation:h 5s infinite}@keyframes h{0%,8%{opacity:0}12%,80%{opacity:1}}",art)
    wave = "M-54 0" + "q13.5 -9 27 0t27 0"*5 + "V70H-54Z"
    art = "".join(f'<g transform="translate(0 {y})"><path class="w" d="{wave}" fill="{TEAL}" fill-opacity="{o}" style="animation-duration:{d}s"/></g>' for y, o, d in [(30,.22,7),(44,.3,5)])
    art += f'<path d="M34 92V66M34 78l-12-12M34 74l12-14M72 92V62M72 80l-11-11M72 74l12-12" stroke="{ORANGE}" stroke-width="6" stroke-linecap="round" fill="none"/>'
    art += "".join(f'<circle class="u" cx="{x}" cy="86" r="{r}" fill="none" stroke="#dff" style="animation-delay:-{d}s"/>' for x, r, d in [(20,2.5,0),(53,3.5,1.4),(92,2.5,2.7)])
    card("coral.svg","Coral Reef Health Monitor","Published research",["Tells healthy coral from bleached coral and","shows which part of the photo decided it."],"77.7%","5-fold accuracy","TensorFlow · Grad-CAM · FastAPI · React",TEAL,
         ".w{animation:w linear infinite}@keyframes w{to{transform:translateX(54px)}}.u{animation:u 4s linear infinite}@keyframes u{to{transform:translateY(-62px);opacity:0}}",art)
    r = random.Random(3); art = f'<circle cx="80" cy="28" r="13" fill="{SUN}"/>'; x = 0
    while x < 108:
        ww, hh = r.randint(14,24), r.randint(20,46)
        art += f'<rect x="{x}" y="{92-hh}" width="{ww}" height="{hh}" fill="#26304f"/><rect class="q" x="{x+5}" y="{100-hh}" width="4" height="5" fill="{SAND}" style="animation-delay:-{r.uniform(0,4):.1f}s"/>'; x += ww+1
    art += f'<g class="x" fill="none" stroke="{ORANGE}" stroke-width="2"><circle cx="54" cy="50" r="13"/><path d="M54 31v11M54 58v11M35 50h11M62 50h11"/></g>'
    card("slumshooter.svg","Slum Shooter","Game",["Open-world third-person shooter set in a","Mumbai-style slum, for Windows and Android."],"6","zones to take back","Unity 6 · C# · URP · Procedural generation",SAND,
         ".x{animation:x 7s ease-in-out infinite}@keyframes x{25%{transform:translate(-22px,8px)}50%{transform:translate(18px,14px)}75%{transform:translate(20px,-8px)}}.q{animation:q 4s infinite}@keyframes q{50%{opacity:.25}}",art)

def skills(name, w):
    rows = [(["Python","Java","TypeScript","JavaScript","C++","C#","SQL","React","Node.js","FastAPI","Tailwind CSS","Vite"],BLUE,"m",38),
            (["TensorFlow","Scikit-learn","XGBoost","LightGBM","Grad-CAM","Pandas","NumPy","PostgreSQL","MySQL","Power BI","Unity 6","Vercel"],SAND,"m r",44)]
    css, b = ".m{animation-timing-function:linear;animation-iteration-count:infinite}.r{animation-direction:reverse}", ""
    b += f'<defs><clipPath id="c"><rect width="{w}" height="120" rx="16"/></clipPath><linearGradient id="f">' + "".join(f'<stop offset="{o}" stop-color="{PANEL}" stop-opacity="{a}"/>' for o, a in [(0,1),(.07,0),(.93,0),(1,1)]) + f'</linearGradient></defs><g clip-path="url(#c)"><rect width="{w}" height="120" fill="{PANEL}"/>'
    for i, (names, col, cls, dur) in enumerate(rows):
        x, one = 0, ""
        for n in names:
            ww = len(n)*9+30
            one += f'<rect x="{x}" width="{ww}" height="36" rx="18" fill="{col}" fill-opacity=".1" stroke="{col}" stroke-opacity=".45"/>' + t(x+ww/2, 23.5, n, 16, FG, 500, 'text-anchor="middle"'); x += ww+12
        css += f"@keyframes k{i}{{to{{transform:translateX(-{x}px)}}}}"
        b += f'<g transform="translate(12 {17+i*50})"><g class="{cls}" style="animation-name:k{i};animation-duration:{dur}s">{one}<g transform="translate({x} 0)">{one}</g></g></g>'
    save(name, w, 120, "Skills: " + ", ".join(rows[0][0]+rows[1][0]), css, b + f'<rect width="{w}" height="120" fill="url(#f)"/></g>')

hero("hero.svg", 840, 300, 672, 150, 1, 40, 104, 46)
hero("hero-mobile.svg", 410, 470, 205, 146, 1, 24, 318, 40)
numbers("numbers.svg", 840, 112, 4)
numbers("numbers-mobile.svg", 410, 212, 2)
cards()
skills("skills.svg", 840)
skills("skills-mobile.svg", 410)
