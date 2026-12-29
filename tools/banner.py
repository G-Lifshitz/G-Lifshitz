"""Draws ../banner.svg. Usage: python3 banner.py <folder with vt323.ttf and golos.ttf>"""
import random, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.varLib.instancer import instantiateVariableFont
from rug import *

fonts = Path(sys.argv[1])
VT = TTFont(fonts / "vt323.ttf")
GO = instantiateVariableFont(TTFont(fonts / "golos.ttf"), {"wght": 700})


def text(font, s, x, y, size, fill, anchor="start"):
    gs, cmap, k = font.getGlyphSet(), font.getBestCmap(), size / font["head"].unitsPerEm
    names = [cmap[ord(c)] for c in s]
    width = sum(gs[n].width for n in names) * k
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for n in names:
        gs[n].draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += gs[n].width * k
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


# ---------------------------------------------------------------- the rug
rug = Rug(306, 105)
K = 1200 / rug.w
rug.lattice(x0=6, y0=25 - 27)
rug.medallion(219, 58, 84, 62, 3, [(1, "n"), (.94, "c"), (.9, "d"), (.8, "g"), (.77, "n"), (.62, "r")])
for sx in (-1, 1):
    rug.stamp(STAR, 219 + sx * 57, 58)
    rug.stamp(BUD, 219 + sx * 67, 58)
px, py, pw, ph = 26, 29, 144, 65
rug.cartouche(px - 2, py - 2, pw + 4, ph + 4, [(0, "r")])
rug.cartouche(px, py, pw, ph, [(0, "c"), (1, "n"), (3, "g"), (4, "n")])
a, b = "GEORGY", "LIFSHITS"
left = px + (pw - text_width(b, 3, 2)) // 2
rug.text(a, left, py + 10, 3, "c", 3)
rug.text(b, left, py + 34, 3, "c", 2)
rug.stamp(GOAT, left + text_width(a, 3, 3) + 13, py + 20)
rug.border("tlr")
RUG = f'<g transform="scale({K:.5f})">{rug.paths(1, "r", .09)}</g>'

# ---------------------------------------------------------------- the channels
X, Y, SW, SH = 716, 124, 288, 214  # the screen
CX, CY = X + SW / 2, Y + SH / 2
LOOP, N = 25, 5
random.seed(7)


def osd(n, name, dark=False):
    c = "#0c3b2c" if dark else "#9dffcf"
    sh = "" if dark else text(VT, f"{n} {name}", X + 23, Y + 41, 28, "#06140e")
    return sh + text(VT, f"{n} {name}", X + 21, Y + 39, 28, c)


hello = f'''<rect x="{X}" y="{Y}" width="{SW}" height="{SH}" fill="url(#mint)"/>
{osd(1, "", True)}{text(VT, "come in,", X + 44, CY + 8, 56, "#0c3b2c")}{text(VT, "the tea is hot", X + 44, CY + 42, 34, "#0c3b2c")}
<rect class="blink" x="{X + 236}" y="{CY + 24}" width="12" height="20" fill="#0c3b2c"/>'''

leaf = "M0 0C-9 -3 -11 -13 0 -21C11 -13 9 -3 0 0z"
vines = [
    ("M800 308C790 280 812 268 802 240S820 214 812 196", [(796, 284, -70), (806, 262, 60), (802, 240, -60), (812, 214, 65), (812, 198, 0)]),
    ("M920 308C932 284 910 270 922 246S908 220 914 204", [(925, 288, 70), (916, 268, -60), (922, 244, 65), (912, 222, -65), (914, 206, 10)]),
    ("M850 308C846 292 862 286 858 268S872 252 868 240", [(850, 294, -60), (860, 276, 65), (860, 260, -65), (868, 242, 10)]),
]
kudzu = f'''<rect x="{X}" y="{Y}" width="{SW}" height="{SH}" fill="#6d8fb0"/>
<path fill="#3f86cf" d="M806 206q0-9 9-9h32q6 0 9 5l4 7h45q9 0 9 9v72h-108z"/>
<rect x="800" y="220" width="120" height="82" rx="9" fill="#7cc4f5"/>
<path fill="#2f6b3c" d="M{X} 306q36-10 72-3t72-2t72 2t72-3v40h-{SW}z"/>'''
for i, (d, leaves) in enumerate(vines):
    kudzu += f'<path class="grow" pathLength="1" d="{d}" fill="none" stroke="#2c5a33" stroke-width="5" stroke-linecap="round"/>'
    for j, (lx, ly, r) in enumerate(leaves):
        col = ["#4f9e4c", "#69b85a", "#3d8445"][(i + j) % 3]
        kudzu += f'<g transform="translate({lx} {ly}) rotate({r})"><path class="leaf l{j}" fill="{col}" d="{leaf}"/></g>'
