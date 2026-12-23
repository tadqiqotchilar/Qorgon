# Haqiqiy yozuvlardan o'yin ovozlarini tayyorlaydi: python tools/ovoz.py <manba-papka> [nom ...]
# Manba papkada fs/<id>.mp3 (Freesound, CC0), oga/<to'plam>/... (OpenGameArt, CC0), music/... (Musopen, public domain) bo'lishi kerak.
# Manbalar ro'yxati: public/assets/ovoz/MANBALAR.txt
import sys, subprocess, json, re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
SR = 44100
SRC = Path(sys.argv[1]); ONLY = set(sys.argv[2:]); OUT = Path(__file__).resolve().parent.parent / 'public/assets/ovoz'; OUT.mkdir(parents=True, exist_ok=True)
WM, RPG, SFX = 'oga/100-CC0-wood-metal-SFX/', 'oga/80-CC0-RPG-SFX_0/', 'oga/100-CC0-SFX_0/'

def load(f, a=0, b=None, af='', ch=1):
    p = SRC / (f'fs/{f}.mp3' if str(f).isdigit() else f)
    c = ['ffmpeg', '-v', 'error', '-ss', str(a)] + (['-t', str(b - a)] if b else []) + ['-i', str(p)] + (['-af', af] if af else []) + ['-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-']
    x = np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.float32).astype(float)
    if not len(x): raise SystemExit(f'bo\'sh: {f} {a}-{b}')
    return x.reshape(-1, ch) if ch > 1 else x

def hit(f, a=0, b=None, dur=None, af='highpass=f=50', fo=.12, thr=.1):
    """bitta zarb: boshini topib kesadi, oxirini so'ndiradi, cho'qqisini tenglaydi"""
    x = load(f, a, b, af); k = int(np.argmax(np.abs(x) > thr * np.abs(x).max())); x = x[max(0, k - int(.006 * SR)):]
    if dur: x = x[:int(dur * SR)]
    return fade(x / np.abs(x).max(), .003, min(fo, len(x) / SR * .5))
def fade(x, i, o):
    x = x.copy(); n, m = int(i * SR), int(o * SR); w = (lambda v: v[:, None]) if x.ndim > 1 else (lambda v: v)
    if n: x[:n] *= w(np.linspace(0, 1, n))
    if m: x[-m:] *= w(np.linspace(1, 0, m) ** 1.5)
    return x
def mix(*p):
    """(ovoz, vaqt, kuch) larni ustma-ust qo'yadi"""
    y = np.zeros(max(int(t * SR) + len(x) for x, t, _ in p))
    for x, t, g in p: k = int(t * SR); y[k:k + len(x)] += x * g
    return y / np.abs(y).max()
def loop(x, s=1.0):
    """tikuvsiz aylanish: oxiri boshiga qorishadi"""
    n = int(s * SR); t = np.linspace(0, np.pi / 2, n); t = t[:, None] if x.ndim > 1 else t; y = x[:-n].copy(); y[:n] = x[:n] * np.sin(t) + x[-n:] * np.cos(t); return y
def rms(x, db): return x * 10 ** (db / 20) / np.sqrt((x ** 2).mean())
def save(n, x, br='96k'):
    x = np.clip(x, -1, 1) * .89; ch = x.shape[1] if x.ndim > 1 else 1
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', str(ch), '-i', '-', '-map_metadata', '-1', '-b:a', br, str(OUT / f'{n}.mp3')], input=x.astype(np.float32).tobytes(), check=True)

J = {}
def many(n, *fs):
    for i, f in enumerate(fs, 1): J[f'{n}_{i}'] = f
