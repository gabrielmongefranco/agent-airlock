<!--
This file is part of Agent Airlock™
docs/branding.md
Author(s): Gabriel Mongefranco
Created: 2026-12-06
Last Modified: 2026-12-06
Summary: Documents the approved identity, original dark and light palette, asset inventory, and reproducible build.
Notes: See README file for documentation and full license information.

Copyright © 2026 Gabriel Mongefranco
Licensed under the GNU Free Documentation License v1.3 or later.
See <https://www.gnu.org/licenses/fdl-1.3.html>. See README for full license information.
-->

# Agent Airlock™

## Branding guide

[Back to project README](../README.md)

Use the approved Agent Airlock identity in documentation, repository previews, and browser icons.
It combines the Mount serif lettering with air stopped by a closed padlock.
The website keeps its original colors and backgrounds, including automatic dark and light mode.

### Name and wording

The product name is Agent Airlock™. Keep the exact tagline:
“For when you just don't trust the AI.”

Use this short description:
“Sandbox your AI agents without admin rights.”

The home page introduces the product in three short sentences:

> Run Claude Code and Codex in a container. They can edit `~/git`, install tools,
> and use your local AI models. Your other folders, keys, and browser profiles stay outside.

The mark does not claim that the network is closed. Other listening host services and the internet
remain reachable by default. Read [Architecture](architecture.md) for the actual boundary and its limits.

### Logo and mark

![The serif Agent Airlock wordmark and wind-and-padlock mark on light and dark surfaces, followed by 96, 48, 32, and 16-pixel mark studies.](../images/agent-airlock-brand-preview.png)

Three air streams stop at a closed padlock. The upper and lower streams curve away from the lock.
The keyhole is transparent, so the same geometry works on different backgrounds.
The mark uses a 96-unit square, with five-unit air strokes and a seven-unit shackle.
The home page and media exports use one geometry definition.

Keep at least eight grid units clear around the mark. Use wordmarks at least 240 pixels wide.
Use the 16-pixel export only for browser icons; 32 pixels or more gives the air streams more detail.
Do not stretch, rotate, crop, add effects, or redraw the mark. Choose the provided variant for its background.

### Colors and backgrounds

The home page retains its original dark blue and cyan colors and its original light-mode alternatives.
Its existing radial and linear backgrounds remain in place. The background decoration stays still.
The following pairs use the Web Content Accessibility Guidelines (WCAG) relative luminance formula:

| Mode | Background | Main text | Accent | Use |
| --- | --- | --- | --- | --- |
| Dark | `#0A1020` | `#E8EEF9` | `#7FE3F2` | Home page and dark media backgrounds |
| Light | `#F6F8FC` | `#0F1A2B` | `#0B5460` | Light pages and transparent logo backgrounds |

Dark surfaces include `#111A2D` and `#16223A`; light surfaces include `#FFFFFF` and `#EFF3FA`.
The dark-mode supporting violet is `#C9A0FF`. Use it as decoration, not as the only way to convey meaning.
Measured ratios and browser checks are recorded in [Verification evidence](compliance.md).
Do not assume that every possible pair in the palette has enough contrast.

### Fonts and provenance

