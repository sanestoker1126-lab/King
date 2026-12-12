// Navegador real (Chromium + game.html): entrega 2026-12-12, personaje nuevo `peleadora` (PROVISIONAL).
//  - Cada golpe con su COMANDO real; captura en el cuadro de impacto (activeIdx[0]); la súper (cinemática), el agarre,
//    caminar, correr, agacharse, golpe recibido, mareo, K.O. (ko_fall) y victoria.
// Mide daño real de cada golpe sobre el rival (0 = no conectó) y junta la consola (filtra ruido de GPU, sw.js y 404).
// Uso: node peleadora_browser.cjs http://127.0.0.1:8000 <prefijo_capturas>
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

  // ---- 1. golpes con su comando real (P1 a la izquierda: adelante = x:+1)
  await start('peleadora', 'tobi', 5);
  const D = 70;
  const qcf = (b) => [{ down: true }, { down: true, x: 1 }, Object.assign({ x: 1 }, b)];
  const qcb = (b) => [{ down: true }, { down: true, x: -1 }, Object.assign({ x: -1 }, b)];
  const dp = (b) => [{ x: 1 }, {}, { down: true }, Object.assign({ down: true, x: 1 }, b)];
  const golpes = [
    ['punch', 'atk_lp', [{ punchPress: true }], D],
    ['kick', 'atk_lk', [{ kickPress: true }], D],
    ['heavy_punch', 'atk_hp', [{ x: 1, punchPress: true }], D],
    ['heavy_kick', 'atk_hk', [{ x: 1, kickPress: true }], D],
    ['golpe_palma', 'atk_palm', qcf({ punchPress: true }), D],
    ['gancho_ascendente', 'atk_upper', dp({ punchPress: true }), D],
    ['gancho_ascendente_cerca', 'atk_upper', dp({ punchPress: true }), 50],
    ['embestida', 'atk_rush', qcf({ kickPress: true }), D],
    ['barrida', 'atk_sweep', qcb({ kickPress: true }), D],
    ['patada_voladora', 'atk_flykick', dp({ kickPress: true }), D],
  ];
  const defs = await page.evaluate(() => JSON.parse(JSON.stringify(window.__PGGAME.defs[0].moves)));
  for (const [nm, clip, seq, dist] of golpes) {
    const mv = nm.replace(/_cerca$/, '');
    await idle(); await reset(dist);
    await q(seq);
    res[nm + '_sale'] = await at(clip, defs[mv].activeIdx[0], 'pel_' + nm);
    await idle(); res[nm + '_danio'] = await hpLost();
  }
  // patada aérea: salto hacia adelante y patada en el aire
  await idle(); await reset(D);
  await q([{ upPress: true, x: 1 }, { x: 1 }, { x: 1 }, { x: 1 }, { x: 1 }, { x: 1 }, { x: 1, kickPress: true }]);
  res.j_kick_sale = await at('atk_jk', defs.j_kick.activeIdx[0], 'pel_j_kick');
  await idle(); res.j_kick_danio = await hpLost();
  // súper: medidor lleno, qcf×2+P, captura en el impacto (con la cinemática)
  await idle(); await reset(D);
  await q([{ down: true }, { down: true, x: 1 }, { x: 1 }, { down: true }, { down: true, x: 1 }, { x: 1, punchPress: true }]);
  res.super_sale = await at('atk_super', defs.punetazo_carrera.activeIdx[0], 'pel_super');
  await idle(); res.super_danio = await hpLost();
  // agarre: Guardia+Puño en corto
  await idle(); await reset(55);
  await q([{ block: true, punchPress: true }]);
  res.agarre_sale = await at('front_grab', 3, 'pel_agarre');
  await idle(); res.agarre_danio = await hpLost();
  // caminar, correr (doble toque adelante) y agacharse (capturas de pose)
  await idle(); await reset(300);
  await q(Array(40).fill({ x: 1 }));
  res.camina = await at('walk', 3, 'pel_camina');
  await idle(); await reset(300);
  await q([{ x: 1 }, {}, { x: 1 }].concat(Array(90).fill({ x: 1 })));
  // OJO (motor, todos los personajes): en DASH el clip `run` NO avanza (engine/pg_sim.js, rama S.DASH sin advClip): se ve
  // solo su cuadro 0. Se captura ese cuadro y se registra cuánto avanzó el reloj del clip tras 12 frames de carrera.
  res.corre = await at('run', 0, 'pel_corre');
  await page.evaluate(() => { const G = window.__PGGAME; G.__stopAt = m => m.fighters[0].state === 'DASH' && m.fighters[0].stateFrame >= 12; });
  if (await wait(() => window.__PGGAME.__hold === true, null, 6000)) res.corre_reloj_clip_tras_12 = await page.evaluate(() => window.__PGGAME.match.fighters[0].clipTime);
  await page.evaluate(() => { const G = window.__PGGAME; G.__stopAt = null; G.__hold = false; });
  await idle(); await reset(300);
  await q(Array(30).fill({ down: true }));
  res.agachada = await at('crouch_guard', 1, 'pel_agachada');

  // ---- 2. la peleadora recibe: golpe, mareo, K.O.
  await start('tobi', 'peleadora', 5);
  await page.evaluate(() => { const [f, o] = window.__PGGAME.match.fighters; f.x = 420; o.x = 480; });
  await q([{ punchPress: true }]);
  res.recibe = await wait(() => { const o = window.__PGGAME.match.fighters[1]; return o.state === 'HITSTUN'; });
  await shot('pel_recibe');
  res.recibeClip = await page.evaluate(() => window.__PGGAME.match.fighters[1].clip);
  await idle();
  await page.evaluate(() => { const [f, o] = window.__PGGAME.match.fighters; f.x = 420; o.x = 470; o.stun = 99.9; });
  await q([{ punchPress: true }]);
  res.mareo = await wait(() => { const o = window.__PGGAME.match.fighters[1]; return o.state === 'DIZZY' && o.clip === 'dizzy'; });
  await page.waitForTimeout(500); await shot('pel_mareo');
  await page.evaluate(() => { const [f, o] = window.__PGGAME.match.fighters; o.hp = 1; f.x = o.x - 50; });
  await q([{}, {}, { punchPress: true }]);
  res.ko = await wait(() => { const o = window.__PGGAME.match.fighters[1]; return o.state === 'KO' && o.clip === 'ko_fall'; });
  await page.waitForTimeout(900); await shot('pel_ko');

  // ---- 3. la peleadora gana (victory_pose)
  await start('peleadora', 'tobi', 5);
  await page.evaluate(() => { const [f, o] = window.__PGGAME.match.fighters; f.x = 420; o.x = 470; o.hp = 1; });
  await q([{ punchPress: true }]);
  res.gana = await wait(() => window.__PGGAME.match.fighters[0].state === 'WIN', null, 9000);
  await page.waitForTimeout(900); await shot('pel_victoria');
  res.ganaClip = await page.evaluate(() => window.__PGGAME.match.fighters[0].clip);

  console.log(JSON.stringify(res));
  console.log(logs.join('\n') || '(consola limpia)');
  await browser.close();
})().catch(e => { console.error('FAIL', e); process.exit(1); });
