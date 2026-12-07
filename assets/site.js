/*
This file is part of Agent Airlock™
assets/site.js
Author(s): Gabriel Mongefranco
Created: 2026-12-06
Last Modified: 2026-12-06
Summary: Adds accessible operating system tabs and an icon-only copy action to the install console.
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
 * Enhance the fixed installation panels without interpreting user input.
 * No parameters or return value. Changes only console visibility, tab focus,
 * labels, and status text. Clipboard writes require a button activation and
 * browser permission; failures leave the commands selectable and show help.
 * All panels remain readable when JavaScript is unavailable. Arrow, Home, and
 * End keys select tabs, and only the active tab enters the normal Tab order.
 */
(function initializeInstallConsole() {
  'use strict';

  const operatingSystems = ['linux', 'windows', 'macos'];
  const tablist = document.getElementById('os-tabs');
  const copy = document.getElementById('copy-install');
  const status = document.getElementById('copy-status');
  const entries = operatingSystems.map(function (name) {
    return {
      name: name,
      tab: document.getElementById('tab-' + name),
      panel: document.getElementById('panel-' + name),
      code: document.getElementById('install-' + name + '-code')
    };
  });
  if (!tablist || !copy || !status || entries.some(function (entry) {
    return !entry.tab || !entry.panel || !entry.code;
  })) { return; }

  let selectedIndex = 0;
  let selectionVersion = 0;

  function selectTab(index, moveFocus) {
    if (!Number.isInteger(index) || index < 0 || index >= entries.length) { return; }
    selectedIndex = index;
    selectionVersion += 1;
    entries.forEach(function (entry, currentIndex) {
      const selected = currentIndex === index;
      entry.tab.setAttribute('aria-selected', String(selected));
      entry.tab.tabIndex = selected ? 0 : -1;
      entry.panel.hidden = !selected;
    });
    copy.setAttribute('aria-label', 'Copy ' + entries[index].tab.textContent.trim() + ' installation commands');
    status.textContent = '';
    if (moveFocus) { entries[index].tab.focus(); }
  }

  entries.forEach(function (entry, index) {
    entry.panel.setAttribute('role', 'tabpanel');
    entry.panel.setAttribute('aria-labelledby', entry.tab.id);
    entry.panel.tabIndex = 0;
    entry.tab.addEventListener('click', function () { selectTab(index, false); });
    entry.tab.addEventListener('keydown', function (event) {
      let nextIndex;
      if (event.key === 'ArrowRight') { nextIndex = (index + 1) % entries.length; }
      else if (event.key === 'ArrowLeft') { nextIndex = (index + entries.length - 1) % entries.length; }
      else if (event.key === 'Home') { nextIndex = 0; }
      else if (event.key === 'End') { nextIndex = entries.length - 1; }
      else { return; }
      event.preventDefault();
      selectTab(nextIndex, true);
    });
  });

  copy.addEventListener('click', async function () {
    const version = selectionVersion;
    const commands = entries[selectedIndex].code.textContent;
    if (!commands.trim()) {
      status.textContent = 'There are no commands to copy. Reload the page and try again.';
      return;
    }
    if (!navigator.clipboard || !window.isSecureContext) {
      status.textContent = 'Your browser cannot copy here. Select the commands and copy them yourself.';
      return;
    }
    try {
      await navigator.clipboard.writeText(commands);
      if (version === selectionVersion) {
        status.textContent = 'Copied the installation commands. Paste them into the terminal named above.';
      }
    } catch {
      if (version === selectionVersion) {
        status.textContent = 'Could not copy. Select the commands and copy them yourself.';
      }
    }
  });

  selectTab(0, false);
  tablist.hidden = false;
  copy.hidden = false;
})();
