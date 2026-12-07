import { readFile, writeFile } from 'node:fs/promises';
import { Script } from 'node:vm';
const root = new URL('../', import.meta.url);
const html = await readFile(new URL('dist/index.html', root), 'utf8');
const css = await readFile(new URL('dist/product.css', root), 'utf8');
const data = await readFile(new URL('dist/data.js', root), 'utf8');
const catalog = await readFile(new URL('dist/catalog.js', root), 'utf8');
const app = await readFile(new URL('dist/product.js', root), 'utf8');
const favicon = await readFile(new URL('dist/favicon.svg', root), 'utf8');
const faviconUrl = `data:image/svg+xml,${encodeURIComponent(favicon)}`;
const script = data.replace(/^export /gm, '') + '\n' + catalog.replace(/^export /gm, '') + '\n' + app.replace(/^import .+ from '.+';\r?\n/gm, '').replaceAll('src="./favicon.svg"', `src="${faviconUrl}"`);
new Script(script, { filename: 'review.html' });
const bundled = html.replace('href="./favicon.svg"', `href="${faviconUrl}"`)
  .replace('<link rel="stylesheet" href="./product.css">', () => `<style>${css}</style>`)
  .replace('<script type="module" src="./product.js"></script>', () => `<script type="module">${script.replaceAll('</script', '<\\/script')}</script>`);
await writeFile(new URL('review.html', root), bundled, 'utf8');
await writeFile(new URL('SuyLuan.html', root), bundled, 'utf8');
console.log('Đã cập nhật SuyLuan.html và review.html. Chạy python app.py để dùng đầy đủ ứng dụng.');
