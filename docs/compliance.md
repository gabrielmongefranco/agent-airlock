<!--
This file is part of Agent Airlock™
docs/compliance.md
Author(s): Gabriel Mongefranco
Created: 2026-12-06
Last Modified: 2026-12-06
Summary: Records accessibility and security checks for the media proposal review page.
Notes: See README file for documentation and full license information.

Copyright © 2026 Gabriel Mongefranco
Licensed under the GNU Free Documentation License v1.3 or later.
See <https://www.gnu.org/licenses/fdl-1.3.html>. See README for full license information.
-->

# Agent Airlock™

## Media proposal verification

[Back to project README](../README.md)

This page records checks on the [media proposal gallery](../media-pack.html) and
its artwork. It helps reviewers separate measured results from remaining human
checks. It does not assess the container's isolation or claim regulatory compliance.

### Automated accessibility checks

Checks ran on December 6, 2026, with Chromium 154 and axe-core 4.14.1.
The temporary browser and checker were kept outside the repository. No runtime
dependency was added. The checker package's SHA-512 checksum matched the npm registry record.

| Check | Result |
| --- | --- |
| axe-core WCAG 2 A/AA, 2.1 AA, 2.2 AA, and best-practice rules | Zero violations and zero incomplete checks in all eight runs |
| Viewports | 320, 375, 768, and 1440 CSS pixels, each in light and dark mode |
| Horizontal page scrolling and broken images | None in the eight viewport checks |
| Text enlargement and spacing | No horizontal page scrolling at 320 pixels with 200% text size and paragraph spacing overrides |
| Keyboard traversal | The skip link worked; every link was reached by Tab |
| Visible keyboard focus | The focused skip link had a 3-pixel outline |
| Pointer targets | All gallery links measured at least 24 × 24 CSS pixels in all eight viewport checks |
| Heading structure | One H1; semantic sections and headings in the gallery |
| Local gallery links | All nine links without fragment identifiers returned successfully |
| Transparent artwork | All nine logo and mark PNGs contained fully transparent and fully opaque pixels |

The text-spacing check used 1.5 line height, 0.12em letter spacing, 0.16em word
spacing, and 2em paragraph spacing. Text enlargement is not a test of a browser's
zoom interface. Automated checks do not establish WCAG conformance.

Palette measurements and intended combinations appear in [Branding proposals](branding.md).
The normal-text combinations range from 4.93:1 to 15.11:1.

### Security and privacy

The gallery contains static HTML, CSS, and images. It has no forms, application
scripts, cookies, remote fonts, analytics, or third-party image requests.
Its Content Security Policy (CSP) denies resources by default and permits only
same-origin images and styles. It also blocks form submission and base URL changes.

A negative browser check inserted an inline script. The policy blocked it, and
the test confirmed that its assignment did not run. This is a check of the gallery's
policy, not a security assessment of the existing home page.

The policy is delivered through a meta element because the review is a static page.
Such a policy cannot set `frame-ancestors`; embedding protection would need a hosting
response header. The gallery holds no private data or privileged controls.
No repository hosting or security settings were changed.

The review uses the [OWASP CSP guidance](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html)
and the applicable client-side concerns in the
[Application Security Verification Standard 5.0](https://github.com/OWASP/ASVS/tree/v5.0.0).
This narrow review is not a full ASVS assessment.

### Remaining human checks

Before publishing the selected identity, review the gallery with a screen reader
and test actual 200% browser zoom. Check the small icons on ordinary and dense displays,
and ask intended users whether the marks suggest the intended concepts.
The selected lettering needs outlines before final SVG delivery so it does not depend on installed fonts.

The fixed-size image compositions remain image studies. A production home page
must keep essential text in HTML and use a responsive layout.
The media pack remains subject to the selection and production work listed in
[Branding proposals](branding.md).

### Conclusion

The recorded checks support review of the three proposals. Complete the human
checks and the selected production pack before treating the identity as final.

### Additional resources

- [Media proposal gallery](../media-pack.html)
- [Branding proposals](branding.md)
- [Accessibility skill](../skills/accessibility/SKILL.md)
- [axe-core](https://github.com/dequelabs/axe-core)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [OWASP Content Security Policy guidance](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html)
- [OWASP ASVS 5.0](https://github.com/OWASP/ASVS/tree/v5.0.0)
- [GNU Free Documentation License 1.3](https://www.gnu.org/licenses/fdl-1.3.html)

[Back to project README](../README.md)
