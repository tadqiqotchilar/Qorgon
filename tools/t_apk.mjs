// APK sinovi (emulyator yoki USB telefon): orqaga tugmasi, ovoz, fonga o'tish, saqlash, jang, klaviatura
// Avval: npm run build; cd android; ./gradlew assembleDebug    So'ng: node tools/t_apk.mjs
import { execFileSync } from 'node:child_process'; import { writeFileSync } from 'node:fs'; import { fileURLToPath } from 'node:url';
const R = fileURLToPath(new URL('..', import.meta.url)), ADB = (process.env.ANDROID_HOME ?? process.env.LOCALAPPDATA + '/Android/Sdk') + '/platform-tools/adb', ID = 'io.github.tadqiqotchilar.qorgon.sinov', ACT = ID + '/io.github.tadqiqotchilar.qorgon.OyinActivity';
const adb = (...a) => execFileSync(ADB, a, { encoding: 'utf8', maxBuffer: 1e8 }), sh = (...a) => adb('shell', ...a), wait = ms => new Promise(r => setTimeout(r, ms));
const shot = n => writeFileSync(`${R}tools/out/apk_${n}.png`, execFileSync(ADB, ['exec-out', 'screencap', '-p'], { maxBuffer: 1e8 }));
let bad = 0; const ok = (n, c, x = '') => { if (!c) bad++; console.log(c ? 'OK  ' : 'XATO', n, typeof x === 'string' ? x : JSON.stringify(x)); };
const errs = []; let ws, seq = 0, wait4 = new Map();
const cmd = (method, params = {}) => new Promise((r, no) => { const id = ++seq; wait4.set(id, r); ws.send(JSON.stringify({ id, method, params })); setTimeout(() => wait4.delete(id) && no(Error('javob yo‘q: ' + method)), 8000); });
const js = async e => { const r = await cmd('Runtime.evaluate', { expression: e, awaitPromise: true, returnByValue: true }); if (r.result.exceptionDetails) throw Error(r.result.exceptionDetails.exception?.description ?? e); return r.result.result.value; };
const until = async (e, ms = 20000) => { const t = Date.now(); for (;;) { try { const v = await js(e); if (v) return v; } catch { /* sahifa ochilmoqda */ } if (Date.now() - t > ms) throw Error('kutildi: ' + e); await wait(150); } };
// ovozni kuzatish uchun: o'yin yaratgan AudioContext va <audio> lar shu yerda to'planadi
const SPY = `if(!window.__a){window.__a={c:[],t:[]};const C=AudioContext,A=Audio;window.AudioContext=class extends C{constructor(...x){super(...x);__a.c.push(this)}};window.Audio=function(s){const e=new A(s);__a.t.push(e);return e}}`;
async function attach(reload) {
  let pid; for (let i = 0; i < 40 && !pid; i++) { try { pid = sh('pidof', ID).trim(); } catch { await wait(150); } }
  adb('forward', 'tcp:9333', 'localabstract:webview_devtools_remote_' + pid); let u; for (let i = 0; i < 60 && !u; i++) { try { u = (await (await fetch('http://127.0.0.1:9333/json')).json()).find(p => p.url.includes('appassets'))?.webSocketDebuggerUrl; } catch { /* hali ochilmadi */ } if (!u) await wait(150); }
  ws = new WebSocket(u); await new Promise((r, n) => { ws.onopen = r; ws.onerror = n; });
  ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id) { wait4.get(d.id)?.(d); wait4.delete(d.id); } else if (d.method === 'Runtime.exceptionThrown') errs.push(d.params.exceptionDetails.exception?.description ?? 'xato'); else if (d.method === 'Runtime.consoleAPICalled' && d.params.type === 'error') errs.push(JSON.stringify(d.params.args.map(a => a.value ?? a.description))); else if (d.method === 'Network.responseReceived' && d.params.response.status >= 400) errs.push(d.params.response.status + ' ' + d.params.response.url); else if (d.method === 'Network.loadingFailed' && !d.params.canceled) errs.push('yuklanmadi: ' + d.params.errorText + ' ' + d.params.type); };
  await cmd('Runtime.enable'); await cmd('Network.enable'); await cmd('Page.enable'); await cmd('Page.addScriptToEvaluateOnNewDocument', { source: SPY }); if (reload) await cmd('Page.reload');
}
const launch = () => sh('am', 'start', '-W', '-n', ACT), back = async () => { sh('input', 'keyevent', '4'); await wait(450); };
const tap = async q => { const p = await until(`(()=>{const e=document.querySelector(${JSON.stringify(q)});if(!e)return null;const r=e.getBoundingClientRect(),d=devicePixelRatio;return r.width?[(r.x+r.width/2)*d,(r.y+r.height/2)*d].map(Math.round):null})()`); sh('input', 'tap', ...p.map(String)); await wait(400); };
const has = q => js(`!!document.querySelector(${JSON.stringify(q)})`), front = () => /topResumedActivity=.*sinov/.test(sh('dumpsys', 'activity', 'activities')), snd = () => js(`({c:__a.c[0]?.state,t:__a.t.map(e=>({s:e.src.split('/').pop(),p:e.paused,at:+e.currentTime.toFixed(2),d:+(e.duration||0).toFixed(0),e:e.error?.message}))})`), disk = () => js(`(()=>{const s=JSON.parse(localStorage.getItem('qorgon_v1'));return{rev:s.rev,n:s.bs.length,oltin:Math.round(s.oltin),name:s.name,intro:s.intro}})()`);

