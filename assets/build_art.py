"""Draw the animated figures on the profile page.

Input:  HD146233_Hbeta_normalized.txt  observed spectrum of 18 Scorpii (ELODIE)
        hbeta_fit_6000K.txt            the same line with the best-fitting model
        sky.txt, union3.txt            written by prepare_data.py
Output: header.svg, header-narrow.svg, fit.svg, galaxy.svg, supernovae.svg

The galaxy is simulated. Everything else is measured data.

Run:    python build_art.py            (standard library only)
"""

import random
from collections import defaultdict
from math import cos, log, log10, pi, radians, sin, tan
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
OPEN = 6.6                 # seconds of opening sequence before the scanner starts
SCO18 = (-116.0947, -8.3694)  # right ascension and declination, degrees
ZOOM = 7


def load(name):
    lines = (HERE / name).read_text().splitlines()
    return [tuple(map(float, s.split())) for s in lines if s and not s.startswith("#")]


def angle(wave):
    return START + (wave - LO) / (HI - LO) * SPAN


def polar(r, deg):
    return f"{r * cos(radians(deg)):.1f} {r * sin(radians(deg)):.1f}"


def arc(r, a, b):
    return f"M{polar(r, a)}A{r} {r} 0 {int(b - a > 180)} 1 {polar(r, b)}"


def project(ra, dec):
    """Stereographic sky map centred on 18 Scorpii, north up and east left."""
    a, d, d0 = radians(ra - SCO18[0]), radians(dec), radians(SCO18[1])
    k = 2 * 6.2 * 180 / pi / (1 + sin(d0) * sin(d) + cos(d0) * cos(d) * cos(a))
    return (-k * cos(d) * sin(a),
            -k * (cos(d0) * sin(d) - sin(d0) * cos(d) * cos(a)))


def night_sky(cx, cy, w, h):
    sizes, shape = defaultdict(list), []
    for row in (HERE / "sky.txt").read_text().splitlines():
        kind, *v = row.split()
        if kind == "star":
            x, y = project(float(v[0]), float(v[1]))
            if -cx < x < w - cx and -cy < y < h - cy:
                mag = float(v[2])
                sizes[max(0, min(4, round(mag))) if mag <= 4.5 else 5].append(f"M{x:.1f} {y:.1f}h0")
        elif kind == "line":
            (a, b), (c, d) = project(*map(float, v[:2])), project(*map(float, v[2:]))
            shape.append(f"M{a:.1f} {b:.1f}L{c:.1f} {d:.1f}")
    stars = "".join(f'<path{' class="faint"' if m == 5 else ""} d="{"".join(d)}" stroke-width="{4.6 - 0.72 * m:.1f}" stroke-opacity="{1 - 0.11 * m:.2f}"/>'
                    for m, d in sorted(sizes.items()))
    return f'''<g class="sky"><g class="shape" stroke="{CYAN}" stroke-width="1.4" fill="none">{"".join(f'<path pathLength="1" d="{d}" style="animation-delay:{0.3 + 0.1 * i:.1f}s"/>' for i, d in enumerate(shape))}</g>
<g stroke="#e8f0ff" stroke-linecap="round" fill="none">{stars}</g></g>
<g class="lock"><path d="M-26 -14V-26H-14M14 -26H26V-14M26 14V26H14M-14 26H-26V14" fill="none" stroke="{AMBER}" stroke-width="2.5"/></g>
<circle class="found" r="4" fill="{AMBER}"/>
<g class="found"><text x="42" y="-2" font-size="26" font-weight="600" fill="{AMBER}">18 Scorpii</text><text x="42" y="26" font-size="20" fill="{SOFT}">46 light-years away</text></g>'''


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
    return f'''<circle class="flash" r="44" fill="none" stroke="#fff3d6" stroke-width="3"/>
<g class="ignite"><circle class="glow" r="150" fill="url(#halo)"/>
<circle r="44" fill="url(#star)"/></g>
<mask id="m" maskUnits="userSpaceOnUse" x="-260" y="-260" width="520" height="520"><path class="unroll" pathLength="1" d="{arc(171, START, START + SPAN)}" fill="none" stroke="#fff" stroke-width="60"/></mask>
<g class="dial">
<circle class="spin" r="100" fill="none" stroke="{CYAN}" stroke-opacity=".55" stroke-width="2" stroke-dasharray="94.2 62.9 20.9 31.4"/>
<circle class="spin back" r="118" fill="none" stroke="{RULE}" stroke-width="9" stroke-dasharray="2 10.36"/></g>
<g mask="url(#m)"><path d="{arc(171, START, START + SPAN)}" fill="none" stroke="url(#band)" stroke-width="42"/>
<g stroke="#03060c" stroke-width="1.1" fill="none">{bars}</g></g>
<path class="curve" pathLength="1" d="{curve}" fill="none" stroke="{CYAN}" stroke-width="1.7" stroke-linejoin="round"/>
<g class="dial"><path d="{ticks}" stroke="{SOFT}" stroke-opacity=".6" stroke-width="1.4"/>
<g class="sweep"><path d="M{polar(52, 62)}L{polar(250, 62)}A250 250 0 0 1 {polar(250, 90)}L{polar(52, 90)}A52 52 0 0 0 {polar(52, 62)}Z" fill="url(#beam)"/><path d="M{polar(52, 90)}L{polar(250, 90)}" stroke="{CYAN}" stroke-width="2"/></g>
<path d="M{polar(146, hb)}L{polar(254, hb)}" stroke="{AMBER}" stroke-width="3"/>
<path d="M{x:.1f} {y:.1f}l18 -18h22" fill="none" stroke="{AMBER}" stroke-width="2"/>
<circle class="ping" cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{AMBER}"/>
<text x="{x + 46:.1f}" y="{y - 16:.1f}" font-size="25" font-weight="600" fill="{AMBER}">Hβ</text>
<text x="{x + 46:.1f}" y="{y + 10:.1f}" font-size="20" fill="{AMBER}">4861 Å</text>
<text x="-78" y="274" text-anchor="end" font-size="20" fill="{SOFT}">4800 Å</text>
<text x="78" y="274" font-size="20" fill="{SOFT}">4900 Å</text></g>'''