H = lambda *a, **k: (lambda: hit(*a, **k))
# --- tugma va xo'jalik
many('tap', H(WM + 'wood_hit_03.ogg', dur=.25), H(WM + 'wood_hit_05.ogg', dur=.25), H(WM + 'wood_hit_07.ogg', dur=.25))
many('err', H(WM + 'wood_slam_02.ogg', dur=.35, af='lowpass=f=1400'))
many('coin', H(733333, 0, 1.2, .8), H(733333, 4.2, 5.4, .8), H(733333, 7.5, 8.6, .8), H(733333, 16, 17, .8))
many('don', H(464006, 7.2, 9, 1.1, fo=.5, thr=.2), H(464006, 10.9, 12.8, 1.1, fo=.5, thr=.2))
# --- qurilish
many('build', lambda: mix((hit(WM + 'wood_falling_03.ogg'), 0, .7), (hit(383270, .3, 2.3, 1.95), .3, 1)), lambda: mix((hit(WM + 'wood_falling_05.ogg'), 0, .7), (hit(383270, 5.5, 7.2, 1.5), .3, 1)))
many('up', lambda: mix((hit(383270, 8.9, 10, .7), 0, .8), (fade(load(675102, 14, 17.6), .25, 1.6) * 2.2, .3, 1)), lambda: mix((hit(383270, 9.0, 10, .7), 0, .8), (fade(load(675102, 41.2, 44.8), .25, 1.6) * 1.8, .3, 1)))
def works():
    dn = 'highpass=f=90,afftdn=nr=18:nf=-38'; xs = [rms(load(383270, .3, 9.9, 'highpass=f=60'), -25), rms(load(566040, .9, 12.6, 'highpass=f=90'), -29), rms(load(812116, 28, 32.2, dn), -30), rms(load(812116, 33.3, 36.8, dn), -30)]
    y = xs[0]; n = int(.5 * SR); t = np.linspace(0, 1, n)
    for x in xs[1:]: y = np.concatenate([y[:-n], y[-n:] * (1 - t) + x[:n] * t, x[n:]])
    return loop(y, .5)
