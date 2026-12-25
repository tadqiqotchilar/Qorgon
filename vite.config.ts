import { defineConfig, type Plugin } from 'vite';
import { createHash } from 'node:crypto'; import { readdirSync, readFileSync, writeFileSync } from 'node:fs'; import { join } from 'node:path';
/** dist/sw.js: internetsiz ishlash uchun barcha fayllar ro'yxati va xeshlari bilan (tools/sw.js) */
const sw = (): Plugin => ({
  name: 'qorgon-sw', apply: 'build', closeBundle() {
    const f: Record<string, string> = {};
    for (const e of readdirSync('dist', { recursive: true, withFileTypes: true })) { const p = join(e.parentPath, e.name).replaceAll('\\', '/').slice(5); if (e.isFile() && !/^sw\.js$|\.(woff|txt|md)$/.test(p)) f[p] = createHash('sha256').update(readFileSync('dist/' + p)).digest('hex').slice(0, 16); }
    writeFileSync('dist/sw.js', readFileSync('tools/sw.js', 'utf8').replace('__FAYLLAR__', () => JSON.stringify(f)));
  },
});
export default defineConfig({ base: './', plugins: [sw()], build: { target: 'es2022', chunkSizeWarningLimit: 1500, assetsInlineLimit: 0 }, server: { port: 5180 } });
