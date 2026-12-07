<!--
This file is part of Agent Airlock™
docs/compliance.md
Author(s): Gabriel Mongefranco
Created: 2026-12-06
Last Modified: 2026-12-06
Summary: Records verified accessibility, security, content preservation, and media export checks for the approved site.
Notes: See README file for documentation and full license information.

Copyright © 2026 Gabriel Mongefranco
Licensed under the GNU Free Documentation License v1.3 or later.
See <https://www.gnu.org/licenses/fdl-1.3.html>. See README for full license information.
-->

# Agent Airlock™

## Website and media verification

[Back to project README](../README.md)

This page records checks on the home page, rendered documentation, installation console, and approved media.
It separates automated evidence from human checks still needed.
It does not assess container isolation or claim regulatory compliance.

### Content and behavior

The Documentation button opens the hosted documentation. The logo and project name link to the home page.
The other toolbar links, bottom footer links, and Google Analytics block are preserved.
The website retains its original dark and light colors and background gradients.
The original boundary and comparison diagrams are unchanged.
The setup diagram now uses equal-width cards and wrapped descriptions, with a vertical version for small screens.

The introduction uses three short sentences. Header buttons are 34 pixels high with 15-pixel icons.
The installation console provides Linux, Windows, and macOS tabs and an icon-only copy button.
All three sections remain readable without JavaScript.

### Automated browser checks

Checks use Chromium 154 and axe-core 4.14.1. The temporary checker and browser stay outside the repository.
The checker package's SHA-512 digest matched the official registry record.
Google Analytics requests are blocked during browser tests so verification does not add test traffic to the site's analytics.
The analytics source code itself remains unchanged.

The browser scripts check these behaviors:

- Home page and selected preview at 320, 375, 768, and 1440 CSS pixels, with all three OS tabs.
- Both dark and light modes.
- One visible panel, correct commands for each OS, and exact clipboard text.
- Keyboard arrow, Home, and End controls, and the normal Tab order.
- Clipboard permission failure, empty commands, and readable content without JavaScript.
- Untrusted query text cannot change the selected tab or add HTML.
- Text enlarged to 200% at 320 pixels with paragraph spacing overrides.
- Seven rendered documentation pages at 320, 768, and 1440 pixels.
- Diagram labels fit inside their cards, and a 320-pixel screen selects the vertical setup image.

The native Jekyll output passed all 42 documentation cases and all 48 home-page cases with zero axe-core violations. Both modes passed the layout checks. The 48 home-page cases covered two URLs, four widths, three OS tabs, and two modes. The 42 documentation cases covered seven pages, three widths, and two modes.

Clipboard success and denial, empty commands, the no-JavaScript view, keyboard controls, and 200% text enlargement at 320 pixels also passed. Every setup-diagram text element stayed inside its card. Header targets measured 34 pixels high with 15-pixel icons.
Automated checks and text-size overrides do not establish WCAG conformance or replace a test of actual browser zoom.

### Security and privacy

The installation script uses a fixed list of operating-system tabs. It copies plain text and never runs a shell command.
It does not read query strings, interpret markup, or send command content to a service.
If copying is unavailable or denied, an actionable status message leaves the text selectable.

Documentation stays in Markdown and uses a shared Jekyll/Pages theme layout. The repository stores no generated
HTML copies of the documents. There is no browser Markdown parser or document upload endpoint.
Reviewed repository content is rendered using Pages' normal Markdown and HTML authoring rules.
The archive uses an explicit allowlist of public files and rejects missing files and symlinks.
It never reads configuration files, credential stores, or the repository's hidden directories.

The review applies the relevant [OWASP DOM guidance](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
and the client-side concerns in [Application Security Verification Standard (ASVS) 5.0](https://github.com/OWASP/ASVS/tree/v5.0.0).
This is a narrow code and browser review, not a complete ASVS assessment.

### Build dependencies

The website has no added browser package dependency. FontTools is pinned with a SHA-256 hash
in `tools/media-build-requirements.txt`:

| Tool | Version | Purpose |
| --- | --- | --- |
| FontTools | 4.69.1 | Convert known installed font glyphs to SVG paths |

On December 6, 2026, the official PyPI record for this exact FontTools version reported no vulnerabilities.
The downloaded wheel matched its pinned digest. The raster exporter reuses the installed browser renderer.

The local theme build matches Pages' supported Jekyll 3.10.0 and Primer 0.6.0 versions.
Plugins and transitive dependencies are locked in `Gemfile.lock`; the local server uses patched WEBrick 1.9.2.
A RubySec advisory check of all 54 locked specifications found no applicable advisories.
The compatible toolchain includes Ruby Sass 3.7.4, which is end-of-life. It is a publishing dependency,
not a server used by the published static website. Review the platform's toolchain when upgrading the theme.
These checks do not claim that future versions or every dependency environment are safe.

### Asset checks

Production logos and wordmarks contain real vector paths and no embedded bitmap or font files.
PNG logo and symbol exports retain transparent pixels. Social previews are 1280 × 640 and under 1 MB.
The repository preview is 912 × 512 and its thumbnail is 360 × 202, both derived from the same composition.
The ICO contains six PNG frames at 16, 32, 48, 64, 128, and 256 pixels.
Required square PNG icons include 16, 32, 48, 64, 128, 180, 192, 256, and 512 pixels.
Image metadata and the archive retain license notices and the font notices. All 16 approved SVG/PNG pairs passed vector, dimension, and PNG-chunk checks. The six ICO frames decoded at their stated sizes. The 76-file archive passed its CRC and path checks, and a negative test confirmed that packaging rejects symlink inputs.

The [branding guide](branding.md) gives placement, typography, and alternative-text guidance.
Unused direction images and the root comparison-gallery files have been removed.

### Remaining human checks

Test the main flows with a screen reader and actual 200% browser zoom.
Inspect the 16-pixel icon on ordinary and dense displays and confirm that its wind and lock remain recognizable.
The commands were checked against the launcher; they were not used to install system packages during these tests.

### Conclusion

Use the browser and asset evidence to review this change. Complete the remaining human accessibility checks before making a conformance claim.

### Additional resources

- [Branding guide](branding.md)
- [Architecture](architecture.md)
- [Documentation index](README.md)
- [WAI tabs pattern](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/)
- [OWASP DOM guidance](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
- [OWASP ASVS 5.0](https://github.com/OWASP/ASVS/tree/v5.0.0)
- [FontTools release](https://pypi.org/project/fonttools/4.69.1/)
- [Pages dependency versions](https://pages.github.com/versions/)
- [RubySec advisory database](https://github.com/rubysec/ruby-advisory-db)
- [GNU Free Documentation License 1.3](https://www.gnu.org/licenses/fdl-1.3.html)

[Back to project README](../README.md)