kudzu += osd(2, "KUDZU")


def wave(x, y, w):
    d, i = f"M{x} {y}", 0
    while i * 6 < w:
        d += f"q3 {-5 if i % 2 else 5} 6 0"
        i += 1
    return d


risk = f'''<rect x="{X}" y="{Y}" width="{SW}" height="{SH}" fill="#fff"/><rect x="{X}" y="{Y}" width="{SW}" height="54" fill="#d9141f"/>
{text(GO, "This tea cures", X + 30, Y + 104, 30, "#14110f")}{text(GO, "everything!", X + 30, Y + 158, 30, "#14110f")}
<path class="ink" pathLength="1" d="{wave(X + 30, Y + 114, 214)}" fill="none" stroke="#d9141f" stroke-width="3"/>
<path class="ink late" pathLength="1" d="M{X + 34} {Y + 134}C{X + 90} {Y + 112} {X + 208} {Y + 116} {X + 210} {Y + 148}S{X + 60} {Y + 182} {X + 22} {Y + 158}S{X + 60} {Y + 124} {X + 130} {Y + 122}" fill="none" stroke="#b97a12" stroke-width="3" stroke-linecap="round"/>
{text(VT, "3 REALISERISK", X + 21, Y + 39, 28, "#fff")}'''

court = f'''<rect x="{X}" y="{Y}" width="{SW}" height="{SH}" fill="#0b1f3a"/>
<g fill="none" stroke="#dfe9f7" stroke-width="3"><rect x="{X + 40}" y="{Y + 62}" width="208" height="116" fill="#2a5fc4"/><path d="M{X + 78} {Y + 62}v116M{X + 210} {Y + 62}v116M{X + 78} {Y + 120}h132"/></g>
<path d="M{CX} {Y + 54}v132" stroke="#fff" stroke-width="5" stroke-dasharray="3 3"/>
<g class="padl"><rect x="{X + 50}" y="{Y + 100}" width="11" height="36" rx="5" fill="#fff"/></g>
<g class="padr"><rect x="{X + 227}" y="{Y + 100}" width="11" height="36" rx="5" fill="#fff"/></g>
<g class="ballx"><g class="bally"><circle cx="{X + 70}" cy="{Y + 118}" r="8" fill="#9be22d"/></g></g>{osd(4, "KORTPLAY")}'''

CAT = [
    ".k...k..........",
    ".kk.kk..........",
    ".kkkkk........k.",
    ".kykyk.........k",
    ".kkpkk.........k",
    "..kkkkkkkkk...k.",
    "..kkkkkkkkkkkk..",
    "..kkkkkkkkkkk...",
    "..kkkkkkkkkk....",
    "..kk.kk.kk.kk...",
]
def pix(art, x, y, s, pal):
    return "".join(f'<rect x="{x + i * s}" y="{y + j * s}" width="{s + .3}" height="{s + .3}" fill="{pal[c]}"/>'
                   for j, r in enumerate(art) for i, c in enumerate(r) if c != ".")
bricks = "".join(f'<rect x="{X + c * 36 - (r % 2) * 18}" y="{Y + r * 18}" width="33" height="15" fill="{random.choice(["#3a2b4a", "#40304f", "#352743"])}"/>' for r in range(9) for c in range(9))
devo = f'''<rect x="{X}" y="{Y}" width="{SW}" height="{SH}" fill="#2b2038"/>{bricks}
<rect x="{X}" y="{Y + 160}" width="{SW}" height="60" fill="#5b3a30"/><rect x="{X}" y="{Y + 160}" width="{SW}" height="6" fill="#7b5140"/>
<rect x="{X + 168}" y="{Y + 84}" width="84" height="66" fill="#cfc3a4"/><rect x="{X + 176}" y="{Y + 92}" width="68" height="46" fill="#123c3a"/><rect x="{X + 192}" y="{Y + 150}" width="36" height="10" fill="#a99c7d"/>
<g class="code" fill="#5fe0bd"><rect x="{X + 182}" y="{Y + 98}" width="34" height="4"/><rect x="{X + 188}" y="{Y + 107}" width="44" height="4"/><rect x="{X + 188}" y="{Y + 116}" width="26" height="4"/><rect x="{X + 182}" y="{Y + 125}" width="18" height="4"/></g>
{pix(CAT, X + 44, Y + 100, 6, {"k": "#e7994c", "y": "#1d1526", "p": "#f7cfa5"})}
<g class="meow"><rect x="{X + 78}" y="{Y + 62}" width="66" height="28" fill="#fff"/><path d="M{X + 88} {Y + 90}h10l-10 9z" fill="#fff"/>{text(VT, "MEOW", X + 111, Y + 84, 26, "#1d1526", "middle")}</g>{osd(5, "DEVOLUTION")}'''

