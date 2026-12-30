"""The cards under the banner."""
from kit import *
B = lambda x, y, s, sz=16, c=MUTE, a="start", f="text", t=0: type_(s, x, y, sz, c, f, a, t)

def about():
    past = [(0,176),(34,168),(68,178),(102,160),(136,166),(170,140),(204,148),(238,118),(272,126),(306,104)]
    mid = [(306,104),(348,84),(390,70),(432,48),(474,36)]
    hi = [(306,104),(348,66),(390,40),(432,8),(474,-14)]; lo = [(306,104),(348,102),(390,100),(432,88),(474,86)]
    fan = curve(hi) + "L" + curve(lo[::-1])[1:] + "Z"
    css = "@keyframes d{0%{stroke-dashoffset:1}35%,100%{stroke-dashoffset:0}}@keyframes f{0%,33%{opacity:0;transform:scaleX(.1)}52%,100%{opacity:1;transform:none}}.d{stroke-dasharray:1;animation:d 9s ease-in-out infinite}.f{transform-origin:306px 0;animation:f 9s ease-out infinite}@keyframes p{50%{r:9px}}.p{animation:p 1.6s ease-in-out infinite}"
    body = f'<g transform="translate(12 122)"><path class="f" d="{fan}" fill="{EMBER}" fill-opacity=".34"/><path class="d" pathLength="1" d="{curve(past)}" fill="none" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/><path class="f" d="{curve(mid)}" fill="none" stroke="#ffe3bd" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/><circle class="p" cx="306" cy="104" r="6" fill="#fff3df"/></g>'
    body += type_("I build models that", 28, 58, 34, CREAM) + type_("see the week ahead", 28, 98, 34, CREAM)
    body += B(28, 128, "Forecasting, machine learning and full web apps")
    card("about", 498, 310, "I build models that see the week ahead. Forecasting, machine learning and full web apps.", [(430, 60, 260, RUBY, .9, 9), (80, 290, 260, "#572b36", .9, 12), (330, 260, 180, "#c8503f", .4, 8)], body, css)

def rows():
    from banner import p
    big = p.loc[["NY", "PA", "FL", "IL", "TX", "OH", "CA", "GA", "WA"]].to_numpy()
    W, cols, rws = 340, 24, 9
    css = "@keyframes t{0%,100%{opacity:.16}45%{opacity:1}}rect.t{animation:t 5s ease-in-out infinite}"
    b = ""
    for r in range(rws):
        for c in range(cols):
            v = big[r][c + 3]
            col = ["#51080d", "#8a1c26", "#c8503f", "#f0b98a"][int(v > .15) + int(v > .35) + int(v > .65)]
            b += f'<rect class="t" x="{28+c*12}" y="{178+r*12}" width="9" height="9" rx="2" fill="{col}" style="animation-delay:{-(c*.16+r*.09):.2f}s"/>'
    b += type_("17,270", 26, 80, 56, CREAM, "bold") + B(28, 108, "weekly hospital reports from the CDC,") + B(28, 130, "cleaned and tested before any model")
    card("data", W, 310, "17,270 weekly hospital reports from the CDC, cleaned and tested before any model sees them. The grid shows last winter's flu in nine large states.", [(300, 40, 200, "#572b36", .95, 10), (40, 280, 200, RUBY, .7, 12)], b, css)

