"""The banner: last winter's flu, one line for each state, drawn from the CDC data in Curavista."""
import sys, pandas as pd
from kit import *
DATA = Path(sys.argv[1] if len(sys.argv) > 1 else HERE.parents[1] / "curavista") / "data/clean/hospital.csv"
d = pd.read_csv(DATA, parse_dates=["week"])
d = d[d.week.between("2025-10-04", "2026-05-02")]
p = d.pivot(index="place", columns="week", values="flu_admissions").fillna(0)
p = p.div(p.max(axis=1), axis=0)
wk = range(p.shape[1]); early = (p * list(wk)).sum(axis=1) / p.sum(axis=1)
p = p.loc[early.sort_values().index]                 # where the wave came first is at the back

def banner():
    W, H, X0, X1, UP = 1200, 660, -20, 1220, 92
    N = len(p); top, gap = 306, 6.75
    x = [mix(X0, X1, i / (p.shape[1] - 1)) for i in wk]
    css = "@keyframes up{from{transform:scaleY(0)}}@keyframes sway{to{transform:scaleY(.8)}}.r{animation:up 1.5s cubic-bezier(.2,.8,.2,1) backwards,sway 5s ease-in-out infinite alternate}@keyframes scan{0%{transform:translateX(-300px)}75%,100%{transform:translateX(1500px)}}.scan{animation:scan 10s linear 2s infinite backwards}"
    ridges, lines = "", ""
    for i, (place, row) in enumerate(p.iterrows()):
        c = curve([(a, -v * UP) for a, v in zip(x, row)]); y = top + i * gap; f = i / (N - 1)
        t = f"animation-delay:{i*.035:.2f}s,{i*.16+1.6:.2f}s"
        ridges += f'<g transform="translate(0 {n(y)})"><g class="r" style="{t}"><path d="{c}V60H-20Z" fill="url(#fill)"/><path id="l{i}" d="{c}" fill="none" stroke="url(#line)" stroke-width="{mix(1.1,2,f):.2f}"/></g></g>'
    defs = f'''<linearGradient id="line" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="-{UP}"><stop stop-color="#6d1420"/><stop offset=".25" stop-color="#a02a30"/><stop offset=".62" stop-color="#e07a58"/><stop offset="1" stop-color="#ffe3bd"/></linearGradient>
<linearGradient id="fill" gradientUnits="userSpaceOnUse" x1="0" y1="20" x2="0" y2="-{UP}"><stop stop-color="#12090c"/><stop offset=".6" stop-color="#260a11"/><stop offset="1" stop-color="#51101b"/></linearGradient>
<radialGradient id="beam"><stop stop-color="#ffd9a8" stop-opacity=".3"/><stop offset=".5" stop-color="#ffb98a" stop-opacity=".1"/><stop offset="1" stop-color="#ffb98a" stop-opacity="0"/></radialGradient>
<linearGradient id="foot" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#12090c" stop-opacity="0"/><stop offset="1" stop-color="#12090c"/></linearGradient>
<linearGradient id="ink" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fffaf1"/><stop offset="1" stop-color="#f3cfa9"/></linearGradient>'''
    body = ridges + '<ellipse class="scan" cy="480" rx="230" ry="190" fill="url(#beam)"/>' + f'<rect y="560" width="{W}" height="100" fill="url(#foot)"/>'
    body += type_("Shivani Sreejith", 600, 146, 136, "url(#ink)", anchor="middle")
    body += type_("AI/ML & DATA SCIENCE ENGINEER", 600, 202, 25, GOLD, "bold", "middle", 7)
    body += type_("Every line is one state's flu winter, from real CDC data", 40, 634, 19, MUTE, "text") + type_("Oct 2025 to May 2026", 1160, 634, 19, MUTE, "text", "end")
    card("banner", W, H, "Shivani Sreejith, AI/ML and Data Science Engineer. Behind the name, 52 glowing lines show last winter's flu wave in every US state, DC and Puerto Rico.",
         [(600, 330, 620, "#a3142a", .75, 11), (180, 60, 460, "#572b36", .95, 14), (1040, 90, 480, "#75020f", .85, 13), (640, 210, 300, "#d8744c", .38, 9), (1130, 420, 340, "#41616a", .3, 16)], body, css, defs, r=24)
if __name__ == "__main__": banner(); print(len(p), "places", list(p.index[:3]), list(p.index[-3:]))
