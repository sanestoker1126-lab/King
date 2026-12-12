// Navegador real (Chromium + game.html): entrega 2026-12-11.
//  - Personaje nuevo (personaje_maestro): cada golpe con su COMANDO real; captura en el cuadro de impacto (activeIdx[0]),
//    la bola en vuelo, la súper (cinemática), el agarre, el golpe recibido, mareo, K.O. (ko_fall) y victoria.
//  - Semillas: mareo, K.O. (ko_fall) y victoria (victory_pose) con las poses nuevas.
// Mide daño real de cada golpe sobre el rival (0 = no conectó) y junta la consola (filtra ruido de GPU, sw.js y 404).
// Uso: node maestro_browser.cjs http://127.0.0.1:8000 <prefijo_capturas>
const { chromium } = require('playwright');
(async () => {
  const [base, out] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 960, height: 540 }, deviceScaleFactor: 1 });
  const logs = [];
  page.on('console', m => { const t = m.text(); if (!/GL Driver|GPU stall|sw\.js|\(?404\)? was received/.test(t)) logs.push(`[${m.type()}] ${t}`); });
  page.on('pageerror', e => logs.push('[pageerror] ' + e.message));
  page.on('requestfailed', r => { if (!/sw\.js/.test(r.url())) logs.push('[requestfailed] ' + r.url()); });
  page.on('response', r => { if (r.status() >= 400 && !/sw\.js/.test(r.url())) logs.push('[http ' + r.status() + '] ' + r.url()); });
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
  const res = {};
  const reset = (dx) => page.evaluate(d => { const G = window.__PGGAME, [f, o] = G.match.fighters;
    f.x = 380; o.x = 380 + d; o.hp = o.maxHp; f.hp = f.maxHp; o.stun = 0; f.meter = f.maxMeter; G.match.projectiles.length = 0; }, dx);
  const idle = () => wait(() => { const [f, o] = window.__PGGAME.match.fighters;
    return f.state === 'IDLE' && o.state === 'IDLE' && f.grounded && o.grounded && !window.__PGGAME.match.projectiles.length; }, null, 9000);
  // detiene la simulación cuando P1 llega al índice idx del clip (cuadro del arte), captura y suelta
  async function at(clip, idx, name) {
    await page.evaluate(([c, t]) => { const G = window.__PGGAME; G.__stopAt = (m, d) => { const f = m.fighters[0];
      return f.clip === c && window.PGSim.clipFrameIndex(d[0].clips[f.clip], f.clipTime) >= t; }; }, [clip, idx]);
    const ok = await wait(() => window.__PGGAME.__hold === true, null, 6000);
    if (ok) { await page.waitForTimeout(150); await shot(name); }
    await page.evaluate(() => { const G = window.__PGGAME; G.__stopAt = null; G.__hold = false; });
    return ok;
  }
  const hpLost = () => page.evaluate(() => { const o = window.__PGGAME.match.fighters[1]; return o.maxHp - o.hp; });

  // ---- 1. personaje_maestro: golpes con su comando real (P1 a la izquierda: adelante = x:+1)
  await start('personaje_maestro', 'tobi', 5);
  const D = 70;
  const golpes = [
    ['punch', 'atk_lp', [{ punchPress: true }]],
    ['kick', 'atk_lk', [{ kickPress: true }]],
    ['heavy_punch', 'atk_hp', [{ x: 1, punchPress: true }]],
    ['heavy_kick', 'atk_hk', [{ x: 1, kickPress: true }]],
    ['barrida', 'atk_sweep', [{ down: true }, { down: true, x: -1 }, { x: -1, kickPress: true }]],
    ['gancho_energia', 'atk_upper', [{ x: 1 }, {}, { down: true }, { down: true, x: 1, punchPress: true }]],
    ['embestida_energia', 'atk_rush', [{ down: true }, { down: true, x: 1 }, { x: 1, kickPress: true }]],
  ];
  const defs = await page.evaluate(() => JSON.parse(JSON.stringify(window.__PGGAME.defs[0].moves)));
  for (const [mv, clip, seq] of golpes) {
    await idle(); await reset(D);
    const a0 = defs[mv].activeIdx[0];
    await q(seq);
    res[mv + '_sale'] = await at(clip, a0, 'maestro_' + mv);
    await idle(); res[mv + '_danio'] = await hpLost();
  }
  // patada aérea: salto hacia adelante y patada en el aire
  await idle(); await reset(D);
  await q([{ upPress: true, x: 1 }, { x: 1 }, { x: 1 }, { x: 1 }, { x: 1 }, { x: 1 }, { x: 1, kickPress: true }]);
  res.j_kick_sale = await at('atk_jk', defs.j_kick.activeIdx[0], 'maestro_j_kick');
  await idle(); res.j_kick_danio = await hpLost();
  // bola: cuadro de salida y la bola en vuelo (rival lejos)
  await idle(); await reset(260);
  await q([{ down: true }, { down: true, x: 1 }, { x: 1, punchPress: true }]);
  res.bola_sale = await at('atk_proj', defs.bola_energia.spawnFrame, 'maestro_bola_salida');
  await page.evaluate(() => { const G = window.__PGGAME; G.__stopAt = m => m.projectiles.length && m.projectiles[0].life0 - m.projectiles[0].life >= 5; });
  res.bola_vuela = await wait(() => window.__PGGAME.__hold === true, null, 6000);
  if (res.bola_vuela) { await page.waitForTimeout(150); await shot('maestro_bola_vuelo'); }
  await page.evaluate(() => { const G = window.__PGGAME; G.__stopAt = null; G.__hold = false; });
  await idle(); res.bola_danio = await hpLost();
  // súper: medidor lleno, qcf×2+P, captura en el impacto (con la cinemática)
  await idle(); await reset(D);
  await q([{ down: true }, { down: true, x: 1 }, { x: 1 }, { down: true }, { down: true, x: 1 }, { x: 1, punchPress: true }]);
  res.super_sale = await at('atk_super', defs.super_energia.activeIdx[0], 'maestro_super');
  await idle(); res.super_danio = await hpLost();
  // agarre: Guardia+Puño en corto
  await idle(); await reset(55);
  await q([{ block: true, punchPress: true }]);
  res.agarre_sale = await at('front_grab', 3, 'maestro_agarre');
  await idle(); res.agarre_danio = await hpLost();
  // caminar y correr (capturas de pose; P1 avanza)
  await idle(); await reset(300);
  await q(Array(40).fill({ x: 1 }));
  res.camina = await at('walk', 3, 'maestro_camina');

  // ---- 2. personaje_maestro recibe: golpe, mareo, K.O. y victoria de Tobi
  await start('tobi', 'personaje_maestro', 5);
  await page.evaluate(() => { const [f, o] = window.__PGGAME.match.fighters; f.x = 420; o.x = 480; });
  await q([{ punchPress: true }]);
  res.maestroRecibe = await wait(() => { const o = window.__PGGAME.match.fighters[1]; return o.state === 'HITSTUN'; });
  await shot('maestro_recibe');
  await idle();
  await page.evaluate(() => { const [f, o] = window.__PGGAME.match.fighters; f.x = 420; o.x = 470; o.stun = 99.9; });
  await q([{ punchPress: true }]);
  res.maestroDizzy = await wait(() => { const o = window.__PGGAME.match.fighters[1]; return o.state === 'DIZZY' && o.clip === 'dizzy'; });
  await page.waitForTimeout(500); await shot('maestro_mareo');
  await page.evaluate(() => { const [f, o] = window.__PGGAME.match.fighters; o.hp = 1; f.x = o.x - 50; });
  await q([{}, {}, { punchPress: true }]);
  res.maestroKO = await wait(() => { const o = window.__PGGAME.match.fighters[1]; return o.state === 'KO' && o.clip === 'ko_fall'; });
  await page.waitForTimeout(900); await shot('maestro_ko');

  // ---- 3. personaje_maestro gana (victory_pose)
  await start('personaje_maestro', 'tobi', 5);
  await page.evaluate(() => { const [f, o] = window.__PGGAME.match.fighters; f.x = 420; o.x = 470; o.hp = 1; });
  await q([{ punchPress: true }]);
  res.maestroWin = await wait(() => window.__PGGAME.match.fighters[0].state === 'WIN', null, 9000);
  await page.waitForTimeout(900); await shot('maestro_victoria');
  res.maestroWinClip = await page.evaluate(() => window.__PGGAME.match.fighters[0].clip);

  // ---- 4. Semillas: mareo, K.O. (ko_fall) y victoria (victory_pose)
  await start('tobi', 'semillas', 2);
  await page.evaluate(() => { const [f, o] = window.__PGGAME.match.fighters; f.x = 420; o.x = 470; o.stun = 99.9; });
  await q([{ punchPress: true }]);
  res.semillasDizzy = await wait(() => { const o = window.__PGGAME.match.fighters[1]; return o.state === 'DIZZY' && o.clip === 'dizzy'; });
  await page.waitForTimeout(500); await shot('semillas_mareo');
  await page.evaluate(() => { const [f, o] = window.__PGGAME.match.fighters; o.hp = 1; f.x = o.x - 50; });
  await q([{}, {}, { punchPress: true }]);
  res.semillasKO = await wait(() => { const o = window.__PGGAME.match.fighters[1]; return o.state === 'KO' && o.clip === 'ko_fall'; });
  await page.waitForTimeout(900); await shot('semillas_ko');
  await start('semillas', 'tobi', 2);
  await page.evaluate(() => { const [f, o] = window.__PGGAME.match.fighters; f.x = 420; o.x = 470; o.hp = 1; });
  await q([{ punchPress: true }]);
  res.semillasWin = await wait(() => window.__PGGAME.match.fighters[0].state === 'WIN', null, 9000);
  await page.waitForTimeout(900); await shot('semillas_victoria');
  res.semillasWinClip = await page.evaluate(() => window.__PGGAME.match.fighters[0].clip);

  console.log(JSON.stringify(res));
  console.log(logs.join('\n') || '(consola limpia)');
  await browser.close();
})().catch(e => { console.error('FAIL', e); process.exit(1); });
