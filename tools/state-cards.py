"""Build the README state cards in media/states from the animation SVGs in t3-arcnet.json.

  python3 tools/state-cards.py
"""
import json, os, re, sys, urllib.parse
repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
css = json.load(open(f"{repo}/t3-arcnet.json"))["css"]
urls = [urllib.parse.unquote(m) for m in re.findall(r'url\("data:image/svg\+xml,([^"]*)"\)', css)]
def inner(i):
    s = urls[i]
    return s[s.index(">") + 1 : s.rindex("</svg>")]
FIELD, FADE, RING_PULSE, TERM, T_IDLE, T_WORK, T_DONE, WAIT = (inner(i) for i in (0, 1, 3, 4, 5, 6, 7, 9))
assert "width='50'" in urls[0] and "width='15'" in urls[9] and urls[9].count("<circle") == 8

FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
THEMES = {
    "light": dict(panel="#f8f8f9", border="#e4e4e7", tile="#eeeded", pix=("#c9c9cd","#d4d4d8","#dddde0","#e5e5e8"), fg="#18181b", muted="#71717a",
                  info="#2344e3", success="#007a56", warning="#d97706", indigo="#6366f1", cap="#71717a"),
    "dark": dict(panel="#141416", border="#27272a", tile="#222225", pix=("#3f3f46","#4a4a52","#35353b","#55555d"), fg="#e4e4e7", muted="#a1a1aa",
                 info="#60a5fa", success="#4ade80", warning="#f59e0b", indigo="#818cf8", cap="#a1a1aa"),
}

def g(x, y, content, fill, scale=1):
    sc = f" scale({scale})" if scale != 1 else ""
    return f'<g transform="translate({x} {y}){sc}" fill="{fill}">{content}</g>'

def folder(x, y, color, size=14):
    s = size / 24
    return (f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{color}" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/></g>')

def server(x, y, color, size=13):
    s = size / 24
    return (f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{color}" stroke-width="2" '
            f'stroke-linecap="round"><rect x="2" y="3" width="20" height="18" rx="3"/><path d="M2 12h20"/></g>')

def provider(x, y, color, size=12, opacity=1):
    # neutral asterisk, stands in for any provider icon
    c, r = size / 2, size / 2
    import math
    spokes = "".join(
        f'<path d="M{c:.2f} {c:.2f}L{c + r * math.cos(a):.2f} {c + r * math.sin(a):.2f}"/>'
        for a in (k * math.pi / 6 for k in range(12)))
    return (f'<g transform="translate({x} {y})" stroke="{color}" stroke-width="1.1" stroke-linecap="round" '
            f'opacity="{opacity}">{spokes}</g>')

def check(x, y, color, size=14):
    s = size / 24
    return (f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{color}" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/></g>')

def text(x, y, s, color, size=13, weight=400, anchor="start", family=FONT, extra=""):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" {extra}>{s}</text>')

def svg(w, h, body, t):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t["panel"]}" stroke="{t["border"]}"/>'
            f'{body}</svg>\n')


import random

def pixels(x, y, words, t, block=5, rows=2, seed=0):
    """Pixelated text: blocks of grey, like the screenshots in this README."""
    rnd = random.Random(seed)
    out, cx = [], x
    for n in words:
        for _ in range(n):
            for r in range(rows):
                out.append(f'<rect x="{cx}" y="{y + r * block}" width="{block}" height="{block}" fill="{rnd.choice(t["pix"])}"/>')
            cx += block
        cx += block
    return "".join(out)

def card(w, h, body, t):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t["panel"]}" stroke="{t["border"]}"/>'
            f'{body}</svg>\n')

