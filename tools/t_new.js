async (page) => {
  const br = await page.context().browser().browserType().launch({ headless: true, channel: 'chrome', args: ['--enable-gpu', '--use-angle=d3d11', '--ignore-gpu-blocklist'] });
  const D = 'D:/Claude code/Total Conquere/tools/', errs = [], out = {}, c = await br.newContext({ viewport: { width: 1440, height: 810 } }), p = await c.newPage(); p.on('pageerror', e => errs.push(String(e).slice(0, 300))); p.on('console', m => { if (m.type() !== 'log' && m.type() !== 'debug' && m.type() !== 'info') errs.push(m.text().slice(0, 200)); });
  const shot = n => p.screenshot({ path: D + 'out/' + n + '.jpg', type: 'jpeg', quality: 82 });
  await p.goto('http://localhost:5180/'); await p.waitForFunction(() => window.G, null, { timeout: 25000 }); await p.waitForTimeout(900); await shot('n0'); await p.addScriptTag({ path: D + 'seed.js' }); await p.waitForTimeout(300); await p.evaluate(() => seedMid()); await p.waitForTimeout(1800); await shot('n1');
  await p.evaluate(() => { const o = G.S.bs.find(b => b.id === 'otov'); G.w.look(o.x + 3, o.y + 1, 1.9); }); await p.waitForTimeout(600); await shot('n2');
  await p.evaluate(() => G.ui.act('ilm', '')); await p.waitForTimeout(700); await shot('n3'); await br.close(); out.errs = errs; return out;
}
