import { Sim } from '../src/sim.ts'; import { level } from '../src/levels.ts'; import { U, CITIES, type UId } from '../src/data.ts';
// har bosqichda kutilgan qo'shin hajmi, askar darajasi va tarkib
const E: [number, number, [UId, number][]][] = [
  [20, 1, [['dehqon', 12], ['nayza', 8]]], [26, 1, [['dehqon', 8], ['nayza', 18]]], [40, 1, [['nayza', 14], ['kamon', 12], ['sipoh', 7]]], [52, 1, [['kamon', 18], ['sipoh', 14], ['nayza', 6]]],
  [60, 2, [['pahlavon', 4], ['kamon', 20], ['sipoh', 6], ['arava', 2]]], [68, 2, [['pahlavon', 5], ['kamon', 22], ['sipoh', 7], ['arava', 1]]], [80, 2, [['pahlavon', 6], ['kamon', 26], ['sipoh', 8], ['arava', 2]]], [100, 3, [['pahlavon', 8], ['kamon', 30], ['sipoh', 7], ['arava', 2]]],
  [110, 3, [['pahlavon', 9], ['kamon', 30], ['otliq', 4], ['arava', 2], ['sipoh', 6]]], [126, 3, [['pahlavon', 10], ['kamon', 34], ['otliq', 5], ['arava', 2], ['sipoh', 5], ['tabib', 1]]], [140, 4, [['pahlavon', 11], ['kamon', 36], ['otliq', 5], ['arava', 2], ['tabib', 3], ['sipoh', 5]]],
  [156, 4, [['pahlavon', 13], ['kamon', 40], ['otliq', 5], ['arava', 2], ['tabib', 4], ['sipoh', 3]]], [190, 5, [['pahlavon', 16], ['kamon', 46], ['otliq', 8], ['arava', 2], ['tabib', 4], ['sipoh', 4]]], [220, 5, [['pahlavon', 18], ['kamon', 60], ['otliq', 8], ['arava', 2], ['tabib', 5], ['sipoh', 5]]]];
for (let i = 0; i < CITIES.length; i++) {
  const L = level(i), out: string[] = []; const t0 = performance.now();
  for (const k of [.6, 1]) {
    const s = new Sim(L.bs, 7); L.guard.forEach(g => s.spawn(g.id, g.l, 1, g.x, g.y)); const [cap, lv, mix] = E[i]; const q: UId[] = []; const order: UId[] = ['pahlavon', 'arava', 'sipoh', 'nayza', 'dehqon', 'tabib', 'kamon', 'otliq'];
    for (const o of order) for (const [u, n] of mix) if (u === o) for (let j = 0; j < Math.round(n * k); j++) q.push(u); let t = 0, idx = 0;
    while (t < 180) { while (idx < q.length && t > idx * .16) { const a = (idx * 7 % 20) / 20 * 12 - 6; s.spawn(q[idx], lv, 0, 20 + a, 40.5); idx++; } s.step(1 / 20); s.ev.length = 0; t += 1 / 20; if (idx >= q.length && !s.alive(0) || s.pct >= 100) break; }
    out.push(`${k * 100}%: ${s.stars}* ${s.pct}% t=${t.toFixed(0)} left=${s.us.filter(u => !u.dead && u.team === 0).length}/${q.length}`);
  }
  console.log(i + 1, CITIES[i].name.padEnd(15), 'binolar', L.bs.filter(b => b.id !== 'devor').length, 'devor', L.bs.filter(b => b.id === 'devor').length, '|', out.join(' | '), Math.round(performance.now() - t0) + 'ms');
}
