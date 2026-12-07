/*
This file is part of Agent Airlock™
assets/docs.js
Author(s): Gabriel Mongefranco
Created: 2026-12-06
Last Modified: 2026-12-06
Summary: Makes wide theme-rendered documentation tables reachable and scrollable with a keyboard.
Notes: See README file for documentation and full license information.

Copyright © 2026 Gabriel Mongefranco

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License along
with this program. If not, see <https://www.gnu.org/licenses/>.
*/

/**
 * Add a labeled, focusable scroll region around each rendered reference table.
 * No parameters or return value. Needs no permissions and makes no requests.
 * Moves existing DOM nodes without parsing markup or changing their content.
 * Tables remain semantic and readable when JavaScript is unavailable.
 */
(function enhanceDocumentationTables() {
  'use strict';
  document.querySelectorAll('.docs-content table').forEach(function (table, index) {
    const region = document.createElement('div');
    region.className = 'table-scroll';
    region.tabIndex = 0;
    region.setAttribute('role', 'region');
    region.setAttribute('aria-label', 'Reference table ' + (index + 1));
    table.before(region);
    region.append(table);
  });
})();