channels = "".join(f'<g class="ch c{i + 1}">{c}</g>' for i, c in enumerate([hello, kudzu, risk, court, devo]))

snow = {c: [] for c in ("#e9f5ee", "#6f7d76", "#1a211e")}
for y in range(Y - 8, Y + SH + 60, 4):
    x = X
    while x < X + SW:
        w = random.choice([3, 5, 8, 12])
        snow[random.choice(list(snow))].append(f"M{x} {y}h{w}v4h-{w}z")
        x += w
snow = "".join(f'<path fill="{c}" d="{"".join(p)}"/>' for c, p in snow.items())

SCREEN = f"M{X + 14} {Y + 4}Q{CX} {Y - 5} {X + SW - 14} {Y + 4}Q{X + SW - 3} {Y + 5} {X + SW - 2} {Y + 17}Q{X + SW + 5} {CY} {X + SW - 2} {Y + SH - 17}Q{X + SW - 3} {Y + SH - 5} {X + SW - 14} {Y + SH - 4}Q{CX} {Y + SH + 5} {X + 14} {Y + SH - 4}Q{X + 3} {Y + SH - 5} {X + 2} {Y + SH - 17}Q{X - 5} {CY} {X + 2} {Y + 17}Q{X + 3} {Y + 5} {X + 14} {Y + 4}z"

p = 100 / N
css = f'''
.ch{{opacity:0;animation:ch {LOOP}s step-end infinite}}.c1{{opacity:1}}
''' + "".join(f".c{i + 1},.c{i + 1} *{{animation-delay:{i * LOOP // N - (LOOP if i else 0)}s}}" for i in range(N)) + f'''
@keyframes ch{{0%{{opacity:1}}{p}%,100%{{opacity:0}}}}
.snow{{opacity:0;animation:snow {LOOP / N}s step-end infinite}}.snow g{{animation:jit .24s steps(1) infinite}}
@keyframes snow{{0%{{opacity:1}}6%,100%{{opacity:0}}}}
@keyframes jit{{0%{{transform:translateY(0)}}33%{{transform:translateY(-22px)}}66%{{transform:translateY(-41px)}}}}
.blink{{animation:blink 1.1s step-end infinite}}@keyframes blink{{50%{{opacity:0}}}}
.grow{{stroke-dasharray:1;animation:grow {LOOP}s ease-out infinite}}@keyframes grow{{0%,1%{{stroke-dashoffset:1}}11%,100%{{stroke-dashoffset:0}}}}
.leaf{{animation:l0 {LOOP}s ease-out infinite}}{"".join(f".l{j}{{animation-name:l{j}}}@keyframes l{j}{{0%,{3 + j * 1.8:g}%{{transform:scale(0)}}{5.4 + j * 1.8:g}%{{transform:scale(1.15)}}{6.4 + j * 1.8:g}%,100%{{transform:scale(1)}}}}" for j in range(5))}
.ink{{stroke-dasharray:1;animation:ink {LOOP}s ease-in-out infinite}}.late{{animation-name:late}}
@keyframes ink{{0%,2%{{stroke-dashoffset:1}}7%,100%{{stroke-dashoffset:0}}}}@keyframes late{{0%,8%{{stroke-dashoffset:1}}13%,100%{{stroke-dashoffset:0}}}}
.ballx{{animation:bx 1s linear infinite alternate}}.bally{{animation:by 1.7s ease-in-out infinite alternate}}
@keyframes bx{{to{{transform:translateX(148px)}}}}@keyframes by{{0%{{transform:translateY(-32px)}}100%{{transform:translateY(32px)}}}}
.padl,.padr{{animation:by 1.7s ease-in-out infinite alternate}}
.code rect{{animation:blink 1.3s step-end infinite}}.meow{{animation:meow 2.5s step-end infinite}}@keyframes meow{{0%{{opacity:0}}30%{{opacity:1}}85%{{opacity:0}}}}
.steam path{{stroke-dasharray:26 90;animation:steam 5s linear infinite}}.steam path+path{{animation-delay:-2.4s}}
@keyframes steam{{0%{{stroke-dashoffset:26;opacity:0}}30%{{opacity:.55}}100%{{stroke-dashoffset:-90;opacity:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.meow{{opacity:1}}}}
'''

