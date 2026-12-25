export const uz = (s: string) => s.replace(/([OoGg])'/g, '$1‘').replace(/([A-Za-z])'/g, '$1’');
export const fmt = (n: number) => Math.floor(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
export const dur = (s: number) => { s = Math.max(0, Math.ceil(s)); const h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), q = s % 60; return h ? `${h} soat ${m} daq` : m ? `${m} daq ${q ? q + ' s' : ''}`.trim() : `${q} s`; };
export const clamp = (v: number, a: number, b: number) => Math.max(a, Math.min(b, v));
export const $ = (q: string) => document.querySelector(q) as HTMLElement;
export const iso = (x: number, y: number) => ({ x: (x - y) * 32, y: (x + y) * 16 });
export const uniso = (sx: number, sy: number) => ({ x: (sx / 32 + sy / 16) / 2, y: (sy / 16 - sx / 32) / 2 });
/** Android ilovasi ichida (android/, OyinActivity.java dagi HOST) */
export const ILOVA = location.hostname === 'appassets.androidplatform.net';
/** bosh ekranga qo'shilgan nusxa (iPhone va boshqalar): o'z oynasida, brauzer panelisiz ochiladi */
export const EKRAN = (navigator as { standalone?: boolean }).standalone === true || matchMedia('(display-mode: standalone)').matches;
/** iPhone yoki iPad brauzeri (iPad o'zini Mac deb tanishtiradi) */
export const IOS = /iPhone|iPad|iPod/.test(navigator.userAgent) || (/Macintosh/.test(navigator.userAgent) && navigator.maxTouchPoints > 1);
