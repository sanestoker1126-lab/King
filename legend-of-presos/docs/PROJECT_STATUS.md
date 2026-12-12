# PROJECT_STATUS — Legend of Presos

> Estado al **2026-11-06** (con añadidos del 2026-11-08 abajo), verificado sobre esta carpeta. Los ZIP recibidos no traían `docs/` ni `CONTINUAR_AQUI.md`; si tienes las versiones completas, este archivo **solo describe lo que se pudo comprobar aquí**.

## Qué funciona (comprobado hoy)
- `game.html` carga en Chromium y se puede pelear. Consola limpia salvo el aviso de PWA por `sw.js` 404 (el archivo no venía en el ZIP).
- 32 personajes jugables (31 de antes + El Paisa Sistem) y 10 escenarios (8 de antes + Oxxo 2 y Pemex 2). No hay referencias rotas en atlas, clips, golpes ni comandos.
- Wasirris: K.O., mareo y victoria con arte nuevo. Cachorro (antes "Personaje 08"): K.O. y victoria con arte nuevo.
- Jugabilidad intacta: las peleas CPU contra CPU con semilla fija dan el mismo resultado cuadro a cuadro que antes de esta entrega (`tools/qa_20261106/determinism.cjs`).

## Al 2026-12-12 (tercera entrega: Marta Tere, Chimuelo y El Dengue)
- **Tres personajes nuevos, PROVISIONALES**, con los nombres del usuario: `marta_tere` "Marta Tere" (mismo diseño que La Tapia, pero personaje aparte; La Tapia no cambia), `chimuelo` "Chimuelo" (gi naranja, fuego) y `el_dengue` "El Dengue" (conserje con trapeador, agua). Script: `tools/build_trio_20261212.py`.
- Juegan con los 10 golpes de la lámina (los mismos de El Aedillo, Gasu y Omar). **La entrega no trae caminar, recibir golpe, caída/K.O., victoria, mareo ni agarre**: el motor muestra la guardia (un cuadro) en su lugar.
- Equilibrio 0.68 / 1.23 / 0.74 → 50 % cada uno.
- Comprobado: navegador (los 33 golpes con su comando real y daño, caminar, recibir y ganar; consola limpia), determinismo, combos 700/709, menús, selector, `--check` (ver CHANGELOG).
- Omar Harfuch se queda igual. El juego **no tiene frases de personajes**; pendiente que el usuario diga dónde vio "las frases invertidas".
- Prisionero y prefecto: archivados en `sources/entregas_2026-12-12c/`, no entran ("Todavía no").
- El roster tiene 41 entradas: 39 jugables (11 con sello PROVISIONAL: los 8 de antes + los 3 nuevos), `mateo_alcaide` sin atlas y `nina_kof` sin datos.

## Al 2026-12-12 (segunda entrega: Aabbc.zip)
- **El Aedillo, Gasu Harlequin y Omar Harfuch**: sus golpes pasan al arte nuevo y los tres juegan igual (10 golpes del JSON de la entrega: 3 especiales y súper "Impacto Final"). Sus especiales de antes se quitaron; quedan en `_antes_2026_12_12` para volver. Caminar, recibir golpe, K.O., victoria y agarre siguen con el arte viejo. Equilibrio recalibrado: 1.13 / 1.22 / 0.83 → 50 %. Script: `tools/integrar_aabbc_20261212.py`.
- **La Tapia**: 8 golpes con dibujo nuevo, en alta resolución. La simulación no cambia (comprobado cuadro a cuadro). Se quitó el fondo blanco que la hoja traía sin recortar, y Panteón Final ya no flota. Script: `tools/integrar_tapia_20261212.py`.
- Comprobado: navegador (los 4, consola sin errores), combos 634/643, determinismo, `--check` y hojas sobre 4 fondos (ver CHANGELOG).
- Pendiente del usuario: confirmar los comandos de los 3 (la entrega no los trae), el cuadro 21 de Omar (otro atuendo, quitado) y el arte del personaje de uniforme naranja ("Lo mando después").
- Problema que ya existía: Cadena gana solo 4 % en el torneo de la CPU.
- El roster sigue con 38 entradas.

