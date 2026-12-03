"""Draw the two animated figures on the profile page from real data.

Input:  HD146233_Hbeta_normalized.txt  observed spectrum of 18 Scorpii (ELODIE)
        hbeta_fit_6000K.txt            the same line with the best-fitting model
Output: header.svg, header-narrow.svg, fit.svg

Run:    python build_art.py            (standard library only)
"""

from collections import defaultdict
from math import cos, radians, sin
from pathlib import Path

HERE = Path(__file__).resolve().parent

BG, INK, SOFT, RULE = "#070b14", "#f2f6fc", "#9fb0c8", "#26334a"
CYAN, BLUE, AMBER = "#5fd4f4", "#1b8fe0", "#ffb454"
FONT = 'text{font-family:"Segoe UI",-apple-system,"Helvetica Neue",Arial,sans-serif}'

NAME = "Fardin Abdullah"
STUDY = ["Computer science and engineering,", "with astronomy and astrophysics"]
MOTTO = ["Understand the fundamentals.", "Build the systems.",
         "Advance the science.", "Engineer the future."]

LO, HI = 4800.0, 4900.0
HBETA = 4861.35            # air wavelength, angstroms
RAW_OFFSET = 1.54          # angstroms between model and star before correction
START, SPAN = 110.0, 320.0  # the spectrum runs clockwise, leaving a gap at the bottom
TURN = 16                  # seconds for one sweep of the scanner


def load(name):
    lines = (HERE / name).read_text().splitlines()
    return [tuple(map(float, s.split())) for s in lines if s and not s.startswith("#")]


def angle(wave):
    return START + (wave - LO) / (HI - LO) * SPAN


def polar(r, deg):
    return f"{r * cos(radians(deg)):.1f} {r * sin(radians(deg)):.1f}"


def arc(r, a, b):
    return f"M{polar(r, a)}A{r} {r} 0 {int(b - a > 180)} 1 {polar(r, b)}"


def ring(rows):
    """The spectrum wrapped round a circle, centred on 0,0 with radius about 250."""
    levels = defaultdict(list)
    for i in range(0, len(rows) - 1, 2):
        depth = 1 - min(rows[i][1], rows[i + 1][1])
        level = round(max(0.0, min(1.0, depth * 1.25)) * 12)
        if level:
            a = angle(rows[i][0])
            levels[level].append(f"M{polar(150, a)}L{polar(192, a)}")
    bars = "".join(f'<path d="{"".join(d)}" stroke-opacity="{n / 12:.2f}"/>'
                   for n, d in sorted(levels.items()))
    curve = "M" + "L".join(polar(200 + 30 * f, angle(w)) for w, f in rows[::2])
    ticks = "".join(f"M{polar(240, angle(w))}L{polar(250 if w % 10 == 0 else 245, angle(w))}"
                    for w in range(int(LO), int(HI) + 1))
    hb = angle(HBETA)
    x, y = (250 * cos(radians(hb)), 250 * sin(radians(hb)))
    return f'''<circle class="glow" r="150" fill="url(#halo)"/>
<circle r="44" fill="url(#star)"/>
<circle class="spin" r="100" fill="none" stroke="{CYAN}" stroke-opacity=".55" stroke-width="2" stroke-dasharray="94.2 62.9 20.9 31.4"/>
<circle class="spin back" r="118" fill="none" stroke="{RULE}" stroke-width="9" stroke-dasharray="2 10.36"/>
<path d="{arc(171, START, START + SPAN)}" fill="none" stroke="url(#band)" stroke-width="42"/>
<g stroke="#03060c" stroke-width="1.1" fill="none">{bars}</g>
<path class="curve" pathLength="1" d="{curve}" fill="none" stroke="{CYAN}" stroke-width="1.7" stroke-linejoin="round"/>
<path d="{ticks}" stroke="{SOFT}" stroke-opacity=".6" stroke-width="1.4"/>
<g class="sweep"><path d="M{polar(52, 62)}L{polar(250, 62)}A250 250 0 0 1 {polar(250, 90)}L{polar(52, 90)}A52 52 0 0 0 {polar(52, 62)}Z" fill="url(#beam)"/><path d="M{polar(52, 90)}L{polar(250, 90)}" stroke="{CYAN}" stroke-width="2"/></g>
<path d="M{polar(146, hb)}L{polar(254, hb)}" stroke="{AMBER}" stroke-width="3"/>
<path d="M{x:.1f} {y:.1f}l18 -18h22" fill="none" stroke="{AMBER}" stroke-width="2"/>
<circle class="ping" cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{AMBER}"/>
<text x="{x + 46:.1f}" y="{y - 16:.1f}" font-size="25" font-weight="600" fill="{AMBER}">Hβ</text>
<text x="{x + 46:.1f}" y="{y + 10:.1f}" font-size="20" fill="{AMBER}">4861 Å</text>
<text x="-78" y="274" text-anchor="end" font-size="20" fill="{SOFT}">4800 Å</text>
<text x="78" y="274" font-size="20" fill="{SOFT}">4900 Å</text>'''


