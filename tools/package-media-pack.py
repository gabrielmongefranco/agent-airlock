#!/usr/bin/env python3
# This file is part of Agent Airlock™
# tools/package-media-pack.py
# Author(s): Gabriel Mongefranco
# Created: 2026-12-06
# Last Modified: 2026-12-06
# Summary: Packages the approved artwork, public site, guides, and font notices without private configuration.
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

"""Build a ZIP from a fixed allowlist of public repository files.

Run with Python 3 and no arguments, after the media build. Documentation stays in Markdown; the theme renders it during publishing.
Requires repository read access and write access to images; no network, secrets,
authentication, or third-party packages are needed. The archive preserves paths.
Symlinks and missing files fail closed. ZIP timestamps are recorded in UTC.
Failures return status 1 with an actionable message, leaving the prior ZIP intact.
"""

from datetime import datetime, timezone
from pathlib import Path
import sys
import zipfile


ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "images/agent-airlock-media-pack.zip"
ARTWORK = (
    "agent-airlock-logo-light", "agent-airlock-logo-dark",
    "agent-airlock-symbol-primary", "agent-airlock-symbol-dark",
    "agent-airlock-symbol-white", "agent-airlock-symbol-monochrome",
    "agent-airlock-readme-banner", "agent-airlock-social-preview",
    "agent-airlock-repository-preview", "agent-airlock-app-icon",
    "agent-airlock-brand-preview", "agent-airlock-illustration",
    "agent-airlock-boundary", "agent-airlock-boundary-mobile",
    "agent-airlock-setup", "agent-airlock-setup-mobile",
)
DOCS = ("README", "architecture", "troubleshooting", "implementation-plan", "pending-decisions", "branding", "compliance")
PUBLIC_FILES = (
    "README.md", "index.html", "LICENSE", "SKILLS.md",
    "assets/site.css", "assets/site.js", "assets/docs.css", "assets/docs.js", "assets/docs-base.css",
    "Gemfile", "Gemfile.lock", "Gemfile.lock.LICENSE.txt", "_config.yml",
    "_data/documentation.yml", "_layouts/documentation.html",
    "assets/fonts/DejaVu-LICENSE.txt", "assets/fonts/Lato-LICENSE.txt",
    "tools/build-media-pack.py", "tools/build-media-directions.py",
    "tools/export-media-pack.mjs",
    "tools/package-media-pack.py", "tools/media-build-requirements.txt",
    "images/agent-airlock-comparison.svg", "images/favicon.svg", "images/favicon.ico",
    "images/Repo-preview.png", "images/Repo-preview-thumb.png", "images/favicon.ico.LICENSE.txt",
)


def main():
    """Write the fixed media ZIP and return None.

    Only the named public files are read. Missing outputs and symlinks raise
    errors before the destination is replaced. Artwork licenses, text alternatives,
    Markdown sources, and font notices are preserved inside the archive.
    """
    names = list(PUBLIC_FILES)
    names += [f"images/{stem}.{extension}" for stem in ARTWORK for extension in ("svg", "png")]
    names += [f"images/agent-airlock-icon-{size}.png" for size in (16, 32, 48, 64, 128, 180, 192, 256, 512)]
    names += [f"docs/{stem}.md" for stem in DOCS]
    files = []
    for name in sorted(set(names)):
        path = ROOT / name
        if not path.is_file() or path.resolve() != path:
            raise ValueError("A public build output is missing or is a symlink")
        files.append((name, path))
    temporary = TARGET.with_name("." + TARGET.name + ".tmp")
    with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.comment = b"Agent Airlock media pack. Artwork and documentation: GNU FDL 1.3 or later, https://www.gnu.org/licenses/fdl-1.3.html. Code: GNU GPL 3 or later. Font notices included."
        for name, path in files:
            timestamp = datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc)
            item = zipfile.ZipInfo(name, date_time=timestamp.timetuple()[:6])
            item.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(item, path.read_bytes())
    temporary.replace(TARGET)
    print(f"Packaged {len(files)} public files with repository paths and font notices.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, zipfile.BadZipFile):
        print("Could not package the media. Build the documented outputs, remove unexpected symlinks, and check write access, then try again.", file=sys.stderr)
        raise SystemExit(1)