def product():
    W, H = 842, 400; css = "@keyframes w{0%,8%{opacity:.1}16%,88%{opacity:1}100%{opacity:.1}}.w{animation:w 12s ease-in-out infinite backwards}@keyframes gl{50%{opacity:.45}}.gl{animation:gl 3s ease-in-out infinite}@keyframes go{50%{transform:translateX(5px)}}.go{animation:go 1.6s ease-in-out infinite}"
    x0, y0 = 424, 118; b = '<path d="M0 400V330C160 300 260 330 420 318S700 290 842 322V400Z" fill="#170a0d"/>'
    b += f'<circle cx="640" cy="96" r="120" fill="url(#halo)"/>'
    b += f'<path d="M{x0-54} 196h70v170h-70zM{x0+372} 176h74v190h-74z" fill="#2a0d13"/>'
    b += "".join(f'<rect x="{x}" y="{y}" width="12" height="16" rx="1.5" fill="#6b2a2e"/>' for x in (x0-42, x0-20) for y in range(214, 340, 32)) + "".join(f'<rect x="{x}" y="{y}" width="12" height="16" rx="1.5" fill="#6b2a2e"/>' for x in (x0+388, x0+410) for y in range(196, 340, 32))
    b += f'<rect x="{x0}" y="{y0}" width="372" height="250" rx="4" fill="url(#wall)"/><rect x="{x0-8}" y="{y0-8}" width="388" height="10" rx="2" fill="#a8434a"/><rect x="{x0+158}" y="{y0-58}" width="56" height="50" rx="5" fill="#571620"/><path class="gl" d="M{x0+180} {y0-50}h12v11h11v12h-11v11h-12v-11h-11v-12h11z" fill="#ffd2a4"/>'
    hs = [2, 3, 2, 3, 3, 4, 3, 4, 4]            # a calm autumn, then the four weeks ahead
    for c in range(13):
        for r in range(5):
            x, y = x0 + 14 + c * 26.8, y0 + 178 - r * 40; ahead = c > 8; on = (5 if c in (10, 11) else 4) if ahead else hs[c]
            b += f'<rect x="{n(x)}" y="{y}" width="20" height="28" rx="2" fill="#1c090d"/>'
            if r < on: b += f'<g class="w" style="animation-delay:{c*.34+r*.12:.2f}s"><rect x="{n(x)}" y="{y}" width="20" height="28" rx="2" fill="{"#ff9d63" if ahead else "#f3dcb8"}"/><path d="M{n(x+10)} {y}v28M{n(x)} {y+10}h20" stroke="#3a1118" stroke-width="1.6"/></g>'
    b += f'<rect x="{x0+150}" y="{y0+212}" width="72" height="38" fill="#ffe3bd"/><path d="M{x0+186} {y0+212}v38" stroke="#571620" stroke-width="4"/><rect x="{x0+136}" y="{y0+206}" width="100" height="7" rx="2" fill="#a8434a"/><path d="M0 368H842V400H0Z" fill="#10070a"/>'
    b += '<g transform="translate(708 342)"><path d="M0 0h54v26H0zM54 7h15l12 11v8H54z" fill="#f4eadb"/><path d="M58 10h10l7 8H58z" fill="#2a0d13"/><path d="M0 16h81v4H0z" fill="#b3363a"/><circle cx="16" cy="27" r="7" fill="#10070a" stroke="#887d77" stroke-width="2.5"/><circle cx="64" cy="27" r="7" fill="#10070a" stroke="#887d77" stroke-width="2.5"/><rect class="gl" x="42" y="-5" width="11" height="5" rx="2" fill="#ff9d63"/></g>'
    b += type_("Curavista", 34, 92, 62, CREAM) + B(36, 134, "See which weeks a hospital will be short", 18, "#ead8c8") + B(36, 159, "of staff, and fix them before they come.", 18, "#ead8c8")
    b += B(36, 206, "A full web app: data, forecasts,", 16) + B(36, 228, "back end, website and sign-in.", 16)
    b += f'<rect x="36" y="262" width="214" height="50" rx="25" fill="{GOLD}"/>' + type_("Open the live demo", 58, 293, 17, "#2b0307", "bold") + '<path class="go" d="M222 287h14M230 281l6 6l-6 6" fill="none" stroke="#2b0307" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
    card("curavista", W, H, "Curavista: see which weeks a hospital will be short of staff, and fix them before they come. Open the live demo.", [(620, 90, 380, "#8a1220", .85, 11), (90, 330, 320, "#572b36", .95, 13), (820, 300, 260, "#c8503f", .3, 9)], b, css,
         '<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#571620"/><stop offset="1" stop-color="#34101a"/></linearGradient><radialGradient id="halo"><stop stop-color="#ffb27a" stop-opacity=".5"/><stop offset="1" stop-color="#ffb27a" stop-opacity="0"/></radialGradient>')

