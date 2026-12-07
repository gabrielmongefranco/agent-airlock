#!/usr/bin/env python3
# This file is part of Agent Airlock™
# tools/build-media-directions.py
# Author(s): Gabriel Mongefranco
# Created: 2026-12-06
# Last Modified: 2026-12-06
# Summary: Defines the approved palette, shared mark geometry, and vector source helpers.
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

"""Provide the approved palette, shared wind-and-padlock mark, and SVG helpers.

The production builder imports these definitions so every export uses the same
geometry and lettering rules. Running this module delegates to build-media-pack.py
and needs its documented build requirements. It never produces unused directions.
"""

from dataclasses import dataclass
from html import escape
from pathlib import Path


OUTPUT_DIRECTORY = Path(__file__).resolve().parents[1] / "images"
TAGLINE = "For when you just don't trust the AI."
DESCRIPTOR = "Sandbox your AI agents without admin rights."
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
        "mount-index", "Mount index", "01", "#F6F8FC", "#0F1A2B",
        "#0B5460", "#7FE3F2", SERIF,
        "Serif lettering, the original blue and teal palette, and air stopped by a padlock.",
        "Three wind streams stop at a closed padlock. The keyhole is transparent.",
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
    if direction.slug == "mount-index":
        geometry = (
            '<g fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round">'
            '<path d="M4 28h24a8 8 0 1 0-8-8"/>'
            '<path d="M2 48h34"/>'
            '<path d="M6 68h22a8 8 0 1 1-8 8"/></g>'
            '<path d="M52 40V30a14 14 0 0 1 28 0v10" fill="none" '
            'stroke="currentColor" stroke-width="7" stroke-linecap="round"/>'
            '<path fill-rule="evenodd" d="M53 40H79A9 9 0 0 1 88 49V69A9 9 0 0 1 79 78H53A9 9 0 0 1 44 69V49A9 9 0 0 1 53 40Z '
            'M66 50A5 5 0 0 0 63.5 59.33V69H68.5V59.33A5 5 0 0 0 66 50Z"/>'
        )
    else:
        geometry = (
            '<path d="M28 72H26C4 72 4 24 26 24H70C92 24 92 72 70 72H52" '
            'fill="none" stroke="currentColor" stroke-width="12"/>'
            '<path d="M20 64H36V80H20Z M44 64H60V80H44Z"/>'
        )
    return (
        f'<g transform="translate({x} {y}) scale({size / 96})" '
        f'fill="{color}" color="{color}">{geometry}</g>'
    )


def background(width, height):
    """Return the original dark blue background with cyan and violet glows."""
    return (
        '<defs><radialGradient id="cyan-wash" cx="12%" cy="10%" r="75%">'
        '<stop stop-color="#7FE3F2" stop-opacity=".18"/><stop offset="1" stop-color="#7FE3F2" stop-opacity="0"/>'
        '</radialGradient><radialGradient id="violet-wash" cx="88%" cy="10%" r="70%">'
        '<stop stop-color="#C9A0FF" stop-opacity=".16"/><stop offset="1" stop-color="#C9A0FF" stop-opacity="0"/>'
        '</radialGradient></defs>'
        + rect(0, 0, width, height, "#0A1020")
        + f'<rect width="{width}" height="{height}" fill="url(#cyan-wash)"/>'
        + f'<rect width="{width}" height="{height}" fill="url(#violet-wash)"/>'
    )


def social(direction):
    """Return the approved identity in the original dark blue and cyan palette."""
    d = direction
    return (
        background(1280, 640)
        + text(60, 78, "Agent Airlock™", 28, d.paper, SANS, 700)
        + text(60, 248, "Agent", 113, d.paper, d.family, 700)
        + text(54, 374, "Airlock", 113, d.paper, d.family, 700)
        + text(60, 446, TAGLINE, 30, d.paper)
        + rect(60, 490, 1160, 3, d.inverse_accent)
        + text(60, 546, "Code lives in ~/git.", 24, d.paper, MONO)
        + text(60, 587, "Models run on the host.", 24, d.paper, MONO)
        + mark(d, 815, 99, 370, d.inverse_accent)
        + text(818, 546, "Sandbox your AI agents", 25, d.paper, SANS)
        + text(818, 587, "without admin rights.", 25, d.paper, SANS)
    )


def nested(x, y, width, height, source_width, source_height, content):
    """Place vector content on a review board without changing its aspect ratio."""
    return (
        f'<svg x="{x}" y="{y}" width="{width}" height="{height}" '
        f'viewBox="0 0 {source_width} {source_height}">{content}</svg>'
    )


def svg_document(filename, width, height, title, description, content):
    """Wrap vector content in an accessible SVG with the documentation license."""
    return f'''<!--
This file is part of Agent Airlock™
{filename}
Author(s): Gabriel Mongefranco
Created: 2026-12-06
Last Modified: 2026-12-06
Summary: {escape(title)}. Selected Mount direction.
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


if __name__ == "__main__":
    import runpy
    runpy.run_path(str(Path(__file__).with_name("build-media-pack.py")), run_name="__main__")
