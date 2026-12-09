import math, base64, sys
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.colorLib.builder import buildCOLR, buildCPAL

UPM, ADV, CX, CY = 1000, 1570, 400, 290   # advance leaves a gap before the text
def circle(pen, r, cw=False):
    k = r * math.tan(math.pi / 8)
    pts = []
    for i in range(8):
        a = i * math.pi / 4
        on = (CX + r * math.cos(a), CY + r * math.sin(a))
        a2 = a + math.pi / 8
        off = (CX + (r / math.cos(math.pi / 8)) * math.cos(a2), CY + (r / math.cos(math.pi / 8)) * math.sin(a2))
        pts.append((on, off))
    if cw: pts = [(on, off) for on, off in reversed([(pts[(i + 1) % 8][0], pts[i][1]) for i in range(8)])]
    pen.moveTo(tuple(round(v) for v in pts[0][0]))
    for i in range(8):
        nxt = pts[(i + 1) % 8][0]
        pen.qCurveTo(tuple(round(v) for v in pts[i][1]), tuple(round(v) for v in nxt))
    pen.closePath()
def glyph(draw):
    p = TTGlyphPen(None); draw(p); return p.glyph()
R = 230
dot = glyph(lambda p: circle(p, R))
def ring(p): circle(p, R); circle(p, R - 95, cw=True)
ringg = glyph(ring)
empty = TTGlyphPen(None).glyph()
names = [".notdef", "done", "running", "pending", "l_dot", "l_ring"]
fb = FontBuilder(UPM, isTTF=True)
fb.setupGlyphOrder(names)
fb.setupCharacterMap({0x2713: "done", 0x25C9: "running", 0x25CB: "pending"})
fb.setupGlyf({".notdef": empty, "done": dot, "running": dot, "pending": ringg, "l_dot": dot, "l_ring": ringg})
fb.setupHorizontalMetrics({n: (ADV, CX - R) for n in names})
fb.setupHorizontalHeader(ascent=800, descent=-200)
fb.setupNameTable({"familyName": "Arc Task Dots", "styleName": "Regular"})
fb.setupOS2(sTypoAscender=800, sTypoDescender=-200, usWinAscent=800, usWinDescent=200)
fb.setupPost()
f = fb.font
# palette: 0 faint grey (done), 1 blue (running), 2 grey (pending ring)
f["CPAL"] = buildCPAL([[(0.55, 0.55, 0.57, 0.45), (0.25, 0.52, 0.96, 1.0), (0.55, 0.55, 0.57, 0.75)]])
f["COLR"] = buildCOLR({"done": [("l_dot", 0)], "running": [("l_dot", 1)], "pending": [("l_ring", 2)]}, version=0)
f.flavor = "woff2"; f.save("dots.woff2")
b = open("dots.woff2", "rb").read()
open("dots.b64", "w").write(base64.b64encode(b).decode())
print(len(b), "bytes")
