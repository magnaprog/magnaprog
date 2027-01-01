"""Build the profile's SVG sheets from the individual icons beside this script."""

import argparse
import re
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent
SHEETS = {
    "contact": "website contact linkedin resume scholar orcid",
    "guide": "guide-paper guide-code guide-recording",
    "sections": "neurips-2026 neurips-2025 noaa eddy titan engineering",
    "actions": "paper poster program code schedule data recording interface slides checks",
    "demos": "fees copy wind tail reports buoy spikes storm atlas logs gap",
    "computing": "skill-python skill-cplusplus skill-matlab",
    "languages": "skill-java skill-swift skill-javascript",
    "models": "skill-pytorch skill-tensorflow skill-numpy",
    "tools": "skill-pandas skill-react skill-docker",
}


def render(names):
    opening = None
    groups = []
    for name in names:
        svg = (ROOT / f"{name}.svg").read_text(encoding="utf-8").strip()
        tag, body = svg.split(">", 1)
        if opening is None:
            opening = tag
        elif tag != opening:
            raise ValueError(
                f"{name} has different SVG dimensions or rendering settings"
            )
        # Several source files use the same IDs for their sky and halo gradients.
        body = re.sub(
            r'(id="|url\(#)([\w.-]+)', rf"\g<1>{name}-\2", body.removesuffix("</svg>")
        )
        groups.append(f'  <g class="icon" id="{name}">{body}  </g>')
    style = "  <style>.icon { display: none } .icon:target { display: inline }</style>"
    result = "\n".join([opening + ">", style, *groups, "</svg>", ""])
    ids = [
        el.attrib["id"]
        for el in ElementTree.fromstring(result).iter()
        if "id" in el.attrib
    ]
    if len(set(ids)) != len(ids) or set(re.findall(r"url\(#([^)]+)\)", result)) - set(
        ids
    ):
        raise ValueError(f"Duplicate or missing SVG IDs in {names}")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Check existing files without writing"
    )
    args = parser.parse_args()
    expected = set()
    for sheet, items in SHEETS.items():
        names = items.split()
        path = ROOT / "sheets" / f"{sheet}.svg"
        contents = render(names)
        if args.check:
            if path.read_text(encoding="utf-8") != contents:
                raise SystemExit(
                    f"Rebuild {path.name} with python3 profile/build_sheets.py"
                )
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(contents, encoding="utf-8")
        expected.update(f"{sheet}.svg#{name}" for name in names)
    readme = (ROOT.parent / "README.md").read_text(encoding="utf-8")
    actual = set(re.findall(r'src="[^"]*/profile/sheets/([^"]+)"', readme))
    if expected != actual:
        raise SystemExit(
            f"README image references differ from the sheets: {sorted(expected ^ actual)}"
        )


if __name__ == "__main__":
    main()