## Al 2026-12-12 (Peleadora)
- **Peleadora** (`peleadora`): personaje nuevo PROVISIONAL. El usuario la mandó como "Valentina Niebla" y decidió que sean dos personajes; la Valentina Niebla de antes no cambia. 24 clips, 5 especiales + 1 súper, sin proyectil. Mezcla dos atuendos (pedido del usuario). Equilibrio 1.16 → 50 %. Script: `tools/build_peleadora.py`. **Falta nombre definitivo del usuario.**
- Comprobado: navegador con consola limpia (12 golpes con su comando real, caminar, correr, agacharse, recibir, mareo, K.O. y victoria), combos 619/628 (los 9 fallos ya estaban antes de la Peleadora: 5 viejos + 4 del personaje maestro), feel_audit igual al diseño, determinismo y `--check` (ver CHANGELOG).
- **Motor**: la carrera (DASH) no anima su clip en ningún personaje (se ve el primer cuadro). Sin cambiar; pendiente de aprobación.
- El roster tiene 38 entradas: 36 jugables (8 con sello PROVISIONAL: don_garras, warriza_wasa, wasita, el_aedillo, personaje_complementario, joven_kof, personaje_maestro y peleadora), `mateo_alcaide` sin atlas y `nina_kof` sin datos.

## Al 2026-12-12 (Semillas + Personaje maestro)
- **Semillas** tiene 3 clips nuevos (dizzy, ko_fall, victory_pose) generados de la entrega `semillas_animaciones_1.zip`. Script: `tools/integrar_semillas_20261211.py`.
- **Personaje maestro** (`personaje_maestro`): nuevo personaje PROVISIONAL, nombre visible "Personaje nuevo". Atlas limpiado con 5 reglas (aura fade, manchas negras, piezas flotantes, ráfagas de puño, fallback de hitbox). 23 clips, 4 especiales + 1 súper, proyectil. Balance 1.08 → 50 %. Script: `tools/build_personaje_maestro.py`. Defectos visuales conocidos documentados en el CHANGELOG. **Falta nombre definitivo del usuario.**
- Nota: `build_sofi_vestia_real --check` reporta DESACTUALIZADO solo por diferencias en Pillow 13 (premultiplicación LANCZOS); el char.json y los FX son idénticos. No es una regresión de esta entrega.
- Ese día el roster tenía 37 entradas: 35 jugables (7 con sello PROVISIONAL), `mateo_alcaide` sin atlas y `nina_kof` sin datos. (Una versión anterior de esta línea decía "33 personajes" y luego nombraba solo 2 provisionales: las dos cosas estaban mal.)

## Al 2026-12-03 (Joven elegante)
- Personaje nuevo `joven_kof`, nombre PROVISIONAL "Joven elegante" (sale del JSON de la entrega). Se puede elegir (sello PROVISIONAL en la selección); nunca sale como rival automático. Lo genera `tools/build_joven_kof.py`.
- Usa 21 de las 31 animaciones de la entrega. Las otras 10 no tienen lugar en el motor: caminar atrás, backdash, agacharse y agachado quieto, guardia de pie, recibir golpe agachado, puño bajo, intro, burla y derrota. El motor usa un solo clip para caminar adelante y atrás y otro para agacharse y cubrirse, y no tiene golpes normales agachado.
- Tiempos y daños = DISEÑO con las fórmulas del resto del elenco; falta revisarlo jugando.
- Comprobado en el navegador (consola limpia), combos 27/27, determinismo y equilibrio contra la CPU.

## Al 2026-12-03 (Don Garravas)
- Jefe final `garravas` con su arte final y nombre "Don Garravas". Clips elegidos a ojo de una hoja sin nombres: falta revisarlo jugando. Sin carrera ni mareo propios.

## Al 2026-11-19 (nombres)
- Nombres corregidos por el usuario: Omar Harfuch (luchador_v2), El Fanta (gordo), El Gordo Tacos (personaje_complementario), Toker (tatuado), El Brayan (cartel). Ids sin cambio.

## Al 2026-11-08 (jefes y Sofi)
- **Arcade**:
  - El jefe final (Garravas) nunca se salta: si lo eliges, es espejo.
  - En Equipos solo Garravas lleva ×2.5 vida y ×1.7 daño (`memberMods`). La sub-jefa Sofi conserva ×2 vida y ×2 daño.
  - QA: `node tools/qa_20261106/arcade_bosses.cjs .` y `node tools/qa_20261106/bosses_check.cjs <copia_original> .`
- **Sofi en Modo Vestía** pelea con arte real del usuario (`sofi_vestia_real.png`, generado por `tools/build_sofi_vestia_real.py`).
  - Pendiente: confirmar con el usuario qué pose va en cada golpe.
  - Chispas de impacto propias (los 43 FX de garras; 2026-11-10). Pendiente: confirmar qué chispa va en cada golpe.
  - Pendiente: la pose "derribada" Vestía está recostada (71 px de alto; la base, acostada, mide 37).