# ---------------------------------------------------------------- the tea
tx, ty = 1098, 412  # middle of the glass, bottom of the holder
filigree = "".join(f'<circle cx="{tx - 24 + i * 12}" cy="{ty - 34}" r="5"/>' for i in range(5)) + "".join(f'<path d="M{tx - 30 + i * 12} {ty - 16}q6 -11 12 0"/>' for i in range(5))
tea = f'''<ellipse cx="{tx + 6}" cy="{ty + 4}" rx="56" ry="9" fill="#1c0b07" opacity=".55"/>
<path d="M{tx - 30} {ty - 118}h60l-3 104h-54z" fill="#d9efe6" opacity=".22"/>
<path d="M{tx - 29} {ty - 96}h58l-2 82h-54z" fill="#8c2f10"/><path d="M{tx - 29} {ty - 96}h58l-.6 26h-57z" fill="#b8501a"/><ellipse cx="{tx}" cy="{ty - 96}" rx="29" ry="5" fill="#d5762c"/>
<path d="M{tx + 6} {ty - 90}L{tx + 20} {ty - 142}" stroke="#cfd3d0" stroke-width="4" stroke-linecap="round"/><ellipse cx="{tx + 21}" cy="{ty - 146}" rx="4.5" ry="8" transform="rotate(15 {tx + 21} {ty - 146})" fill="#e6e9e6"/>
<ellipse cx="{tx}" cy="{ty - 118}" rx="30" ry="5.5" fill="none" stroke="#e8f6ef" stroke-width="2" opacity=".75"/>
<path d="M{tx - 22} {ty - 108}l2 46" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".4"/>
<path d="M{tx + 32} {ty - 56}c30 -8 32 42 -2 40" fill="none" stroke="#8d928f" stroke-width="7"/><path d="M{tx + 32} {ty - 57}c28 -8 30 38 -2 38" fill="none" stroke="#d5d9d5" stroke-width="3"/>
<path d="M{tx - 33} {ty - 60}h66l-3 54q0 6 -7 6h-46q-7 0 -7 -6z" fill="url(#silver)"/><g fill="none" stroke="#5d625f" stroke-width="1.8">{filigree}<path d="M{tx - 33} {ty - 50}h66M{tx - 31} {ty - 19}h62"/></g>
<path d="M{tx - 34} {ty - 61}h68" stroke="#eef1ee" stroke-width="4" stroke-linecap="round"/><path d="M{tx - 36} {ty + 1}h72" stroke="#a9aeaa" stroke-width="5" stroke-linecap="round"/>
<g class="steam" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".8"><path d="M{tx - 8} {ty - 124}c-14 -16 12 -28 0 -44s12 -28 2 -46" opacity="0"/><path d="M{tx + 6} {ty - 126}c12 -16 -10 -26 2 -42s-10 -26 0 -42" opacity="0"/></g>'''