def row(t, state, seed):
    W, H, x, rx = 300, 100, 22, 278
    b = []
    ly = 18
    icon = {"t_idle": (T_IDLE, t["muted"]), "t_work": (T_WORK, t["info"]), "t_done": (T_DONE, t["success"])}
    kind = state.split(":")
    if kind[0] in icon:
        c, col = icon[kind[0]]
        b.append(g(x, ly, c, col, 15 / 15))
    else:
        b.append(folder(x, ly, t["muted"], 15))
    b.append(pixels(x + 22, ly + 3, [6], t, block=4, seed=seed))
    st = kind[-1]
    if st == "working":
        b.append(text(rx, ly + 12, "1m 12s", t["info"], 12, 500, "end"))
        b.append(g(rx - 40 - 6 - 50, ly + 3, FIELD, t["info"]))
    elif st == "waiting":
        b.append(text(rx, ly + 12, "4m", t["muted"], 12, 500, "end"))
        b.append(g(rx - 16 - 6 - 15, ly, WAIT, t["muted"]))
    elif st == "done":
        b.append(text(rx, ly + 12, "Done", t["success"], 13, 600, "end"))
        b.append(check(rx - 34 - 21, ly - 1, t["success"], 16))
    b.append(pixels(x, ly + 26, [7, 6, 5], t, block=5, seed=seed + 1))
    b.append(server(x, ly + 51, t["muted"], 14))
    b.append(pixels(x + 22, ly + 54, [3, 5], t, block=4, seed=seed + 2))
    b.append(provider(rx - 13, ly + 52, t["muted"], 13))
    return card(W, H, "".join(b), t)

def tiles(t):
    TW, TH, GAP, PAD = 80, 56, 7, 22
    W, H = 300, 100
    states = ["Working", "Approval", "Done"]
    b = []
    for i, state in enumerate(states):
        cx, cy = PAD + i * (TW + GAP), (H - TH) // 2
        b.append(f'<rect x="{cx}" y="{cy}" width="{TW}" height="{TH}" rx="9" fill="{t["tile"]}"/>')
        b.append(folder(cx + 7, cy + 7, t["muted"], 15))
        b.append(pixels(cx + 7, cy + TH - 10, [5], t, block=3, rows=1, seed=10 + i))
        b.append(provider(cx + TW - 16, cy + TH - 15, t["muted"], 11, .55))
        dx, dy = cx + TW - 13, cy + 7
        if state == "Working":
            b.append(g(dx, dy, FADE, t["info"]))
        elif state == "Done":
            b.append(f'<circle cx="{dx + 3}" cy="{dy + 3}" r="3" fill="{t["success"]}"/>')
        else:
            b.append(g(dx - 4, dy - 4, RING_PULSE, t["warning"]))
    return card(W, H, "".join(b), t)

def groups(t):
    """Pinned tiles, then a group heading and its threads as plain rows: done is a green dot at the title's
    top-left, waiting a grey fading dot there, working half the dot field left of the provider icon."""
    W, H, PAD = 300, 220, 22
    TW, TH, GAP = 80, 50, 7
    b = []
    for i in range(3):
        cx, cy = PAD + i * (TW + GAP), 18
        b.append(f'<rect x="{cx}" y="{cy}" width="{TW}" height="{TH}" rx="9" fill="{t["tile"]}"/>')
        b.append(folder(cx + 7, cy + 7, t["muted"], 14))
        b.append(pixels(cx + 7, cy + TH - 10, [4 + i], t, block=3, rows=1, seed=20 + i))
        b.append(provider(cx + TW - 16, cy + TH - 15, t["muted"], 11, .55))
    hy = 18 + TH + 22
    m = t["muted"]
    b.append(f'<g transform="translate({PAD - 2} {hy - 6}) scale(.5)" fill="none" stroke="{m}" stroke-width="2.4" '
             f'stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></g>')
    b.append(f'<g transform="translate({PAD + 14} {hy - 6.5}) scale(.54)" fill="none" stroke="{m}" stroke-width="2.2" '
             f'stroke-linecap="round" stroke-linejoin="round" opacity=".8"><path d="M21 12h-8"/><path d="M21 6H8"/>'
             f'<path d="M21 18h-8"/><path d="M3 6v4c0 1.1.9 2 2 2h3"/><path d="M3 10v6c0 1.1.9 2 2 2h3"/></g>')
    b.append(pixels(PAD + 33, hy - 3, [4], t, block=3, rows=2, seed=30))
    b.append(text(W - PAD - 4, hy + 4, "3", m, 11, 500, "end"))
    lx, rx0, RH = PAD + 4, PAD + 16, 30
    states = [("done", [5, 4]), ("working", [6]), ("waiting", [4, 5])]
    b.append(f'<defs><clipPath id="half"><rect width="25" height="10"/></clipPath></defs>')
    for j, (state, words) in enumerate(states):
        ry = hy + 14 + j * (RH + 4)
        mid = ry + RH / 2
        top = hy + 10 if j == 0 else ry - 4 - RH / 2
        b.append(f'<path d="M{lx} {top}V{mid - 6}q0 6 6 6h4" fill="none" stroke="{t["border"]}" stroke-width="1.5" stroke-linecap="round"/>')
        if j == 0:
            b.append(f'<rect x="{rx0}" y="{ry}" width="{W - PAD - rx0}" height="{RH}" rx="8" fill="#7f7f7f" fill-opacity=".16"/>')
        tx = rx0 + 12
        b.append(pixels(tx, mid - 4, words, t, block=4, rows=2, seed=40 + j))
        if state == "done":
            b.append(f'<circle cx="{tx - 4}" cy="{mid - 7}" r="3" fill="{t["success"]}"/>')
        elif state == "waiting":
            b.append(g(tx - 7, mid - 10, FADE, t["muted"]))
        px = W - PAD - 10 - 13
        b.append(provider(px, mid - 6.5, t["muted"], 13))
        if state == "working":
            b.append(f'<g transform="translate({px - 6 - 25} {mid - 5})" fill="{t["info"]}" clip-path="url(#half)">{FIELD}</g>')
    return card(W, H, "".join(b), t)

