"""Build figures/web/three_stars.html from its template and the exported model data.

Run analysis/export_profile.py for each model first (outputs in data/web/), then:

    python analysis/build_web.py
"""

from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
WEB = REPO / "figures/web"
DATA = REPO / "data/web"

SLOTS = {
    "__SUN_MATCHED__": "sun_1.0M_tau100.json",
    "__SUN_VALIDATED__": "sun_1.0M.json",
    "__MDW__": "mdwarf_0.30M.json",
    "__WD__": "wd_0.6M.json",
}


def main():
    html = (WEB / "three_stars.template.html").read_text()
    for slot, name in SLOTS.items():
        html = html.replace(slot, (DATA / name).read_text())
    out = WEB / "three_stars.html"
    out.write_text(html)
    print(f"wrote {out} ({len(html) / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
