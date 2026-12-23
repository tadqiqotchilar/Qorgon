// Dushman shaharlarini yaratish (har shahar doim bir xil chiqadi)
import { B, CITIES, GRID, type BId, type UId } from './data.ts';
export interface Placed { id: BId; l: number; x: number; y: number }
export interface Level { bs: Placed[]; guard: { id: UId; l: number; x: number; y: number }[]; loot: { oltin: number; don: number } }
const P: [number, BId[], BId[], BId[], number, [UId, number, number][]][] = [
  // bino darajasi, ichki, o'rta, tashqi, devor halqalari, qo'riqchilar
  [1, ['burj'], [], ['dala', 'bozor'], 0, [['dehqon', 3, 1]]],
  [1, ['burj', 'xazina'], ['otov'], ['burj', 'dala', 'dala', 'bozor'], 0, [['nayza', 4, 1]]],
  [2, ['burj', 'burj', 'xazina'], ['otov'], ['top', 'dala', 'dala', 'bozor', 'ombor'], 1, [['nayza', 6, 1], ['kamon', 2, 1]]],
  [2, ['burj', 'top', 'xazina', 'ombor'], ['burj'], ['burj', 'otov', 'dala', 'dala', 'bozor', 'sarboz'], 1, [['otliq', 2, 1], ['kamon', 3, 1]]],
  [3, ['burj', 'top', 'top', 'xazina'], ['burj', 'madrasa'], ['burj', 'top', 'otov', 'dala', 'dala', 'bozor', 'bozor', 'ombor'], 1, [['sipoh', 4, 2], ['kamon', 4, 2]]],
  [3, ['burj', 'burj', 'top', 'xazina', 'ombor'], ['top', 'burj', 'manjaniq'], ['otov', 'dala', 'dala', 'bozor', 'sarboz'], 2, [['sipoh', 5, 2], ['nayza', 6, 2]]],
  [3, ['burj', 'manjaniq', 'top', 'ombor', 'ombor'], ['burj', 'top', 'burj', 'xazina'], ['otov', 'dala', 'dala', 'dala', 'bozor', 'bozor', 'sarboz', 'burj'], 2, [['sipoh', 6, 2], ['kamon', 6, 2]]],
  [4, ['burj', 'manjaniq', 'top', 'xazina', 'burj'], ['burj', 'top', 'top', 'madrasa'], ['otov', 'dala', 'dala', 'bozor', 'bozor', 'sarboz', 'burj', 'ombor'], 2, [['pahlavon', 2, 2], ['kamon', 8, 2]]],
  [4, ['burj', 'manjaniq', 'manjaniq', 'top', 'xazina'], ['burj', 'burj', 'top', 'top', 'ombor'], ['otov', 'otov', 'dala', 'dala', 'bozor', 'bozor', 'sarboz', 'burj', 'top'], 2, [['pahlavon', 2, 3], ['sipoh', 6, 3]]],
  [4, ['burj', 'burj', 'manjaniq', 'top', 'top', 'xazina'], ['burj', 'burj', 'top', 'manjaniq', 'ombor'], ['otov', 'dala', 'dala', 'dala', 'bozor', 'bozor', 'sarboz', 'burj', 'top', 'madrasa'], 2, [['pahlavon', 3, 3], ['otliq', 4, 3], ['kamon', 6, 3]]],
  [5, ['burj', 'burj', 'manjaniq', 'top', 'top', 'xazina'], ['burj', 'burj', 'top', 'manjaniq', 'ombor', 'madrasa'], ['otov', 'otov', 'dala', 'dala', 'dala', 'bozor', 'bozor', 'sarboz', 'burj', 'top'], 2, [['pahlavon', 3, 3], ['sipoh', 8, 3], ['kamon', 8, 3]]],
  [5, ['burj', 'burj', 'manjaniq', 'manjaniq', 'top', 'top'], ['burj', 'burj', 'burj', 'top', 'top', 'xazina', 'ombor'], ['otov', 'otov', 'dala', 'dala', 'dala', 'bozor', 'bozor', 'sarboz', 'burj', 'top', 'madrasa'], 2, [['pahlavon', 4, 4], ['otliq', 5, 4], ['kamon', 8, 4]]],
  [5, ['burj', 'burj', 'manjaniq', 'manjaniq', 'top', 'top', 'xazina'], ['burj', 'burj', 'burj', 'top', 'top', 'manjaniq', 'ombor'], ['otov', 'otov', 'dala', 'dala', 'dala', 'bozor', 'bozor', 'bozor', 'sarboz', 'burj', 'burj', 'top', 'madrasa'], 2, [['pahlavon', 5, 4], ['sipoh', 10, 4], ['kamon', 10, 4]]],
  [6, ['burj', 'burj', 'burj', 'manjaniq', 'manjaniq', 'top', 'top', 'xazina'], ['burj', 'burj', 'burj', 'top', 'top', 'top', 'manjaniq', 'ombor', 'madrasa'], ['otov', 'otov', 'dala', 'dala', 'dala', 'bozor', 'bozor', 'bozor', 'sarboz', 'sarboz', 'burj', 'burj', 'top', 'top'], 2, [['pahlavon', 6, 5], ['sipoh', 10, 5], ['otliq', 5, 5], ['kamon', 12, 5]]],
];
export const arkL = (i: number) => P[i][0]; // shahar Arkining darajasi
const cache: Level[] = [];
export function level(i: number): Level {
  if (cache[i]) return cache[i];
  let s = 97 + i * 131; const R = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  const [l, inner, mid, outer, rings, guard] = P[i], bs: Placed[] = [], occ = new Set<number>(), A = 17;
  const free = (x: number, y: number, n: number, g: number) => { for (let a = x - g; a < x + n + g; a++) for (let b = y - g; b < y + n + g; b++) if (a < 1 || b < 1 || a > GRID - 2 || b > GRID - 2 || occ.has(a * 100 + b)) return false; return true; };
  const put = (id: BId, x: number, y: number, lv = l) => { const n = B[id].n; bs.push({ id, l: lv, x, y }); for (let a = x; a < x + n; a++) for (let b = y; b < y + n; b++) occ.add(a * 100 + b); };
  put('ark', A, A);
  const place = (list: BId[], sq: boolean) => { for (const id of list) { const n = B[id].n; let best = 1e9, bx = -1, by = -1; for (let x = 1; x < GRID - n; x++) for (let y = 1; y < GRID - n; y++) { if (!free(x, y, n, 1)) continue; const dx = Math.abs(x + n / 2 - 19.5), dy = Math.abs(y + n / 2 - 19.5), d = (sq ? Math.max(dx, dy) + .25 * Math.min(dx, dy) : Math.hypot(dx, dy)) + R() * 1.6; if (d < best) { best = d; bx = x; by = y; } } if (bx > 0) put(id, bx, by); } };
  const ring = () => { let x0 = 99, y0 = 99, x1 = 0, y1 = 0; for (const b of bs) { const n = B[b.id].n; x0 = Math.min(x0, b.x); y0 = Math.min(y0, b.y); x1 = Math.max(x1, b.x + n); y1 = Math.max(y1, b.y + n); } x0--; y0--; for (let x = x0; x <= x1; x++) for (const y of [y0, y1]) if (free(x, y, 1, 0)) put('devor', x, y, Math.max(1, l)); for (let y = y0; y <= y1; y++) for (const x of [x0, x1]) if (free(x, y, 1, 0)) put('devor', x, y, Math.max(1, l)); };
  place(inner, true); if (rings > 0) ring(); place(mid, true); if (rings > 1) ring(); place(outer, false);
  const dec: BId[] = CITIES[i].g === 'sahro' ? ['terak', 'gulzor'] : CITIES[i].g === 'tog' ? ['archa', 'archa', 'tosh'] : ['meva', 'chinor', 'gulzor', 'terak'];
  for (let k = 0; k < 12 + i; k++) { const id = dec[Math.floor(R() * dec.length)], x = 2 + Math.floor(R() * 35), y = 2 + Math.floor(R() * 35); if (free(x, y, B[id].n, 1)) put(id, x, y, 1); }
  const g: Level['guard'] = []; for (const [id, n, lv] of guard) for (let k = 0; k < n; k++) for (let t = 0; t < 60; t++) { const a = R() * 6.28, r = 3.6 + R() * 5, x = 19.5 + Math.cos(a) * r, y = 19.5 + Math.sin(a) * r; if (!occ.has(Math.floor(x) * 100 + Math.floor(y))) { g.push({ id, l: lv, x, y }); break; } }
  const q = Math.round(700 * Math.pow(1.48, i) / 50) * 50;
  return cache[i] = { bs, guard: g, loot: { oltin: q, don: q } };
}
