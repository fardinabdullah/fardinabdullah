"""Draw the profile header from a real stellar spectrum.

Input:  HD146233_Hbeta_normalized.txt (wavelength in angstroms, normalised flux)
Output: header-dark.svg and header-light.svg

Run:    python build_header.py      (standard library only)
"""

from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
W, H = 1200, 470
X0, X1 = 48, 1152
BAND_TOP, BAND_H = 178, 104
PLOT_TOP, PLOT_BOTTOM = 304, 410
LO, HI = 4800.0, 4900.0
HBETA = 4861.35  # air wavelength

THEMES = {
    "dark": dict(bg="#070b14", ink="#f2f6fc", soft="#9fb0c8", line="#5fd4f4",
                 rule="#26334a", gap="#03060c", a="#1b8fe0", b="#2fd0ea", mark="#ffb454"),
    "light": dict(bg="#f5f8fc", ink="#0d1726", soft="#48586f", line="#0b6fa8",
                  rule="#c5d0df", gap="#071a2c", a="#3aa5ee", b="#55d8ec", mark="#a84e00"),
}


def load():
    rows = []
    for text in (HERE / "HD146233_Hbeta_normalized.txt").read_text().splitlines():
        if text and not text.startswith("#"):
            wave, flux = map(float, text.split())
            rows.append((wave, flux))
    return rows


def x_of(wave):
    return X0 + (wave - LO) / (HI - LO) * (X1 - X0)


def y_of(flux):
    return PLOT_BOTTOM - flux / 1.05 * (PLOT_BOTTOM - PLOT_TOP)


def absorption_bars(rows):
    """One bar per pair of samples; darker means less light reached us."""
    levels = defaultdict(list)
    for i in range(0, len(rows) - 1, 2):
        depth = 1 - min(rows[i][1], rows[i + 1][1])
        level = round(max(0.0, min(1.0, depth * 1.25)) * 20)
        if level:
            levels[level].append(f"M{x_of(rows[i][0]):.1f} {BAND_TOP}v{BAND_H}")
    return "".join(
        f'<path d="{"".join(d)}" stroke-opacity="{level / 20:.2f}"/>'
        for level, d in sorted(levels.items())
    )


def build(theme, rows):
    c = THEMES[theme]
    curve = "M" + "L".join(f"{x_of(w):.1f} {y_of(f):.1f}" for w, f in rows)
    ticks = "".join(
        f'<path d="M{x_of(w):.1f} {PLOT_BOTTOM + 6}v7" stroke="{c["rule"]}" stroke-width="2"/>'
        f'<text x="{x_of(w):.1f}" y="{PLOT_BOTTOM + 37}" text-anchor="{anchor}" class="t">{w} Å</text>'
        for w, anchor in [(4800, "start"), (4820, "middle"), (4840, "middle"),
                          (4880, "middle"), (4900, "end")]
    )
    hb = x_of(HBETA)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Fardin Abdullah: software for starlight, and for the web</title>
<desc id="d">The measured absorption spectrum of the star 18 Scorpii between 4800 and 4900 angstroms, with the hydrogen beta line marked.</desc>
<defs><linearGradient id="g"><stop stop-color="{c["a"]}"/><stop offset="1" stop-color="{c["b"]}"/></linearGradient></defs>
<style>
text{{font-family:"Segoe UI",-apple-system,"Helvetica Neue",Arial,sans-serif}}
.t{{font-size:20px;fill:{c["soft"]}}}
.curve{{stroke-dasharray:1;animation:draw 2.8s ease-out both}}
@keyframes draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
@media (prefers-reduced-motion:reduce){{.curve{{animation:none;stroke-dasharray:none}}}}
</style>
<rect width="{W}" height="{H}" rx="14" fill="{c["bg"]}"/>
<text x="46" y="92" font-size="66" font-weight="700" letter-spacing="-1.5" fill="{c["ink"]}">Fardin Abdullah</text>
<text x="48" y="137" font-size="28" fill="{c["soft"]}">Software for starlight, and for the web.</text>
<rect x="{X0}" y="{BAND_TOP}" width="{X1 - X0}" height="{BAND_H}" fill="url(#g)"/>
<g stroke="{c["gap"]}" stroke-width="1.15" fill="none">{absorption_bars(rows)}</g>
<path d="M{X0} {PLOT_BOTTOM + 6}H{X1}" stroke="{c["rule"]}" stroke-width="2"/>
<path class="curve" pathLength="1" d="{curve}" fill="none" stroke="{c["line"]}" stroke-width="1.8" stroke-linejoin="round"/>
{ticks}
<path d="M{hb:.1f} {BAND_TOP - 12}V{BAND_TOP}M{hb:.1f} {PLOT_BOTTOM + 6}v9" stroke="{c["mark"]}" stroke-width="3"/>
<text x="{hb:.1f}" y="{BAND_TOP - 20}" text-anchor="middle" font-size="22" font-weight="600" fill="{c["mark"]}">Hβ</text>
<text x="{hb:.1f}" y="{PLOT_BOTTOM + 37}" text-anchor="middle" font-size="20" font-weight="600" fill="{c["mark"]}">4861 Å</text>
</svg>
'''


if __name__ == "__main__":
    data = load()
    for name in THEMES:
        out = HERE / f"header-{name}.svg"
        out.write_text(build(name, data), encoding="utf-8")
        print(out.name, f"{out.stat().st_size / 1024:.0f} KB")
