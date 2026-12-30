"""The guessing game (real numbers from Texas) and the 3D winter."""
import sys, pandas as pd
from kit import *
ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parents[1] / "curavista")
d = pd.read_csv(ROOT / "data/clean/hospital.csv", parse_dates=["week"]); tx = d[d.place == "TX"].set_index("week").occupancy
now = pd.Timestamp("2026-02-14"); wk = pd.Timedelta(weeks=1)
past = [tx[now - k * wk] for k in range(12, -1, -1)]; real = [tx[now + k * wk] for k in range(1, 5)]
f = pd.read_csv(ROOT / "data/forecasts/lightgbm.csv", parse_dates=["start"])
model = list(f[(f.start == now) & (f.place == "TX")].sort_values("weeks_ahead").forecast)
W, H = 842, 360; X = lambda i: 74 + i * 42; Y = lambda v: 300 - (v - 68) / 10 * 190
def base(q):
    b = "".join(f'<path d="M74 {Y(v):.0f}H{X(16)}" stroke="#fff" stroke-opacity=".1"/>' + type_(f"{v}%", 62, Y(v) + 5, 14, MUTE, "text", "end") for v in (68, 72, 76))
    b += f'<rect x="{X(12)}" y="92" width="{X(16)-X(12)+14}" height="208" fill="#ffd9a8" opacity=".07"/><path d="{curve([(X(i), Y(v)) for i, v in enumerate(past)])}" fill="none" stroke="{GOLD}" stroke-width="3.5" stroke-linecap="round"/><circle cx="{X(12)}" cy="{Y(past[-1]):.1f}" r="6" fill="#fff3df"/>'
    b += type_("22 Nov 2025", 74, 328, 14, MUTE, "text") + type_("14 Feb 2026", X(12), 328, 14, CREAM, "bold", "middle") + type_("4 weeks later", X(16) + 14, 328, 14, MUTE, "text", "end")
    return type_(q, 30, 56, 34, CREAM) + b
def ask():
    css = "@keyframes q{50%{opacity:.25}}.q{animation:q 1.8s ease-in-out infinite}"
    b = base("Can you beat the model?") + f'<g class="q">{type_("?", X(14)+7, 226, 104, GOLD, anchor="middle")}</g>'
    b += type_("Share of hospital beds in use, Texas", W - 30, 54, 16, MUTE, "text", "end")
    card("game", W, H, f"Can you beat the model? In Texas on 14 February 2026, {past[-1]:.1f} percent of hospital beds were in use. What happened in the next four weeks?", SPOTS, b, css)
def answer():
    end, m = real[-1], model[-1]
    css = "@keyframes d{from{stroke-dashoffset:1}}.d{stroke-dasharray:1;animation:d 1.6s ease-in-out .3s backwards}@keyframes o{from{opacity:0}}.o{animation:o .6s ease-out 1.7s backwards}"
    R = curve([(X(12 + i), Y(v)) for i, v in enumerate([past[-1]] + real)]); M = curve([(X(12 + i), Y(v)) for i, v in enumerate([past[-1]] + model)])
    b = base("It got emptier") + f'<path class="o" d="{M}" fill="none" stroke="#b9d0d2" stroke-width="3" stroke-dasharray="3 8" stroke-linecap="round"/><path class="d" pathLength="1" d="{R}" fill="none" stroke="#ff9d63" stroke-width="4" stroke-linecap="round"/><g class="o"><circle cx="{X(16)}" cy="{Y(end):.0f}" r="6" fill="#ff9d63"/><circle cx="{X(16)}" cy="{Y(m):.0f}" r="5" fill="#b9d0d2"/>'
    b += type_(f"The model said {m:.1f}%", W - 30, 54, 16, "#cfe0e0", "bold", "end") + type_(f"It really was {end:.1f}%", W - 30, 78, 16, "#ffb58a", "bold", "end") + "</g>"
    card("game-answer", W, H, f"It got emptier. The model said {m:.1f} percent, and it really was {end:.1f} percent.", SPOTS, b, css)
SPOTS = [(720, 60, 300, "#8a1220", .85, 11), (80, 340, 320, "#572b36", .95, 13), (640, 330, 220, "#41616a", .3, 9)]

def solid():
    """The banner's mountains as an object: weeks across, states front to back, flu upwards."""
    w = d[d.week.between("2025-11-01", "2026-04-04")]; p = w.pivot(index="place", columns="week", values="flu_admissions").fillna(0)
    p = p.div(p.max(axis=1), axis=0); e = (p * range(p.shape[1])).sum(axis=1) / p.sum(axis=1); p = p.loc[e.sort_values(ascending=False).index]
    g = p.to_numpy(); g = (g[::2] + g[1::2]) / 2; r, c = g.shape
    P = lambda i, j: (j * 5, i * 4, round(6 + 34 * g[i][j])); Q = lambda i, j: (j * 5, i * 4, 0); T = []
    quad = lambda a, b_, c_, d_: T.extend([(a, b_, c_), (a, c_, d_)])
    for i in range(r - 1):
        for j in range(c - 1): quad(P(i, j), P(i, j+1), P(i+1, j+1), P(i+1, j))
    for j in range(c - 1): quad(Q(0, j), Q(0, j+1), P(0, j+1), P(0, j)); quad(Q(r-1, j+1), Q(r-1, j), P(r-1, j), P(r-1, j+1))
    for i in range(r - 1): quad(Q(i+1, 0), Q(i, 0), P(i, 0), P(i+1, 0)); quad(Q(i, c-1), Q(i+1, c-1), P(i+1, c-1), P(i, c-1))
    quad(Q(0, 0), Q(r-1, 0), Q(r-1, c-1), Q(0, c-1))
    v = lambda q: "vertex %d %d %d" % q
    def normal(t):
        a, b_, c_ = t; u = [b_[k]-a[k] for k in range(3)]; w_ = [c_[k]-a[k] for k in range(3)]
        m = (u[1]*w_[2]-u[2]*w_[1], u[2]*w_[0]-u[0]*w_[2], u[0]*w_[1]-u[1]*w_[0]); l = math.hypot(*m) or 1
        return " ".join(f"{q/l:.2f}" for q in m)
    s = "solid winter\n" + "".join(f"facet normal {normal(t)}\nouter loop\n{v(t[0])}\n{v(t[1])}\n{v(t[2])}\nendloop\nendfacet\n" for t in T) + "endsolid winter\n"
    (ART / "winter.stl").write_text(s); print("winter.stl", len(T), "triangles", len(s) // 1024, "KB")
if __name__ == "__main__": ask(); answer(); solid(); print([round(v, 1) for v in past], real, model)
