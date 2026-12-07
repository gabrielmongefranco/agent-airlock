/*
This file is part of Agent Airlock™
tools/export-media-pack.mjs
Author(s): Gabriel Mongefranco
Created: 2026-12-06
Last Modified: 2026-12-06
Summary: Renders approved SVG masters to licensed PNGs and a multi-resolution browser icon.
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
 * Render the fixed approved inventory with the environment's installed Playwright.
 * No arguments. Requires Node, Playwright with Chromium, and repository write
 * access; no network or private data is used. Writes named PNGs and favicon.ico.
 * PNGs retain actual alpha channels and embed the artwork license. The same
 * repository-preview source produces both required thumbnail sizes without
 * distortion. On failure, prints a short action and exits with status 1.
 */
import { createRequire } from 'node:module';
import { readFile, writeFile } from 'node:fs/promises';
import { dirname, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const require = createRequire(import.meta.url);
const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const images = resolve(root, 'images');
const iconSizes = [16, 32, 48, 64, 128, 180, 192, 256, 512];
const masters = [
  'agent-airlock-logo-light', 'agent-airlock-logo-dark',
  'agent-airlock-symbol-primary', 'agent-airlock-symbol-dark',
  'agent-airlock-symbol-white', 'agent-airlock-symbol-monochrome',
  'agent-airlock-readme-banner', 'agent-airlock-social-preview',
  'agent-airlock-repository-preview', 'agent-airlock-app-icon', 'agent-airlock-brand-preview',
  'agent-airlock-illustration', 'agent-airlock-boundary-mobile',
  'agent-airlock-boundary', 'agent-airlock-setup', 'agent-airlock-setup-mobile',
  'agent-airlock-mount-index-logo', 'agent-airlock-mount-index-logo-dark',
  'agent-airlock-mount-index-readme', 'agent-airlock-mount-index-social',
  'agent-airlock-mount-index-icon', 'agent-airlock-mount-index-board'
];

function crc32(bytes) {
  let crc = 0xffffffff;
  for (const byte of bytes) {
    crc ^= byte;
    for (let bit = 0; bit < 8; bit += 1) {
      crc = (crc >>> 1) ^ (0xedb88320 & -(crc & 1));
    }
  }
  return (crc ^ 0xffffffff) >>> 0;
}

function licensedPng(png) {
  const text = 'Copyright © 2026 Gabriel Mongefranco. GNU Free Documentation License v1.3 or later. https://www.gnu.org/licenses/fdl-1.3.html';
  const data = Buffer.concat([Buffer.from('License\0\0\0\0\0'), Buffer.from(text)]);
  const type = Buffer.from('iTXt');
  const chunk = Buffer.alloc(12 + data.length);
  chunk.writeUInt32BE(data.length, 0);
  type.copy(chunk, 4);
  data.copy(chunk, 8);
  chunk.writeUInt32BE(crc32(Buffer.concat([type, data])), 8 + data.length);
  return Buffer.concat([png.subarray(0, 33), chunk, png.subarray(33)]);
}

async function main() {
  const { chromium } = require('playwright');
  const browser = await chromium.launch({ headless: true });
  let count = 0;
  try {
    const page = await browser.newPage({ deviceScaleFactor: 1, javaScriptEnabled: false });
    async function render(source, target, width, height) {
      await page.setViewportSize({ width, height });
      await page.goto(pathToFileURL(resolve(images, source + '.svg')).href);
      await page.evaluate(({ width, height }) => {
        document.documentElement.setAttribute('width', String(width));
        document.documentElement.setAttribute('height', String(height));
      }, { width, height });
      const png = licensedPng(await page.screenshot({ omitBackground: true }));
      await writeFile(resolve(images, target + '.png'), png);
      count += 1;
      return png;
    }
    for (const name of masters) {
      const svg = await readFile(resolve(images, name + '.svg'), 'utf8');
      const dimensions = svg.match(/<svg[^>]*\bwidth="(\d+)"[^>]*\bheight="(\d+)"/);
      if (!dimensions) { throw new Error('Missing SVG dimensions'); }
      await render(name, name, Number(dimensions[1]), Number(dimensions[2]));
    }
    for (const size of iconSizes) {
      await render('agent-airlock-app-icon', 'agent-airlock-icon-' + size, size, size);
    }
    for (const size of [16, 32, 48]) {
      await render('agent-airlock-symbol-primary', 'agent-airlock-mount-index-icon-' + size, size, size);
    }
    await render('agent-airlock-repository-preview', 'Repo-preview', 912, 512);
    await render('agent-airlock-repository-preview', 'Repo-preview-thumb', 360, 202);
    const icoSizes = [16, 32, 48, 64, 128, 256];
    const header = Buffer.alloc(6 + icoSizes.length * 16);
    header.writeUInt16LE(1, 2);
    header.writeUInt16LE(icoSizes.length, 4);
    const frames = [];
    let offset = header.length;
    for (const [index, size] of icoSizes.entries()) {
      const png = await readFile(resolve(images, 'agent-airlock-icon-' + size + '.png'));
      const entry = 6 + index * 16;
      header[entry] = size === 256 ? 0 : size;
      header[entry + 1] = size === 256 ? 0 : size;
      header.writeUInt16LE(1, entry + 4);
      header.writeUInt16LE(32, entry + 6);
      header.writeUInt32LE(png.length, entry + 8);
      header.writeUInt32LE(offset, entry + 12);
      frames.push(png);
      offset += png.length;
    }
    await writeFile(resolve(images, 'favicon.ico'), Buffer.concat([header, ...frames]));
    console.log('Rendered ' + count + ' licensed PNGs and a six-resolution favicon.ico.');
  } finally {
    await browser.close();
  }
}

main().catch(() => {
  process.stderr.write('Could not export the media pack. Check the SVG masters, installed Playwright browser, and write access, then try again.\n');
  process.exitCode = 1;
});
