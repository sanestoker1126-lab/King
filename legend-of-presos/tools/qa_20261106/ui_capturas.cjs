// QA: capturas de las pantallas principales de la interfaz (tema). Uso: node ui_capturas.cjs <url_base> <dir_salida> [ancho alto]
// Capturas de las pantallas principales de la interfaz. Uso: node shots.cjs <url_base> <dir_salida> [w h]
const { chromium } = require('playwright');
(async () => {
  const [base, out, W = '1280', H = '720'] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: +W, height: +H } }); const logs = [];
  p.on('console', m => { const t = m.text(); if (!/GL Driver|GPU stall|\(404\) was received/.test(t)) logs.push(`[${m.type()}] ${t}`); });
  p.on('pageerror', e => logs.push('[pageerror] ' + e.message));
  await p.goto(base + '/game.html'); await p.waitForFunction(() => window.__READY === true, { timeout: 30000 });
  const shot = async (n, wait = 700) => { await p.waitForTimeout(wait); await p.screenshot({ path: `${out}/${n}.png` }); };
  await shot('01_splash');
  const fe = () => p.evaluate(f => { const F = window.__PGGAME.fe; return eval(f); }, '');
  await p.evaluate(() => { const F = window.__PGGAME.fe; F._started = true; F._menu(); }); await shot('02_menu');
  await p.evaluate(() => { const F = window.__PGGAME.fe; F.sel.mode = 'versus'; F.select(); }); await shot('03_select', 1200);
  await p.evaluate(() => { const G = window.__PGGAME, s = G.fe.sel; s.mode = 'versus'; s.p1 = 'tobi'; s.p2 = 'garravas'; s.stage = 6; s.difficulty = 2; G.fe.vs(); }); await shot('04_vs', 900);
  await p.waitForFunction(() => { const G = window.__PGGAME; return G.match && G.match.phase === 'fight'; }, { timeout: 30000 }).catch(() => {});
  await shot('05_hud', 1500);
  await p.evaluate(() => { const G = window.__PGGAME; G.fe.pause && G.fe.pause(); }); await shot('06_pause', 600);
  await p.evaluate(() => { const F = window.__PGGAME.fe; F.options('menu'); }); await shot('07_options', 600);
  await p.evaluate(() => { const F = window.__PGGAME.fe; F.results({ winner: 0, winnerName: 'Tobi', wins: [2, 1], names: ['Tobi', 'Garravas'], ids: ['tobi', 'garravas'], stats: null, modeName: 'Versus' }); }); await shot('08_results', 800);
  console.log(logs.join('\n') || '(consola limpia)'); await b.close();
})().catch(e => { console.error('FAIL', e); process.exit(1); });
