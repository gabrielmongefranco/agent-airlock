#!/usr/bin/env python3
# This file is part of Agent Airlock™
# tools/build-media-directions.py
# Author(s): Gabriel Mongefranco
# Created: 2026-12-06
# Last Modified: 2026-12-06
# Summary: Builds three vector media proposals from shared geometry and colors.
# Notes: See README file for documentation and full license information.
#
# Copyright © 2026 Gabriel Mongefranco
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License along
# with this program. If not, see <https://www.gnu.org/licenses/>.

"""Write self-contained SVG proposals to the repository's images directory.

Run with Python 3 and no arguments. No network access or third-party packages
are required. Existing proposal SVGs with the same names are replaced; other
files are untouched. Filesystem failures propagate with a nonzero exit status.
Each SVG includes a text alternative. These are design studies, not approved
brand assets, and their lettering uses the documented installed font families.
"""

from dataclasses import dataclass
from html import escape
from pathlib import Path


OUTPUT_DIRECTORY = Path(__file__).resolve().parents[1] / "images"
TAGLINE = "For when you just don't trust the AI."
SANS = "Lato, Arial, sans-serif"
MONO = "DejaVu Sans Mono, Consolas, monospace"
SERIF = "DejaVu Serif, Georgia, serif"


@dataclass(frozen=True)
class Direction:
    """Hold a proposal's name, fonts, colors, and explanatory text."""

    slug: str
    name: str
    number: str
    paper: str
    ink: str
    accent: str
    inverse_accent: str
    family: str
    description: str
    mark_description: str


DIRECTIONS = (
    Direction(
        "machined-port", "Machined port", "01", "#F3EFE4", "#202621",
        "#B83C24", "#FF967B", SANS,
        "A solid boundary with a visible opening for a connection.",
        "A square enclosure has a gap on its right side, crossed by a short bar.",
    ),
    Direction(
        "local-circuit", "Local circuit", "02", "#EFF4FF", "#111D3A",
        "#2357D9", "#9BB9FF", MONO,
        "The local model connection becomes the central visual.",
        "A rounded loop ends in two square terminals beside each other.",
    ),
    Direction(
        "mount-index", "Mount index", "03", "#FCFAF3", "#20251F",
        "#43551B", "#D5F66A", SERIF,
        "One connected directory stands out in a type-led identity.",
        "Three index tabs sit above a mounting rail. Only the middle tab connects to the rail.",
    ),
)


def text(x, y, value, size=24, color="#202621", family=SANS, weight=400):
    """Return encoded SVG text at a baseline in SVG user units."""
    return (
        f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}" '
        f'font-size="{size}" font-weight="{weight}">{escape(value)}</text>'
    )


def rect(x, y, width, height, fill, radius=0):
    """Return a rectangle using the proposal's trusted numeric constants."""
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" fill="{fill}"/>'


def mark(direction, x=0, y=0, size=96, color=None):
    """Return a scaled mark, reusing identical geometry across every placement."""
    color = color or direction.accent
    if direction.slug == "machined-port":
        geometry = '<path d="M68 12H12V84H68V60H56V72H24V24H56V36H68Z M44 42H84V54H44Z"/>'
    elif direction.slug == "local-circuit":
        geometry = (
            '<path d="M28 72H26C4 72 4 24 26 24H70C92 24 92 72 70 72H52" '
            'fill="none" stroke="currentColor" stroke-width="12"/>'
            '<path d="M20 64H36V80H20Z M44 64H60V80H44Z"/>'
        )
    else:
        geometry = (
            '<path d="M12 72H84V84H12Z M12 12H28V52H12Z '
            'M40 24H56V72H40Z M68 12H84V52H68Z"/>'
        )
    return (
        f'<g transform="translate({x} {y}) scale({size / 96})" '
        f'fill="{color}" color="{color}">{geometry}</g>'
    )


def wordmark(direction, inverse=False):
    """Return a transparent logo intended for the documented light or dark ground."""
    ink = direction.paper if inverse else direction.ink
    accent = direction.inverse_accent if inverse else direction.accent
    return (
        mark(direction, 16, 46, 108, accent)
        + text(154, 125, "Agent Airlock™", 66, ink, direction.family, 700)
    )


