import {access, readFile, readdir} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';

async function sourceFiles(dir) {
  const entries = await readdir(dir, {withFileTypes: true});
  const nested = await Promise.all(entries.map(entry => {
    const path = `${dir}/${entry.name}`;
    return entry.isDirectory() ? sourceFiles(path) : /\.(tsx?|css)$/.test(path) ? [path] : [];
  }));
  return nested.flat();
}

const app = (await Promise.all(['App', 'ProjectGallery', 'Contact'].map(name =>
  readFile(`src/${name}.tsx`, 'utf8')
))).join('\n');
const data = await readFile('src/data.ts', 'utf8');
const html = await readFile('index.html', 'utf8');
const sources = await Promise.all((await sourceFiles('src')).map(file => readFile(file, 'utf8')));
const source = [...sources, html].join('\n');
const ids = [...app.matchAll(/\bid="([^"]+)"/g)].map(match => match[1]);
if (new Set(ids).size !== ids.length) throw new Error('Duplicate section IDs');
for (const match of app.matchAll(/href="#([^"]+)"/g)) {
  if (!ids.includes(match[1])) throw new Error(`Missing section target: ${match[1]}`);
}
const assets = new Set([...source.matchAll(/\/assets\/[\w./-]+\.(?:webp|mp4|png|jpe?g|svg|woff2)|\/Ouadie-Laachkar-CV\.pdf/g)].map(match => match[0]));
for (const asset of assets) await access(`public${asset}`);
const cv = await readFile('public/Ouadie-Laachkar-CV.pdf');
if (!cv.subarray(0, 5).equals(Buffer.from('%PDF-'))) throw new Error('CV is not a PDF');
const hash = createHash('sha256').update(cv).digest('hex');
assert.equal(hash, '7af5164507f6c6b748c91de964b75fedea40e724d9ab34192730471b83f5edec', 'The supplied CV must remain unchanged');
for (const destination of [
  'https://ouadielaachkar.com/',
  'https://github.com/ltlani',
  'https://linkedin.com/in/ouadielaachkar/',
  'https://austinjbroughton.com/',
  'me@ouadielaachkar.com',
]) {
  assert.ok(`${app}\n${data}`.includes(destination), `Missing exact destination: ${destination}`);
}
for (const required of ['#top', '#work', '#verba', '#robotics', '#austin', '#about', '#contact', '#approach']) {
  if (!ids.includes(required.slice(1))) throw new Error(`Legacy anchor missing: ${required}`);
}
console.log(`PASS: ${assets.size} local assets/CV references; exact contact URLs; unique IDs; internal and legacy anchors.`);
console.log(`CV SHA-256: ${hash}`);
