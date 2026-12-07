#!/usr/bin/env python3
# This file is part of Agent Airlock™
# tools/build-media-pack.py
# Author(s): Gabriel Mongefranco
# Created: 2026-12-06
# Last Modified: 2026-12-06
# Summary: Builds the approved Mount media masters with outlined lettering and shared wind-and-padlock geometry.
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

"""Build approved SVG masters and synchronize the home page's inline symbol.

Run with Python 3, fontconfig, the documented fonts, and the pinned optional build
requirements. No arguments, network, credentials, or private data are needed.
Writes only named images and the existing aa-mark symbol in index.html. Lettering
is converted to vector paths, with accessible titles and descriptions retained.
PNG and ICO exports are produced by export-media-pack.mjs. Failures return a
nonzero exit status with an actionable message.
"""

from functools import lru_cache
from pathlib import Path
import re
import runpy
import subprocess
import sys
import xml.etree.ElementTree as ET

try:
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont
except ImportError:
    raise SystemExit("Install the pinned media build requirement before building the artwork.") from None


ROOT = Path(__file__).resolve().parents[1]
IMAGES = ROOT / "images"
MEDIA = runpy.run_path(str(ROOT / "tools/build-media-directions.py"))
DIRECTION = next(d for d in MEDIA["DIRECTIONS"] if d.slug == "mount-index")
SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)


@lru_cache(maxsize=None)
def _font(family, weight):
    style = "Black" if weight >= 900 else "Bold" if weight >= 700 else "Regular"
    result = subprocess.run(
        ["fc-match", "-f", "%{file}\n%{family}", f"{family}:style={style}"],
        check=True, capture_output=True, text=True,
    )
    filename, matched_family = result.stdout.split("\n", 1)
    path = Path(filename)
    families = {name.strip().casefold() for name in matched_family.split(",")}
    if not path.is_file() or family.casefold() not in families:
        raise ValueError("A required font is missing")
    return TTFont(path)


def _outline(document):
    header = document[:document.index("<svg")]
    root = ET.fromstring(document[document.index("<svg"):])
    for parent in root.iter():
        for node in list(parent):
            if node.tag != f"{{{SVG}}}text":
                continue
            value = "".join(node.itertext())
            family = node.get("font-family", "Lato").split(",")[0]
            font = _font(family, int(node.get("font-weight", "400")))
            glyphs = font.getGlyphSet()
            cmap = font.getBestCmap()
            scale = float(node.get("font-size", "24")) / font["head"].unitsPerEm
            group = ET.Element(f"{{{SVG}}}g", {
                "fill": node.get("fill", DIRECTION.ink),
                "aria-label": value,
                "transform": f'translate({node.get("x", "0")} {node.get("y", "0")}) scale({scale} {-scale})',
            })
            cursor = 0
            previous = None
            kerning = {}
            if "kern" in font:
                for table in font["kern"].kernTables:
                    kerning.update(getattr(table, "kernTable", {}))
            for character in value:
                name = cmap.get(ord(character))
                if name is None:
                    raise ValueError("A required glyph is missing")
                cursor += kerning.get((previous, name), 0)
                pen = SVGPathPen(glyphs)
                glyphs[name].draw(TransformPen(pen, (1, 0, 0, 1, cursor, 0)))
                commands = pen.getCommands()
                if commands:
                    ET.SubElement(group, f"{{{SVG}}}path", {"d": commands})
                cursor += font["hmtx"].metrics[name][0]
                previous = name
            parent.insert(list(parent).index(node), group)
            parent.remove(node)
    attribution = "<!-- Lettering uses DejaVu Serif, DejaVu Sans Mono, and Lato. Font notices are in assets/fonts. -->\n"
    return header + attribution + ET.tostring(root, encoding="unicode") + "\n"


def _document(name, width, height, title, description, content):
    document = MEDIA["svg_document"](name, width, height, title, description, content)
    document = document.replace(". Unapproved design proposal.", ". Approved Mount direction.")
    return _outline(document)


def _write(name, width, height, title, description, content):
    (IMAGES / name).write_text(_document(name, width, height, title, description, content), encoding="utf-8")


