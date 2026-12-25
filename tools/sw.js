// Internetsiz ishlash: bosh ekrandagi nusxa (iPhone va boshqalar) uchun. vite.config.ts ro'yxatni qo'yib, dist/sw.js ga yozadi.
// Har fayl o'z xeshi bilan saqlanadi: yangilanishda faqat o'zgargani yuklanadi, uzilib qolgan yuklash keyingi safar davom etadi.
// Yangi versiya hammasi yuklangach, ilova yopib ochilganda ishga tushadi, shu sabab eski va yangi fayllar aralashmaydi.
const F = __FAYLLAR__;
const OMBOR = 'qorgon-fayllar', BOSH = new URL('./', self.location).href, kalit = p => `${BOSH}${p}?h=${F[p]}`;

async function yukla(c, p) {
  if (await c.match(kalit(p))) return;
  for (const cache of ['default', 'reload']) { // brauzer keshi eskirgan bo'lsa, ikkinchi urinish serverdan oladi
    const r = await fetch(BOSH + p, { cache }); if (!r.ok) continue;
    const b = await r.arrayBuffer(), h = [...new Uint8Array(await crypto.subtle.digest('SHA-256', b))].map(x => x.toString(16).padStart(2, '0')).join('');
    if (h.startsWith(F[p])) return c.put(kalit(p), new Response(b, { headers: { 'Content-Type': r.headers.get('Content-Type') ?? 'application/octet-stream', 'Content-Length': String(b.byteLength) } }));
  }
  throw Error('yuklanmadi: ' + p);
}
self.addEventListener('install', e => e.waitUntil((async () => {
  const c = await caches.open(OMBOR), q = Object.keys(F);
  await Promise.all([1, 2, 3, 4].map(async () => { for (let p = q.shift(); p; p = q.shift()) await yukla(c, p); }));
})()));
self.addEventListener('activate', e => e.waitUntil((async () => {
  const c = await caches.open(OMBOR), bor = new Set(Object.keys(F).map(kalit)); for (const r of await c.keys()) if (!bor.has(r.url)) await c.delete(r);
})()));

/** Safari musiqani bo'laklab so'raydi (Range) va 206 javobsiz chalmaydi */
async function bolak(r, range) {
  const m = /^bytes=(\d*)-(\d*)$/.exec(range); if (!m || (!m[1] && !m[2])) return r;
  const b = await r.blob(), n = b.size, a = m[1] ? +m[1] : Math.max(0, n - +m[2]), z = m[1] && m[2] ? Math.min(+m[2], n - 1) : n - 1;
  if (a > z) return new Response(null, { status: 416, headers: { 'Content-Range': `bytes */${n}` } });
  return new Response(b.slice(a, z + 1), { status: 206, headers: { 'Content-Type': r.headers.get('Content-Type'), 'Content-Length': String(z - a + 1), 'Content-Range': `bytes ${a}-${z}/${n}`, 'Accept-Ranges': 'bytes' } });
}
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url); if (e.request.method !== 'GET' || !u.href.startsWith(BOSH)) return;
  const p = decodeURIComponent(u.origin + u.pathname).slice(BOSH.length) || 'index.html'; if (!Object.hasOwn(F, p)) return;
  e.respondWith((async () => { const r = await (await caches.open(OMBOR)).match(kalit(p)), g = e.request.headers.get('range'); return !r ? fetch(e.request) : g ? bolak(r, g) : r; })());
});
