/*
 * File: render.test.cjs
 * Author: AI Assistant
 * Created: 2026-12-31
 * Purpose: Check that render.cjs picks the right frame size for each video format.
 * Usage: node --test tests/render.test.cjs
 */
const test = require('node:test');
const assert = require('node:assert');
const { spawnSync } = require('child_process');
const fs = require('fs');
const os = require('os');
const path = require('path');

const RENDER = path.join(__dirname, '../src/render.cjs');

/** Render one still of a minimal video whose <html> tag has the given attributes. */
function renderStill(t, htmlAttributes) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'format-'));
  t.after(() => fs.rmSync(dir, { recursive: true }));
  fs.writeFileSync(path.join(dir, 'timeline.json'), '{}');
  fs.writeFileSync(path.join(dir, 'scenes.html'),
    `<!DOCTYPE html><html ${htmlAttributes}><script>window.setup = window.seek = () => {};</script></html>`);
  const run = spawnSync('node', [RENDER, dir, path.join(dir, 'out'), '1'], { encoding: 'utf8' });
  const still = path.join(dir, 'out', 't00001.jpg');
  const size = fs.existsSync(still) && spawnSync('ffprobe', ['-v', 'error', '-show_entries',
    'stream=width,height', '-of', 'csv=p=0', still], { encoding: 'utf8' }).stdout.trim();
  return { ...run, size };
}

test('a video without a format is tall', (t) => {
  assert.strictEqual(renderStill(t, 'lang="en"').size, '1080,1920');
});

test('a wide video is 1920x1080', (t) => {
  assert.strictEqual(renderStill(t, 'data-format="wide"').size, '1920,1080');
});

test('an unknown format stops with a clear error', (t) => {
  const run = renderStill(t, 'data-format="square"');
  assert.notStrictEqual(run.status, 0);
  assert.match(run.stderr, /Unknown data-format "square"/);
});