try {
  adb('install', '-r', R + 'android/app/build/outputs/apk/debug/app-debug.apk'); sh('pm', 'clear', ID); launch(); await attach(true);
  await until(`!!document.querySelector('.dlg button')&&!document.querySelector('#load')`); ok('ochildi', true, await js(`({ekran:[innerWidth,innerHeight],dpr:devicePixelRatio,chrome:navigator.userAgent.match(/Chrome\\/(\\d+)/)[1]})`));
  await tap('.dlg button'); await back(); await back(); ok('orqaga: hikoya oldinga yuradi', !await has('.dlg')); await wait(1500);
  const s1 = await snd(); await wait(1000); const s2 = await snd(); ok('musiqa chalinmoqda', s2.c === 'running' && s2.t[0] && !s2.t[0].p && s2.t[0].at > s1.t[0].at, s2);
  await tap('#bBuild'); const a = await has('.pn'); await back(); ok('orqaga: oyna yopiladi', a && !await has('.pn') && front());
  await tap('#bBuild'); await tap('[data-a=place][data-v=bozor]'); shot('qurish'); await tap('[data-a=pok]'); await wait(600); await back(); const d1 = await disk(); ok('bozor qurildi', d1.n >= 26, d1);
  await tap('[data-a=set]'); await tap('#inm'); await wait(900); shot('klaviatura'); const kb = /mInputShown=true/.test(sh('dumpsys', 'input_method')); await js(`document.querySelector('#inm').select()`); sh('input', 'text', 'Temur'); await wait(300); const vis = await js(`(()=>{const r=document.querySelector('#inm').getBoundingClientRect(),v=visualViewport;return[Math.round(r.bottom),Math.round(v.offsetTop+v.height),innerHeight]})()`); ok('klaviatura chiqadi, maydon ko‘rinadi', kb && vis[0] <= vis[1], vis);
  if (kb) await back(); await back(); await wait(300); ok('ism yozildi', (await js(`document.querySelector('#nm').textContent`)).startsWith('Temur')); while (await has('.pn')) await back();
  // fonga o'tish
  await back(); const f1 = front(); shot('chiqish'); await wait(2600); /* skrinshot sekin bo'lishi mumkin, ikki bosish esa 2,5 s ichida bo'lsin */ sh('input keyevent 4; sleep 0.5; input keyevent 4'); await wait(900); ok('orqaga: ikki bosishda chiqadi', f1 && !front()); const h = await snd(), hid = await js('document.hidden'); ok('fonda jim', hid && h.c === 'suspended' && h.t.every(t => t.p), { hid, ...h });
  launch(); await wait(1200); const v = await snd(); ok('qaytganda ovoz tiklanadi', v.c === 'running' && v.t.some(t => !t.p), v);
  // butunlay yopib, qayta ochish
  const d2 = await disk(); sh('input', 'keyevent', '3'); await wait(1000); sh('am', 'force-stop', ID); ws.close(); launch(); await attach(true); await until(`!!document.querySelector('#bBuild')&&!document.querySelector('#load')`); const d3 = await disk(); ok('yopib ochilganda saqlangan', d3.rev >= d2.rev && d3.n === d2.n && d3.name === 'Temur' && !await has('.dlg'), d3);
  // jang: saqlangan holatga qo'shin beriladi
  await js(`(async()=>{const s=JSON.parse(localStorage.getItem('qorgon_v1'));s.army={dehqon:12};s.rev+=50;window.__s=JSON.stringify(s)})()`);
  const u = await cmd('Page.addScriptToEvaluateOnNewDocument', { source: `localStorage.setItem('qorgon_v1',${JSON.stringify(await js('__s'))})` }); await cmd('Page.reload'); await wait(500); await until(`!!document.querySelector('#bMap')&&!document.querySelector('#load')`); await cmd('Page.removeScriptToEvaluateOnNewDocument', { identifier: u.result.identifier });
  await tap('#bMap'); await wait(700); shot('xarita'); await tap('[data-a=city][data-v="0"]'); await tap('[data-a=war]'); await until(`!!document.querySelector('.dlg button')`); await tap('.dlg button'); await until(`!!document.querySelector('[data-a=flee]')`); await wait(900);
  await back(); await wait(900); ok('orqaga: boshlanmagan jangdan shaharga', await has('#bMap'));
  await tap('#bMap'); await tap('[data-a=city][data-v="0"]'); await tap('[data-a=war]'); await tap('.dlg button'); await until(`!!document.querySelector('[data-a=flee]')`); await wait(900);
  const [W, H] = await js('[innerWidth*devicePixelRatio,innerHeight*devicePixelRatio]'); for (const [x, y] of [[.3, .5], [.35, .6], [.7, .5], [.65, .35], [.4, .7], [.28, .4]]) sh('input', 'tap', String(Math.round(W * x)), String(Math.round(H * y))); await wait(1200);
  const fps = await js(`new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;const q=performance.now()-t;q>3000?r(Math.round(n/q*1000)):requestAnimationFrame(f)};f()})`); shot('jang'); const w1 = await snd(); ok('jang musiqasi', w1.t.some(t => t.s === 'm_jang.mp3' && !t.p && t.at > 1), { fps, ...w1 });
  await back(); ok('orqaga: jang uzilmaydi', await has('[data-a=flee]') && await has('.tst'), await js(`document.querySelector('.tst')?.textContent??''`)); await tap('[data-a=flee]'); await until(`!!document.querySelector('.pn')`, 8000); shot('natija'); await back(); await wait(900); ok('orqaga: natijadan shaharga', await has('#bMap'));
  await js(`(()=>{const e=__a.t.find(e=>/m_jang/.test(e.src));e.currentTime=0})()`); await wait(300); ok('kuy boshiga qaytadi', (await snd()).t.find(t => /m_jang/.test(t.s)).at < 1, await js(`(()=>{const e=__a.t.find(e=>/m_jang/.test(e.src));return e.seekable.length?e.seekable.end(0):0})()`));
  ok('xatosiz', !errs.length, errs.slice(0, 6));
} catch (e) { bad++; console.log('XATO', e.message, errs.slice(0, 6)); shot('xato'); }
ws?.close(); try { adb('forward', '--remove', 'tcp:9333'); } catch { /* yo'q */ } console.log(bad ? `${bad} ta xato` : 'Hammasi joyida'); process.exit(bad ? 1 : 0);
