async (page) => {
  const br = await page.context().browser().browserType().launch({ headless: true, channel: 'chrome', args: ['--enable-gpu', '--use-angle=d3d11', '--ignore-gpu-blocklist'] });
  const D = 'D:/Claude code/Total Conquere/tools/', errs = [], out = {}, c = await br.newContext({ viewport: { width: 1280, height: 720 } });
  const seed = async (p) => { await p.goto('http://localhost:5180/'); await p.waitForFunction(() => window.G, null, { timeout: 25000 }); await p.addScriptTag({ path: D + 'seed.js' }); await p.waitForTimeout(300); await p.evaluate(() => seedMid()); await p.waitForTimeout(700); };
  const shot = (p, n) => p.screenshot({ path: D + 'out/' + n + '.jpg', type: 'jpeg', quality: 75 }), A = (p, a, v) => p.locator(`[data-a="${a}"]` + (v !== undefined ? `[data-v="${v}"]` : '')).first().click({ timeout: 4000 });
  const at = (p, x, y) => p.evaluate(([x, y]) => G.w.toScreen(x, y), [x, y]);
  const run = async (nm, vp, touch) => {
    const c = await br.newContext({ viewport: vp, hasTouch: touch, isMobile: touch }), p = await c.newPage(), o = out[nm] = {}; p.on('pageerror', e => errs.length < 6 && errs.push(nm + String(e.stack).slice(0, 400))); await seed(p);
    const pos = () => p.evaluate(() => { const b = G.S.bs.find(b => b.id === 'hovuz'), v = G.city.views.get(b.i); return [b.x, b.y, v.c.alpha].join(); });
    const cam = () => p.evaluate(() => [G.w.cx, G.w.cy].map(Math.round).join());
    const foc = () => p.evaluate(() => { const b = G.S.bs.find(b => b.id === 'hovuz'); G.w.vx = G.w.vy = 0; G.w.look(b.x + 1, b.y + 1, 1); });
    const drag = async (dx, dy) => { const [x, y] = (await pos()).split(',').map(Number), s = await at(p, x + 1, y + 1), e = await at(p, x + 1 + dx, y + 1 + dy); await p.mouse.move(s.x, s.y); await p.mouse.down(); await p.mouse.move((s.x + e.x) / 2, (s.y + e.y) / 2, { steps: 4 }); await p.mouse.move(e.x, e.y, { steps: 4 }); await p.mouse.up(); await p.waitForTimeout(150); };
    const tap = async (x, y) => { const s = await at(p, x, y); await p.mouse.click(s.x, s.y); await p.waitForTimeout(150); };
    const bar = () => p.evaluate(() => [...document.querySelectorAll('.sel [data-a]')].map(e => e.dataset.a).join());
    try {
      await foc(); const b0 = await pos(), [x, y] = b0.split(',').map(Number); await tap(x + 1, y + 1); o.tanlash = await bar(); await shot(p, 'ko_' + nm + '_1');
      const c0 = await cam(); await drag(2, -2); o.sudrash = { surilmadi: b0 === await pos(), kamera: c0 !== await cam() };
      await foc(); await A(p, 'move'); o.panel = await bar(); await drag(3, -4); await shot(p, 'ko_' + nm + '_2'); await A(p, 'mno'); o.bekor = b0 === await pos() && await bar();
      await foc(); await A(p, 'move'); await p.keyboard.press('Escape'); o.esc = await p.evaluate(() => !G.city.mv && !!G.city.sel);
      const f = await p.evaluate(() => { const b = G.S.bs.find(b => b.id === 'hovuz'), n = 3; const ok = (x, y) => { G.city.sel = b; G.city.mv = { b, ox: 0, oy: 0, x: b.x, y: b.y, ok: true }; G.city.moveTo(x, y); const r = G.city.mv.ok; G.city.endMove(false); return r; }; let best = null, bd = 99; for (let x = 0; x < 40; x++) for (let y = 0; y < 40; y++) { const d = Math.hypot(x - b.x, y - b.y); if (d > 3 && d < bd && ok(x, y)) { bd = d; best = [x, y]; } } return best; });
      await foc(); await A(p, 'move'); const ark = await p.evaluate(() => { const b = G.S.bs.find(b => b.id === 'ark'); return [b.x, b.y]; }); await p.evaluate(a => G.city.moveTo(a[0], a[1]), ark); await A(p, 'mok'); o.band = await p.evaluate(() => !!G.city.mv && !G.city.mv.ok);
      const n = await p.evaluate(() => G.city.views.get(G.city.mv.b.i).n || 2); await tap(f[0] + n / 2, f[1] + n / 2); await A(p, 'mok'); await p.waitForTimeout(200); o.kochdi = [b0, f.join(), await pos(), await bar()];
      o.saqlandi = await p.evaluate(() => { const q = JSON.parse(localStorage.qorgon_v1).bs.find(b => b.id === 'hovuz'); return q.x + ',' + q.y; });
    } catch (e) { o.XATO = String(e).slice(0, 300); } await c.close();
  };
  await run('komp', { width: 1280, height: 720 }, false); await run('tel', { width: 390, height: 844 }, true); await run('yon', { width: 844, height: 390 }, true); await br.close(); return { out, errs };
}
