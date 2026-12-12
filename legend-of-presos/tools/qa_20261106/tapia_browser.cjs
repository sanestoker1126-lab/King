// Navegador real (Chromium + game.html): La Tapia (id calavera) con el arte de la entrega Aabbc.zip (2026-12-12),
// tools/integrar_tapia_20261212.py.
//  - Los 8 golpes que cambiaron de dibujo, cada uno con su COMANDO real; captura en su cuadro de impacto (activeIdx[0]).
//    Panteón Final es oculto: solo sale en MAX (la prueba pone MAX a mano).
//  - Golpes que siguen con el arte de antes (patada, proyectil, barrida) y caminar, recibir golpe y victoria.
//  - Que la hoja nueva calavera_aabbc_hd.png se descargue (HTTP 200).
// Mide el daño real de cada golpe sobre el rival (0 = no conectó) y junta la consola (filtra ruido de GPU, sw.js y 404).
// Uso: node tapia_browser.cjs http://127.0.0.1:8000 <prefijo_capturas>
const { chromium } = require('playwright');
(async () => {
  const [base, out] = process.argv.slice(2);
  const CID = 'calavera';
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 960, height: 540 }, deviceScaleFactor: 1 });
  const logs = [], hojas = {};
  page.on('console', m => { const t = m.text(); if (!/GL Driver|GPU stall|sw\.js|\(?404\)? was received/.test(t)) logs.push(`[${m.type()}] ${t}`); });
  page.on('pageerror', e => logs.push('[pageerror] ' + e.message));
  page.on('requestfailed', r => { if (!/sw\.js/.test(r.url())) logs.push('[requestfailed] ' + r.url()); });
  page.on('response', r => { if (/calavera_/.test(r.url()) && /\.png/.test(r.url())) hojas[r.url().replace(/^.*\//, '')] = r.status();
    if (r.status() >= 400 && !/sw\.js/.test(r.url())) logs.push('[http ' + r.status() + '] ' + r.url()); });
  await page.goto(base + '/game.html');
  await page.waitForFunction(() => window.__READY === true, { timeout: 30000 });
  async function start(p1, p2, stage) {
    await page.evaluate(([a, b, s]) => { const G = window.__PGGAME, S = G.fe.sel; S.mode = 'versus'; S.p1 = a; S.p2 = b; S.stage = s; S.difficulty = 1; G.fe._startMatch(); }, [p1, p2, stage]);
    await page.waitForFunction(() => { const G = window.__PGGAME; return G.match && G.render && G.match.phase === 'fight'; }, { timeout: 30000 });
    await page.evaluate(() => { const G = window.__PGGAME; G.__q = []; const orig = G.p1ctl.snapshot.bind(G.p1ctl);
      G.p1ctl.snapshot = function () { const s = orig(); const n = G.__q.shift(); return n ? Object.assign(s, n) : s; };
      if (!window.__wrapped) { window.__wrapped = true; const st = window.PGSim.step;
        window.PGSim.step = function (m, d, i) { const G2 = window.__PGGAME; if (G2.__hold) return; st(m, d, i);
          if (G2.__stopAt && G2.__stopAt(m, d)) { G2.__hold = true; G2.__stopAt = null; } }; } });
  }
  const q = seq => page.evaluate(s => { window.__PGGAME.__q.push(...s); }, seq);
  const wait = (fn, arg, ms = 8000) => page.waitForFunction(fn, arg, { timeout: ms }).then(() => true).catch(() => false);
  const shot = name => page.screenshot({ path: `${out}_${name}.png` });
  const reset = (dx, max) => page.evaluate(([d, mx]) => { const G = window.__PGGAME, [f, o] = G.match.fighters;
    f.x = 380; o.x = 380 + d; o.hp = o.maxHp; f.hp = f.maxHp; o.stun = 0; f.meter = f.maxMeter; G.match.projectiles.length = 0;
    if (mx) { f.maxMode = true; f.maxT = 900; } }, [dx, !!max]);
  const idle = () => wait(() => { const [f, o] = window.__PGGAME.match.fighters;
    return (f.state === 'IDLE' || f.state === 'MAXACT') && o.state === 'IDLE' && f.grounded && o.grounded && !window.__PGGAME.match.projectiles.length; }, null, 9000);
  async function at(clip, idx, name) {   // detiene la simulación cuando P1 muestra el índice idx del clip, captura y suelta
    await page.evaluate(([c, t]) => { const G = window.__PGGAME; G.__stopAt = (m, d) => { const f = m.fighters[0];
      return f.clip === c && window.PGSim.clipFrameIndex(d[0].clips[f.clip], f.clipTime) >= t; }; }, [clip, idx]);
    const ok = await wait(() => window.__PGGAME.__hold === true, null, 6000);
    if (ok) { await page.waitForTimeout(150); await shot(name); }
    await page.evaluate(() => { const G = window.__PGGAME; G.__stopAt = null; G.__hold = false; });
    return ok;
  }
  const hpLost = () => page.evaluate(() => { const o = window.__PGGAME.match.fighters[1]; return o.maxHp - o.hp; });
  const qcf = (b) => [{ down: true }, { down: true, x: 1 }, Object.assign({ x: 1 }, b)];
  const qcb = (b) => [{ down: true }, { down: true, x: -1 }, Object.assign({ x: -1 }, b)];
  const dp = (b) => [{ x: 1 }, {}, { down: true }, Object.assign({ down: true, x: 1 }, b)];
  const qcf2 = (b) => [{ down: true }, { down: true, x: 1 }, { x: 1 }, { down: true }, { down: true, x: 1 }, Object.assign({ x: 1 }, b)];
  const salto = (b) => [{ upPress: true, x: 1 }, { x: 1 }, { x: 1 }, { x: 1 }, { x: 1 }, { x: 1 }, Object.assign({ x: 1 }, b)];
  const res = { nuevos: {}, viejos: {} }; const D = 70;
  await start(CID, 'tobi', 5);
  const defs = await page.evaluate(() => JSON.parse(JSON.stringify({ moves: window.__PGGAME.defs[0].moves })));
  const nuevos = [
    ['punch', [{ punchPress: true }], D], ['heavy_punch', [{ x: 1, punchPress: true }], D],
    ['j_punch', salto({ punchPress: true }), D], ['j_kick', salto({ kickPress: true }), D],
    ['uppercut', dp({ punchPress: true }), 45], ['anima_roja', qcb({ punchPress: true }), D],
    ['super', qcf2({ punchPress: true }), D], ['panteon_final', qcf2({ kickPress: true }), D, true],
  ];
  const viejos = [['kick', [{ kickPress: true }], D], ['fireball', qcf({ punchPress: true }), 200], ['seismic', qcb({ kickPress: true }), D]];
  for (const [lista, dest] of [[nuevos, res.nuevos], [viejos, res.viejos]]) {
    for (const [nm, seq, dist, max] of lista) {
      const mv = defs.moves[nm];
      if (!mv) { dest[nm] = 'NO EXISTE'; continue; }
      await idle(); await reset(dist, max); await q(seq);
      const sale = await at(mv.clip, mv.activeIdx[0], `${CID}_${nm}`);
      await idle(); await page.waitForTimeout(400);
      dest[nm] = `${mv.clip}: ${sale ? 'sale' : 'NO SALE'} / daño ${await hpLost()}`;
    }
  }
  await idle(); await reset(300); await q(Array(40).fill({ x: 1 }));
  res.camina = await at('walk', 1, `${CID}_camina`);
  await start('tobi', CID, 5);   // recibe un golpe (arte viejo)
  await page.evaluate(() => { const [f, o] = window.__PGGAME.match.fighters; f.x = 420; o.x = 480; });
  await q([{ punchPress: true }]);
  res.recibe = await wait(() => window.__PGGAME.match.fighters[1].state === 'HITSTUN'); await shot(`${CID}_recibe`);
  await start(CID, 'tobi', 5);   // gana (arte viejo)
  await page.evaluate(() => { const [f, o] = window.__PGGAME.match.fighters; f.x = 420; o.x = 470; o.hp = 1; });
  await q([{ punchPress: true }]);
  res.gana = await wait(() => window.__PGGAME.match.fighters[0].state === 'WIN', null, 9000);
  await page.waitForTimeout(900); await shot(`${CID}_victoria`); res.ganaClip = await page.evaluate(() => window.__PGGAME.match.fighters[0].clip);
  res.hojas = hojas;
  console.log(JSON.stringify(res, null, 1));
  console.log(logs.join('\n') || '(consola limpia)');
  await browser.close();
})().catch(e => { console.error('FAIL', e); process.exit(1); });