J['l_usta'] = works
J['l_shahar'] = lambda: loop(rms(load(734740, 2, 34.5, 'highpass=f=1100,highpass=f=1100,afftdn=nr=10:nf=-50', 2), -36), 2)
# --- jang
many('qilich', *[H(588278, t, t + .9, .5, fo=.25) for t in (.55, 3.2, 6.25, 8.85, 11.4, 13.85, 17.2)], *[H(568790, t, t + .7, .45, fo=.2) for t in (.4, 1.35, 9.95)])
many('bino', *[H(WM + f, dur=.4) for f in ('wood_hammer_01.ogg', 'wood_breaking_01.ogg', 'wood_breaking_02.ogg', 'wood_hit_01.ogg')], *[H(179360, t, t + .7, .45, fo=.25) for t in (10, 16.2, 19.8)])
bow = lambda w: (lambda: mix((hit(542559, .2, 1, .3), 0, .8), (hit(427979, w, w + .5, .28, thr=.15), .02, .75)))
many('oq', bow(.1), bow(1.15), bow(3.3), bow(8.95), bow(10))
many('oqteg', H(534956, 0, .6, .25), H(249160, 10.37, 10.7, .25), H(521552))
volley = lambda s: (lambda: mix(*[(hit(427979, w, w + .5, .28, thr=.15), t, g) for w, t, g in zip((.1, 1.15, 2.2, 3.3, 4.55, 8.95, 10, 11.2), np.random.default_rng(s).uniform(0, .7, 8), np.random.default_rng(s + 9).uniform(.5, 1, 8))]))
many('volley', volley(1), volley(2))
many('toplama', H(187767, 0, 2.6, 2.2, fo=1.2, af='highpass=f=30'), H(187767, 6.2, 8.6, 2.2, fo=1.2, af='highpass=f=30'), H(252281, 0, 2, 1.8, fo=1, af='highpass=f=30'))
many('tosh', lambda: mix((hit(WM + 'wood_squeak_01.ogg', dur=.5), 0, .4), (hit(WM + 'wood_slam_01.ogg'), .22, 1), (hit(427979, 8.95, 9.6, .4, thr=.1), .28, .7)), lambda: mix((hit(WM + 'wood_squeak_02.ogg', dur=.5), 0, .4), (hit(WM + 'wood_slam_03.ogg'), .22, 1), (hit(427979, 13, 13.7, .4, thr=.1), .28, .7)))
many('boom', *[H(675741, t, t + 1.3, 1.1, fo=.6, af='highpass=f=35') for t in (2.4, 4.3, 6.4)])
many('crash', H(675900, 0, 5, 3.6, fo=1.6), H(487142, 0, 4.6, 3.8, fo=1.6), H(845932, 0, 5, 3.4, fo=1.8))
many('udie', *[H(610998, t, t + 1.5, d, fo=.3) for t, d in ((.9, 1.1), (4.7, 1.1), (6.9, 1.1), (10.1, .9), (12.4, 1.1), (15.9, 1.1), (19.1, .9), (21.6, .9))])
many('heal', H(SFX + 'bell_02.ogg', dur=1.4, fo=.9))
many('zirh', *[H(RPG + f'chain_0{i}.ogg', dur=.45) for i in (1, 2, 3)])
many('ot', H(656661, 1.0, 3.6, 2.2, fo=.6), H(656661, 5.0, 6.2, .9, fo=.4))
many('hujum', lambda: rms(fade(load(480809, 2.2, 8.6, 'highpass=f=120'), .3, 2.2), -20))
J['l_jang'] = lambda: loop(rms(load(675091, .6, 23.6, 'highpass=f=120'), -24), 1.5)
J['l_otlar'] = lambda: loop(rms(load(479736, 4.2, 11.6, 'highpass=f=50'), -24), .8)
# --- karnay (Toshkent, 2019) va orkestr
KF = 'highpass=f=60,afftdn=nr=8:nf=-45'
many('horn', lambda: rms(fade(load(494998, 15.5, 18.1, KF), .04, .5), -17), lambda: rms(fade(load(494998, 18.2, 20.6, KF), .04, .6), -17))
def win():
    o = load('music/easter.mp3', 922.5, 935.5, ch=2); o = rms(fade(o, .5, .3), -17); k = rms(fade(load(494998, 7.35, 11.9, KF), .05, 1.2), -21); o[:len(k)] += k[:, None]; return o
J['win_1'] = win
J['lose_1'] = lambda: rms(fade(load('music/aase.mp3', .5, 10.5, ch=2), .15, 3), -21)
# --- musiqa: tinch joylari o'yinda ham eshitilishi uchun dinamikasi biroz siqiladi
def song(f, a, b, fi, fo, m, lp=0):
    def g():
        x = load(f, a, b, f'dynaudnorm=f=1000:g=31:p=.7:m={m}', 2); x = rms(loop(x, lp) if lp else fade(x, fi, fo), -21); pk = np.abs(x).max(); return np.tanh(x / .9) * .9 if pk > .9 else x
    return g
J['m_shahar1'] = song('music/borodin.flac', 4, 454, 1.5, 5, 7); J['m_shahar2'] = song('music/anitra.flac', 0, 239, .5, 3, 4); J['m_jang'] = song('music/march.flac', 345, 591, 0, 0, 2, 2.5)

def run(n):
    try: x = J[n](); save(n, x, '112k' if n[0:2] == 'm_' else '96k'); return f'{n} {len(x) / SR:.2f}s'
    except Exception as e: return f'XATO {n}: {e}'
names = [n for n in J if not ONLY or n in ONLY or n.rsplit('_', 1)[0] in ONLY]
with ThreadPoolExecutor(6) as ex: print(' | '.join(ex.map(run, names)))
cnt = {}
for n in J:
    k, _, i = n.rpartition('_')
    if i.isdigit() and not k.startswith('m'): cnt[k] = max(cnt.get(k, 0), int(i))
print('CNT', json.dumps(cnt))
