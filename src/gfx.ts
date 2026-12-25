// Atlaslar va iso sahna: kamera, yer, binolar, qatlamlar
import { Application, Assets, Container, Rectangle, Sprite, Texture, Graphics } from 'pixi.js';
import { B, type BId } from './data.ts'; import { clamp, iso, uniso } from './util.ts';
export interface Fr { t: Texture; ax: number; ay: number; w: number; h: number }
export const app = new Application(); const BF = new Map<string, Fr>(), UF = new Map<string, (Fr | null)[]>(); const A = './assets/'; let uj: Record<string, PJ> = {}; const ul = new Map<string, Promise<void>>();
type PJ = { pages: number; frames: Record<string, number[]> };
const tex = (u: string) => Assets.load<Texture>({ src: A + u, data: { autoGenerateMipmaps: true } });
const cut = (p: Texture[], f: number[]): Fr => ({ t: new Texture({ source: p[f[0]].source, frame: new Rectangle(f[1], f[2], f[3], f[4]) }), ax: f[5] / f[3], ay: f[6] / f[4], w: f[3], h: f[4] });
export async function loadAll(prog: (p: number) => void) {
  const [bj, uu] = await Promise.all([fetch(A + 'b.json').then(r => r.json()) as Promise<PJ>, fetch(A + 'u.json').then(r => r.json()) as Promise<Record<string, PJ>>]); uj = uu;
  let n = 0; const tot = bj.pages + 6; const tk = <X,>(p: Promise<X>) => p.then(x => { prog(++n / tot); return x; });
  const bp = await Promise.all(Array.from({ length: bj.pages }, (_, i) => tk(tex(`b${i}.webp`)))); for (const k in bj.frames) BF.set(k, cut(bp, bj.frames[k]));
  await tk(ground('vodiy')); for (let i = 0; i < 5; i++) prog(1);
}
/** askar qiyofasi: 6 kuch darajasi -> 4 ko'rinish (oddiy, tajribali, elita, xon askari) */
export const vt = (l: number) => l <= 1 ? 1 : l <= 3 ? 2 : l <= 5 ? 3 : 4; const ONE = ['erkak', 'ayol', 'oqsoqol']; export const ukey = (u: string, team: string, l = 1) => `${u}_${team}_${ONE.includes(u) ? 1 : vt(l)}`;
async function loadU(k: string) { const j = uj[k]; if (!j) return; const p = await Promise.all(Array.from({ length: j.pages }, (_, i) => tex(`u_${k}_${i}.webp`))); const a: (Fr | null)[] = new Array(8 * 15).fill(null); for (const f in j.frames) { const [d, q] = f.split('_').map(Number); a[d * 15 + q] = cut(p, j.frames[f]); } UF.set(k, a); }
/** kerakli askar rasmlarini yuklash; fresh - sahna almashganda (ekran bo'sh) ortiqchasini xotiradan chiqarish */
export async function needU(ks: Iterable<string>, fresh = false) { const w = new Set(ks); if (fresh && ul.size > 14) for (const k of [...ul.keys()]) if (!w.has(k) && UF.has(k)) { UF.get(k)!.forEach(f => f?.t.destroy()); UF.delete(k); ul.delete(k); for (let i = 0; i < uj[k].pages; i++) void Assets.unload(A + `u_${k}_${i}.webp`); } await Promise.all([...w].map(k => { let p = ul.get(k); if (!p) { p = loadU(k).catch(e => { ul.delete(k); console.warn(k, e); }); ul.set(k, p); } return p; })); }
const gc = new Map<string, Texture[]>();
export async function ground(k: string) { if (gc.has(k)) return gc.get(k)!; const l: Texture[] = await Promise.all([0, 1, 2, 3, 4, 5].map(i => tex(`g_${k}_${i >> 1}${i & 1}.webp`))); gc.set(k, l); return l; }
export const bfr = (k: string) => BF.get(k)!; export const ufr = (k: string, d: number, c: number) => UF.get(k)?.[d * 15 + c] ?? null;
export const setFr = (s: Sprite, f: Fr | null) => { if (!f) return; if (s.texture !== f.t) { s.texture = f.t; s.anchor.set(f.ax, f.ay); } };

