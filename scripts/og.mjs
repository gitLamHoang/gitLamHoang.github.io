// Link-preview cards and app icons. The cards are the pages themselves: headless Chrome captures
// the home page's first screen and each write-up's title sheet at 1200x630, so the cards carry the
// real type and etchings. Run against a built site: npm run build && npm run preview, then
// node scripts/og.mjs [http://localhost:4321]. The PNGs are committed, so CI never runs this.
import sharp from 'sharp';
import { execFileSync } from 'node:child_process';
import { mkdtemp, readFile, readdir } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const root = fileURLToPath(new URL('..', import.meta.url));
const base = process.argv[2] ?? 'http://localhost:4321';
const chrome = process.env.CHROME ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const tmp = await mkdtemp(path.join(tmpdir(), 'og-'));

function capture(url, file, height) {
  execFileSync(chrome, [
    '--headless=new',
    '--disable-gpu',
    '--hide-scrollbars',
    '--force-prefers-reduced-motion',
    `--window-size=1200,${height}`,
    '--virtual-time-budget=8000',
    `--screenshot=${file}`,
    url,
  ], { stdio: 'ignore' });
}

// The home card: the hero is at least 640px tall, so capture 640 and drop the top 10px of margin.
const home = path.join(tmp, 'home.png');
capture(`${base}/`, home, 640);
await sharp(home).extract({ left: 0, top: 10, width: 1200, height: 630 }).png({ compressionLevel: 9 }).toFile(path.join(root, 'public/og.png'));

// One card per write-up.
const slugs = (await readdir(path.join(root, 'src/content/work'))).filter((f) => f.endsWith('.md')).map((f) => f.replace(/\.md$/, ''));
for (const slug of slugs) {
  const shot = path.join(tmp, `${slug}.png`);
  capture(`${base}/work/${slug}/`, shot, 630);
  await sharp(shot).png({ compressionLevel: 9 }).toFile(path.join(root, 'public/og', `${slug}.png`));
}

// App icons from the favicon: the H, full bleed on the ink (phones round the corners).
const favicon = (await readFile(path.join(root, 'public/favicon.svg'))).toString().replace('rx="6"', 'rx="0"');
for (const [size, name] of [
  [180, 'apple-touch-icon.png'],
  [512, 'icon-512.png'],
]) {
  await sharp(Buffer.from(favicon), { density: (72 * size) / 32 })
    .resize(size, size)
    .png()
    .toFile(path.join(root, 'public', name));
}

console.log(`cards for home and ${slugs.length} write-ups, and two icons`);