def tasks(t):
    """The agent task list: filled check done, spinning arc running, dashed circle pending, in an outlined box."""
    W, H, PAD, RH = 300, 132, 22, 28
    m, b = t["muted"], []
    bx, by, bw, bh = PAD, 18, W - 2 * PAD, 3 * RH + 12
    b.append(f'<rect x="{bx}.5" y="{by}.5" width="{bw - 1}" height="{bh - 1}" rx="11" fill="none" stroke="{t["border"]}"/>')
    rows = [("done", [5, 3, 5]), ("running", [5, 3, 5, 2, 4]), ("pending", [7, 3, 6])]
    for j, (state, words) in enumerate(rows):
        cy = by + 6 + j * RH + RH / 2
        ix = bx + 14
        g0 = f'<g transform="translate({ix} {cy - 7})" fill="none" stroke="{m}" stroke-width="1.4" stroke-linecap="round">'
        if state == "done":
            b.append(f'<g transform="translate({ix} {cy - 7})" fill="{m}" opacity=".6"><path fill-rule="evenodd" d="M7 .3a6.7 6.7 0 1 0 0 13.4a6.7 6.7 0 1 0 0-13.4ZM4.60 5.78L6.37 7.54L9.46 4.10L10.62 5.14L6.43 9.82L3.50 6.88Z"/></g>')
        elif state == "running":
            b.append(g0 + f'<circle cx="7" cy="7" r="6" opacity=".3"/><path d="M7 1a6 6 0 0 1 6 6" stroke="{t["fg"]}"><animateTransform attributeName="transform" type="rotate" from="0 7 7" to="360 7 7" dur="1s" repeatCount="indefinite"/></path></g>')
        else:
            b.append(g0 + '<circle cx="7" cy="7" r="6" stroke-dasharray="2.6 2.11" opacity=".7"/></g>')
        b.append(pixels(ix + 24, cy - 4, words, t, block=4, rows=2, seed=60 + j))
    return card(W, H, "".join(b), t)

out = os.path.join(repo, "media", "states")
for name, t in THEMES.items():
    for key, state, seed in [("working", "folder:working", 1), ("waiting", "folder:waiting", 4),
                             ("no-project-working", "t_work:working", 7), ("no-project-done", "t_done:done", 10),
                             ("no-project-idle", "t_idle:", 13)]:
        open(f"{out}/{key}-{name}.svg", "w").write(row(t, state, seed))
    open(f"{out}/tiles-{name}.svg", "w").write(tiles(t))
    open(f"{out}/groups-{name}.svg", "w").write(groups(t))
    open(f"{out}/tasks-{name}.svg", "w").write(tasks(t))
print("ok")
