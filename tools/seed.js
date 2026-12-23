// sinov uchun o'rta o'yin holati (faqat dev rejimida, brauzer konsolida)
window.seedMid = async () => {
  for (let i = 0; i < 4; i++) { document.querySelector('.dlg button')?.click(); await new Promise(r => setTimeout(r, 60)); }
  const s = G.S, t = Date.now() / 1000; s.intro = true; s.oltin = 90000; s.don = 90000; s.lal = 900; s.quest = 17; s.bs = s.bs.filter(b => ['ark', 'dala', 'usta'].includes(b.id)); s.bs[0].l = 5; s.bs[1].l = 5; s.bs[2].l = 4;
  const add = (id, x, y, l) => s.bs.push({ i: s.uid++, id, l, x, y, t: t - 900 });
  [['madrasa', 11, 17, 5], ['bozor', 23, 23, 5], ['bozor', 19, 24, 3], ['dala', 27, 18, 3], ['dala', 27, 22, 5], ['ombor', 23, 13, 5], ['xazina', 18, 12, 5], ['sarboz', 12, 23, 5], ['otov', 12, 27, 5], ['otov', 17, 28, 3], ['burj', 15, 14, 5], ['burj', 24, 27, 5], ['top', 27, 14, 5], ['top', 9, 22, 3], ['manjaniq', 12, 12, 5], ['hovuz', 22, 9, 1], ['chinor', 28, 9, 1], ['burj', 28, 27, 3]].forEach(a => add(...a));
  for (let i = 7; i <= 32; i++) { add('devor', i, 7, 5); add('devor', i, 32, 5); if (i > 7 && i < 32) { add('devor', 7, i, 5); add('devor', 32, i, 5); } }
  s.army = { dehqon: 6, nayza: 10, kamon: 40, sipoh: 12, pahlavon: 9, arava: 3, otliq: 6, tabib: 4 }; s.ul = { kamon: 4, sipoh: 3, pahlavon: 4, otliq: 3 }; ['nurota', 'gijduvon', 'buxoro', 'qorakol', 'xiva', 'urganch', 'qarshi'].forEach((k, i) => s.won[k] = i % 3 + 1); s.tax = t - 900; s.raidAt = t - 1;
  return G.city.show().then(() => G.ui.cityHud());
};