def race():
    M = [("LightGBM", 1.67), ("With virus variants", 1.67), ("Chronos-2", 1.72), ("Exponential smoothing", 1.85), ("ARIMA", 1.87), ("Nothing changes", 1.95), ("Prophet", 2.53)]
    css = "@keyframes grow{0%{stroke-dashoffset:1}14%,100%{stroke-dashoffset:0}}.g{stroke-dasharray:1 2;animation:grow 12s cubic-bezier(.2,.8,.2,1) infinite backwards}"
    b = type_("Seven forecasts raced", 28, 52, 31, CREAM) + B(28, 78, "Average miss in percentage points. Shorter is better.", 15)
    for i, (m, v) in enumerate(M):
        y = 98 + i * 28; w = v / 2.53 * 236; win = i == 0
        b += B(176, y + 15, m, 14.5, CREAM if win else MUTE, "end", "bold" if win else "text") + f'<path class="g" pathLength="1" style="animation-delay:{i*.12:.2f}s" d="M186 {y+10}h{w:.0f}" fill="none" stroke="{GOLD if win else "#8f3036"}" stroke-width="20"/>' + B(186 + w + 9, y + 15, f"{v:.2f}", 14.5, CREAM, "start", "bold")
    card("race", 498, 310, "Seven forecasts raced. Average miss in percentage points: " + ", ".join(f"{m} {v}" for m, v in M), [(460, 20, 240, "#572b36", .95, 12), (40, 300, 260, RUBY, .75, 10)], b, css)

def lock():
    css = "@keyframes h{0%,20%{opacity:0}30%,90%{opacity:1}100%{opacity:0}}.h{animation:h 7s ease-in-out infinite}@keyframes s{0%,14%{transform:translateY(-9px)}24%,92%{transform:none}100%{transform:translateY(-9px)}}.s{animation:s 7s ease-in-out infinite}"
    b = type_("55 tests", 26, 80, 56, CREAM, "bold") + B(28, 108, "Some of them try to break in and read") + B(28, 130, "another hospital's rows. They can't.")
    for r in range(5):
        y = 160 + r * 25; mine = r == 2
        b += f'<rect x="28" y="{y}" width="284" height="19" rx="4" fill="{"#7d2028" if mine else "#2a1016"}"/>'
        cells = "".join(f'<rect x="{38+c*68}" y="{y+6.5}" width="{[42,30,48,34][(r+c)%4]}" height="6" rx="3" fill="{"#ffe3bd" if mine else "#a8655f"}"/>' for c in range(4))
        b += cells + ("" if mine else f'<rect class="h" x="28" y="{y}" width="284" height="19" rx="4" fill="url(#no)"/>')
    b += f'<g transform="translate(170 218)"><circle r="31" fill="#130c0e" stroke="{GOLD}" stroke-width="1.5"/><path class="s" d="M-8 -2v-6a8 8 0 0 1 16 0v6" fill="none" stroke="{GOLD}" stroke-width="4"/><rect x="-13" y="-3" width="26" height="19" rx="4" fill="{GOLD}"/><circle cy="6" r="3" fill="#2b0307"/></g>'
    card("tests", 340, 310, "55 tests. Some of them try to break in and read another hospital's rows. They can't.", [(300, 30, 200, RUBY, .85, 11), (30, 290, 210, "#41616a", .42, 13)], b, css, '<pattern id="no" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="9" height="9" fill="#1d0b10"/><rect width="3" height="9" fill="#43171f"/></pattern>')

def pill(name, label, icon, hue):
    w = 197; d = (f'<g transform="translate(24 17) scale(.92)">{icon}</g>')
    card(name, w, 56, label, [(w*.8, 6, 90, hue, .95, 7), (10, 60, 70, "#572b36", .9, 9)], d + type_(label, 58, 34, 17, CREAM, "bold"), r=28)

if __name__ == "__main__":
    about(); rows(); product(); race(); lock()
    line = lambda p: f'<path d="{p}" fill="none" stroke="{GOLD}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
    pill("go-demo", "Live demo", line("M4 3l16 9l-16 9z"), RUBY)
    pill("go-code", "Read the code", line("M8 5l-6 7l6 7M16 5l6 7l-6 7"), "#8a3a2c")
    pill("go-3d", "Turn it in 3D", line("M12 2l9 5v10l-9 5l-9-5V7zM3 7l9 5l9-5M12 12v10"), "#41616a")
    pill("go-linkedin", "LinkedIn", line("M3 3h18v18H3zM8 11v6M8 7.4v.1M12 17v-6M12 14q0-3 2.500-3t2.500 3v3"), RUBY)
