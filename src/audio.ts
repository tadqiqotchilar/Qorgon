// Ovozlar: hammasi haqiqiy yozuvlar (orkestr, Toshkentda yozilgan karnay, jonli shovqinlar).
// Fayllarni tools/ovoz.py tayyorlaydi, manbalar: public/assets/ovoz/MANBALAR.txt
import { S } from './state.ts';
const A = './assets/ovoz/';
type Mode = 'city' | 'war' | null; type Loop = 'l_usta' | 'l_shahar' | 'l_jang' | 'l_otlar';
/** har bir tovush: variantlar soni, kuchi, ketma-ket ikki chalinish orasidagi eng qisqa vaqt (s) */
const DEF: Record<string, [n: number, g: number, gap: number]> = {
  tap: [3, .3, .04], err: [1, .5, .15], coin: [4, .5, .06], don: [2, .6, .1], build: [2, .55, .15], up: [2, .6, .5],
  qilich: [10, .34, .08], bino: [7, .42, .09], oq: [5, .3, .07], oqteg: [3, .26, .09], volley: [2, .7, .2], toplama: [3, .75, .12], tosh: [2, .6, .12],
  boom: [3, .6, .12], crash: [3, .85, .25], udie: [8, .34, .2], heal: [1, .16, .4], zirh: [3, .32, .09], ot: [2, .5, 1.5], hujum: [1, 1.1, 4], horn: [2, 1.2, 1], win: [1, 1.25, 2], lose: [1, 1.3, 2],
};
const DUCK: Record<string, number> = { win: 11, lose: 8, horn: 2.2 }, LOOPS: Loop[] = ['l_usta', 'l_shahar', 'l_jang', 'l_otlar'], LIST = { city: ['m_shahar1', 'm_shahar2'], war: ['m_jang'] };
let c: AudioContext | null = null, mg: GainNode, dg: GainNode, sg: GainNode, mode: Mode = 'city', voices = 0;
const buf = new Map<string, AudioBuffer>(), last: Record<string, number> = {}, prev: Record<string, number> = {}, lp = new Map<Loop, { g: GainNode; v: number }>();
interface Track { el: HTMLAudioElement; g: GainNode; off: number } const tr = new Map<string, Track>(); let cur: Track | null = null; const song = { city: 0, war: 0 };

/** Bosish paytida chaqiriladi. iOS ovozni faqat bosish ichida yoqadi, qo'ng'iroqdan keyin esa 'interrupted' holatida qoldiradi */
const resume = () => { void c!.resume().catch(() => { /* keyingi bosishda yoqiladi */ }); };
export function wake() {
  if (c) { if (document.hidden) return; if (c.state !== 'running') resume(); if (S.mus && cur?.el.paused) play(); return; } try { c = new AudioContext(); } catch { return; }
  const m = c.createDynamicsCompressor(); m.threshold.value = -14; m.ratio.value = 5; m.connect(c.destination); mg = c.createGain(); dg = c.createGain(); sg = c.createGain(); mg.connect(dg).connect(m); sg.connect(m); vol(); void loadSfx(); start();
}
async function loadSfx() { // tez-tez kerak bo'ladiganlari birinchi
  const q = [...Object.entries(DEF).flatMap(([k, [n]]) => Array.from({ length: n }, (_, i) => `${k}_${i + 1}`)), ...LOOPS];
  await Promise.all([0, 1, 2, 3, 4, 5].map(async () => { for (let k = q.shift(); k; k = q.shift()) try { const r = await fetch(A + k + '.mp3'); if (r.ok) buf.set(k, await c!.decodeAudioData(await r.arrayBuffer())); } catch { /* bitta tovush yuklanmasa, o'yin davom etadi */ } }));
}
export function vol() { if (!c) return; mg.gain.value = S.mus ? .55 : 0; sg.gain.value = S.sfx ? .8 : 0; play(); }
export function hush(h: boolean) { if (!c) return; if (h) { for (const t of tr.values()) t.el.pause(); void c.suspend(); } else { resume(); play(); } }

