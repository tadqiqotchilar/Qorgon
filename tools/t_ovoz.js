async (page) => {
  // ovoz sinovi: yuklanish, kuy almashishi, fon tovushlari va balandlik (dev server 5180 da ishlab turishi kerak)
  const br = await page.context().browser().browserType().launch({ headless: true, channel: 'chrome', args: ['--enable-gpu', '--use-angle=d3d11', '--ignore-gpu-blocklist'] }); const errs = [], bad = [], out = {};
  try {
    const p = await (await br.newContext({ viewport: { width: 1280, height: 720 } })).newPage(); p.on('pageerror', e => errs.push(String(e.stack).slice(0, 300))); p.on('console', m => m.type() === 'error' && errs.push(m.text())); p.on('response', r => r.status() >= 400 && bad.push(r.url()));
    await p.goto('http://localhost:5180/'); await p.waitForFunction(() => window.G, null, { timeout: 25000 }); await p.addScriptTag({ path: 'D:/Claude code/Total Conquere/tools/seed.js' }); await p.waitForTimeout(400); await p.locator('.dlg button').click({ force: true }); await p.evaluate(() => seedMid());
    await p.waitForFunction(() => G.audioInfo().buf >= 77, null, { timeout: 15000 }).catch(() => { });
    await p.evaluate(() => { const a = G.tap(), d = new Float32Array(a.fftSize); window.M = async s => { let pk = 0, e = 0, n = 0, vo = 0, over = 0; const t = performance.now(); while (performance.now() - t < s * 1000) { a.getFloatTimeDomainData(d); let q = 0; for (const x of d) { q += x * x; if (Math.abs(x) > pk) pk = Math.abs(x); if (Math.abs(x) > 1) over++; } e += q / d.length; n++; vo = Math.max(vo, G.audioInfo().voices); await new Promise(r => setTimeout(r, 120)); } return { rms: +(10 * Math.log10(e / n + 1e-9)).toFixed(1), pk: +pk.toFixed(2), over: +(over / n / d.length * 100).toFixed(3) + '%', vo, ...G.audioInfo() }; }; });
    out.shahar = await p.evaluate(() => M(5));
    out.qurilish = await p.evaluate(async () => { const b = G.S.bs.find(x => x.id === 'bozor'), t = Date.now() / 1000; b.up = t + 60; b.ups = 60; return M(4); });
    await p.evaluate(() => { G.S.bs.forEach(b => delete b.up); G.ui.toBattle(7, false); }); await p.waitForFunction(() => G.battle.sim?.bs.length && G.battle.act, null, { timeout: 15000 }); await p.waitForTimeout(1500);
    await p.evaluate(() => { const B = G.battle; for (const u of ['otliq', 'nayza', 'sipoh', 'pahlavon', 'kamon', 'dehqon']) for (let i = 0; i < (G.S.army[u] ?? 0); i++) { B.sent[u] = (B.sent[u] ?? 0) + 1; B.hand[u]--; B.sim.spawn(u, G.S.ul[u] ?? 1, 0, -2, 12 + i % 14); } B.pick = 'dehqon'; B.hand.dehqon = 1; B.canDrop = () => true; B.drop(200, 360); });
    out.boshi = await p.evaluate(() => M(4)); out.jang = await p.evaluate(() => M(8)); await p.screenshot({ path: 'D:/Claude code/Total Conquere/tools/out/ov_jang.jpg', type: 'jpeg', quality: 70 });
    await p.evaluate(() => G.battle.finish()); out.natija = await p.evaluate(() => M(4)); await p.locator('.pn button').last().click({ force: true, timeout: 5000 }).catch(e => errs.push('tugma: ' + e.message.slice(0, 80))); await p.waitForTimeout(3500); out.qaytish = await p.evaluate(() => M(2));
    out.ochiq = await p.evaluate(async () => { G.S.mus = false; document.querySelector('[data-a=set]')?.click(); await new Promise(r => setTimeout(r, 300)); document.querySelector('[data-a=mus]')?.click(); await new Promise(r => setTimeout(r, 300)); const a = G.audioInfo().paused; document.querySelector('[data-a=mus]')?.click(); await new Promise(r => setTimeout(r, 300)); return { yoniq_paused: a, ochiq_paused: G.audioInfo().paused, mus: G.S.mus }; });
  } catch (e) { errs.push('SINOV: ' + e.message.slice(0, 300)); } finally { await br.close(); }
  return { out, errs, bad };
}