def header(rows, narrow):
    w, h = (640, 1040) if narrow else (1200, 580)
    cx, cy = (320, 490) if narrow else (890, 290)
    x, top = (48, 92) if narrow else (56, 164)
    motto_top = 838 if narrow else 336
    ping = TURN * (angle(HBETA) - 90) / 360
    study = "".join(f'<text x="{x}" y="{top + 50 + 36 * i}" font-size="28" fill="{SOFT}">{s}</text>'
                    for i, s in enumerate(STUDY))
    motto = "".join(
        f'<g class="line" style="animation-delay:{i * TURN / 4:g}s"><path d="M{x + 1.5} {motto_top + 46 * i - 23}v29" stroke="{CYAN}" stroke-width="3"/></g>'
        f'<text class="say" style="animation-delay:{i * TURN / 4:g}s" x="{x + 20}" y="{motto_top + 46 * i}" font-size="30">{s}</text>'
        for i, s in enumerate(MOTTO))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">{NAME}. {" ".join(STUDY)}. {" ".join(MOTTO)}</title>
<desc id="d">The measured spectrum of the star 18 Scorpii from 4800 to 4900 angstroms, wrapped into a ring around a star, with the hydrogen beta line marked.</desc>
<defs>
<linearGradient id="band" gradientUnits="userSpaceOnUse" x1="-190" y1="0" x2="190" y2="0"><stop stop-color="{BLUE}"/><stop offset="1" stop-color="#2fd0ea"/></linearGradient>
<radialGradient id="star"><stop stop-color="#fffdf5"/><stop offset=".6" stop-color="#ffeec4"/><stop offset="1" stop-color="{AMBER}"/></radialGradient>
<radialGradient id="halo"><stop offset=".2" stop-color="{AMBER}" stop-opacity=".5"/><stop offset=".55" stop-color="{AMBER}" stop-opacity=".1"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>
<linearGradient id="beam" gradientUnits="userSpaceOnUse" x1="117" y1="221" x2="0" y2="250"><stop stop-color="{CYAN}" stop-opacity="0"/><stop offset="1" stop-color="{CYAN}" stop-opacity=".3"/></linearGradient>
</defs>
<style>
{FONT}
.say{{fill:{INK};animation:say {TURN}s linear infinite both}}
.line{{animation:line {TURN}s linear infinite both}}
.curve{{stroke-dasharray:1;animation:draw 3s ease-out both}}
.glow{{animation:glow 8s ease-in-out infinite}}
.spin{{animation:turn 80s linear infinite}}
.back{{animation-duration:120s;animation-direction:reverse}}
.sweep{{animation:turn {TURN}s linear infinite}}
.ping{{transform-box:fill-box;transform-origin:center;animation:ping {TURN}s ease-out {ping:.2f}s infinite}}
@keyframes say{{0%,26%,100%{{fill:{SOFT}}}2%,23%{{fill:{INK}}}}}
@keyframes line{{0%,26%,100%{{opacity:0}}2%,23%{{opacity:1}}}}
@keyframes draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
@keyframes glow{{50%{{opacity:.6}}}}
@keyframes turn{{to{{transform:rotate(360deg)}}}}
@keyframes ping{{0%{{transform:scale(2.6)}}9%,100%{{transform:scale(1)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.curve{{stroke-dasharray:none}}.sweep{{display:none}}}}
</style>
<rect width="{w}" height="{h}" rx="14" fill="{BG}"/>
<text x="{x - 3}" y="{top}" font-size="{70 if narrow else 72}" font-weight="650" letter-spacing="-1.5" fill="{INK}">{NAME}</text>
{study}
{motto}
<g transform="translate({cx} {cy})">
{ring(rows)}
</g>
</svg>
'''


def fit(rows):
    """The model slides by the real offset, from the first comparison to the corrected one."""
    w, h, x0, x1, y0, y1 = 760, 470, 40, 720, 130, 396
    lo, hi = 4853.0, 4870.0
    scale = (x1 - x0) / (hi - lo)
    px = lambda v: x0 + (v - lo) * scale
    py = lambda f: y1 - f / 1.08 * (y1 - y0)
    star = "M" + "L".join(f"{px(v):.1f} {py(o):.1f}" for v, o, _ in rows if lo <= v <= hi)
    model = "M" + "L".join(f"{px(v):.1f} {py(m):.1f}" for v, _, m in rows)
    ticks = "".join(f'<path d="M{px(v):.1f} {y1}v7" stroke="{SOFT}" stroke-width="1.5"/>'
                    f'<text x="{px(v):.1f}" y="{y1 + 31}" text-anchor="middle" font-size="20" fill="{SOFT}">{v} Å</text>'
                    for v in (4855, 4860, 4865))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">Correcting the wavelengths moves the temperature from 7000 K to 6000 K</title>
<desc id="d">The hydrogen beta line of 18 Scorpii and a model spectrum. At first the model sits 1.54 angstroms too far right. Once both use the same wavelength frame, the two lines overlap. The published temperature is 5823 K.</desc>
<defs><clipPath id="c"><path d="M{x0} {y0 - 10}H{x1}V{y1}H{x0}z"/></clipPath></defs>
<style>
{FONT}
.model{{animation:slide 12s ease-in-out infinite}}
.before{{opacity:0;animation:before 12s linear infinite}}
.after{{animation:after 12s linear infinite}}
@keyframes slide{{0%,28%,100%{{transform:translateX({RAW_OFFSET * scale:.1f}px)}}44%,94%{{transform:none}}}}
@keyframes before{{0%,32%,100%{{opacity:1}}36%,96%{{opacity:0}}}}
@keyframes after{{0%,36%,98%,100%{{opacity:0}}40%,94%{{opacity:1}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<rect width="{w}" height="{h}" rx="14" fill="{BG}"/>
<g class="before"><text x="{x0}" y="62" font-size="42" font-weight="650" fill="{INK}">7000 K</text><text x="{x0 + 154}" y="60" font-size="23" fill="{SOFT}">first fit, lines 1.54 Å apart</text></g>
<g class="after"><text x="{x0}" y="62" font-size="42" font-weight="650" fill="{INK}">6000 K</text><text x="{x0 + 154}" y="60" font-size="23" fill="{SOFT}">corrected fit, published value 5823 K</text></g>
<path d="M{x0} 94h26" stroke="{CYAN}" stroke-width="3"/><text x="{x0 + 36}" y="101" font-size="20" fill="{CYAN}">18 Scorpii, observed</text>
<path d="M{x0 + 270} 94h26" stroke="{AMBER}" stroke-width="3"/><text x="{x0 + 306}" y="101" font-size="20" fill="{AMBER}">PHOENIX model, 6000 K</text>
<path d="M{x0} {y1}H{x1}" stroke="{RULE}" stroke-width="2"/>{ticks}
<g clip-path="url(#c)" fill="none" stroke-linejoin="round"><path d="{star}" stroke="{CYAN}" stroke-width="2.2"/><g class="model"><path d="{model}" stroke="{AMBER}" stroke-width="2.6"/></g></g>
</svg>
'''


if __name__ == "__main__":
    spectrum = load("HD146233_Hbeta_normalized.txt")
    figures = {
        "header.svg": header(spectrum, narrow=False),
        "header-narrow.svg": header(spectrum, narrow=True),
        "fit.svg": fit(load("hbeta_fit_6000K.txt")),
    }
    for name, svg in figures.items():
        (HERE / name).write_text(svg, encoding="utf-8", newline="\n")
        print(name, f"{len(svg.encode()) / 1024:.0f} KB")
