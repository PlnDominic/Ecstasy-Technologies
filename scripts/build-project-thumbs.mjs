// Runs before `next build`. Makes small WebP copies of every image listed in
// data/projects.json so the projects page does not download full screenshots.
// Images added later (e.g. from Tagett) are picked up on the next build.
import { mkdir, readFile, stat } from 'node:fs/promises';
import path from 'node:path';

const SIZES = { card: { width: 800, quality: 74 }, large: { width: 1600, quality: 80 } };
const root = process.cwd();
const publicDir = path.join(root, 'public');

let sharp;
try {
  sharp = (await import('sharp')).default;
} catch (error) {
  console.warn('[project-thumbs] sharp unavailable, the page will use the originals:', error.message);
  process.exit(0);
}

const projects = JSON.parse(await readFile(path.join(root, 'data/projects.json'), 'utf8'));
const images = [...new Set(projects.map((p) => p.image).filter((i) => i && i.startsWith('/')))];

for (const size of Object.keys(SIZES)) {
  await mkdir(path.join(publicDir, 'project-thumbs', size), { recursive: true });
}

let made = 0;
for (const image of images) {
  const source = path.join(publicDir, image);
  try {
    await stat(source);
    for (const [size, { width, quality }] of Object.entries(SIZES)) {
      await sharp(source)
        .rotate()
        .resize({ width, withoutEnlargement: true })
        .webp({ quality })
        .toFile(path.join(publicDir, 'project-thumbs', size, `${path.basename(image)}.webp`));
    }
    made += 1;
  } catch (error) {
    console.warn(`[project-thumbs] skipped ${image}: ${error.message}`);
  }
}
console.log(`[project-thumbs] optimised ${made} of ${images.length} images`);
