<!--
This file is part of Agent Airlock™
docs/branding.md
Author(s): Gabriel Mongefranco
Created: 2026-12-06
Last Modified: 2026-12-06
Summary: Records three proposed visual identities, their assets, and the work awaiting selection.
Notes: See README file for documentation and full license information.

Copyright © 2026 Gabriel Mongefranco
Licensed under the GNU Free Documentation License v1.3 or later.
See <https://www.gnu.org/licenses/fdl-1.3.html>. See README for full license information.
-->

# Agent Airlock™

## Branding proposals

[Back to project README](../README.md)

Compare three visual directions for developers and cybersecurity analysts.
Each includes a logo, README banner, social preview, and small icon.
No direction is approved yet. The full pack and home page integration await a selection.

### Design review

Open the [visual comparison page](../media-pack.html) in a browser to inspect every placement.
You can also review the boards below without running a server.

![Comparison of Machined port in warm paper and vermilion, Local circuit in navy and pale blue, and Mount index in chartreuse and ink.](../images/agent-airlock-media-directions.png)

The established name is Agent Airlock™. The exact tagline stays:
“For when you just don't trust the AI.” No new slogan is proposed.

These studies describe a container that mounts `~/git` and connects to local models.
They do not imply a closed network or a restriction to one host port.
Other listening host services and the internet remain reachable by default.
See [Architecture](architecture.md) for the full boundary and its limits.

### 01 / Machined port

![Machined port review board: a square enclosure with an opening crossed by a connection bar, heavy sans-serif lettering, warm paper, and vermilion.](../images/agent-airlock-machined-port-board.png)

A solid enclosure has an opening crossed by a connection bar.
The geometry refers to the file boundary and the host connection.
The mark has a 96-unit square grid with 12-unit strokes and openings.

Lato gives the name heavy, compact lettering. The home page would use a split
composition, with the title on paper and a large mark on vermilion.
Documentation would keep the paper surface and use vermilion for section markers.

This is the recommended direction. The enclosure and connection remain visible
at small sizes, and the mark can accompany technical diagrams without replacing them.
Its silhouette may also read as a letter E. Check recognition with intended users before release.

### 02 / Local circuit

![Local circuit review board: a rounded loop with two adjacent terminals, monospaced lettering, navy surfaces, and pale blue connection lines.](../images/agent-airlock-local-circuit-board.png)

A rounded route ends in two adjacent square terminals. The mark uses a 96-unit
grid, a 12-unit route, and 16-unit terminals.
The connection to local models becomes the main visual subject.

DejaVu Sans Mono gives the title the same rhythm as the connection labels.
The home page would pair the introduction with a labeled connection diagram.
Documentation would use a light blue reading surface and numbered routes.

The social study shows agents and tools inside the container, read and write
access to `~/git`, and a route to the host model server.
The diagram states that the network stays open. It is not a complete security diagram.

### 03 / Mount index

![Mount index review board: three directory index tabs, with only the middle tab joined to a mounting rail, large serif lettering, chartreuse, and dark ink.](../images/agent-airlock-mount-index-board.png)

Three directory tabs sit above a mounting rail. Only the middle tab joins the
mounting rail, referring to the one host directory exposed to the container.
The mark uses a 96-unit grid, a 12-unit rail, and 16-unit tabs.
The detached tabs are identity geometry, not a list of blocked host services.

DejaVu Serif gives the title a different voice from the two technical directions.
The home page would use a large title and wide, numbered sections.
Documentation would retain serif headings, a system sans-serif body, and directory tab markers.

### Color and contrast

These ratios use the Web Content Accessibility Guidelines (WCAG) relative
luminance formula. Ratios are rounded to two decimal places.
Use these combinations for text and essential graphics. Do not assume that other
combinations within the same palette have enough contrast.

| Direction | Ink | Paper | Accent on paper | Light accent on ink |
| --- | --- | --- | --- | --- |
| Machined port | `#202621` | `#F3EFE4` | `#B83C24`, 4.93:1 | `#FF967B`, 7.28:1 |
| Local circuit | `#111D3A` | `#EFF4FF` | `#2357D9`, 5.54:1 | `#9BB9FF`, 8.55:1 |
| Mount index | `#20251F` | `#FCFAF3` | `#43551B`, 7.87:1 | `#D5F66A`, 12.79:1 |

Ink on paper measures 13.43:1, 15.11:1, and 14.94:1, respectively.
Machined port uses paper text on vermilion at 4.93:1.
Mount index uses ink on chartreuse at 12.79:1.
Each intended combination exceeds the 4.5:1 target for normal text.
Contrast measurements alone do not establish accessibility conformance.

### Typography and provenance

