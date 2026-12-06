// Site görsel yapısı doğrulaması: her uygulama için assets/apps/<slug>-icon.png ve <slug>-1..4.webp
// bulunmalı; ana sayfa ve uygulama sayfaları yalnız bu kuralla referans vermeli.
// Kullanım: node tools/check_assets.mjs   (hata varsa çıkış kodu 1)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const problems = [];
const index = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const slugs = [...index.matchAll(/\{id:'[a-z0-9-]+',legal:'([a-z0-9]+)'/g)].map((m) => m[1]);
if (slugs.length === 0) problems.push('index.html içinde uygulama listesi bulunamadı');

const need = (rel, who) => {
  if (!fs.existsSync(path.join(root, rel))) problems.push(`${who}: eksik dosya ${rel}`);
};
for (const s of slugs) {
  need(`assets/apps/${s}-icon.png`, s);
  for (let n = 1; n <= 4; n++) need(`assets/apps/${s}-${n}.webp`, s);
  need(`apps/${s}/index.html`, s);
}
for (const d of fs.readdirSync(path.join(root, 'apps'))) {
  const p = path.join(root, 'apps', d, 'index.html');
  if (!fs.existsSync(p)) continue;
  const h = fs.readFileSync(p, 'utf8');
  for (const m of h.matchAll(/\/assets\/[^"')\s]+\.(?:png|webp|svg|jpg)/g)) need(m[0].slice(1), `apps/${d}`);
  if (!h.includes('class="shots"') && slugs.includes(d)) problems.push(`apps/${d}: ekran görüntüsü şeridi yok`);
}
if (problems.length) {
  console.error(problems.join('\n'));
  process.exit(1);
}
console.log(`Tamam: ${slugs.length} uygulama için simge ve 4 ekran görüntüsü var.`);