def header(rows, narrow):
    w, h = (640, 1040) if narrow else (1200, 580)
    cx, cy = (320, 490) if narrow else (890, 290)
    x, top = (48, 92) if narrow else (56, 164)
    motto_top = 838 if narrow else 336
    ping = OPEN + TURN * (angle(HBETA) - 90) / 360
    study = "".join(f'<text x="{x}" y="{top + 50 + 36 * i}" font-size="28" fill="{SOFT}">{s}</text>'
                    for i, s in enumerate(STUDY))
    motto = "".join(
        f'<g class="line" style="animation-delay:{OPEN + i * TURN / 4:g}s"><path d="M{x + 1.5} {motto_top + 46 * i - 23}v29" stroke="{CYAN}" stroke-width="3"/></g>'
        f'<text class="say" style="animation-delay:{OPEN + i * TURN / 4:g}s" x="{x + 20}" y="{motto_top + 46 * i}" font-size="30">{s}</text>'
        for i, s in enumerate(MOTTO))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">{NAME}. {" ".join(STUDY)}. {" ".join(MOTTO)}</title>
<desc id="d">The night sky around Scorpius. The view flies into the star 18 Scorpii, and its measured spectrum from 4800 to 4900 angstroms unrolls into a ring, with the hydrogen beta line marked.</desc>
<defs>
<linearGradient id="band" gradientUnits="userSpaceOnUse" x1="-190" y1="0" x2="190" y2="0"><stop stop-color="{BLUE}"/><stop offset="1" stop-color="#2fd0ea"/></linearGradient>
<radialGradient id="star"><stop stop-color="#fffdf5"/><stop offset=".6" stop-color="#ffeec4"/><stop offset="1" stop-color="{AMBER}"/></radialGradient>
<radialGradient id="halo"><stop offset=".2" stop-color="{AMBER}" stop-opacity=".5"/><stop offset=".55" stop-color="{AMBER}" stop-opacity=".1"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>
<linearGradient id="beam" gradientUnits="userSpaceOnUse" x1="117" y1="221" x2="0" y2="250"><stop stop-color="{CYAN}" stop-opacity="0"/><stop offset="1" stop-color="{CYAN}" stop-opacity=".3"/></linearGradient>
<linearGradient id="shade"{' x2="0" y2="1"' if narrow else ''}><stop stop-color="{BG}" stop-opacity=".85"/><stop offset="{.16 if narrow else .4}" stop-color="{BG}" stop-opacity="{.8 if narrow else .7}"/><stop offset="{.24 if narrow else .56}" stop-color="{BG}" stop-opacity="0"/>{f'<stop offset=".74" stop-color="{BG}" stop-opacity="0"/><stop offset=".8" stop-color="{BG}" stop-opacity=".8"/>' if narrow else ''}</linearGradient>
<clipPath id="panel"><rect width="{w}" height="{h}" rx="14"/></clipPath>
</defs>
<style>
{FONT}
.say{{fill:{INK};animation:say {TURN}s linear infinite both}}
.line{{animation:line {TURN}s linear infinite both}}
.sky path{{vector-effect:non-scaling-stroke}}
.sky{{transform:scale({ZOOM});opacity:.75;animation:fly 1.9s cubic-bezier(.7,0,.25,1) 2.9s both}}
.faint{{animation:show 1.5s linear 3s both}}
.shape{{opacity:0;animation:hide 1s linear 3.1s both}}
.shape path{{stroke-dasharray:1;animation:draw .3s linear both}}
.lock{{opacity:0;animation:lock 2.6s ease-out 1.3s both}}
.found{{opacity:0;animation:found 1.9s linear 1.9s both}}
.ignite{{animation:ignite 1.7s cubic-bezier(.6,0,.2,1) 3.1s both}}
.flash{{opacity:0;animation:flash 1.3s ease-out 4.3s both}}
.unroll{{stroke-dasharray:1;animation:draw 1.8s cubic-bezier(.5,0,.2,1) 4.7s both}}
.dial{{animation:show .8s linear 5.6s both}}
.curve{{stroke-dasharray:1;animation:draw 2s ease-out 5s both}}
.glow{{animation:glow 8s ease-in-out infinite}}
.spin{{animation:turn 80s linear infinite}}
.back{{animation-duration:120s;animation-direction:reverse}}
.sweep{{animation:turn {TURN}s linear {OPEN}s infinite}}
.ping{{transform-box:fill-box;transform-origin:center;animation:ping {TURN}s ease-out {ping:.2f}s infinite}}
@keyframes say{{0%,26%,100%{{fill:{SOFT}}}2%,23%{{fill:{INK}}}}}
@keyframes line{{0%,26%,100%{{opacity:0}}2%,23%{{opacity:1}}}}
@keyframes draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
@keyframes glow{{50%{{opacity:.6}}}}
@keyframes fly{{from{{transform:scale(1);opacity:1}}}}
@keyframes hide{{from{{opacity:.75}}to{{opacity:0}}}}
@keyframes lock{{0%{{opacity:0;transform:scale(4)}}25%,75%{{opacity:1;transform:scale(1)}}100%{{opacity:0;transform:scale(2)}}}}
@keyframes found{{0%,100%{{opacity:0}}15%,80%{{opacity:1}}}}
@keyframes ignite{{0%{{opacity:0;transform:scale(.06)}}12%{{opacity:1}}}}
@keyframes flash{{0%{{opacity:0;transform:scale(.6)}}15%{{opacity:.9}}100%{{opacity:0;transform:scale(6)}}}}
@keyframes show{{from{{opacity:0}}}}
@keyframes turn{{to{{transform:rotate(360deg)}}}}
@keyframes ping{{0%{{transform:scale(2.6)}}9%,100%{{transform:scale(1)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.curve,.unroll{{stroke-dasharray:none}}.sweep{{display:none}}}}
</style>
<rect width="{w}" height="{h}" rx="14" fill="{BG}"/>
<g clip-path="url(#panel)"><g transform="translate({cx} {cy})">{night_sky(cx, cy, w, h)}</g><rect width="{w}" height="{h}" fill="url(#shade)"/></g>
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


def frames(name, steps):
    return f"@keyframes {name}{{{''.join(f'{t:g}%{{{css}}}' for t, css in steps)}}}"


def galaxy():
    """A simulated spiral that turns from face-on to edge-on. Not a real image."""
    rnd = random.Random(10)
    w, h, cx, cy = 760, 470, 400, 252
    layers = (-18, -11, -6, -3, 0, 3, 6, 11, 18)
    dots = defaultdict(list)

    def add(r, a, z, colour):
        z = min(layers, key=lambda v: abs(v - z))
        dots[z, colour].append(f"M{r * cos(a):.0f} {r * sin(a):.0f}h0")

    for _ in range(1250):                       # two spiral arms
        r = 20 + 176 * rnd.random() ** 0.85
        a = log(r / 20) / tan(radians(20)) + pi * rnd.randrange(2)
        add(r + rnd.gauss(0, 6), a + rnd.gauss(0, 0.2), rnd.gauss(0, 3.5),
            rnd.choice(["#8fd6ff", "#8fd6ff", "#d8efff", "#ff9fb8"] if r > 50 else ["#ffe2b0", "#d8efff"]))
    for _ in range(750):                        # smooth disc
        add(202 * rnd.random() ** 0.7, rnd.uniform(0, 2 * pi), rnd.gauss(0, 4), "#7d93b8")
    for _ in range(330):                        # round central bulge
        add(abs(rnd.gauss(0, 17)), rnd.uniform(0, 2 * pi), rnd.gauss(0, 12), "#ffe2b0")

    def tilt(t):                                # degrees from face-on, t in percent
        ease = lambda u: u * u * (3 - 2 * u)
        if t <= 22: return 8
        if t <= 50: return 8 + 79 * ease((t - 22) / 28)
        if t <= 76: return 87
        return 87 - 79 * ease((t - 76) / 24)

    times = [0, *range(22, 51, 2), *range(76, 101, 2)]
    css, body = [], []
    for n, z in enumerate(layers):
        css.append(frames(f"t{n}", [(t, f"transform:translateY({-z * sin(radians(tilt(t))):.1f}px) scaleY({cos(radians(tilt(t))):.3f})") for t in times]))
        css.append(f".t{n}{{transform:translateY({-z * 0.64:.1f}px) scaleY(.766);animation:t{n} 18s linear infinite}}")
        paths = "".join(f'<path d="{"".join(d)}" stroke="{c}"/>' for (k, c), d in sorted(dots.items()) if k == z)
        body.append(f'<g class="t{n}"><g class="spin">{paths}</g></g>')
    css.append(frames("disc", [(t, f"transform:scaleY({max(0.1, cos(radians(tilt(t)))):.3f})") for t in times]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">Why sorting galaxies by shape is hard: the same galaxy, seen face-on and edge-on</title>
<desc id="d">A simulated spiral galaxy rotates and tilts. Face-on, its spiral arms are clear. Edge-on, the arms disappear and only a thin disc with a central bulge is left.</desc>
<defs><radialGradient id="g"><stop stop-color="#ffdca0" stop-opacity=".75"/><stop offset=".22" stop-color="#e0b98a" stop-opacity=".28"/><stop offset=".6" stop-color="#4f7fc0" stop-opacity=".13"/><stop offset="1" stop-color="#4f7fc0" stop-opacity="0"/></radialGradient>
<radialGradient id="b"><stop stop-color="#fff6e0"/><stop offset=".4" stop-color="#ffdca0" stop-opacity=".6"/><stop offset="1" stop-color="#ffdca0" stop-opacity="0"/></radialGradient></defs>
<style>
{FONT}
.dots path{{vector-effect:non-scaling-stroke;stroke-width:1.9;stroke-linecap:round;fill:none;stroke-opacity:.85}}
.spin{{animation:turn 70s linear infinite}}
.disc{{transform:scaleY(.766);animation:disc 18s linear infinite}}
.face{{animation:face 18s linear infinite}}
.edge{{opacity:0;animation:edge 18s linear infinite}}
@keyframes turn{{to{{transform:rotate(-360deg)}}}}
@keyframes face{{0%,32%{{opacity:1}}38%,86%{{opacity:0}}92%,100%{{opacity:1}}}}
@keyframes edge{{0%,38%{{opacity:0}}44%,80%{{opacity:1}}86%,100%{{opacity:0}}}}
{"".join(css)}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<rect width="{w}" height="{h}" rx="14" fill="{BG}"/>
<g transform="translate({cx} {cy})"><circle class="disc" r="225" fill="url(#g)"/><g class="dots">{"".join(body)}</g><circle r="46" fill="url(#b)"/></g>
<g class="face"><text x="40" y="62" font-size="42" font-weight="650" fill="{INK}">Spiral</text><text x="40" y="94" font-size="23" fill="{SOFT}">arms in plain view</text></g>
<g class="edge"><text x="40" y="62" font-size="42" font-weight="650" fill="{INK}">Edge-on with bulge</text><text x="40" y="94" font-size="23" fill="{SOFT}">same galaxy, arms hidden</text></g>
<text x="720" y="446" text-anchor="end" font-size="20" fill="{SOFT}">Simulated</text>
</svg>
'''


def supernovae(rows, matter=0.356):
    """Union3 distances against a matter-only universe and a flat one with dark energy."""
    w, h, x0, x1, y0, y1 = 760, 470, 40, 720, 130, 396
    px = lambda z: x0 + (log10(z) - log10(0.043)) / (log10(2.6) - log10(0.043)) * (x1 - x0)
    py = lambda m: y1 - 44 - m / 0.95 * (y1 - 44 - y0)

    def distance(z, om, n=400):
        step = z / n
        f = [(om * (1 + i * step) ** 3 + 1 - om) ** -0.5 for i in range(n + 1)]
        return step * (f[0] / 2 + sum(f[1:-1]) + f[-1] / 2)

    zs = [0.043 * (2.6 / 0.043) ** (i / 90) for i in range(91)]
    curve = "M" + "L".join(f"{px(z):.1f} {py(5 * log10(distance(z, matter) / distance(z, 1))):.1f}" for z in zs)
    points = "".join(
        f'<g class="sn" style="animation-delay:{0.6 + 0.17 * i:.2f}s"><path d="M{px(z):.1f} {py(m - e):.1f}V{py(m + e):.1f}" stroke="{CYAN}" stroke-opacity=".6" stroke-width="2"/><circle cx="{px(z):.1f}" cy="{py(m):.1f}" r="5.5" fill="{CYAN}"/></g>'
        for i, (z, m, e) in enumerate(rows))
    ticks = "".join(f'<path d="M{px(z):.1f} {y1}v7" stroke="{SOFT}" stroke-width="1.5"/><text x="{px(z):.1f}" y="{y1 + 31}" text-anchor="middle" font-size="20" fill="{SOFT}">{z:g}</text>'
                    for z in (0.1, 0.2, 0.5, 1, 2))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">Distant supernovae are fainter than a universe of matter alone predicts</title>
<desc id="d">Twenty-two binned supernova distances from Union3, plotted by redshift. They rise steadily above the flat line for a matter-only universe and follow the curve for a universe with dark energy and a matter density of {matter}.</desc>
<style>
{FONT}
.sn{{animation:sn 16s ease-out infinite both}}
.sn circle{{transform-box:fill-box;transform-origin:center}}
.fit{{stroke-dasharray:1;animation:fit 16s ease-in-out infinite both}}
.say{{animation:say 16s linear infinite both}}
@keyframes sn{{0%{{opacity:0}}2%,90%{{opacity:1}}93%,100%{{opacity:0}}}}
@keyframes fit{{0%,30%{{stroke-dashoffset:1;opacity:1}}46%,93%{{stroke-dashoffset:0;opacity:1}}97%,100%{{stroke-dashoffset:0;opacity:0}}}}
@keyframes say{{0%,42%{{opacity:0}}47%,93%{{opacity:1}}97%,100%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.fit{{stroke-dasharray:none}}}}
</style>
<rect width="{w}" height="{h}" rx="14" fill="{BG}"/>
<text x="{x0}" y="62" font-size="42" font-weight="650" fill="{INK}">Dark energy</text>
<text x="{x0}" y="94" font-size="23" fill="{SOFT}">Distant supernovae look fainter than matter alone predicts</text>
<path d="M{x0} {py(0):.1f}H{x1}" stroke="{SOFT}" stroke-width="2.5" stroke-dasharray="7 7"/><text x="{x1}" y="{py(0) + 28:.1f}" text-anchor="end" font-size="20" fill="{SOFT}">matter only</text>
<path class="fit" pathLength="1" d="{curve}" fill="none" stroke="{AMBER}" stroke-width="3.5"/>
{points}
<text class="say" x="{px(0.36):.1f}" y="{py(0.42):.1f}" text-anchor="end" font-size="22" font-weight="600" fill="{AMBER}">with dark energy</text>
<path d="M{x0} {y1}H{x1}" stroke="{RULE}" stroke-width="2"/>{ticks}<text x="{x0}" y="{y1 + 31}" font-size="20" fill="{SOFT}">redshift</text>
</svg>
'''


if __name__ == "__main__":
    spectrum = load("HD146233_Hbeta_normalized.txt")
    figures = {
        "header.svg": header(spectrum, narrow=False),
        "header-narrow.svg": header(spectrum, narrow=True),
        "fit.svg": fit(load("hbeta_fit_6000K.txt")),
        "galaxy.svg": galaxy(),
        "supernovae.svg": supernovae(load("union3.txt")),
    }
    for name, svg in figures.items():
        (HERE / name).write_text(svg, encoding="utf-8", newline="\n")
        print(name, f"{len(svg.encode()) / 1024:.0f} KB")