| Placement | Family and weights | Fallbacks | Source and license |
| --- | --- | --- | --- |
| Machined port name | Lato, 700 and 900 | Arial, sans-serif | [Lato](https://www.latofonts.com/), SIL Open Font License 1.1 |
| Local circuit name and technical labels | DejaVu Sans Mono, 400 and 700 | Consolas, monospace | [DejaVu fonts](https://dejavu-fonts.github.io/), Bitstream Vera license with DejaVu additions in the public domain |
| Mount index name | DejaVu Serif, 700 | Georgia, serif | [DejaVu fonts](https://dejavu-fonts.github.io/), same license |
| Supporting image text | Lato, 400 and 700 | Arial, sans-serif | Same Lato source and license |
| Review page body | System interface font | sans-serif | Supplied by the reader's operating system |

The PNG files were rendered with the named fonts installed in the build environment.
No font files are redistributed. SVG lettering remains editable text, so another
computer may use a fallback. Outline the selected lettering before final delivery.
The geometry and lettering use no generated bitmap artwork or stock symbols.
Trademark clearance has not been assessed.

### Asset inventory

All artwork is under the repository-root `images` directory.
Each proposal uses `agent-airlock-{direction}-{placement}` as its filename,
where direction is `machined-port`, `local-circuit`, or `mount-index`.

| Placement suffix | Dimensions in pixels | Formats | Use |
| --- | --- | --- | --- |
| `logo` | 960 × 200 | SVG, PNG | Transparent logo for paper surfaces |
| `logo-dark` | 960 × 200 | SVG, PNG | Transparent logo for dark surfaces |
| `readme` | 1280 × 300 | SVG, PNG | Proposed README banner |
| `social` | 1280 × 640 | SVG, PNG | Social preview and home page composition study |
| `icon` | 96 × 96 | SVG, PNG | Mark source and medium-size preview |
| `icon-16`, `icon-32`, `icon-48` | 16, 32, or 48 square | PNG | Actual-size small icon review |
| `board` | 1600 × 1210 | SVG, PNG | Complete review board |

The additional `agent-airlock-media-directions.png` is a 1800 × 470 comparison.
The boards include light and dark surfaces, palette values, and typography.
PNG files contain copyright and license text in their metadata.

[GitHub's social preview guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview),
checked December 6, 2026, recommends 1280 × 640 for best display.
Uploads must be PNG, JPG, or GIF and under 1 MB. These proposal PNGs use a solid
background and meet that limit. SVG remains an editable source, not the upload format.

### Source and reproduction

The [proposal builder](../tools/build-media-directions.py) defines each mark once
and reuses its geometry across the placements. It needs Python 3 and no third-party packages.
From the repository root, run:

```sh
python3 tools/build-media-directions.py
```

The command replaces the 18 named proposal SVGs. It does not replace other artwork
or regenerate PNGs. After editing a proposal, render the SVGs at their declared
sizes with the documented fonts installed, then refresh the PNG previews.
Keep transparent backgrounds for the logo and icon exports.

The existing home page, README images, and repository previews remain the published
identity while these proposals are reviewed. Open `media-pack.html` from the repository
root to inspect the proposal gallery. It makes no network requests to third parties.

### Accessibility and placement

Keep the name and tagline as real text when integrating a design into the home page.
Use empty alternative text for a decorative mark beside the same visible name.
Use the mark descriptions in this guide when an image conveys information on its own.
Keep a text description beside any connection or boundary diagram.

The review page repeats the important image content as text. Its layout adapts to
320 CSS pixels, and the browser can enlarge the page. Large review boards remain
available separately for close inspection. See [Verification evidence](compliance.md)
for automated checks and remaining human checks.

Provisional spacing is at least 12 grid units around a mark and half the mark's
height around a standalone logo. The gallery includes 16-pixel icon studies;
these do not establish a production minimum. Keep standalone wordmarks at least
240 pixels wide during review. Confirm minimum sizes after selecting and outlining the lettering.

Do not stretch, rotate, crop, recolor, or add effects to a mark. Do not remove
an opening or connect a detached tab. Use the intended light or dark version.
Do not use a connection illustration to claim that all other network routes are blocked.

### Planned production work

The repository's media-pack skill requires selection before the full pack.
After selection, the remaining work is:

1. Refine and outline the selected master, then confirm spacing and minimum sizes.
2. Export dark, light, primary-color, white, and monochrome logo or mark variants.
3. Produce the 1024-pixel icon master and the full required icon size set, including browser icons.
4. Add a supporting illustration and desktop and mobile architecture graphics with equivalent text.
5. Derive `Repo-preview.png` at 912 × 512 and `Repo-preview-thumb.png` at 360 × 202 from one composition.
6. Integrate the approved banner and useful supporting graphics into the README.
7. Apply the selected design to the home page and assess documentation rendering requested in issue #5.
8. Package the approved assets in a ZIP that preserves repository paths and record final verification.

The production ZIP, final browser icons, and redesigned documentation rendering
are not included in these proposals. Issue #5 remains open.

### Conclusion

Choose a direction or name the parts to combine. The next media pack will use that
selection consistently across the home page, documentation, and image exports.

### Additional resources

- [Visual comparison page](../media-pack.html)
- [Proposal builder](../tools/build-media-directions.py)
- [Architecture](architecture.md)
- [Verification evidence](compliance.md)
- [Media-pack skill](../skills/create-media-pack/SKILL.md)
- [Issue #5](https://github.com/gabrielmongefranco/agent-airlock/issues/5)
- [Lato fonts](https://www.latofonts.com/)
- [DejaVu fonts](https://dejavu-fonts.github.io/)
- [GitHub social preview requirements](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)
- [GNU Free Documentation License 1.3](https://www.gnu.org/licenses/fdl-1.3.html)

[Back to project README](../README.md)
