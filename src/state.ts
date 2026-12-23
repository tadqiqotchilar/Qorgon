// Shahar holati, iqtisod, saqlash
import { B, U, UIDS, PROD, PRODCAP, STORE, STORE0, CAMP, CITIES, QUESTS, GRID, uCost, uTime, type BId, type UId, type Res } from './data.ts';
export interface PB { i: number; id: BId; l: number; x: number; y: number; up?: number; ups?: number; t?: number; q?: UId[]; qt?: number }
export interface Save { v: 1; rev: number; oltin: number; don: number; lal: number; bs: PB[]; uid: number; army: Partial<Record<UId, number>>; ul: Partial<Record<UId, number>>; res?: { u: UId; end: number; s: number }; won: Record<string, number>; tax: number; quest: number; stat: { c: number; t: number; r: number; u: number }; raidAt: number; name: string; intro: boolean; mus: boolean; sfx: boolean; end: boolean }
const KEY = 'qorgon_v1', now = () => Date.now() / 1000;
export const T = now;
function fresh(): Save {
  const bs: PB[] = []; let uid = 1; const add = (id: BId, x: number, y: number, l = 1) => bs.push({ i: uid++, id, l, x, y, t: now() - 300 });
  add('ark', 17, 17); add('dala', 23, 18); add('usta', 18, 24); add('meva', 15, 20); add('meva', 15, 22);
  const R: [BId, number, number][] = [['tosh', 8, 9], ['tosh', 30, 7], ['tosh', 6, 27], ['tosh', 33, 29], ['tosh', 26, 34], ['buta', 11, 14], ['buta', 28, 12], ['buta', 12, 30], ['buta', 34, 20], ['buta', 20, 5], ['buta', 5, 18], ['archa', 4, 5], ['archa', 35, 4], ['terak', 36, 12], ['terak', 36, 14], ['terak', 36, 16], ['chinor', 3, 34], ['buta', 22, 33], ['tosh', 14, 36], ['terak', 9, 36]];
  R.forEach(r => add(...r));
  return { v: 1, rev: 0, oltin: 900, don: 900, lal: 40, bs, uid, army: {}, ul: {}, won: {}, tax: now(), quest: 0, stat: { c: 0, t: 0, r: 0, u: 0 }, raidAt: 0, name: 'Botir', intro: false, mus: true, sfx: true, end: false };
}
export let S: Save = fresh();
// ---- saqlash: localStorage (darhol) va IndexedDB (zaxira). rev har yozuvda oshadi, yuklashda kattasi olinadi
let raw: string | null = null, last = '', stale = false, bad = false;
const parse = (r: unknown): Save | null => { try { const s = typeof r === 'string' ? JSON.parse(r) : null; return s && s.v === 1 && Array.isArray(s.bs) ? s : null; } catch { return null; } };
let db: Promise<IDBDatabase> | null = null;
const openDb = () => db ??= new Promise<IDBDatabase>((ok, no) => { const q = indexedDB.open('qorgon', 1); q.onupgradeneeded = () => q.result.createObjectStore('s'); q.onsuccess = () => { const d = q.result; d.onclose = () => { db = null; }; d.onversionchange = () => { d.close(); db = null; }; ok(d); }; q.onerror = () => no(q.error); });
/** javob bermay qolgan IndexedDB o'yinni to'xtatib qo'ymasin */
const within = <X,>(p: Promise<X>, ms: number) => Promise.race([p, new Promise<never>((_, no) => setTimeout(() => no(Error('IndexedDB javob bermadi')), ms))]);
async function dbGet() { const d = await openDb(); return new Promise<unknown>((ok, no) => { const q = d.transaction('s').objectStore('s').get(KEY); q.onsuccess = () => ok(q.result); q.onerror = () => no(q.error); }); }
/** false: bazada boshqa varaq yozgan yangiroq holat turibdi, unga tegilmadi */
async function dbPut(j: string, rev: number) { const d = await openDb(); return new Promise<boolean>((ok, no) => { const t = d.transaction('s', 'readwrite', { durability: 'strict' }), o = t.objectStore('s'), q = o.get(KEY); let mine = true; q.onsuccess = () => { const c = parse(q.result); if (c && (c.rev ?? 0) >= rev && q.result !== j) mine = false; else o.put(j, KEY); }; t.oncomplete = () => ok(mine); t.onerror = t.onabort = () => no(t.error); }); }
export async function load() {
  try { raw = localStorage.getItem(KEY); } catch { /* yopiq: zaxiradan o'qiladi */ } const a = parse(raw); let b: Save | null = null; try { b = parse(await within(dbGet(), 2000)); } catch { db = null; }
  const s = a && b ? ((b.rev ?? 0) > (a.rev ?? 0) ? b : a) : a ?? b; if (s) S = { ...fresh(), ...s };
}
function setStale() { if (!stale) { stale = true; emit('stale'); } }
export function save() {
  if (stale) return; try { const r = localStorage.getItem(KEY); if (r !== null && r !== raw) { setStale(); return; } } catch { /* yopiq */ }
  if (JSON.stringify(S) === last) return; S.rev++; last = JSON.stringify(S); let ok = false; try { localStorage.setItem(KEY, last); raw = last; ok = true; } catch { /* yopiq yoki to'la: zaxiraga yoziladi */ }
  want = { j: last, rev: S.rev, ok }; run ??= pump();
}
let want: { j: string; rev: number; ok: boolean } | null = null, run: Promise<void> | null = null;
async function pump() {
  while (want) { const w = want; want = null; let ok = w.ok; for (let i = 0; i < 2; i++) try { if (!await within(dbPut(w.j, w.rev), 4000)) { setStale(); break; } ok = true; break; } catch { db = null; /* telefon fonda ulanishni uzgan bo'lishi mumkin: qayta ochiladi */ }
    if (stale) break; if (!ok) last = ''; if (bad !== !ok) { bad = !ok; if (bad) emit('nosave'); } } run = null;
}
export async function resetGame() { const rev = S.rev; S = fresh(); S.rev = rev; save(); await run; }
type L = (what: string, a?: any) => void; const ls: L[] = [];
export const on = (f: L) => { ls.push(f); }; export const emit = (w: string, a?: any) => ls.forEach(f => f(w, a));
export const lvl = (id: BId) => S.bs.reduce((m, b) => b.id === id ? Math.max(m, b.l) : m, 0);
export const cnt = (id: BId, built = false) => S.bs.filter(b => b.id === id && (!built || b.l > 0)).length;
export const ark = () => lvl('ark');
export const maxCnt = (id: BId) => id === 'devor' || B[id].cat !== 'tosiq' ? B[id].count[Math.max(0, ark() - 1)] : 0;
export const maxLvl = (id: BId) => ['bezak', 'tosiq'].includes(B[id].cat) ? 1 : id === 'ark' ? 6 : ark();
export const cap = (r: 'oltin' | 'don') => STORE0 + S.bs.filter(b => b.id === (r === 'oltin' ? 'xazina' : 'ombor') && b.l > 0).reduce((s, b) => s + STORE[b.l - 1], 0) + (ark() - 1) * 3000;
export const obod = () => S.bs.reduce((s, b) => s + (B[b.id].ob ?? 0), 0);
export const bonus = () => 1 + Math.min(.4, obod() * .01);
export const builders = () => cnt('usta', true);
export const busy = () => S.bs.filter(b => b.up).length;
export const housing = () => S.bs.filter(b => b.id === 'otov' && b.l > 0).reduce((s, b) => s + CAMP[b.l - 1], 0);
export const armySp = () => UIDS.reduce((s, u) => s + (S.army[u] ?? 0) * U[u].sp, 0);
export const queueSp = () => S.bs.reduce((s, b) => s + (b.q?.reduce((a, u) => a + U[u].sp, 0) ?? 0), 0);
export const pend = (b: PB) => { if (b.l < 1 || b.up) return 0; const p = PROD[b.l - 1] * bonus() / 60; return Math.min(p * (now() - (b.t ?? now())), PROD[b.l - 1] * PRODCAP); };
export const isProd = (id: BId) => id === 'dala' || id === 'bozor';
export const give = (r: Res, n: number) => { if (r === 'lal') S.lal += n; else S[r] = Math.max(S[r], Math.min(cap(r), S[r] + n)); emit('res'); };
export function pay(r: Res, n: number) { if (S[r] < n) return false; S[r] -= n; emit('res'); return true; }
export function collect(b: PB) { const p = Math.floor(pend(b)); if (p < 1) return 0; const r = b.id === 'dala' ? 'don' : 'oltin', room = Math.max(0, cap(r) - S[r]), g = Math.min(p, room); if (g < 1) return -1; b.t = now() - (p - g) / (PROD[b.l - 1] * bonus() / 60); give(r, g); S.stat.c += g; return g; }
export const upCost = (b: PB) => B[b.id].cost[b.l]; export const upTime = (id: BId, l: number) => B[id].time[l] ?? 0;
export const gemFor = (s: number) => Math.max(1, Math.ceil(s / 25));
export function free(x: number, y: number, n: number, skip = -1) { if (x < 0 || y < 0 || x + n > GRID || y + n > GRID) return false; for (const b of S.bs) { if (b.i === skip) continue; const m = B[b.id].n; if (x < b.x + m && x + n > b.x && y < b.y + m && y + n > b.y) return false; } return true; }
export function build(id: BId, x: number, y: number): string | PB {
  const d = B[id]; if (!free(x, y, d.n)) return "Bu yerga qurib bo'lmaydi"; if (cnt(id) >= maxCnt(id)) return "Arkni ko'taring, keyin ko'proq qura olasiz"; const tm = d.time[0]; if (tm && busy() >= builders()) return "Barcha ustalar band"; if (!pay(d.res, d.cost[0])) return `${d.res === 'oltin' ? 'Oltin' : 'Don'} yetmaydi`;
  const b: PB = { i: S.uid++, id, l: tm ? 0 : 1, x, y, t: now() }; if (tm) { b.up = now() + tm; b.ups = tm; } S.bs.push(b); emit('b', b); save(); return b;
}
export function upgrade(b: PB): string | null { const d = B[b.id]; if (b.up || b.l >= maxLvl(b.id)) return "Avval Arkni ko'taring"; const tm = upTime(b.id, b.l); if (tm && busy() >= builders()) return 'Barcha ustalar band'; if (b.q?.length) return "Avval askar tayyorlash tugasin"; if (isProd(b.id)) collect(b); if (!pay(d.res, d.cost[b.l])) return `${d.res === 'oltin' ? 'Oltin' : 'Don'} yetmaydi`; if (tm) { b.up = now() + tm; b.ups = tm; } else b.l++; emit('b', b); save(); return null; }
function done(b: PB) { b.up = undefined; b.l++; b.t = now(); emit('done', b); emit('b', b); }
export function rush(b: PB) { if (!b.up) return false; if (!pay('lal', gemFor(b.up - now()))) return false; done(b); save(); return true; }
export function remove(b: PB) { S.bs = S.bs.filter(x => x !== b); emit('rm', b); save(); }
export const trainTime = (b: PB, u: UId) => U[u].time * (1 - .1 * (b.l - 1));
export function train(b: PB, u: UId): string | null { if (armySp() + queueSp() + U[u].sp > housing()) return housing() ? "O'tovlarda joy qolmadi" : "Avval o'tovlar o'rnating"; if ((b.q?.length ?? 0) >= 30) return "Navbat to'la"; if (!pay('don', U[u].cost)) return 'Don yetmaydi'; b.q ??= []; if (!b.q.length) b.qt = now() + trainTime(b, u); b.q.push(u); emit('army'); return null; }
export function untrain(b: PB, k: number) { const u = b.q?.[k]; if (!u) return; b.q!.splice(k, 1); give('don', U[u].cost); if (k === 0 && b.q!.length) b.qt = now() + trainTime(b, b.q![0]); emit('army'); }
export function rushTrain(b: PB) { if (!b.q?.length) return false; let t = b.qt! - now(); for (let i = 1; i < b.q.length; i++) t += trainTime(b, b.q[i]); if (!pay('lal', gemFor(t))) return false; for (const u of b.q) { S.army[u] = (S.army[u] ?? 0) + 1; S.stat.t++; } b.q = []; emit('army'); return true; }
export const queueLeft = (b: PB) => { if (!b.q?.length) return 0; let t = b.qt! - now(); for (let i = 1; i < b.q.length; i++) t += trainTime(b, b.q[i]); return t; };
export function research(u: UId): string | null { const l = S.ul[u] ?? 1; if (S.res) return "Olimlar band"; if (l >= Math.min(6, lvl('madrasa') + 1)) return "Madrasani oshiring"; if (!pay('oltin', uCost(u, l))) return 'Oltin yetmaydi'; const s = uTime(l); S.res = { u, end: now() + s, s }; emit('army'); save(); return null; }
export function rushRes() { if (!S.res || !pay('lal', gemFor(S.res.end - now()))) return false; S.res.end = 0; tick(); return true; }
export const taxRate = () => CITIES.reduce((s, c) => s + (S.won[c.id] ? c.tax : 0), 0);
export const taxPend = () => Math.min(taxRate() * 120, taxRate() * (now() - S.tax) / 60);
export function tick() {
  const t = now(); for (const b of S.bs) { if (b.up && b.up <= t) done(b); if (b.q?.length && b.l > 0) { let ch = false; while (b.q.length && b.qt! <= t) { const u = b.q.shift()!; S.army[u] = (S.army[u] ?? 0) + 1; S.stat.t++; ch = true; if (b.q.length) b.qt = b.qt! + trainTime(b, b.q[0]); } if (ch) emit('army'); } }
  if (S.res && S.res.end <= t) { const u = S.res.u; S.ul[u] = (S.ul[u] ?? 1) + 1; S.res = undefined; S.stat.u++; emit('research', u); emit('army'); }
}
export function qProg(i = S.quest): [number, number] {
  const q = QUESTS[i]; if (!q) return [0, 1]; const [k, a, b] = q.id.split(':'); const n = Number(b ?? a);
  switch (k) { case 'b': return [cnt(a as BId, true), n]; case 'l': return [lvl(a as BId), n]; case 'c': return [S.stat.c, n]; case 't': return [S.stat.t, n]; case 'w': return [CITIES.filter(c => S.won[c.id]).length, n]; case 'r': return [S.stat.r, n]; case 'u': return [S.stat.u, n]; case 'o': return [obod(), n]; } return [0, 1];
}
export const PROD_MIN = (b: PB) => b.l < 1 ? 1e9 : PROD[b.l - 1] * .35;
