"""Export the GitHub profile's double-resolution PNGs and responsive SVG skills row."""

import argparse
import base64
import re
import subprocess
import tempfile
from pathlib import Path
from xml.etree import ElementTree

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
BADGES = {
    (84, 35): "website contact linkedin resume scholar orcid",
    (100, 40): "fdl jpl lockheed northrop micro1 evaluation mercor cryogenics",
    (189, 42): "guide-paper guide-code guide-recording",
    (54, 17): "neurips-2026 neurips-2025 noaa eddy titan engineering",
    (
        24,
        27,
    ): "paper poster program code schedule data recording interface slides checks",
    (44, 27): "fees copy wind tail reports buoy spikes storm atlas logs gap",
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


def validate(path, contents):
    root = ElementTree.fromstring(contents)
    ids = [node.attrib["id"] for node in root.iter() if "id" in node.attrib]
    refs = set(re.findall(r"url\(#([^)]+)\)", contents))
    if len(set(ids)) != len(ids) or not refs.issubset(ids):
        raise ValueError(f"Duplicate or missing SVG IDs in {path.name}")


def export_badges(folder):
    # Render the same SVGs the profile used to display, including embedded logos.
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        page = browser.new_page(device_scale_factor=2)
        page.set_content('<body style="margin:0"><img style="display:block"></body>')
        image = page.locator("img")
        for (width, height), group in BADGES.items():
            for name in group.split():
                svg = (ROOT / f"{name}.svg").read_bytes()
                url = "data:image/svg+xml;base64," + base64.b64encode(svg).decode()
                image.evaluate(
                    """async (img, [src, width, height]) => {
                        img.width = width;
                        img.height = height;
                        img.src = src;
                        await img.decode();
                    }""",
                    [url, width, height],
                )
                image.screenshot(path=folder / f"{name}.png", omit_background=True)
        browser.close()
    subprocess.run(
        ["optipng", "-quiet", "-o2", *sorted(folder.glob("*.png"))], check=True
    )


def check_references(readme, labels):
    if readme.count('/profile/skills.svg"') != 1 or f'alt="{labels}"' not in readme:
        raise SystemExit("Check the skill row path and alt text in the README")
    expected = {
        f"{name}.png": size for size, group in BADGES.items() for name in group.split()
    }
    seen = set()
    for tag in re.findall(r"<img [^>]+>", readme):
        attrs = dict(re.findall(r'(\w+)="([^"]*)"', tag))
        src = attrs["src"]
        if "/profile/" not in src or src.endswith("/profile/skills.svg"):
            continue
        name = src.split("/profile/images/")[-1]
        if expected.get(name) != (int(attrs["width"]), int(attrs["height"])):
            raise SystemExit(f"Unexpected image path or display size: {src}")
        seen.add(name)
    if expected.keys() != seen:
        raise SystemExit(f"Missing README images: {sorted(expected.keys() - seen)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Compare exports without changing the profile",
    )
    args = parser.parse_args()
    labels, row = skill_row()
    validate(ROOT / "skills.svg", row)
    check_references((ROOT.parent / "README.md").read_text(encoding="utf-8"), labels)
    with tempfile.TemporaryDirectory() as tmp:
        output = Path(tmp)
        (output / "skills.svg").write_text(row, encoding="utf-8")
        (output / "images").mkdir()
        export_badges(output / "images")
        for source in sorted(output.rglob("*")):
            if not source.is_file():
                continue
            dest = ROOT / source.relative_to(output)
            if args.check:
                if not dest.is_file() or dest.read_bytes() != source.read_bytes():
                    raise SystemExit(
                        f"Rebuild {dest.name} with python3 profile/build_sheets.py"
                    )
            else:
                dest.parent.mkdir(exist_ok=True)
                dest.write_bytes(source.read_bytes())


if __name__ == "__main__":
    main()
