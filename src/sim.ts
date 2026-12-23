// Jang simulyatsiyasi (grafikasiz): devorlarni hisobga oluvchi A*, burjlar, askarlar
import { B, U, DEF, ULM, GRID, type BId, type UId } from './data.ts';
export interface SB { i: number; id: BId; l: number; x: number; y: number; n: number; hp: number; max: number; cd: number; ang: number; def: boolean; fired: number; hit: number }
export interface SU { i: number; id: UId; l: number; team: 0 | 1; x: number; y: number; hp: number; max: number; dps: number; range: number; speed: number; cd: number; st: 'idle' | 'walk' | 'attack'; t: number; dir: number; tb: SB | null; tu: SU | null; path: number[]; rp: number; hx: number; hy: number; ox: number; oy: number; buff: number; block: SB | null; dead: boolean; hit: number }
export interface SP { kind: 'oq' | 'toplama' | 'tosh' | 'yomgir'; x0: number; y0: number; z0: number; x1: number; y1: number; t: number; d: number; dmg: number; splash: number; team: 0 | 1; u: SU | null; b: SB | null }
export type Ev = { e: 'hit' | 'boom' | 'udie' | 'bdie' | 'shot' | 'heal'; x: number; y: number; k?: string; b?: SB; u?: SU };
const OFF = 7, W = GRID + OFF * 2, D8 = [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]];
const RESB: BId[] = ['dala', 'bozor', 'ombor', 'xazina'];
export const bHp = (id: BId, l: number) => B[id].hp[Math.min(l, B[id].hp.length) - 1];
export interface RW { t: number; u: UId; l: number; x: number; y: number }
/** bosqin to'lqini: a - ark darajasi. 3-darajadan boshlab, shaharda devor bo'lsa, oldinda qo'chqor aravalar keladi (arava 3 birlik hisoblanadi: tools/sim_raid.mjs bo'yicha qiyinlik 3-5 da avvalgidek, 6 da biroz ortiq) */
export function raidWave(a: number, walls: boolean, rnd: () => number = Math.random): RW[] {
  const side = Math.floor(rnd() * 4), pool: UId[] = (['dehqon', 'nayza', 'kamon', 'sipoh', 'pahlavon', 'otliq'] as UId[]).slice(a > 2 ? 1 : 0, Math.min(6, a + 1)), w: RW[] = []; let sp = 8 + a * 7, t = 2.5, n = walls && a >= 3 ? Math.floor(a / 2) : 0;
  while (sp > 0) { const u = n > 0 ? 'arava' : pool[Math.floor(rnd() * pool.length)]; if (n > 0) n--; sp -= u === 'arava' ? 3 : U[u].sp; const q = 12 + rnd() * 16; w.push({ t, u, l: Math.max(1, a - 1), x: side < 2 ? q : side === 2 ? -4 : 44, y: side < 2 ? (side ? -4 : 44) : q }); t += .35 + rnd() * .5; }
  return w;
}
export class Sim {
  bs: SB[] = []; us: SU[] = []; ps: SP[] = []; ev: Ev[] = []; time = 0; uid = 0; total = 0; killed = 0; arkDown = false; hunt = false;
  cell: (SB | null)[] = new Array(W * W).fill(null); budget = 0; rnd: () => number;
  constructor(list: { id: BId; l: number; x: number; y: number }[], seed = 1) {
    this.rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
    for (const b of list) {
      const d = B[b.id]; if (d.cat === 'bezak' || d.cat === 'tosiq') continue; const hp = bHp(b.id, b.l);
      const s: SB = { i: this.uid++, id: b.id, l: b.l, x: b.x, y: b.y, n: d.n, hp, max: hp, cd: this.rnd(), ang: this.rnd() * 6, def: !!DEF[b.id], fired: -9, hit: -9 };
      this.bs.push(s); if (b.id !== 'devor') this.total++; this.mark(s, s);
    }
  }
  mark(b: SB, v: SB | null) { for (let x = b.x; x < b.x + b.n; x++) for (let y = b.y; y < b.y + b.n; y++) this.cell[(x + OFF) * W + y + OFF] = v; }
  spawn(id: UId, l: number, team: 0 | 1, x: number, y: number) {
    const d = U[id], m = ULM[l - 1], hp = d.hp * m;
    const u: SU = { i: this.uid++, id, l, team, x, y, hp, max: hp, dps: d.dps * m, range: d.range, speed: d.speed * (.94 + this.rnd() * .12), cd: this.rnd() * .3, st: 'idle', t: this.rnd(), dir: 5, tb: null, tu: null, path: [], rp: 0, hx: x, hy: y, ox: (this.rnd() - .5) * .5, oy: (this.rnd() - .5) * .5, buff: 0, block: null, dead: false, hit: -9 };
    this.us.push(u); return u;
  }
  get pct() { return this.total ? Math.round(this.killed / this.total * 100) : 0; }
  get stars() { return (this.pct >= 50 ? 1 : 0) + (this.arkDown ? 1 : 0) + (this.pct >= 100 ? 1 : 0); }
  alive(team: number) { return this.us.some(u => !u.dead && u.team === team); }
  static bd(b: SB, x: number, y: number) { const m = b.n > 1 ? .25 : .1, dx = Math.max(b.x + m - x, 0, x - (b.x + b.n - m)), dy = Math.max(b.y + m - y, 0, y - (b.y + b.n - m)); return Math.hypot(dx, dy); }
  hurtB(b: SB, d: number) {
    if (b.hp <= 0) return; b.hp -= d; b.hit = this.time;
    if (b.hp <= 0) { b.hp = 0; this.mark(b, null); if (b.id !== 'devor') this.killed++; if (b.id === 'ark') this.arkDown = true; this.ev.push({ e: 'bdie', x: b.x + b.n / 2, y: b.y + b.n / 2, b }); for (const u of this.us) if (u.tb === b || u.block === b) { u.tb = u.tb === b ? null : u.tb; u.block = null; u.path = []; } }
  }
  hurtU(u: SU, d: number) { if (u.dead) return; u.hp -= d; u.hit = this.time; if (u.hp <= 0) { u.dead = true; this.ev.push({ e: 'udie', x: u.x, y: u.y, u }); } }
  // ---- A*
  path(u: SU, gx0: number, gy0: number, n: number): number[] {
    const wallc = u.id === 'arava' ? .4 : Math.min(26, 5 + 900 / u.dps * .35), g = new Float32Array(W * W).fill(1e9), from = new Int32Array(W * W).fill(-1), done = new Uint8Array(W * W);
    const cl = (v: number) => Math.max(0, Math.min(W - 1, Math.floor(v) + OFF)), s = cl(u.x) * W + cl(u.y);
    const hx = (c: number) => { const x = ((c / W) | 0) - OFF, y = c % W - OFF, dx = Math.max(gx0 - x, 0, x - (gx0 + n - 1)), dy = Math.max(gy0 - y, 0, y - (gy0 + n - 1)); return Math.max(dx, dy) + .41 * Math.min(dx, dy); };
    const hk: number[] = [], hv: number[] = []; const push = (k: number, v: number) => { let i = hk.length; hk.push(k); hv.push(v); while (i > 0) { const p = (i - 1) >> 1; if (hk[p] <= k) break; hk[i] = hk[p]; hv[i] = hv[p]; i = p; } hk[i] = k; hv[i] = v; };
    const pop = () => { const r = hv[0], k = hk.pop()!, v = hv.pop()!; if (hk.length) { let i = 0; for (; ;) { let c = 2 * i + 1; if (c >= hk.length) break; if (c + 1 < hk.length && hk[c + 1] < hk[c]) c++; if (hk[c] >= k) break; hk[i] = hk[c]; hv[i] = hv[c]; i = c; } hk[i] = k; hv[i] = v; } return r; };
    g[s] = 0; push(hx(s), s); let end = -1;
    while (hk.length) {
      const c = pop(); if (done[c]) continue; done[c] = 1; if (hx(c) === 0) { end = c; break; }
      const cx = (c / W) | 0, cy = c % W;
      for (let k = 0; k < 8; k++) {
        const nx = cx + D8[k][0], ny = cy + D8[k][1]; if (nx < 0 || ny < 0 || nx >= W || ny >= W) continue; const q = nx * W + ny; if (done[q]) continue;
        const b = this.cell[q]; let w = k < 4 ? 1 : 1.414; if (k > 3 && (this.cell[cx * W + ny] || this.cell[nx * W + cy])) continue;
        if (b && hx(q) > 0) { if (k > 3) continue; w += b.id === 'devor' ? wallc : 40; }
        const ng = g[c] + w; if (ng < g[q]) { g[q] = ng; from[q] = c; push(ng + hx(q), q); }
      }
    }
    const r: number[] = []; for (let c = end; c >= 0 && c !== s; c = from[c]) r.push(c); return r; // oxiridan boshiga
  }
  pick(u: SU) {
    const p = U[u.id].pref, f = (t: (b: SB) => boolean) => { let r: SB | null = null, bd = 1e9; for (const b of this.bs) { if (b.hp <= 0 || !t(b)) continue; const d = Sim.bd(b, u.x, u.y); if (d < bd) { bd = d; r = b; } } return r; };
    let r: SB | null = null;
    if (p === 'def') r = f(b => b.def && b.id !== 'ark'); else if (p === 'res') r = f(b => RESB.includes(b.id)); else if (p === 'wall') { r = f(b => b.id === 'devor'); if (r && Sim.bd(r, u.x, u.y) > 12) r = null; }
    return r ?? f(b => b.id !== 'devor');
  }
  near(u: SU, team: number, R: number, ok?: (x: SU) => boolean) { let r: SU | null = null, bd = R; for (const o of this.us) { if (o.dead || o.team !== team || o === u || (ok && !ok(o))) continue; const d = Math.hypot(o.x - u.x, o.y - u.y); if (d < bd) { bd = d; r = o; } } return r; }
  step(dt: number) {
    this.time += dt; this.budget = 6;
    for (const u of this.us) if (!u.dead) this.unit(u, dt);
    for (let i = 0; i < this.us.length; i++) { const a = this.us[i]; if (a.dead) continue; for (let j = i + 1; j < this.us.length; j++) { const b = this.us[j]; if (b.dead) continue; const dx = b.x - a.x, dy = b.y - a.y, d = dx * dx + dy * dy; if (d < .16 && d > 1e-6) { const q = Math.sqrt(d), k = (.4 - q) * dt * 1.6 / q; a.x -= dx * k; a.y -= dy * k; b.x += dx * k; b.y += dy * k; } } }
    for (const b of this.bs) if (b.hp > 0 && b.def) this.tower(b, dt);
    for (const p of this.ps) { p.t += dt; if (p.t >= p.d) this.land(p); } this.ps = this.ps.filter(p => p.t < p.d);
    if (this.us.length > 260) this.us = this.us.filter(u => !u.dead);
  }
  land(p: SP) {
    if (p.splash) { this.ev.push({ e: 'boom', x: p.x1, y: p.y1, k: p.kind }); for (const u of this.us) if (!u.dead && u.team !== p.team && Math.hypot(u.x - p.x1, u.y - p.y1) < p.splash) this.hurtU(u, p.dmg); if (p.team === 0) for (const b of this.bs) if (b.hp > 0 && Sim.bd(b, p.x1, p.y1) < p.splash * .7) this.hurtB(b, p.dmg); }
    else if (p.u) { this.ev.push({ e: 'hit', x: p.x1, y: p.y1, k: 'oq' }); this.hurtU(p.u, p.dmg); } else if (p.b) { this.ev.push({ e: 'hit', x: p.x1, y: p.y1, k: 'oq' }); this.hurtB(p.b, p.dmg); }
  }
  tower(b: SB, dt: number) {
    b.cd -= dt; if (b.cd > 0) return; const s = DEF[b.id]!, cx = b.x + b.n / 2, cy = b.y + b.n / 2; let t: SU | null = null, bd = s.range;
    for (const u of this.us) { if (u.dead || u.team !== 0) continue; const d = Math.hypot(u.x - cx, u.y - cy); if (d < bd && d >= s.min) { bd = d; t = u; } }
    if (!t) { b.cd = .15; return; } b.cd = s.cd; b.fired = this.time; b.ang = Math.atan2(t.x - cx, t.y - cy); const d = s.proj === 'tosh' ? .9 + bd * .07 : s.proj === 'oq' ? bd * .05 + .05 : bd * .06 + .05;
    this.ps.push({ kind: s.proj, x0: cx, y0: cy, z0: b.id === 'burj' || b.id === 'ark' ? 1.7 + b.l * .17 : .6, x1: t.x, y1: t.y, t: 0, d, dmg: s.dmg[b.l - 1] * (s.splash ? 1 : s.cd), splash: s.splash, team: 1, u: t, b: null }); this.ev.push({ e: 'shot', x: cx, y: cy, k: s.proj });
  }
  face(u: SU, x: number, y: number) { const a = Math.atan2(x - u.x, y - u.y); u.dir = ((Math.round(a / (Math.PI / 4)) % 8) + 8) % 8; }
  strike(u: SU, dt: number, tb: SB | null, tu: SU | null) {
    if (u.st !== 'attack') { u.st = 'attack'; u.t = 0; } const d = U[u.id], k = u.buff > 0 ? 1.5 : 1, tx = tb ? Math.max(tb.x + .3, Math.min(tb.x + tb.n - .3, u.x)) : tu!.x, ty = tb ? Math.max(tb.y + .3, Math.min(tb.y + tb.n - .3, u.y)) : tu!.y;
    if (tb && Math.hypot(tx - u.x, ty - u.y) < .05) this.face(u, tb.x + tb.n / 2, tb.y + tb.n / 2); else this.face(u, tx, ty);
    u.t += dt * k; u.cd -= dt * k; if (u.cd > 0) return; u.cd = d.cd; u.t = 0; let dm = u.dps * d.cd; if (tb && u.id === 'arava') dm *= tb.id === 'devor' ? 6 : 1; if (tb && u.id === 'dehqon' && tb.id === 'devor') dm *= 1.3;
    if (u.id === 'kamon') { this.ps.push({ kind: 'oq', x0: u.x, y0: u.y, z0: .6, x1: tx, y1: ty, t: 0, d: Math.hypot(tx - u.x, ty - u.y) * .06 + .05, dmg: dm, splash: 0, team: u.team, u: tu, b: tb }); this.ev.push({ e: 'shot', x: u.x, y: u.y, k: 'oq' }); }
    else { this.ev.push({ e: 'hit', x: tx, y: ty, k: tb ? 'bino' : 'qilich' }); if (tb) this.hurtB(tb, dm); else this.hurtU(tu!, dm); }
  }
  move(u: SU, x: number, y: number, dt: number) { const dx = x - u.x, dy = y - u.y, d = Math.hypot(dx, dy); if (d < 1e-4) return true; const s = u.speed * (u.buff > 0 ? 1.4 : 1) * dt; this.face(u, x, y); if (u.st !== 'walk') { u.st = 'walk'; u.t = 0; } u.t += dt; if (s >= d) { u.x = x; u.y = y; return true; } u.x += dx / d * s; u.y += dy / d * s; return false; }
  unit(u: SU, dt: number) {
    if (u.buff > 0) u.buff -= dt; u.rp -= dt; const d = U[u.id];
    if (d.pref === 'heal') {
      if (u.rp <= 0) { u.rp = .5; let b: SU | null = null, s = 1e9; for (const o of this.us) { if (o.dead || o.team !== u.team || o === u || o.id === 'tabib') continue; const q = Math.hypot(o.x - u.x, o.y - u.y) - (o.hp < o.max ? 8 : 0) - (o.id === 'pahlavon' ? 2 : 0); if (q < s) { s = q; b = o; } } if (b !== u.tu) { u.tu = b; u.path = []; } }
      const t = u.tu; if (!t || t.dead) { u.st = 'idle'; u.tu = null; return; } const r = Math.hypot(t.x - u.x, t.y - u.y);
      if (r > (t.hp < t.max ? u.range : 1.6)) { this.follow(u, dt, Math.floor(t.x), Math.floor(t.y), 1); return; } u.path = []; if (t.hp < t.max) { if (u.st !== 'attack') { u.st = 'attack'; u.t = 0; } this.face(u, t.x, t.y); u.t += dt; u.cd -= dt; if (u.cd <= 0) { u.cd = d.cd; u.t = 0; this.ev.push({ e: 'heal', x: t.x, y: t.y }); for (const o of this.us) if (!o.dead && o.team === u.team && Math.hypot(o.x - t.x, o.y - t.y) < 1.5) o.hp = Math.min(o.max, o.hp + u.dps * d.cd); } } else u.st = 'idle'; return;
    }
    const foe = u.team ? 0 : 1; if (u.tu?.dead) { u.tu = null; u.path = []; }
    if (u.rp <= 0) {
      u.rp = .45 + this.rnd() * .2;
      if (u.team === 1) { const t = this.hunt ? this.near(u, foe, 60, o => o.x > -3 && o.y > -3 && o.x < GRID + 3 && o.y < GRID + 3) : this.near(u, foe, 8, o => Math.hypot(o.x - u.hx, o.y - u.hy) < 11); if (t !== u.tu) { u.tu = t; u.path = []; } else if (t && t.st === 'walk') u.path = []; }
      else if (d.pref === 'any') { const t = this.near(u, foe, u.id === 'kamon' ? 4.6 : 2.6); if (t !== u.tu) { u.tu = t; u.path = []; } else if (t && t.st === 'walk') u.path = []; }
    }
    if (u.tu) { const t = u.tu, r = Math.hypot(t.x - u.x, t.y - u.y); if (r <= Math.max(.75, u.range)) { this.strike(u, dt, null, t); return; } this.follow(u, dt, Math.floor(t.x), Math.floor(t.y), 1); return; }
    if (u.team === 1) { if (Math.hypot(u.x - u.hx, u.y - u.hy) > .4) this.follow(u, dt, Math.floor(u.hx), Math.floor(u.hy), 1); else u.st = 'idle'; return; }
    if (!u.tb || u.tb.hp <= 0) { u.tb = this.pick(u); u.path = []; if (!u.tb) { u.st = 'idle'; return; } }
    if (Sim.bd(u.tb, u.x, u.y) <= u.range) { this.strike(u, dt, u.tb, null); return; } this.follow(u, dt, u.tb.x, u.tb.y, u.tb.n);
  }
  follow(u: SU, dt: number, gx: number, gy: number, n: number) {
    if (u.block) { if (u.block.hp <= 0) u.block = null; else if (u.team === 0) { if (Sim.bd(u.block, u.x, u.y) <= Math.max(.8, Math.min(u.range, 1.2))) { this.strike(u, dt, u.block, null); return; } } else u.block = null; }
    if (!u.path.length) { if (this.budget <= 0) return; this.budget--; u.path = this.path(u, gx, gy, n); if (!u.path.length) { this.move(u, gx + n / 2, gy + n / 2, dt); return; } }
    const c = u.path[u.path.length - 1], cx = ((c / W) | 0) - OFF, cy = c % W - OFF, b = this.cell[c];
    if (b && b !== u.tb) { if (u.team === 0) { u.block = b; if (Sim.bd(b, u.x, u.y) <= .8) { this.strike(u, dt, b, null); return; } } else { /* himoyachilar o'z devoridan o'ta oladi */ } }
    if (this.move(u, cx + .5 + u.ox, cy + .5 + u.oy, dt)) u.path.pop();
  }
  buff(x: number, y: number) { for (const u of this.us) if (!u.dead && u.team === 0 && Math.hypot(u.x - x, u.y - y) < 4) u.buff = 9; }
  rain(x: number, y: number, dmg: number) { for (let i = 0; i < 14; i++) { const a = this.rnd() * 6.28, r = Math.sqrt(this.rnd()) * 2.6; this.ps.push({ kind: 'yomgir', x0: x + Math.cos(a) * r - 3, y0: y + Math.sin(a) * r - 3, z0: 9, x1: x + Math.cos(a) * r, y1: y + Math.sin(a) * r, t: -i * .11, d: .55, dmg, splash: 1.1, team: 0, u: null, b: null }); } }
}