grain = "".join(f'<path d="M0 {y}q300 {random.randint(-5, 5)} 600 0t600 0" stroke="{random.choice(["#2f130b", "#7a3d22", "#3b190e"])}" stroke-width="{random.choice([1, 1.5, 2.5])}" opacity="{random.choice([.35, .5, .6])}" fill="none"/>' for y in range(412, 500, 7))
vents = "".join(f'<rect x="{700 + i * 9}" y="92" width="4" height="7" rx="1"/>' for i in range(36))

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 500" role="img" aria-labelledby="t d">
<title id="t">Georgy Lifshits</title>
<desc id="d">The name Georgy Lifshits woven into a red rug. In front of it, an old beige TV on a wooden table flips through five channels: a hello, Kudzu, RealiseRisk, KortPlay and Devolution. A glass of tea steams beside it.</desc>
<style>{css}</style>
<defs>
<linearGradient id="mint" x2="0" y2="1"><stop stop-color="#a5f0cd"/><stop offset="1" stop-color="#6fceA6"/></linearGradient>
<linearGradient id="body" x2="0" y2="1"><stop stop-color="#e9dfc6"/><stop offset=".12" stop-color="#d8ccb0"/><stop offset="1" stop-color="#b5a788"/></linearGradient>
<linearGradient id="silver"><stop stop-color="#8b918d"/><stop offset=".3" stop-color="#eef1ee"/><stop offset=".6" stop-color="#b3b8b4"/><stop offset="1" stop-color="#6f7571"/></linearGradient>
<linearGradient id="wood" x2="0" y2="1"><stop stop-color="#6d331c"/><stop offset="1" stop-color="#3d1a0f"/></linearGradient>
<linearGradient id="shade" x2="0" y2="1"><stop stop-color="#000" stop-opacity=".1"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></linearGradient>
<radialGradient id="glow"><stop stop-color="#8affcb" stop-opacity=".42"/><stop offset="1" stop-color="#8affcb" stop-opacity="0"/></radialGradient>
<radialGradient id="tube" cx=".5" cy=".45" r=".72"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient>
<pattern id="knots" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="scale({K / 4:.5f})"><path d="M0 3.4h4" stroke="#000" stroke-opacity=".22" stroke-width="1.2"/><path d="M3.6 0v4" stroke="#000" stroke-opacity=".1" stroke-width=".8"/></pattern>
<pattern id="lines" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M0 1h4" stroke="#000" stroke-opacity=".13" stroke-width="1.6"/></pattern>
<clipPath id="scr"><path d="{SCREEN}"/></clipPath><clipPath id="all"><rect width="1200" height="500" rx="14"/></clipPath>
</defs>
<g clip-path="url(#all)">
<rect width="1200" height="410" fill="{PALETTE["r"]}"/>{RUG}<rect width="1200" height="410" fill="url(#knots)"/><rect width="1200" height="410" fill="url(#shade)"/>
<ellipse cx="{CX}" cy="{CY + 20}" rx="330" ry="260" fill="url(#glow)"/>
<rect y="402" width="1200" height="98" fill="url(#wood)"/><path d="M0 403h1200" stroke="#a65d38" stroke-width="3"/>{grain}
<ellipse cx="{CX}" cy="452" rx="190" ry="34" fill="url(#glow)"/><ellipse cx="{CX}" cy="418" rx="196" ry="11" fill="#1c0b07" opacity=".6"/>
<rect x="722" y="402" width="44" height="14" rx="4" fill="#5b523f"/><rect x="954" y="402" width="44" height="14" rx="4" fill="#5b523f"/>
<path d="M694 100q2 -12 14 -12h304q12 0 14 12z" fill="#c4b799"/><g fill="#5b523f">{vents}</g>
<rect x="682" y="98" width="356" height="308" rx="20" fill="url(#body)"/><rect x="683.5" y="99.5" width="353" height="305" rx="19" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>
<rect x="696" y="108" width="328" height="246" rx="22" fill="#6b604b"/><rect x="702" y="113" width="316" height="236" rx="20" fill="#3d362a"/>
<g clip-path="url(#scr)"><rect x="{X - 8}" y="{Y - 8}" width="{SW + 16}" height="{SH + 16}" fill="#0b1512"/>{channels}<g class="snow"><g>{snow}</g></g>
<rect x="{X - 8}" y="{Y - 8}" width="{SW + 16}" height="{SH + 16}" fill="url(#lines)"/><rect x="{X - 8}" y="{Y - 8}" width="{SW + 16}" height="{SH + 16}" fill="url(#tube)"/>
<path d="M{X + SW - 96} {Y - 8}h104v96q-20 -70 -104 -96z" fill="#fff" opacity=".13"/></g>
<g fill="#7d7159">{"".join(f'<rect x="{706 + i * 7}" y="368" width="3.5" height="22" rx="1.5"/>' for i in range(14))}</g>
<g stroke="#5b523f" stroke-width="2"><circle cx="908" cy="380" r="10" fill="#cfc3a4"/><circle cx="940" cy="380" r="10" fill="#cfc3a4"/><path d="M908 380v-9M940 380l7 -6" stroke-width="3" stroke-linecap="round"/><rect x="966" y="370" width="50" height="20" rx="4" fill="#cfc3a4"/></g><circle cx="978" cy="380" r="3.5" fill="#e4442f"/>
{tea}
</g></svg>'''
out = Path(__file__).parent.parent / "banner.svg"
out.write_text(svg)
print(out, len(svg) // 1024, "KB")