def banner(direction):
    """Return a 1280 by 300 README composition with the existing tagline."""
    d = direction
    if d.slug == "machined-port":
        return (
            rect(0, 0, 1280, 300, d.paper)
            + rect(0, 0, 16, 300, d.accent)
            + mark(d, 56, 71, 158)
            + text(254, 137, "Agent Airlock", 76, d.ink, d.family, 900)
            + text(711, 84, "™", 20, d.ink)
            + text(258, 192, TAGLINE, 30, d.ink)
            + text(258, 255, "Rootless container / Local model access", 21, d.accent, MONO)
        )
    if d.slug == "local-circuit":
        return (
            rect(0, 0, 1280, 300, d.ink)
            + mark(d, 48, 59, 182, d.inverse_accent)
            + text(272, 116, "Agent Airlock™", 64, d.paper, d.family, 700)
            + text(276, 173, TAGLINE, 29, d.paper, SANS)
            + f'<path d="M278 235H924V206H1168" fill="none" stroke="{d.inverse_accent}" stroke-width="4"/>'
            + rect(266, 223, 24, 24, d.inverse_accent)
            + rect(1156, 194, 24, 24, d.inverse_accent)
            + text(316, 218, "~/git", 20, d.paper, MONO)
            + text(976, 256, "Local models", 20, d.paper, MONO)
        )
    return (
        rect(0, 0, 1280, 300, d.inverse_accent)
        + text(52, 112, "Agent Airlock", 78, d.ink, d.family, 700)
        + text(747, 63, "™", 22, d.ink)
        + text(58, 176, TAGLINE, 28, d.ink)
        + rect(56, 221, 850, 2, d.ink)
        + text(58, 260, "~/git  /  Rootless podman  /  Local models", 20, d.ink, MONO)
        + mark(d, 972, 36, 224, d.ink)
    )


def diagram(direction, x, y, scale=1):
    """Return a labeled connection study, not an exhaustive security diagram."""
    d = direction
    return (
        f'<g transform="translate({x} {y}) scale({scale})">'
        + f'<rect x="0" y="0" width="400" height="232" fill="none" stroke="{d.inverse_accent}" stroke-width="4"/>'
        + text(24, 40, "Container", 21, d.paper, MONO)
        + text(24, 105, "Agents + tools", 26, d.paper, SANS, 700)
        + text(24, 158, "~/git read + write", 22, d.paper, MONO)
        + f'<path d="M300 232V292H96V346" fill="none" stroke="{d.inverse_accent}" stroke-width="5"/>'
        + rect(86, 336, 20, 20, d.inverse_accent)
        + text(127, 352, "Host model server", 22, d.paper, SANS, 700)
        + text(0, 411, "Connection shown; network stays open.", 17, d.paper, SANS)
        + '</g>'
    )


def social(direction):
    """Return a 1280 by 640 social composition and home-page style study."""
    d = direction
    if d.slug == "machined-port":
        return (
            rect(0, 0, 1280, 640, d.paper)
            + rect(842, 0, 438, 640, d.accent)
            + mark(d, 52, 40, 84)
            + text(154, 91, "Agent Airlock™", 28, d.ink, d.family, 900)
            + text(58, 253, "Agent", 112, d.ink, d.family, 900)
            + text(53, 367, "Airlock", 112, d.ink, d.family, 900)
            + text(432, 301, "™", 28, d.ink)
            + text(60, 436, TAGLINE, 32, d.ink)
            + rect(60, 478, 666, 2, d.ink)
            + text(60, 531, "Agents inside a rootless container.", 26, d.ink)
            + text(60, 572, "Local models stay on the host.", 26, d.ink)
            + mark(d, 884, 157, 330, d.paper)
            + text(884, 566, "~/git", 29, d.paper, MONO, 700)
        )
    if d.slug == "local-circuit":
        return (
            rect(0, 0, 1280, 640, d.ink)
            + f'<path d="M48 127H1232 M762 48V592" stroke="{d.inverse_accent}" stroke-width="2" fill="none"/>'
            + mark(d, 42, 29, 74, d.inverse_accent)
            + text(139, 79, "Agent Airlock™", 30, d.paper, d.family, 700)
            + text(48, 242, "Agent", 85, d.paper, d.family, 700)
            + text(48, 337, "Airlock", 85, d.paper, d.family, 700)
            + text(48, 413, "For when you just", 30, d.paper)
            + text(48, 455, "don't trust the AI.", 30, d.paper)
            + text(48, 557, "Rootless podman", 24, d.inverse_accent, d.family)
            + diagram(d, 804, 169, 0.96)
        )
    return (
        rect(0, 0, 1280, 640, d.inverse_accent)
        + text(60, 78, "Agent Airlock™", 28, d.ink, SANS, 700)
        + text(60, 248, "Agent", 113, d.ink, d.family, 700)
        + text(54, 374, "Airlock", 113, d.ink, d.family, 700)
        + text(60, 446, TAGLINE, 30, d.ink)
        + rect(60, 490, 1160, 3, d.ink)
        + text(60, 546, "Code lives in ~/git.", 24, d.ink, MONO)
        + text(60, 587, "Models run on the host.", 24, d.ink, MONO)
        + mark(d, 815, 99, 370, d.ink)
        + text(894, 576, "Rootless podman", 24, d.ink, MONO)
    )


