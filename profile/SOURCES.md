# Profile artwork

The SVGs in this directory are the editable originals. The README loads the skills row as one responsive SVG. Each other badge has its own PNG in `images/`. Repeated links to the same kind of resource share the same PNG.

## Experience

The [FDL Heliolab](https://heliolab.ai/) and [micro1](https://www.micro1.ai/) wordmarks come from their site headers. The Mercor symbol comes from [Mercor’s documentation](https://talent.docs.mercor.com/welcome). These badges identify work listed on the [résumé](https://magnapercept.com/resume).

The [NASA insignia](https://www.nasa.gov/wp-content/themes/nasa/assets/images/nasa-logo.svg) sits beside the JPL mark in the experience badge. The [JPL logo](https://github.com/nasa-jpl/explorer-1/blob/main/packages/common/src/images/png/brand-jpl-logo-FFFFFF-94h28w@2x.png) comes from JPL’s Explorer 1 project. Its [license](JPL-LICENSE.txt) is included here. The [Lockheed Martin logo](https://www.lockheedmartin.com/content/dam/lockheed-martin/general/lm-logo.svg) and [Northrop Grumman wordmark](https://www.northropgrumman.com/) come from their corporate sites.

The LinkedIn experience badge uses the wordmark from [LinkedIn’s brand downloads](https://brand.linkedin.com/downloads). The separate LinkedIn contact button includes its Font Awesome attribution in the SVG. The Harmonized Cryogenics badge uses the logo from the [company’s About page](https://www.harmonizedcryo.com/pagew).

## Project icons

The PNGs have twice the width and height displayed in the README. Transparent margins keep each project link at least 24 CSS pixels wide and 27 pixels tall.

### Updating an icon

Edit the individual SVG in this directory. The exporter uses Python 3, Playwright for Python, Google Chrome, and OptiPNG. From the repository root, run `python3 profile/build_sheets.py` to rebuild the PNGs and `skills.svg`. Run `python3 profile/build_sheets.py --check` on the same system to compare a fresh export with the saved files and check the README references. Chrome versions and installed fonts can affect the rendered pixels.

The README loads these images from jsDelivr at a specific commit. GitHub passes them through its image proxy, and browsers can keep them for a year. Files linked directly from GitHub expire after five minutes, so each later visit requests every image again, and any refused request leaves a broken image. After changing an image, commit it, then put that commit’s full hash in every image URL in the README. The profile shows the old image until the hash changes.

Older copies of the README reference the files in `sheets/`. Those URLs rely on the fragment after `#` to select a picture. Without the fragment, all the pictures in a sheet stay hidden. The current README links directly to files such as `images/paper.png`.

## Skills

The skill badges use the original SVGs from [Devicon v2.16.0](https://github.com/devicons/devicon/tree/v2.16.0/icons). Each file named `skill-NAME.svg` embeds the icon from `icons/NAME/NAME-original.svg`. The [Devicon license](DEVICON-LICENSE.txt) applies to these icons. Brand names and marks belong to their respective owners.

The README loads all twelve skill logos from `skills.svg`. At widths of 555 pixels or less, the row gives more room to the logos and leaves the names in the image’s alt text. Edit the original `skill-NAME.svg` files and run the exporter to update the row.
