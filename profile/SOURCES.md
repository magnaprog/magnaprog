# Profile artwork

Each badge is a self-contained SVG. The profile embeds these files directly so it can render without a badge service.

## Experience

The [FDL Heliolab](https://heliolab.ai/) and [micro1](https://www.micro1.ai/) wordmarks come from their site headers. The Mercor symbol comes from [Mercor’s documentation](https://talent.docs.mercor.com/welcome). These badges identify work listed on the [résumé](https://magnapercept.com/resume).

The [NASA insignia](https://www.nasa.gov/wp-content/themes/nasa/assets/images/nasa-logo.svg) sits beside the JPL mark in the experience badge. The [JPL logo](https://github.com/nasa-jpl/explorer-1/blob/main/packages/common/src/images/png/brand-jpl-logo-FFFFFF-94h28w@2x.png) comes from JPL’s Explorer 1 project. Its [license](JPL-LICENSE.txt) is included here. The [Lockheed Martin logo](https://www.lockheedmartin.com/content/dam/lockheed-martin/general/lm-logo.svg) and [Northrop Grumman wordmark](https://www.northropgrumman.com/) come from their corporate sites.

The LinkedIn experience badge uses the wordmark from [LinkedIn’s brand downloads](https://brand.linkedin.com/downloads). The separate LinkedIn contact button includes its Font Awesome attribution in the SVG. The Harmonized Cryogenics badge uses the logo from the [company’s About page](https://www.harmonizedcryo.com/pagew).

## Project icons

The icons keep the original pixel art at one SVG unit per CSS pixel in the README. Blank margins inside the SVGs keep the links at least 24 pixels wide and 27 pixels tall.

### Updating an icon

Edit the individual SVG in this directory. From the repository root, run `python3 profile/build_sheets.py` to regenerate the files in `profile/sheets/`. Run `python3 profile/build_sheets.py --check` to check the generated files and README references.

Each image URL selects an icon by its fragment. For example, `actions.svg#paper` and `actions.svg#code` share a file and keep separate links and alt text in the README. WebKit and Chrome can fetch the file once. Firefox can request a copy for each fragment on the first visit, so the larger company logos stay separate.

## Skills

The skill badges use the original SVGs from [Devicon v2.16.0](https://github.com/devicons/devicon/tree/v2.16.0/icons). Each file named `skill-NAME.svg` embeds the icon from `icons/NAME/NAME-original.svg`. The [Devicon license](DEVICON-LICENSE.txt) applies to these icons. Brand names and marks belong to their respective owners.

The README loads all twelve skill logos from `skills.svg`. At widths of 555 pixels or less, the row gives more room to the logos and leaves the names in the image’s alt text. Edit the original `skill-NAME.svg` files and rebuild the sheets to update the row. The previous skill sheets remain available for older copies of the README.