def nested(x, y, width, height, source_width, source_height, content):
    """Place vector content on a review board without changing its aspect ratio."""
    return (
        f'<svg x="{x}" y="{y}" width="{width}" height="{height}" '
        f'viewBox="0 0 {source_width} {source_height}">{content}</svg>'
    )


def board(direction):
    """Return a review board showing each required placement and small-size samples."""
    d = direction
    parts = [
        rect(0, 0, 1600, 1210, "#E8E8E3"),
        text(40, 62, f"{d.number} / {d.name}", 40, d.ink, SANS, 700),
        text(40, 102, d.description, 23, d.ink),
        text(40, 148, "Logo on light", 20, d.ink),
        text(1000, 148, "Logo on dark", 20, d.ink),
        rect(40, 168, 920, 192, d.paper),
        rect(1000, 168, 560, 192, d.ink),
        nested(50, 169, 900, 190, 960, 200, wordmark(d)),
        nested(1010, 169, 540, 190, 960, 200, wordmark(d, True)),
        text(40, 405, "README banner", 20, d.ink),
        nested(40, 426, 920, 216, 1280, 300, banner(d)),
        text(1000, 405, "Mark at 96 / 48 / 32 / 16 px", 20, d.ink),
        rect(1000, 426, 560, 216, d.paper),
        mark(d, 1020, 444, 96),
        mark(d, 1144, 468, 48),
        mark(d, 1224, 476, 32),
        mark(d, 1292, 484, 16),
        rect(1360, 426, 200, 216, d.ink),
        mark(d, 1400, 453, 112, d.inverse_accent),
        text(40, 691, "Social preview / home page composition", 20, d.ink),
        nested(40, 712, 920, 460, 1280, 640, social(d)),
        text(1000, 716, "Palette", 28, d.ink, SANS, 700),
    ]
    for index, color in enumerate((d.paper, d.ink, d.accent, d.inverse_accent)):
        parts += [
            rect(1000 + index * 140, 746, 128, 72, color),
            text(1000 + index * 140, 850, color, 18, d.ink, MONO),
        ]
    parts += [
        text(1000, 925, "Type", 28, d.ink, SANS, 700),
        text(1000, 972, d.family.split(",")[0], 30, d.ink, d.family, 700),
        text(1000, 1020, "Supporting text: Lato", 23, d.ink),
        text(1000, 1090, "Concept study. Selection pending.", 22, d.ink),
        text(1000, 1125, "The existing tagline is unchanged.", 22, d.ink),
        text(1000, 1160, "Not an exhaustive security diagram.", 22, d.ink),
    ]
    return "".join(parts)


def svg_document(filename, width, height, title, description, content):
    """Wrap vector content in an accessible SVG with the documentation license."""
    return f'''<!--
This file is part of Agent Airlock™
{filename}
Author(s): Gabriel Mongefranco
Created: 2026-12-06
Last Modified: 2026-12-06
Summary: {escape(title)}. Unapproved design proposal.
Notes: See README file for documentation and full license information.

Copyright © 2026 Gabriel Mongefranco
Licensed under the GNU Free Documentation License v1.3 or later.
See <https://www.gnu.org/licenses/fdl-1.3.html>.
-->
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"
     viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title>
<desc id="desc">{escape(description)}</desc>
{content}
</svg>
'''


def main():
    """Write the fixed proposal inventory; print filenames after successful writes."""
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    for d in DIRECTIONS:
        compositions = (
            ("logo", 960, 200, wordmark(d), d.mark_description + " Agent Airlock™ wordmark on a transparent background for light surfaces."),
            ("logo-dark", 960, 200, wordmark(d, True), d.mark_description + " Agent Airlock™ wordmark on a transparent background for dark surfaces."),
            ("readme", 1280, 300, banner(d), f"Agent Airlock™. {TAGLINE} Rootless container with local model access."),
            ("social", 1280, 640, social(d), f"Agent Airlock™. {TAGLINE} Agents work inside a rootless container, write to ~/git, and connect to models on the host. This is a connection study, not a full security diagram; the network stays open by default."),
            ("icon", 96, 96, mark(d), d.mark_description),
            ("board", 1600, 1210, board(d), f"{d.name} proposal: logo on light and dark, README banner, social preview, icon at 96, 48, 32 and 16 pixels, palette, and typography. {d.mark_description} {d.description} The adjacent branding guide describes all placements."),
        )
        for placement, width, height, content, description in compositions:
            filename = f"agent-airlock-{d.slug}-{placement}.svg"
            title = f"{d.name}: {placement.replace('-', ' ')}"
            (OUTPUT_DIRECTORY / filename).write_text(
                svg_document(filename, width, height, title, description, content),
                encoding="utf-8",
            )
            print(f"Wrote images/{filename}")


if __name__ == "__main__":
    main()