| Placement | Family and weights | Fallbacks | Source and license |
| --- | --- | --- | --- |
| Website headings and wordmark | DejaVu Serif, 700 | Georgia, serif | [DejaVu source](https://github.com/dejavu-fonts/dejavu-fonts), Bitstream Vera license with DejaVu additions in the public domain |
| Technical labels in media | DejaVu Sans Mono, 400 and 700 | Consolas, monospace | Same DejaVu source and license |
| Supporting media text | Lato, 400 and 700 | Arial, sans-serif | [Lato](https://www.latofonts.com/), SIL Open Font License 1.1 |
| Website body | System interface font | sans-serif | Provided by the reader's operating system |

Production SVG (Scalable Vector Graphics) lettering is outlined and needs no installed fonts or external resources.
HTML remains real text and uses the stated fallbacks. No font files are redistributed.
The original font notices are included under `assets/fonts`. No generated bitmap lettering or stock artwork is used.
Trademark clearance has not been assessed.

### Downloads and inventory

[Download the media pack ZIP](../images/agent-airlock-media-pack.zip).
It preserves repository paths and includes the media files, this guide, and font notices.
All images are under the repository-root `images` directory. PNG means Portable Network Graphics; ICO is a browser icon container.

| Asset | Dimensions in pixels | Formats |
| --- | --- | --- |
| `agent-airlock-logo-light`, `agent-airlock-logo-dark` | 960 × 200 | SVG, transparent PNG |
| `agent-airlock-symbol-primary`, `-dark`, `-white`, `-monochrome` | 96 × 96 | SVG, transparent PNG |
| `agent-airlock-readme-banner` | 1280 × 300 | SVG, PNG |
| `agent-airlock-social-preview` | 1280 × 640 | SVG, PNG |
| `agent-airlock-app-icon` | 1024 × 1024 | SVG, PNG |
| `agent-airlock-icon-{size}` | 16, 32, 48, 64, 128, 180, 192, 256, 512 square | PNG |
| `favicon.svg`, `favicon.ico` | Scalable; ICO frames at 16, 32, 48, 64, 128, 256 | SVG, ICO |
| `agent-airlock-illustration` | 1200 × 640 | SVG, PNG |
| `agent-airlock-boundary` | 960 × 540 | SVG, PNG |
| `agent-airlock-boundary-mobile` | 480 × 820 | SVG, PNG |
| `agent-airlock-setup` | 960 × 420 | SVG, PNG |
| `agent-airlock-setup-mobile` | 480 × 1060 | SVG, PNG |
| `agent-airlock-repository-preview` | 1280 × 720 source | SVG, PNG |
| `Repo-preview.png`, `Repo-preview-thumb.png` | 912 × 512; 360 × 202 | PNG |
| `agent-airlock-brand-preview` | 1280 × 520 | SVG, PNG |

The two repository previews derive from one composition. Their small aspect-ratio difference uses padding, never distortion.
PNG files contain license text in their metadata. ICO frames contain the same licensed PNGs.
The selected Mount study files remain available; images from unused directions were removed.

[GitHub's social preview requirements](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview),
checked December 6, 2026, recommend 1280 × 640 for best display.
Uploads must be PNG, JPG, or GIF and under 1 MB. The social PNG meets that limit.
Use SVG as the editable source and PNG for the upload.

### Home page and documentation

The home page preserves the original navigation labels, footer links, Google Analytics code, and explanatory sections.
The header links to the hosted home page and documentation.
The introduction is shorter, header buttons are smaller, and the console has Linux, Windows, and macOS tabs.
Its icon-only copy button copies the active tab's installation commands.
The Windows panel explains that the commands run inside WSL2; the macOS commands omit `--gui`.
Without JavaScript, all three operating-system sections remain readable.

The existing boundary and comparison diagrams remain in place. The setup diagram has equal-width cards
and wrapped descriptions. Small screens use its vertical version. Each diagram has equivalent text beside it.

The [documentation](README.md) uses a shared Jekyll/Pages theme layout. Markdown remains the maintained source;
there are no parallel HTML documents to edit or commit. Pages renders the theme during publishing,
and the local preview rebuilds when Markdown changes. Relative Markdown links work on GitHub and on the site.
The shared layout reuses the original navigation, footer, analytics, and automatic color modes.

### Build and reproduce

Use Python 3.10 or newer with fontconfig, the documented fonts, and the pinned media build requirement.
FontTools outlines lettering; the existing browser renderer creates PNGs.
For the documentation preview, use Ruby and Bundler with the versions locked in `Gemfile.lock`.
The published website serves static files and needs no Ruby server or browser Markdown library.

```sh
python3 -m pip install --require-hashes -r tools/media-build-requirements.txt
python3 tools/build-media-pack.py
node tools/export-media-pack.mjs
python3 tools/package-media-pack.py
```

Run these commands from the repository root in an environment where the documented build tools are installed.
The raster exporter needs the installed `playwright` module and its Chromium browser.
If the module is installed globally, configure Node's module lookup for that installation.
The builders write only their named outputs; they do not run installation commands or change hosting settings.
Rebuild the ZIP after changing artwork or this guide. For a live theme preview, run:

```sh
bundle install
bundle exec jekyll serve --destination /tmp/agent-airlock-site --baseurl "" --port 4005
```

Jekyll writes only disposable build output to that temporary directory. Do not commit that output.
The shared layout, navigation, and site address live in `_layouts/documentation.html`, `_data/documentation.yml`, and `_config.yml`.

### Accessibility and use

Keep essential page text in HTML. Use empty alternative text for a decorative mark beside the visible product name.
For a standalone mark, use “Air stopped by a closed padlock.” Pair connection diagrams with a text description.
The mark describes the brand; it is not a complete security diagram.

The console supports arrow keys, Home, End, and the normal Tab order.
Copy failures show a message and leave the commands selectable.
The current verification record separates automated results from screen-reader and actual browser-zoom checks still needed.

### Conclusion

Choose the provided logo variant for its background and use the documented files and dimensions.
For future changes, edit the shared source geometry and rebuild the exports instead of drawing assets separately.

### Additional resources

- [Documentation index](README.md)
- [Architecture](architecture.md)
- [Verification evidence](compliance.md)
- [Media pack ZIP](../images/agent-airlock-media-pack.zip)
- [Media builder](https://github.com/gabrielmongefranco/agent-airlock/blob/main/tools/build-media-pack.py)
- [Raster exporter](https://github.com/gabrielmongefranco/agent-airlock/blob/main/tools/export-media-pack.mjs)
- [Packager](https://github.com/gabrielmongefranco/agent-airlock/blob/main/tools/package-media-pack.py)
- [Pages theme configuration](https://github.com/gabrielmongefranco/agent-airlock/blob/main/_config.yml)
- [Pinned build requirements](https://github.com/gabrielmongefranco/agent-airlock/blob/main/tools/media-build-requirements.txt)
- [DejaVu source](https://github.com/dejavu-fonts/dejavu-fonts)
- [Lato](https://www.latofonts.com/)
- [GitHub social preview requirements](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)
- [GNU Free Documentation License 1.3](https://www.gnu.org/licenses/fdl-1.3.html)

[Back to project README](../README.md)
