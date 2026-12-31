/*
 * File: render.cjs
 * Author: AI Assistant
 * Created: 2026-12-30
 * Purpose: Render an episode (scenes.html + timeline.json + voice.wav) to MP4.
 * Usage: node render.cjs <episode_dir> <out.mp4>          full video
 *        node render.cjs <episode_dir> <out_dir> 1.0 7.5  still frames only
 * Frame size: tall (Shorts) unless scenes.html has <html data-format="wide">.
 */
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const os = require('os');
const path = require('path');

const FPS = 30;
const WORKERS = 4;
const SIZES = { tall: { width: 1080, height: 1920 }, wide: { width: 1920, height: 1080 } };

async function main([episodeDir, out, ...stills]) {
  if (!episodeDir || !out) throw new Error('Usage: render.cjs <episode_dir> <out> [seconds...]');
  const dir = path.resolve(episodeDir);
  const timeline = JSON.parse(fs.readFileSync(path.join(dir, 'timeline.json')));
  const browser = await chromium.launch();
  const open = async () => {
    const page = await browser.newPage({ viewport: SIZES.tall });
    page.on('pageerror', (e) => { throw e; });
    await page.goto(`file://${dir}/scenes.html`);
    const format = await page.evaluate(() => document.documentElement.dataset.format ?? 'tall');
    if (!Object.hasOwn(SIZES, format)) throw new Error(`Unknown data-format "${format}" in scenes.html`);
    await page.setViewportSize(SIZES[format]);
    await page.evaluate(async (t) => { await document.fonts.ready; window.setup(t); }, timeline);
    return page;
  };
  const shoot = async (page, t, file) => {
    await page.evaluate((s) => window.seek(s), t);
    await page.screenshot({ path: file, type: 'jpeg', quality: 95 });
  };

  if (stills.length) {
    fs.mkdirSync(out, { recursive: true });
    const page = await open();
    for (const s of stills) await shoot(page, Number(s), path.join(out, `t${s.padStart(5, '0')}.jpg`));
    return browser.close();
  }

  const frames = fs.mkdtempSync(path.join(os.tmpdir(), 'short-'));
  const total = Math.ceil(timeline.duration * FPS);
  await Promise.all(Array.from({ length: WORKERS }, async (_, w) => {
    const page = await open();
    for (let i = w; i < total; i += WORKERS) {
      await shoot(page, i / FPS, path.join(frames, `${String(i).padStart(5, '0')}.jpg`));
    }
  }));
  await browser.close();
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS),
    '-i', path.join(frames, '%05d.jpg'), '-i', path.join(dir, 'voice.wav'),
    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17',
    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], { stdio: 'inherit' });
  fs.rmSync(frames, { recursive: true });
}

main(process.argv.slice(2)).catch((e) => { console.error(e); process.exit(1); });