## Al 2026-11-13
- 33 jugables: se agregó `personaje_complementario` (provisional, sin nombre). Reacciones nuevas de Nadia, Regente y Tobi. El golpeado vibra en la pausa de impacto.
- Historia entre combates: estructura lista en `data/story.json`, con textos de relleno ocultos. Falta el contenido (Toxi Familia).
- Detalle y pendientes en `CONTINUAR_AQUI.md`.

## Al 2026-11-15
- Especiales, súpers y ocultos con tiempos explícitos (`data/frame_data.json`, `tools/build_frame_data.py`): ya no quedan a favor en guardia y los ganchos invulnerables se castigan. Multi-golpes dibujados pegan cada impacto. Bug de guardia baja en multi-golpes corregido. Proyectil → súper en MAX funciona.
- Entrega "frames trabajadas": Sentencia Firme de Wasirris (16 cuadros con FX), mareo/K.O./victoria de Tobi y Diego (`tools/integrar_frames_20261115.py`). Defecto de escala entre cuadros en algunas hojas de la fuente (ver CHANGELOG).
- Todo es DISEÑO: **TODO: VERIFICAR jugando en Android**.

- Controles táctiles v2 con arena despejada, IA con comandos/combos/MAX/ocultos, menú con Pelea rápida y selección lista para pelear (2026-11-15, segunda entrega). Sin probar en Android físico.

- APK compilado aquí (`android/`, 71.5 MB, firma de prueba) y Reto Bluetooth (lockstep). Verificado en navegador y con el puente simulado; **sin probar en teléfonos reales** (2026-11-16).

- Cachorro (personaje_08): nombre corregido y hojas sin sombra azul ni cuadrícula; rayas de piso flotantes quitadas en Bigotes, Cartel y Carmesí (2026-11-16).

- Poder nivelado (CPU difícil: 64–39 % de victorias, antes 84–0 %), CPU y jefes más accesibles, Sofi seleccionable, Modo Vestía con carga (2026-11-19). Medido con la IA: falta jugarlo.

## Qué NO se pudo verificar
- `tools/test_sim.js` (la "huella" de 197 pruebas), `tools/validate_data.py` y `tools/run_regression.sh` no venían en los ZIP y no se corrieron.
- Android: el APK de `android/` se compiló y se verificó (firma, permisos, archivos), pero no se ejecutó en un emulador ni en un teléfono.
- El "feel": daños, tiempos y cajas de El Paisa son **DISEÑO**, hay que ajustarlos jugando.
- Fidelidad del arte: los manifests de Wasirris y Cachorro (personaje_08) dicen que sus poses nuevas son generativas, hechas desde JPEG de baja resolución, con "revisión artística pendiente".

## Pendientes
1. **Cachorro (personaje_08): falta `dizzy`** (8 cuadros, según su manifest). Hoy usa el respaldo del motor.
2. **El Paisa Sistem: falta `dizzy`**. Además, el motor no usa 14 de sus animaciones (agachado, rodadas, burla, entrada, golpe recibido por altura); necesitarían soporte del motor.
3. Jugar en Android y ajustar a El Paisa:
   - el súper usa una sola caja para sus 4 golpes (medida en el recto);
   - la CPU casi solo usa su primer especial, la Embestida (igual que con todos los personajes).
4. Decidir:
   - si "Oxxo — Guadalajara 2" y "Pemex — Guadalajara 2" se quedan como escenarios aparte o reemplazan a otros;
   - sus nombres;
   - si El Paisa entra a campañas (hoy no está en `data/campaigns.json`).
5. Lo que ya estaba pendiente en el proyecto completo (ver tu `CONTINUAR_AQUI.md`): sincronizar `ANDROID/`, los 22 WAV de audio y la lista de nombres y trama.
6. Reponer en este repo `sw.js`, `tools/`, `docs/` y `qa/` del proyecto completo, para poder correr la regresión oficial.

## Cómo seguir
```bash
cd legend-of-presos
python3 -m http.server 8000 --bind 127.0.0.1           # http://127.0.0.1:8000/game.html
python3 -I tools/integrar_entregas_20261106.py --check   # ¿generados al día?
node tools/qa_20261106/test_moves.cjs . el_paisa_sistem personaje_08
node tools/qa_20261106/cpu_bouts.cjs . el_paisa_sistem tobi,wasirris,personaje_08
node tools/qa_20261106/determinism.cjs <copia_original> . wasirris personaje_08 777 20000
```
