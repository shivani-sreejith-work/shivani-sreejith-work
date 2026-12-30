"""Shared pieces: type as outlines, colours, easing and the glow."""
import math
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
HERE = Path(__file__).parent; ART = HERE.parent / "art"
_f = lambda n: TTFont(HERE / "fonts" / n)
FONTS = {"title": _f("marcellus-latin-400-normal.woff2"),
         "text": instantiateVariableFont(_f("figtree-latin-wght-normal.woff2"), {"wght": 480}),
         "bold": instantiateVariableFont(_f("figtree-latin-wght-normal.woff2"), {"wght": 680})}

def type_(s, x, y, size, fill, font="title", anchor="start", track=0, extra=""):
    """Words drawn as shapes, so they look the same on every computer."""
    f = FONTS[font]; gs = f.getGlyphSet(); cmap = f.getBestCmap(); k = size / f["head"].unitsPerEm
    names = [cmap[ord(c)] for c in s]
    w = sum(gs[n].width * k + track for n in names) - track
    cx = x - {"start": 0, "middle": w / 2, "end": w}[anchor]
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for n in names:
        gs[n].draw(TransformPen(pen, (k, 0, 0, -k, cx, y))); cx += gs[n].width * k + track
    return f'<path d="{pen.getCommands()}" fill="{fill}" {extra}/>'

SAGE, SAND, OCEAN, PLUM, IVORY = "#4c553f", "#c3a588", "#41616a", "#572b36", "#e6d9c6"
INK, SIENNA, COCOA, ROCK, DOVE = "#160f0c", "#391214", "#52423d", "#887d77", "#c0bab3"
CREAM = "#f4eadb"
cl = lambda v, a=0., b=1.: max(a, min(b, v))
mix = lambda a, b, p: a + (b - a) * p
ease = lambda p: (lambda p: p * p * (3 - 2 * p))(cl(p))
n = lambda v: (f"{v:.1f}".rstrip("0").rstrip(".") or "0").replace("-0", "0") if abs(v) < .05 else f"{v:.1f}".rstrip("0").rstrip(".")

def frames(name, fn, steps=120):
    """A CSS animation made by asking fn(0..1) for its value at each step."""
    rows, vals = [], [fn(i / steps) for i in range(steps + 1)]
    for i, v in enumerate(vals):
        if 0 < i < steps and vals[i - 1] == v == vals[i + 1]: continue
        rows.append(f"{i / steps * 100:.2f}%{{{v}}}")
    return f"@keyframes {name}{{{''.join(rows)}}}"
move = lambda x, y=0: f"transform:translate({n(x)}px,{n(y)}px)"
CALM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

n2 = lambda v: f"{v:.2f}".rstrip("0").rstrip(".") or "0"
NIGHT, WINE, RUBY, BLOOD, EMBER, GOLD = "#130c0e", "#2b0307", "#75020f", "#51080d", "#c8503f", "#f0b98a"
MUTE = "#c9b3a6"

def glow(w, h, spots, base=NIGHT, r=18, uid="g"):
    """A dark card with soft lights that drift. spots: (x, y, radius, colour, strength, seconds)"""
    d = f'<clipPath id="{uid}c"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>'; s = ""; css = ""
    for i, (x, y, rad, c, o, t) in enumerate(spots):
        d += f'<radialGradient id="{uid}{i}"><stop stop-color="{c}" stop-opacity="{o}"/><stop offset=".45" stop-color="{c}" stop-opacity="{o*.42:.2f}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
        dx, dy = (w * .13 * (1 if i % 2 else -1)), h * .12 * (1 if i % 3 else -1)
        css += f"@keyframes {uid}d{i}{{to{{transform:translate({dx:.0f}px,{dy:.0f}px)}}}}.{uid}d{i}{{animation:{uid}d{i} {t}s ease-in-out infinite alternate}}"
        s += f'<ellipse class="{uid}d{i}" cx="{x}" cy="{y}" rx="{rad}" ry="{rad*.8:.0f}" fill="url(#{uid}{i})"/>'
    return css, d, f'<rect width="{w}" height="{h}" fill="{base}"/>{s}'

def card(name, w, h, label, spots, body, css="", defs="", r=18, base=NIGHT):
    gcss, gd, gs = glow(w, h, spots, base, r)
    out = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}"><title>{label}</title><style>{gcss}{css}{CALM}</style><defs>{gd}{defs}<linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff" stop-opacity=".3"/><stop offset=".4" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="{GOLD}" stop-opacity=".22"/></linearGradient></defs><g clip-path="url(#gc)">{gs}{body}</g><rect x=".6" y=".6" width="{w-1.2}" height="{h-1.2}" rx="{r-.6}" fill="none" stroke="url(#edge)" stroke-width="1.2"/></svg>'
    (ART / f"{name}.svg").write_text(out); print(f"{name:12}{len(out)/1024:6.0f} KB")

def curve(pts):
    """A smooth line through points."""
    s = f"M{n(pts[0][0])} {n(pts[0][1])}"
    for i in range(len(pts) - 1):
        a, b, c, d = pts[max(0, i-1)], pts[i], pts[i+1], pts[min(len(pts)-1, i+2)]
        s += f"C{n(b[0]+(c[0]-a[0])/6)} {n(b[1]+(c[1]-a[1])/6)} {n(c[0]-(d[0]-b[0])/6)} {n(c[1]-(d[1]-b[1])/6)} {n(c[0])} {n(c[1])}"
    return s
