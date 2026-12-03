"""Download public data and write the small files that build_art.py draws.

sky.txt     bright stars and the lines of Scorpius, from d3-celestial
            https://github.com/ofrohn/d3-celestial (Copyright 2015 Olaf Frohn, BSD 3-clause)
union3.txt  Type Ia supernova distances from Union3 (Rubin et al.), compared with
            a universe that contains only matter
            https://github.com/rubind/union3_release

Run:        python prepare_data.py     (needs numpy, scipy and astropy)
"""

import io
import json
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from astropy.io import fits
from scipy.integrate import quad
from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent
CELESTIAL = "https://raw.githubusercontent.com/ofrohn/d3-celestial/master/data/"
UNION3 = ("https://raw.githubusercontent.com/rubind/union3_release/main/"
          "mu_mat_union3_cosmo%3D2_mu.fits")
SCO18 = (-116.0947, -8.3694)  # 18 Scorpii, right ascension and declination in degrees


def fetch(url):
    with urlopen(url, timeout=120) as reply:
        return reply.read()


def separation(ra, dec):
    a, d, a0, d0 = np.radians([ra, dec, *SCO18])
    c = np.sin(d) * np.sin(d0) + np.cos(d) * np.cos(d0) * np.cos(a - a0)
    return np.degrees(np.arccos(np.clip(c, -1, 1)))


def sky():
    rows = ["# star RA Dec magnitude, or line RA Dec RA Dec, in degrees"]
    for star in json.loads(fetch(CELESTIAL + "stars.6.json"))["features"]:
        ra, dec = star["geometry"]["coordinates"]
        mag, away = star["properties"]["mag"], separation(ra, dec)
        # all bright stars, plus fainter ones near 18 Scorpii for the close-up
        if star["id"] != 79672 and (mag <= 4.5 and away < 100 or away < 22):
            rows.append(f"star {ra} {dec} {mag}")
    for shape in json.loads(fetch(CELESTIAL + "constellations.lines.json"))["features"]:
        if shape["id"] == "Sco":
            for line in shape["geometry"]["coordinates"]:
                rows += [f"line {a[0]} {a[1]} {b[0]} {b[1]}" for a, b in zip(line, line[1:])]
    (HERE / "sky.txt").write_text("\n".join(rows) + "\n", newline="\n")


def modulus(z, matter):
    """Distance modulus in a flat universe, without the constant term."""
    return np.array([5 * np.log10((1 + x) * quad(
        lambda t: (matter * (1 + t) ** 3 + 1 - matter) ** -0.5, 0, x)[0]) for x in z])


def union3():
    table = fits.getdata(io.BytesIO(fetch(UNION3))).astype(float)
    z, mu, inverse = table[0, 1:], table[1:, 0], table[1:, 1:]
    weight = inverse.sum(axis=0) / inverse.sum()

    def misfit(matter):
        left = mu - modulus(z, matter)
        left = left - weight @ left  # the overall brightness is not known
        return left @ inverse @ left

    best = minimize_scalar(misfit, bounds=(0.05, 0.95), method="bounded").x
    offset = weight @ (mu - modulus(z, best))
    # remove the shared brightness offset from the errors as well
    project = np.eye(len(z)) - np.outer(np.ones(len(z)), weight)
    error = np.sqrt(np.diag(project @ np.linalg.inv(inverse) @ project.T))
    rows = [f"# flat universe fit: matter density {best:.3f}, chi-square {misfit(best):.1f}; "
            f"matter only: chi-square {misfit(1.0):.1f}",
            "# redshift, magnitudes fainter than a matter-only universe, error"]
    rows += [f"{a:.3f} {b:.3f} {c:.3f}" for a, b, c in zip(z, mu - offset - modulus(z, 1.0), error)]
    (HERE / "union3.txt").write_text("\n".join(rows) + "\n", newline="\n")
    print(rows[0])


if __name__ == "__main__":
    sky()
    union3()
