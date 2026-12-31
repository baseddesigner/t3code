"""Generate the one-character WOFF2 for the Arcnet sidebar. Run with fonttools and brotli."""
import base64
import io
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

pen = TTGlyphPen(None)
pen.moveTo((99, 529))
pen.qCurveTo((105, 748), (365, 748))
pen.qCurveTo((605, 748), (605, 546))
pen.qCurveTo((605, 444), (481, 364))
pen.qCurveTo((403, 314), (403, 252))
pen.lineTo((403, 220))
pen.lineTo((271, 220))
pen.lineTo((271, 263))
pen.qCurveTo((271, 367), (391, 449))
pen.qCurveTo((461, 494), (461, 545))
pen.qCurveTo((461, 631), (359, 631))
pen.qCurveTo((246, 631), (239, 529))
pen.closePath()
pen.moveTo((337, 150))
pen.qCurveTo((418, 150), (418, 70))
pen.qCurveTo((418, -10), (337, -10))
pen.qCurveTo((256, -10), (256, 70))
pen.qCurveTo((256, 150), (337, 150))
pen.closePath()

font = FontBuilder(1000, isTTF=True)
font.setupGlyphOrder([".notdef", "question"])
font.setupCharacterMap({0x2754: "question"})
font.setupGlyf({".notdef": TTGlyphPen(None).glyph(), "question": pen.glyph()})
font.setupHorizontalMetrics({".notdef": (700, 0), "question": (700, 99)})
font.setupHorizontalHeader(ascent=900, descent=-200)
font.setupNameTable({"familyName": "Arc Question", "styleName": "Regular"})
font.setupOS2(sTypoAscender=900, sTypoDescender=-200, usWinAscent=900, usWinDescent=200)
font.setupPost()
font.font.recalcTimestamp = False
font.font["head"].created = font.font["head"].modified = 3800000000
font.font.flavor = "woff2"
buf = io.BytesIO()
font.save(buf)
print(base64.b64encode(buf.getvalue()).decode())
