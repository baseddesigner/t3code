"""Build the tiny colour font the theme uses for the chat task list (✓ ◉ ○ drawn as status rings).

  pip install fonttools brotli && python3 tools/task-dots-font.py   -> dots.woff2, dots.b64
"""
import math, base64
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.colorLib.builder import buildCOLR, buildCPAL

UPM, R, T = 1000, 500, 105            # ring radius and stroke, in font units (about 14px and 1.5px at 14px text)
CX, CY, ADV = R + 40, 350, 2 * R + 40 + 800
def area(pts): return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1])) / 2
def poly(pen, pts, ccw=True):
    if (area(pts) > 0) != ccw: pts = pts[::-1]
    pts = [(round(x), round(y)) for x, y in pts]
    pen.moveTo(pts[0])
    for p in pts[1:]: pen.lineTo(p)
    pen.closePath()
def arc(r, a0, a1, n): return [(CX + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), CY + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def sector(pen, a0, a1, n=10): poly(pen, arc(R, a0, a1, n) + arc(R - T, a1, a0, n))
def ring(pen): poly(pen, arc(R, 0, 360, 48)[:-1]); poly(pen, arc(R - T, 0, 360, 48)[:-1], ccw=False)
def seg(pen, p, q, t=T):
    dx, dy = q[0] - p[0], q[1] - p[1]; l = math.hypot(dx, dy); nx, ny = -dy / l * t / 2, dx / l * t / 2
    ex, ey = dx / l * t / 2, dy / l * t / 2
    poly(pen, [(p[0] - ex + nx, p[1] - ey + ny), (q[0] + ex + nx, q[1] + ey + ny), (q[0] + ex - nx, q[1] + ey - ny), (p[0] - ex - nx, p[1] - ey - ny)])
def glyph(draw):
    p = TTGlyphPen(None); draw(p); return p.glyph()
def dashes(p):
    for k in range(8): sector(p, k * 45 + 9, k * 45 + 36, 4)
def check(p):
    a, b, c = (CX - .42 * R, CY + .02 * R), (CX - .1 * R, CY - .3 * R), (CX + .44 * R, CY + .32 * R)
    seg(p, a, b); seg(p, b, c)
G = {".notdef": TTGlyphPen(None).glyph(), "done": glyph(ring), "running": glyph(ring), "pending": glyph(dashes),
     "l_ring": glyph(ring), "l_arc": glyph(lambda p: sector(p, 20, 130, 14)), "l_dash": glyph(dashes), "l_check": glyph(check)}
fb = FontBuilder(UPM, isTTF=True)
fb.setupGlyphOrder(list(G))
fb.setupCharacterMap({0x2713: "done", 0x25C9: "running", 0x25CB: "pending"})
fb.setupGlyf(G)
fb.setupHorizontalMetrics({n: (ADV, 40) for n in G})
fb.setupHorizontalHeader(ascent=900, descent=-200)
fb.setupNameTable({"familyName": "Arc Task Dots", "styleName": "Regular"})
fb.setupOS2(sTypoAscender=900, sTypoDescender=-200, usWinAscent=900, usWinDescent=200)
fb.setupPost()
f = fb.font
g = (0.58, 0.58, 0.6)
# palette: 0 faint ring, 1 bright arc / check, 2 pending dashes
f["CPAL"] = buildCPAL([[(*g, 0.3), (*g, 1.0), (*g, 0.65)]])
f["COLR"] = buildCOLR({"done": [("l_ring", 0), ("l_check", 2)], "running": [("l_ring", 0), ("l_arc", 1)], "pending": [("l_dash", 2)]}, version=0)
f.flavor = "woff2"; f.save("dots.woff2")
b = open("dots.woff2", "rb").read()
open("dots.b64", "w").write(base64.b64encode(b).decode())
print(len(b), "bytes")