// ---- musiqa: uzun kuylar oqim bilan chalinadi, sahna almashganda biri so'nib, biri kiradi
function play() { if (!cur) return; if (S.mus && !document.hidden) void cur.el.play().catch(() => { /* keyingi bosishda chalinadi */ }); else cur.el.pause(); }
function track(n: string): Track { let t = tr.get(n); if (!t) { const el = new Audio(A + n + '.mp3'), g = c!.createGain(); el.preload = 'auto'; g.gain.value = 0; c!.createMediaElementSource(el).connect(g).connect(mg); t = { el, g, off: 0 }; tr.set(n, t); el.addEventListener('ended', () => { if (cur !== t || !mode) return; song[mode]++; start(); }); } return t; }
function fadeTo(t: Track, v: number, s: number) { const n = c!.currentTime; t.g.gain.cancelScheduledValues(n); t.g.gain.setTargetAtTime(v, n, s / 3); }
function start() {
  if (!c) return; const o = cur; cur = null; if (mode) { const l = LIST[mode], t = track(l[song[mode] % l.length]); clearTimeout(t.off); if (mode === 'war') t.el.currentTime = 0; cur = t; fadeTo(t, mode === 'war' ? .85 : 1.7, mode === 'war' ? .6 : 2); play(); }
  if (o && o !== cur) { fadeTo(o, 0, 1.2); o.off = window.setTimeout(() => o.el.pause(), 1600); }
}
export function music(m: Mode) { if (m === mode) return; mode = m; start(); }

// ---- uzluksiz fon: ustalar ishi, tabiat, jang shovqini, ot tuyoqlari
export function amb(k: Loop, v: number) {
  let l = lp.get(k); if (!l) { const b = buf.get(k); if (!c || !b || v <= 0) return; const s = c.createBufferSource(), g = c.createGain(); s.buffer = b; s.loop = true; g.gain.value = 0; s.connect(g).connect(sg); s.start(0, Math.random() * b.duration); l = { g, v: 0 }; lp.set(k, l); }
  if (Math.abs(l.v - v) < .02 && (v > 0 || l.v === 0)) return; l.v = v; l.g.gain.cancelScheduledValues(c!.currentTime); l.g.gain.setTargetAtTime(v, c!.currentTime, .45);
}
export const quiet = () => LOOPS.forEach(k => amb(k, 0));

/** k: tovush nomi; pan: ekrandagi o'rni (-1 chap, 1 o'ng); far: ekrandan uzoqligi (0 yaqin) */
export function sfx(k: string, pan = 0, far = 0) {
  if (!c || !S.sfx || c.state !== 'running') return; const d = DEF[k]; if (!d) return; const t = c.currentTime, [n, g, gap] = d; if (t - (last[k] ?? -9) < gap || (voices > 26 && !DUCK[k])) return;
  let i = Math.floor(Math.random() * n); if (n > 1 && i === prev[k]) i = (i + 1) % n; const b = buf.get(`${k}_${i + 1}`); if (!b) return; last[k] = t; prev[k] = i;
  const s = c.createBufferSource(), a = c.createGain(), du = DUCK[k]; s.buffer = b; if (!du) s.playbackRate.value = .95 + Math.random() * .1; a.gain.value = g * (du ? 1 : .8 + Math.random() * .35) / (1 + Math.max(0, far) * 1.6); s.connect(a);
  if (pan && c.createStereoPanner) { const p = c.createStereoPanner(); p.pan.value = Math.max(-.7, Math.min(.7, pan * .7)); a.connect(p).connect(sg); } else a.connect(sg);
  voices++; s.onended = () => { voices--; }; s.start(t); if (du && S.mus) { dg.gain.cancelScheduledValues(t); dg.gain.setTargetAtTime(.22, t, .12); dg.gain.setTargetAtTime(1, t + du, .9); }
}
/** sinov uchun: yuklangan tovushlar va kuy holati */
export const audioInfo = () => ({ st: c?.state, buf: buf.size, voices, mode, song: cur?.el.src.split('/').pop(), at: cur?.el.currentTime, paused: cur?.el.paused, err: cur?.el.error?.message, loops: Object.fromEntries([...lp].map(([k, l]) => [k, l.v])) });
export function tap() { const a = c!.createAnalyser(); a.fftSize = 32768; mg.connect(a); sg.connect(a); return a; }