def main():
    """Write the fixed approved SVG inventory and update only the inline mark.

    Returns None. Requires write access to images and index.html. Font and file
    errors propagate to the command entry point; all text alternatives survive
    outlining, and the transparent keyhole uses the same geometry in every asset.
    """
    d = DIRECTION
    mark, text, rect = MEDIA["mark"], MEDIA["text"], MEDIA["rect"]
    serif, sans, mono = MEDIA["SERIF"], MEDIA["SANS"], MEDIA["MONO"]
    IMAGES.mkdir(exist_ok=True)
    for suffix, ink, accent in (("light", d.ink, d.accent), ("dark", d.paper, d.inverse_accent)):
        logo = mark(d, 24, 30, 140, accent) + text(194, 123, "Agent Airlock™", 64, ink, serif, 700)
        _write(f"agent-airlock-logo-{suffix}.svg", 960, 200, f"Agent Airlock logo for {suffix} surfaces", d.mark_description + " Agent Airlock wordmark.", logo)
    for suffix, color in (("primary", d.accent), ("dark", d.ink), ("white", "#FFFFFF"), ("monochrome", "#000000")):
        _write(f"agent-airlock-symbol-{suffix}.svg", 96, 96, f"Agent Airlock {suffix} symbol", d.mark_description, mark(d, color=color))
    banner = (
        MEDIA["background"](1280, 300) + mark(d, 44, 62, 176, d.inverse_accent)
        + text(260, 130, "Agent Airlock™", 76, d.paper, serif, 700)
        + text(263, 193, MEDIA["TAGLINE"], 28, d.paper, sans)
        + text(263, 253, MEDIA["DESCRIPTOR"], 23, d.paper, sans)
    )
    _write("agent-airlock-readme-banner.svg", 1280, 300, "Agent Airlock README banner", MEDIA["TAGLINE"] + " " + MEDIA["DESCRIPTOR"], banner)
    social = MEDIA["social"](d)
    _write("agent-airlock-social-preview.svg", 1280, 640, "Agent Airlock social preview", MEDIA["TAGLINE"] + " " + MEDIA["DESCRIPTOR"] + " Air stops at a closed padlock.", social)
    preview = rect(0, 0, 1280, 720, "#0A1020") + MEDIA["nested"](0, 40, 1280, 640, 1280, 640, social)
    _write("agent-airlock-repository-preview.svg", 1280, 720, "Agent Airlock repository preview", "Agent Airlock in serif lettering on dark blue with air stopped by a padlock. " + MEDIA["TAGLINE"], preview)
    icon = rect(0, 0, 1024, 1024, "#0A1020", 128) + mark(d, 120, 120, 784, d.inverse_accent)
    _write("agent-airlock-app-icon.svg", 1024, 1024, "Agent Airlock app icon", d.mark_description, icon)
    _write("favicon.svg", 1024, 1024, "Agent Airlock browser icon", d.mark_description, icon)
    brand_preview = (
        rect(0, 0, 1280, 520, d.paper)
        + text(32, 49, "Logo on light", 24, d.ink, sans, 700)
        + text(672, 49, "Logo on dark", 24, d.ink, sans, 700)
        + rect(16, 72, 608, 190, "#FFFFFF", 8)
        + rect(656, 72, 608, 190, "#0A1020", 8)
        + MEDIA["nested"](25, 86, 590, 160, 960, 200, mark(d, 24, 30, 140) + text(194, 123, "Agent Airlock™", 64, d.ink, serif, 700))
        + MEDIA["nested"](665, 86, 590, 160, 960, 200, mark(d, 24, 30, 140, d.inverse_accent) + text(194, 123, "Agent Airlock™", 64, d.paper, serif, 700))
        + text(32, 322, "The same mark at 96 / 48 / 32 / 16 pixels", 24, d.ink, sans, 700)
        + mark(d, 32, 355, 96) + mark(d, 172, 379, 48)
        + mark(d, 260, 387, 32) + mark(d, 332, 395, 16)
        + text(470, 401, "Original dark and light palette", 30, d.ink, serif, 700)
        + text(470, 450, MEDIA["DESCRIPTOR"], 24, d.ink, sans)
    )
    _write("agent-airlock-brand-preview.svg", 1280, 520, "Agent Airlock light, dark, and small icon previews", "The approved wind-and-padlock mark with the serif wordmark on light and dark surfaces, followed by the same mark at 96, 48, 32, and 16 pixels.", brand_preview)
    illustration = (
        rect(0, 0, 1200, 640, d.paper) + rect(50, 105, 590, 445, "#EFF3FA", 16)
        + text(84, 162, "Inside the airlock", 35, d.ink, serif, 700)
        + text(84, 243, "Agents + editor", 30, d.ink, sans, 700)
        + text(84, 299, "Extensions + installed tools", 28, d.ink, sans)
        + text(84, 379, "~/git", 34, d.accent, mono, 700)
        + text(84, 430, "Read and write your code", 27, d.ink, sans)
        + text(84, 508, "Local models stay on the host.", 27, d.ink, sans)
        + mark(d, 748, 162, 330) + text(746, 560, "Agent Airlock™", 31, d.ink, serif, 700)
    )
    _write("agent-airlock-illustration.svg", 1200, 640, "Agent work inside the airlock", "Agents, the editor, extensions, and installed tools stay inside the airlock. The container reads and writes ~/git and calls local models on the host. The mark is air stopped by a padlock.", illustration)
    mobile = rect(0, 0, 480, 820, d.paper) + text(28, 47, "The airlock boundary", 29, d.ink, serif, 700)
    for y, title, line1, line2 in (
        (90, "Inside the container", "Agents, editor, tools", "Persistent home volume"),
        (300, "Your host code folder", "~/git", "Read + write"),
        (510, "Your host models", "Local model server", "GPU stays on the host"),
    ):
        mobile += rect(28, y, 424, 150, "#EFF3FA", 10)
        mobile += text(48, y + 41, title, 25, d.ink, serif, 700)
        mobile += text(48, y + 85, line1, 23, d.ink, sans)
        mobile += text(48, y + 123, line2, 21, d.ink, sans)
    # The container connects separately to the host code folder and model server.
    mobile += f'<path d="M240 240V270H14V585H28M14 375H28" fill="none" stroke="{d.accent}" stroke-width="5"/>'
    mobile += text(28, 722, "Other host files are not mounted.", 23, d.ink, sans)
    mobile += text(28, 761, "Host services and the internet", 21, d.ink, sans)
    mobile += text(28, 793, "remain reachable by default.", 21, d.ink, sans)
    _write("agent-airlock-boundary-mobile.svg", 480, 820, "The airlock boundary on a small screen", "The container holds agents, the editor, tools, and its home volume. It reads and writes the host's ~/git folder and calls host model servers. Other host files are not mounted. Host services and the internet remain reachable by default.", mobile)
    page = ROOT / "index.html"
    source = page.read_text(encoding="utf-8")
    updated, count = re.subn(r'(<symbol id="aa-mark" viewBox="0 0 96 96">).*?(</symbol>)', lambda match: match[1] + mark(d, color="currentColor") + match[2], source, count=1, flags=re.S)
    if count != 1:
        raise ValueError("The home page mark was not found")
    page.write_text(updated, encoding="utf-8")
    aliases = {
        "agent-airlock-mount-index-logo.svg": "agent-airlock-logo-light.svg",
        "agent-airlock-mount-index-logo-dark.svg": "agent-airlock-logo-dark.svg",
        "agent-airlock-mount-index-readme.svg": "agent-airlock-readme-banner.svg",
        "agent-airlock-mount-index-social.svg": "agent-airlock-social-preview.svg",
        "agent-airlock-mount-index-icon.svg": "agent-airlock-symbol-primary.svg",
        "agent-airlock-mount-index-board.svg": "agent-airlock-brand-preview.svg",
    }
    for alias, master in aliases.items():
        content = (IMAGES / master).read_text(encoding="utf-8").replace(master, alias)
        (IMAGES / alias).write_text(content, encoding="utf-8")
    print("Built approved vector masters with outlined lettering and synchronized the home page mark.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError):
        print("Could not build the media pack. Check the documented fonts, build requirements, and repository write access, then try again.", file=sys.stderr)
        raise SystemExit(1)
