// QA: capturas de Comandos, capítulo de historia (borrador), Torneo y Equipos. Uso: node ui_capturas_2.cjs <url_base> <dir_salida>
const { chromium } = require('playwright');
(async () => {
  const [base, out] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 } }); const logs = [];
  p.on('console', m => { const t = m.text(); if (!/GL Driver|GPU stall|\(404\) was received/.test(t)) logs.push(`[${m.type()}] ${t}`); });
  p.on('pageerror', e => logs.push('[pageerror] ' + e.message));
  await p.goto(base + '/game.html?story=draft'); await p.waitForFunction(() => window.__READY === true, { timeout: 30000 });
  const shot = async (n, w = 700) => { await p.waitForTimeout(w); await p.screenshot({ path: `${out}/${n}.png` }); };
  await p.evaluate(() => { const F = window.__PGGAME.fe; F._started = true; F.commands('brome', () => F._menu()); }); await shot('09_comandos');
  await p.evaluate(() => { const F = window.__PGGAME.fe; F.storyBeat({ tag: 'HISTORIA // CAPÍTULO 1 DE 6 — PENDIENTE', title: '[Falta el texto]', sub: 'Aquí va la historia.', bg: 'assets/stages/puente_grande_exterior.webp' }, () => {}); }); await shot('10_historia', 1200);
  await p.evaluate(() => { const F = window.__PGGAME.fe; F.tournamentSetup(); }); await shot('11_torneo');
  await p.evaluate(() => { const F = window.__PGGAME.fe; F.sel.mode = 'team'; F.teamSelect(); }); await shot('12_equipos', 1200);
  console.log(logs.join('\n') || '(consola limpia)'); await b.close();
})().catch(e => { console.error('FAIL', e); process.exit(1); });
