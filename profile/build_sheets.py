"""Build the profile's SVG sheets from the individual icons beside this script."""

import argparse
import re
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent
SHEETS = {
    "contact": "website contact linkedin resume scholar orcid",
    "wordmarks": "lockheed northrop micro1",
    "guide": "guide-paper guide-code guide-recording",
    "sections": "neurips-2026 neurips-2025 noaa eddy titan engineering",
    "actions": "paper poster program code schedule data recording interface slides checks",
    "demos": "fees copy wind tail reports buoy spikes storm atlas logs gap",
}
SKILLS = (
    "python cplusplus matlab java swift javascript "
    "pytorch tensorflow numpy pandas react docker"
).split()


def skill_row():
    labels = []
    cells = []
    for index, key in enumerate(SKILLS):
        raw = (ROOT / f"skill-{key}.svg").read_text(encoding="utf-8")
        label = ElementTree.fromstring(raw).findtext("{*}title")
        labels.append(label)
        # Keep the original vector artwork and its gradients at every screen size.
        start = raw.index("<svg ", 1)
        logo = raw[start : raw.index("</svg>", start) + 6]
        if 'x="9" y="8" width="18" height="18"' not in logo:
            raise ValueError(f"Unexpected logo dimensions in skill-{key}.svg")
        logo = logo.replace(
            'x="9" y="8" width="18" height="18"', 'x="3" y="3" width="30" height="30"'
        )
        size = 10.5 if len(label) > 8 else 12
        cells.append(f'''  <g transform="translate({68 * index} 0)">
    <path fill="#10233c" stroke="#48729c" d="M5 2H63v2h3v56h-3v2H5v-2H2V4h3Z"/>
    <g class="mark" transform="translate(16 6)">
      <path fill="#edf6ff" d="M3 0h30v3h3v30h-3v3H3v-3H0V3h3z"/>
      {logo}
    </g>
    <text x="34" y="56" font-size="{size}">{label}</text>
  </g>''')
    title = ", ".join(labels)
    width = 68 * len(labels)
    body = "\n".join(cells)
    return (
        title,
        f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="64" viewBox="0 0 {width} 64">
  <!-- Devicon v2.16.0. See DEVICON-LICENSE.txt. -->
  <title>{title}</title>
  <style>
    text {{ fill: #eff9ff; font-family: Arial, sans-serif; font-weight: bold; text-anchor: middle }}
    @media (max-width: 555px) {{
      text {{ display: none }}
      .mark {{ transform: translate(7px, 5px) scale(1.5) }}
    }}
  </style>
{body}
</svg>
''',
    )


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
    return "\n".join([opening + ">", style, *groups, "</svg>", ""])


def validate(path, contents):
    root = ElementTree.fromstring(contents)
    ids = [node.attrib["id"] for node in root.iter() if "id" in node.attrib]
    refs = set(re.findall(r"url\(#([^)]+)\)", contents))
    if len(set(ids)) != len(ids) or not refs.issubset(ids):
        raise ValueError(f"Duplicate or missing SVG IDs in {path.name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Check existing files without writing"
    )
    args = parser.parse_args()

    def output(path, contents):
        validate(path, contents)
        if args.check:
            if path.read_text(encoding="utf-8") != contents:
                raise SystemExit(
                    f"Rebuild {path.name} with python3 profile/build_sheets.py"
                )
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(contents, encoding="utf-8")

    expected = set()
    for sheet, items in SHEETS.items():
        names = items.split()
        path = ROOT / "sheets" / f"{sheet}.svg"
        output(path, render(names))
        expected.update(f"{sheet}.svg#{name}" for name in names)
    readme = (ROOT.parent / "README.md").read_text(encoding="utf-8")
    labels, row = skill_row()
    if readme.count('/profile/skills.svg"') != 1 or f'alt="{labels}"' not in readme:
        raise SystemExit("Check the skill row path and alt text in the README")
    output(ROOT / "skills.svg", row)
    actual = set(re.findall(r'src="[^"]*/profile/sheets/([^"]+)"', readme))
    if expected != actual:
        raise SystemExit(
            f"README image references differ from the sheets: {sorted(expected ^ actual)}"
        )


if __name__ == "__main__":
    main()