const cv = (w: number, h: number, f: (c: CanvasRenderingContext2D) => void) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d')!); return Texture.from(c); };
const rad = (r: number, a: string, b: string, sq = 1) => cv(r * 2, r * 2 * sq, c => { c.scale(1, sq); const g = c.createRadialGradient(r, r, 0, r, r, r); g.addColorStop(0, a); g.addColorStop(1, b); c.fillStyle = g; c.fillRect(0, 0, 2 * r, 2 * r); });
export let TX: Record<string, Texture> = {};
/** bino ostidagi yumshoq chetli to'q maydoncha (oq, rangi tint bilan). Safari'da ctx.filter yo'q, shu sabab ekrandan tashqaridagi shaklning soyasi chiziladi */
const plotTex = () => cv(512, 256, c => { c.shadowColor = c.fillStyle = '#fff'; c.shadowBlur = 10; c.shadowOffsetX = 600; c.beginPath(); c.moveTo(-344, 14); c.lineTo(-116, 128); c.lineTo(-344, 242); c.lineTo(-572, 128); c.fill(); }); const PT: Record<string, [number, number]> = { vodiy: [0x3f7d12, .62], sahro: [0x8a6a26, .45], tog: [0x46601e, .55] };
export function mkTex() { TX = { plot: plotTex(), shadow: rad(32, 'rgba(20,24,10,.55)', 'rgba(20,24,10,0)', .5), puff: rad(32, 'rgba(226,205,165,.9)', 'rgba(200,175,130,0)'), smoke: rad(32, 'rgba(70,62,56,.75)', 'rgba(70,62,56,0)'), glow: rad(32, 'rgba(255,220,120,1)', 'rgba(255,120,20,0)'), heal: rad(32, 'rgba(140,255,180,1)', 'rgba(60,220,120,0)'), arrow: cv(40, 8, c => { c.fillStyle = '#7a4c22'; c.fillRect(4, 3, 28, 2); c.fillStyle = '#dfe6ec'; c.beginPath(); c.moveTo(40, 4); c.lineTo(30, 0); c.lineTo(30, 8); c.fill(); c.fillStyle = '#f6efe0'; c.fillRect(0, 1, 8, 6); }), ball: rad(10, '#8b919a', '#23262b'), rock: rad(16, '#d6c8ae', '#6f634d') }; TX.ball = cv(18, 18, c => { const g = c.createRadialGradient(6, 6, 1, 9, 9, 9); g.addColorStop(0, '#aab2bc'); g.addColorStop(1, '#22262c'); c.fillStyle = g; c.beginPath(); c.arc(9, 9, 8, 0, 7); c.fill(); }); TX.rock = cv(30, 30, c => { const g = c.createRadialGradient(10, 9, 2, 15, 15, 15); g.addColorStop(0, '#e4d6ba'); g.addColorStop(1, '#6d5f48'); c.fillStyle = g; c.beginPath(); c.moveTo(8, 3); c.lineTo(21, 2); c.lineTo(28, 11); c.lineTo(26, 23); c.lineTo(14, 28); c.lineTo(3, 21); c.lineTo(2, 10); c.fill(); }); }
interface Pt { s: Sprite; vx: number; vy: number; g: number; l: number; m: number; s0: number; s1: number; a: number }
export class World {
  root = new Container(); gnd = new Container(); low = new Container(); obj = new Container({ sortableChildren: true }); fx = new Container(); zoom = 1; cx = 0; cy = 640; vx = 0; vy = 0; pts: Pt[] = []; shake = 0; pt = PT.vodiy;
  constructor() { this.root.addChild(this.gnd, this.low, this.obj, this.fx); app.stage.addChild(this.root); }
  addB(v: BView) { this.obj.addChild(v.c); if (v.p) { v.p.tint = this.pt[0]; v.p.alpha = this.pt[1]; this.low.addChildAt(v.p, 0); } }
  /** shahar yeri doim turadi, boshqa yerlar xotiradan chiqariladi (har biri 110 MB, iPhone ko'p xotira olgan sahifani yopib qo'yadi) */
  async setGround(k: string) { this.pt = PT[k]; const t = await ground(k); this.gnd.removeChildren().forEach(c => c.destroy()); t.forEach((x, i) => { const s = new Sprite(x); s.scale.set(2 / 3); s.position.set((i >> 1) * 2048 * 2 / 3 - 2048, (i & 1) * 1728 * 2 / 3 - 1152 + 640); this.gnd.addChild(s); }); for (const q of [...gc.keys()]) if (q !== k && q !== 'vodiy') { gc.delete(q); for (const i of [0, 1, 2, 3, 4, 5]) void Assets.unload(A + `g_${q}_${i >> 1}${i & 1}.webp`); } }
  apply() { const W = app.screen.width, H = app.screen.height, mz = Math.max(W / 4080, H / 2290, .42); this.zoom = clamp(this.zoom, mz, 2); const hw = W / 2 / this.zoom, hh = H / 2 / this.zoom; this.cx = clamp(this.cx, -2044 + hw, 2044 - hw); this.cy = clamp(this.cy, 640 - 1148 + hh, 640 + 1148 - hh); const q = this.shake > 0 ? this.shake * 9 : 0; this.root.scale.set(this.zoom); this.root.position.set(W / 2 - this.cx * this.zoom + (Math.random() - .5) * q, H / 2 - this.cy * this.zoom + (Math.random() - .5) * q); }
  toWorld(x: number, y: number) { return { x: (x - app.screen.width / 2) / this.zoom + this.cx, y: (y - app.screen.height / 2) / this.zoom + this.cy }; }
  toGrid(x: number, y: number) { const w = this.toWorld(x, y); return uniso(w.x, w.y); }
  toScreen(gx: number, gy: number, up = 0) { const p = iso(gx, gy); return { x: (p.x - this.cx) * this.zoom + app.screen.width / 2, y: (p.y - up - this.cy) * this.zoom + app.screen.height / 2 }; }
  zoomAt(x: number, y: number, k: number) { const a = this.toWorld(x, y); this.zoom *= k; this.apply(); const b = this.toWorld(x, y); this.cx += a.x - b.x; this.cy += a.y - b.y; this.apply(); }
  look(gx: number, gy: number, z?: number) { const p = iso(gx, gy); this.cx = p.x; this.cy = p.y; if (z) this.zoom = z; this.apply(); }
  part(t: string, gx: number, gy: number, up: number, o: Partial<Pt> & { tint?: number; add?: boolean; sp?: number } = {}) { if (this.pts.length > 420) return; const p = iso(gx, gy), s = new Sprite(TX[t]); s.anchor.set(.5); s.position.set(p.x, p.y - up); if (o.tint !== undefined) s.tint = o.tint; if (o.add) s.blendMode = 'add'; const sp = o.sp ?? 30, a = Math.random() * 6.28; const q: Pt = { s, vx: o.vx ?? Math.cos(a) * sp * Math.random(), vy: o.vy ?? Math.sin(a) * sp * .6 * Math.random() - 10, g: o.g ?? 0, l: 0, m: o.m ?? .7, s0: o.s0 ?? .3, s1: o.s1 ?? 1, a: o.a ?? .8 }; s.scale.set(q.s0); s.alpha = q.a; this.fx.addChild(s); this.pts.push(q); }
  tick(dt: number) { if (this.shake > 0) this.shake -= dt * 1.6; for (const p of this.pts) { p.l += dt; const k = Math.min(1, p.l / p.m); p.vy += p.g * dt; p.s.x += p.vx * dt; p.s.y += p.vy * dt; p.s.scale.set(p.s0 + (p.s1 - p.s0) * k); p.s.alpha = p.a * (1 - k * k); if (k >= 1) p.s.destroy(); } this.pts = this.pts.filter(p => p.l < p.m); if (this.vx || this.vy) { this.cx += this.vx * dt; this.cy += this.vy * dt; const f = Math.exp(-dt * 6); this.vx *= f; this.vy *= f; if (Math.abs(this.vx) + Math.abs(this.vy) < 4) this.vx = this.vy = 0; } this.apply(); }
  clear() { this.low.removeChildren().forEach(c => c.destroy({ children: true })); this.obj.removeChildren().forEach(c => c.destroy({ children: true })); this.fx.removeChildren().forEach(c => c.destroy({ children: true })); this.pts = []; }
}
export const depth = (x: number, y: number, n = 0) => (x + y + n) * 100;
/** bino spraytining nomi; devor uchun qo'shnilar hisobga olinadi */
/** har bino har darajada (1..6) alohida ko'rinishga ega; 1->2 kichik, keyingilari sezilarli o'zgaradi */
export const look = (l: number) => Math.max(1, Math.min(6, l)); export const arkk = (l: number) => `ark_${look(l)}`; const ARKH = [45, 57, 69, 82, 96, 112];
export function bkey(id: BId, l: number, has?: (dx: number, dy: number) => boolean) { if (id === 'devor') return `devor_${look(l)}_${has?.(0, 1) ? 1 : 0}${has?.(1, 0) ? 1 : 0}`; return ['bezak', 'tosiq'].includes(B[id].cat) ? id : `${id}_${look(l)}`; }
export const canv = (ang: number) => ((Math.round(ang / (Math.PI / 8)) % 16) + 16) % 16;
export class BView {
  p: Sprite | null = null; c = new Container(); s = new Sprite(); gun: Sprite | null = null; key = ''; n: number;
  constructor(public id: BId, public x: number, public y: number) { this.n = B[id].n; this.s.scale.set(.5); this.c.addChild(this.s); if (this.n > 1 && B[id].cat !== 'bezak' && B[id].cat !== 'tosiq') { const p = this.p = new Sprite(TX.plot); p.anchor.set(.5); p.scale.set((this.n + .75) * 64 / 456); this.c.on('destroyed', () => { if (!p.destroyed) p.destroy(); }); } this.at(x, y); }
  at(x: number, y: number) { this.x = x; this.y = y; const p = iso(x + this.n / 2, y + this.n / 2); this.c.position.set(p.x, p.y); this.p?.position.set(p.x, p.y); this.c.zIndex = depth(x, y, this.n); }
  set(k: string) { if (k === this.key) return; this.key = k; setFr(this.s, bfr(k)); const m = /^top_(\d)$/.exec(k); if (m) { if (!this.gun) { this.gun = new Sprite(); this.gun.scale.set(.5); this.c.addChild(this.gun); } this.aim(.6, Number(m[1])); this.gun.visible = true; } else if (this.gun) this.gun.visible = false; }
  aim(a: number, t = Number(this.key.slice(4))) { if (this.gun) setFr(this.gun, bfr(`cannon_${t}_${canv(a)}`)); }
  /** nuqta bino "silueti" ichidami */
  hit(wx: number, wy: number) { const f = bfr(this.key), dx = wx - this.c.x, H = this.id === 'ark' && Math.abs(dx) > 72 ? ARKH[Number(this.key.slice(4)) - 1] ?? 0 : Math.max(0, f.ay * f.h / 2 - this.n * 16) * (this.id === 'ark' ? .9 : Math.abs(dx) > this.n * 20 ? .45 : .78); if (Math.abs(dx) > this.n * 32) return false; const m = this.n * 16 * (1 - Math.abs(dx) / (this.n * 32)), dy = wy - this.c.y; return dy < m && dy > -m - H; }
}
export function diamond(g: Graphics, x: number, y: number, n: number, col: number, a = .35) { const p = [iso(x, y), iso(x + n, y), iso(x + n, y + n), iso(x, y + n)]; return g.poly(p.flatMap(q => [q.x, q.y])).fill({ color: col, alpha: a }).stroke({ width: 2, color: col, alpha: .9 }); }
export class Bar { c = new Container(); f: Graphics; constructor(public w = 40, col = 0x57d24a) { const b = new Graphics().roundRect(-w / 2 - 2, -2, w + 4, 9, 4).fill({ color: 0x1b130a, alpha: .85 }); this.f = new Graphics().roundRect(0, 0, w, 5, 2).fill(col); this.f.x = -w / 2; this.c.addChild(b, this.f); } set(k: number) { this.f.scale.x = clamp(k, .001, 1); } }
