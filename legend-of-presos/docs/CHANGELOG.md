# CHANGELOG

> Los ZIP recibidos el 2026-11-06 no traían `docs/`, así que **el historial anterior no está aquí**. Si tienes el `docs/CHANGELOG.md` completo, pega esta entrada al principio del tuyo.

## 2026-12-12 (tercera entrega) — Personajes nuevos: Marta Tere, Chimuelo y El Dengue

Entrega del usuario: 7 ZIP. Pidió: "agregas a la mujer como Marta Tere i al conserge lo agregas como el dengue i al otro de naranja como chimuelo i al de El cabello medio rubio como momar harfuch". Archivado con SHA-256 en `sources/entregas_2026-12-12c/` (detalle en su `ORIGEN_SHA256.txt`).

**Revisión de la entrega:**
- 3 de las 6 hojas del paquete (vendas, verde y chaqueta) son idénticas byte a byte a las de `Aabbc.zip`: El Aedillo, Gasu y Omar ya las tienen. `Spritesheets_4_personajes.zip` no trae nada nuevo, salvo un JSON.
- Los cuadros sueltos de naranja, prisionero y chaqueta son el mismo dibujo que sus hojas: solo cambia el suavizado de la orilla.

**Respuestas del usuario:**
- La mujer de cara de calavera es el mismo diseño que La Tapia: **"Personaje nuevo aparte"**. La Tapia no cambia.
- "momar harfuch" = **Omar Harfuch** (`luchador_v2`, ya en el juego con esa hoja): se queda igual.
- El prisionero y el prefecto (sin nombre): **"Todavía no"**. Solo se archivan.
- Después: "a Omar déjalo como Omar harfuch pero solo remplasas las frases que estén mucho mejor echas ya que las que tiene en el juego están invertidas". **En este repo no hay frases de personajes** (ni texto ni audio). Se revisó si lo "invertido" eran sus golpes: la tabla de Omar en `Aabbc.zip` y en el paquete nuevo es idéntica cuadro por cuadro (solo se acortaron 4 nombres). No se cambió nada; se le preguntó dónde las vio.

### Los tres personajes
Todo lo genera `python3 -I tools/build_trio_20261212.py` (`--check`, `--preview DIR`): hojas, char.json, entradas del roster y lista offline. **No editar a mano** lo generado en `assets/combat/{marta_tere,chimuelo,el_dengue}/`.

| id | Nombre (del usuario) | Fuente | Efecto |
|---|---|---|---|
| `marta_tere` | Marta Tere | hoja `luchadora_calavera` + JSON | energía roja y morada |
| `chimuelo` | Chimuelo | hoja `peleador_naranja` + JSON (gi naranja) | fuego |
| `el_dengue` | El Dengue | 34 cuadros sueltos de `Frames_Conserje.zip`, sin JSON: se usa la tabla de `peleador_naranja` (mismos números de cuadro) | agua; pelea con trapeador |

- **Golpes:** los mismos 10 de El Aedillo, Gasu y Omar (misma lámina de 34 cuadros), con los nombres del JSON:
  - P = Puño ligero · K = Patada ligera · →+P = Puño fuerte · →+K = Patada fuerte · aire P = Rodilla · aire K = Patada fuerte.
  - ↓↘→+P = Proyectil · →↓↘+P = Ascendente (lanza, invencible al salir) · ↓↙←+K = Barrida · ↓↘→↓↘→+P = Impacto Final (súper).
  - Comandos: la entrega no trae; son los de esas ranuras en El Aedillo/Gasu/Omar (TODO: VERIFICAR con el usuario). El proyectil no viaja (no viene sprite de bola).
- **LO QUE NO TRAE LA ENTREGA** (no se inventó): caminar, correr, recibir golpe, caída, tendido, K.O., levantarse, victoria, mareo y agarre.
  - El motor dibuja la guardia en su lugar. Es un solo cuadro: **se ven quietos al caminar, al recibir golpe, al caer y al ganar**.
  - No tienen agarre (Guardia+P no hace nada, como El Aedillo).
  - Por eso entran como **PROVISIONALES**: se pueden elegir, pero no salen solos como rivales.
- **Arreglos a la fuente (medidos):**
  - **Tamaño por cuadro.** Algunos cuadros vienen más grandes o más chicos: arranque y ascendente (60–63), patadas 26–27 y el agachado del Dengue (16).
    - Se midió la cabeza del cuadro 18 en cada cuadro, a varias escalas y giros.
    - Solo se corrige donde la medida es confiable o el cambio se ve; 13 valores se pusieron a ojo comparando tiras (marca "o"/"v" en `ESCALA`).
    - En Marta Tere (pixel art, coleta larga) la medida es poco confiable: la mitad de sus correcciones son a ojo.
  - **Pivote por cuadro** (pie de atrás, cabeza o aire), como Aabbc. El piso se mide sin el efecto (fuego, agua, energía), para que las llamas o el chapoteo no cuenten como pie.
    - En Marta Tere la cabeza casi no se encuentra (correlación 0.3–0.5). Sus patadas usan el pie de atrás (aviso al correr el script).
  - **Cajas de El Dengue.** En su guardia el trapeador ya sale 67 px por delante. Con la regla del elenco (la caja empieza donde termina la guardia), su jab no pegaba a un rival pegado: en el navegador, a 50 px no conectaba y la prueba de victoria falló.
    - Para él, el frente es el del cuerpo: columnas de al menos 25 % del alto. Medido: cuerpo ≥ 58 px, palo 13–17, cabeza del trapeador 27–40, de 200.
    - La caja cubre todo lo dibujado de ahí hacia adelante, palo incluido. Su jab mide 100 px de ancho (el de El Aedillo, 54).
- **Hojas** (`<id>_{base,golpes,especiales}.png`): guardia de 200 px, `renderScale` 0.75 (Marta 0.7538) → 150 px lógicos, como el elenco.
- **Equilibrio** (`config.json › balance._docTrio2026_12_12`):
  - Con los mismos golpes, sin ajuste ganaban 88.6 % / 21.9 % / 77.6 %. La causa (tamaño de las cajas medidas) no está medida a fondo.
  - Valores: Marta Tere 0.68, Chimuelo 1.23, El Dengue 0.74 → 50.0 / 50.0 / 49.6 % (228 peleas de cada uno; ruido ±3.3 puntos).
  - Torneo completo (`balance_roster . 3 3`, 4446 peleas): los tres en 50 %; la dispersión baja de 11.7 a 11.1, sobre todo porque se suman tres personajes en 50 % (no mejora a los demás). No se recalibró a nadie más. Cadena sigue en 7 % (ya pasaba).
- **Fichas del selector:** `python3 -I tools/build_fichas.py` → 39 fichas.

### Comprobado (salida real)
- `node tools/qa_20261106/trio_browser.cjs http://127.0.0.1:8000 <prefijo>` (nuevo), en Chromium con `game.html`:
  - En los tres, los 11 golpes salen con su comando real y hacen daño.
  - Camina (sin clip propio), recibe golpe y gana.
  - Consola limpia (solo 2 avisos `[info]` de memoria).
- `determinism.cjs` (sofi vs tobi, 9000): jugabilidad idéntica cuadro a cuadro a la del commit 4b7450a. `bosses_check` y `arcade_bosses`: TODO OK.
- `combo_audit . all`: 700/709 (antes 634/643: las 66 cadenas nuevas completan todas; los 9 fallos son los de antes). 0 referencias rotas.
- `menu_flow_browser` (teléfono y PC): OK. `selector_perf`: selección 2.1 MB, 58 fps al deslizar.
- `--check` al día: build_trio, build_fichas, build_peleadora, build_personaje_maestro, build_joven_kof, integrar_aabbc, integrar_tapia, build_garravas_final, build_personaje_complementario, integrar_semillas y sofi_vestia_carga.
- **Ya fallaba antes de esta entrega** (comprobado sobre una copia limpia de 4b7450a, misma salida): `--check` da DESACTUALIZADO en build_sofi_vestia_real, integrar_entregas_20261106, build_frame_data (calavera, bigotes), integrar_frames_20261115, limpiar_atlas_cachorro y limpiar_lineas_atlas. Probablemente es la versión de Pillow o numpy de este entorno (Pillow 13.0.0); no se investigó más.
- No se corrieron (no están en este repo): `tools/test_sim.js`, `tools/validate_data.py`, `tools/run_regression.sh`. No se probó en Android.

### Pendiente del usuario
- Los cuadros que faltan de los tres: caminar, recibir golpe, caída/K.O., victoria (y si se puede, agarre y mareo).
- Confirmar los comandos.
- Ficha e historia de cada uno, y si entran a la campaña.
- Las frases de Omar: dónde las vio.
- Nombres del prisionero y del prefecto, si van a entrar (su arte ya está archivado).
- `frases_personajes_6.json` (texto de voz de 6 personajes; los nombres que sugiere no son los del juego) está archivado y **no se usa**: el juego no tiene dónde mostrar frases.

## 2026-12-12 (segunda entrega) — Golpes nuevos de El Aedillo, Gasu Harlequin, Omar Harfuch y La Tapia

Entrega del usuario, sin texto: `Aabbc.zip`, `joven_kof_atlas_3.zip` y la imagen `49853.jpg`. Archivado con SHA-256 en `sources/entregas_2026-12-12b/` (detalle en su `ORIGEN_SHA256.txt`). Respuestas del usuario:
- Las 4 hojas de `Aabbc.zip` (luchadora_calavera = La Tapia, peleador_vendas = El Aedillo, peleador_verde = Gasu Harlequin, peleador_chaqueta = Omar Harfuch): **"Cambiar sus golpes"**.
- Los 34 cuadros sueltos nuevos de `joven_kof_atlas_3.zip`: **"Son de El Aedillo"**. Son el mismo dibujo que peleador_vendas; no se usan aparte.
- La imagen muestra un personaje de uniforme naranja con la misma tabla de golpes: **"Lo mando después"**. Su arte no vino.

### El Aedillo, Gasu Harlequin y Omar Harfuch
Todo lo genera `python3 -I tools/integrar_aabbc_20261212.py` (`--check`, `--preview DIR`). Las tres hojas traen el mismo JSON, así que **los tres juegan igual**: los 10 golpes del JSON, con sus nombres y cuadros.
- **Comandos.** La entrega no los trae; son los que ya usaban esas ranuras (TODO: VERIFICAR con el usuario).
  - P = Puño ligero · K = Patada ligera · →+P = Puño fuerte · →+K = Patada fuerte.
  - En el aire: P = Rodilla en aire (el JSON no trae puño en el aire) · K = Patada fuerte en aire.
  - Especiales: ↓↘→+P = Proyectil de fuego · →↓↘+P = Ascendente de fuego (invencible al salir) · ↓↙←+K = Barrida.
  - Súper: ↓↘→↓↘→+P = Impacto Final.
- **Se quitaron sus especiales de antes.** Quedan, con sus comandos, en `_antes_2026_12_12` de cada char.json, para poder volver:
  - El Aedillo: `embestida`, `rodillazo`, `patada_giratoria`, `super` y el oculto `contragolpe_ex`.
  - Gasu: 6 especiales (entre ellos `especial_cartas`) y `super`.
  - Omar: 5 especiales y `super`.
  - El agarre de Gasu y Omar se queda (arte viejo).
- **Siguen con el arte viejo:** caminar, correr, saltar, guardia, recibir golpe, mareo, K.O., victoria y agarre. Se ven dos estilos en el mismo personaje (el usuario lo aceptó).
- **Sin ranura en el motor (no se usan):** C cerca (Gancho), 2A, 2B y CD.
- **No viajan** el Proyectil de fuego ni el Impacto Final: no viene sprite de bola. Pegan donde está dibujado el fuego.
- **Arreglos a la fuente:**
  - Tamaño por cuadro normalizado: la cabeza medía de ×0.74 a ×1.33 de la de la guardia.
  - Pivote medido por cuadro (pie de atrás, cabeza, aire o vuelo; el modo de cada cuadro está en `_src` de su clip).
  - Omar: se quitó de su puño ligero el cuadro 21, que trae otro atuendo (TODO: VERIFICAR con el usuario).
- **Hojas:** 6 PNG `<id>_aabbc_{golpes,especiales}.png`. El Aedillo 1220×1144 y 978×1208; Gasu 600×680 y 579×612; Omar 744×1015 y 680×552.
- **Equilibrio** (`config.json › balance._docAabbc2026_12_12`).
  - Con los valores de antes y los golpes nuevos ganaban 96.2 %, 1.4 % y 36.2 %.
  - Valores nuevos: El Aedillo 2.197 → 1.13, Gasu 0.654 → 1.22, Omar 0.74 → 0.83. Medidos juntos: 50.5 %, 49.5 % y 49.5 % (ruido ±3.5 puntos).
  - En el torneo completo (`balance_roster . 3 3`) la dispersión pasa de 11.8 a 11.7. No se recalibró a nadie más.
- **Limitaciones medidas** (TODO: VERIFICAR jugando):
  - El pie de apoyo se desliza entre cuadros en algunas patadas: hasta 70 px del atlas en la Patada fuerte de El Aedillo (detalle en el script).
  - La CPU acierta poco con algunos golpes (16 peleas): barrida de Omar 13 de 264 (alcance 63 px contra 85 y 93 de los otros dos), ascendente de Gasu 31 de 773, patada aérea de Gasu 4 de 417.
  - `data/hidden_particle_fx.json › el_aedillo` sigue apuntando a `contragolpe_ex`, que ya no existe. No hace nada; se dejó para poder volver.

### La Tapia (id `calavera`)
Todo lo genera `python3 -I tools/integrar_tapia_20261212.py` (`--check`, `--preview DIR`).
- **Qué es la hoja.** `luchadora_calavera` (40 cuadros en filas de 12, 15 y 13) no nombra golpes: su JSON dice "Falta confirmar qué movimiento es cada fila". Es el MISMO contenido, cuadro por cuadro, que la hoja vieja `calavera_combo_sequences.png`, redibujado a más resolución. Esa hoja vieja dice de qué cuadros del atlas base sale cada tramo (`_sources`), así que cada cuadro nuevo tiene su cuadro viejo sin adivinar. La silueta lo confirma: coincidencia (IoU) de 0.74 a 0.92.
- **Solo cambia el dibujo de 8 golpes:** Puño, Golpe fuerte, Puño Aéreo, Patada Aérea, Gancho Ascendente, Ánima Roja, Juicio de Huesos (súper) y Panteón Final (oculto). Nombres, comandos, tiempos, daños y cajas quedan igual.
- **Siguen con el arte de antes** (la hoja nueva no los trae): Patada, Patada fuerte, Corte Sepulcral, Ánima Carmesí, Barrida Sísmica, agarres, caminar, saltar, recibir golpe, K.O. y victoria.
- **Colocación.** Cada cuadro nuevo va encima de su cuadro viejo, con la escala y el desplazamiento de mayor coincidencia de silueta. Así sirven el mismo tamaño, pivote y cajas, y la simulación no cambia.
- **Gancho:** el cuadro base 51 usa el 30 de la hoja, no el 12 (que coincide algo más): el 12 trae la máscara gris oscuro, distinta de todas las demás.
- **Fondo blanco sin quitar.** La hoja trae blanco opaco encerrado por el dibujo: entre mechones de la coleta, entre coleta y cuello, entre brazo y cintura, entre lenguas de fuego. Se hicieron transparentes 36 zonas en 17 cuadros (4956 px de la hoja nueva).
  - Criterio, medido zona por zona: blanco neutro (muchas veces 255,255,255 exacto), en un hueco entre partes del cuerpo, y transparente u oscuro en el dibujo viejo.
  - Se dejaron la cara de calavera (blanca a propósito, con tinte) y los brillos de los efectos.
  - TODO: VERIFICAR jugando: el centro blanco-lila del fuego de Panteón Final (cuadro 20) se dejó; los blancos alrededor del cuerpo en el último cuadro de Ánima Roja (cuadro 19) se quitaron.
- **Panteón Final ya no flota.** Con la hoja vieja se veía unos 9 px del atlas arriba del piso.
- **Defectos de la fuente que no se arreglan sin redibujar:**
  - La cara cambia entre cuadros: calavera de azúcar con flores, calavera lisa, con cruz en la frente…
  - Hay cuadros en pixel art y cuadros en pintura suave.
  - El color del pantalón varía un poco.
  - Los cuadros 2 y 13 traen hoyos transparentes en la cara; no se usan.
- **Ya era así, no se cambió:** el Puño Aéreo usa en medio una pose de pie (cuadro base 19).
- **Hoja:** `calavera_aabbc_hd.png`, 765×835 (23 cuadros de 153×167). Lo de antes queda en `_antes_2026_12_12.clips_de_moves`.

### Comprobado
- **Simulación de La Tapia idéntica:** 15 peleas cuadro a cuadro iguales al commit anterior (contra Tobi, El Fanta, Cadena, La Tapia y Regente, 3 semillas). `bosses_check`: TODO OK.
- **Navegador:**
  - `aabbc_browser.cjs` (los 3): todos los golpes salen. En consola solo los 2 avisos de memoria de siempre.
  - `tapia_browser.cjs` (nuevo): los 8 golpes salen con su comando real. Daños iguales a los de antes: 11, 19, 0, 0, 25, 22, 53 y 67. Los dos 0 (golpes aéreos) también salen así en el commit anterior: en la prueba el salto no alcanza al rival. La hoja nueva carga (HTTP 200). Consola limpia.
  - `menu_flow_browser`: en teléfono y en PC se llega a la pelea. El único 404 es `sw.js`, ya conocido.
- **combo_audit:** 634/643, 0 referencias rotas; los 9 fallos son los de siempre.
- **feel_audit:** multi-golpe 18/19, igual. Cadenas en MAX 93/97: las 6 nuevas combean; las 4 que fallan son de otros personajes y ya estaban.
- **ai_stats** (`. 3 24`): 0 errores.
- **`auditar_atlas --solo-usadas`:** 164 hojas y los mismos 23 avisos; las 7 hojas nuevas no salen. Además se revisaron sobre fondo claro, oscuro, magenta y verde.
- **`--check`:** al día los 2 scripts nuevos y los 12 de siempre. Desactualizados que ya venían de antes (no se tocaron):
  - integrar_entregas_20261106 (wasirris);
  - build_frame_data (calavera, bigotes: cambiaría el `punch` de los dos, arranque 4 → 6);
  - integrar_frames_20261115 (diego_cancha, wasirris);
  - build_reacciones_prototipo;
  - build_sofi_vestia_real (falso aviso de Pillow 13).
- **Problema que ya existía:** en el torneo, Cadena gana 4 %, también en el commit anterior. No estaba documentado.
- **No están en este repo** (no se corrieron): `tools/test_sim.js`, `tools/validate_data.py`, `tools/run_regression.sh`.

## 2026-12-12 — Peleadora (personaje nuevo, provisional)

Entrega del usuario: `peleadora_atlas_maestro_1.zip`, con el texto "Esta es Valentina niebla … me equivoqué de proyecto, este es otra versión anterior". Se buscó otra versión más nueva del proyecto: no la hay (las otras ramas y repos son otros juegos, o versiones con otro motor y sin Valentina). Respuestas del usuario a las preguntas:
- Proyecto: **"Aquí, en este"**.
- El arte no es la Valentina Niebla del juego (pelo negro, traje blanco, 81 cuadros): **"Que sean dos personajes"**. La Valentina Niebla de antes **no cambia**.
- El atlas mezcla dos atuendos: **"Usar todo tal cual"**.

Id nuevo `peleadora`. Nombre visible **"Peleadora" — PROVISIONAL** (sale del JSON: "Atlas maestro — peleadora"). Se puede elegir (sello PROVISIONAL); no sale como rival automático. ZIP archivado con SHA-256 en `sources/entregas_2026-12-12/`. Todo lo genera `python3 -I tools/build_peleadora.py` (`--check`; `--medir` imprime el alcance de cada cuadro): 4 hojas (base, suelo, golpes, especiales; 6.43 MP en total), char.json, entrada del roster y lista offline.

**Arte de la entrega**: atlas de 4096×3427 con 219 cuadros recortados de 8 hojas fuente que no vienen; alfa suave. Mujer pelirroja, chamarra azul verdosa con emblema de ave. Dos atuendos: pantalón verde olivo con chamarra corta (guardia, golpes, reacciones) y pantalón gris oscuro con camisa (caminar, correr, victoria y varios ataques). Cada clip sale de una sola fila, así que el atuendo no cambia a media animación, pero sí entre clips (p. ej. de la guardia a caminar).

**Limpieza**:
- Borde naranja de 1 a 3 px (resto del fondo naranja) alrededor de toda la silueta, también en píxeles opacos. El color de esos 3 px se toma del píxel de adentro más cercano; el alfa no se toca. Revisado sobre fondo oscuro, claro y verde: ya no se ve. El pelo sigue rojizo y las agujetas rojas de las botas (dibujadas) se quedan.
- Pedazos del cuadro vecino dentro del recorte en 104, 105, 108 y 109 (correr): quitados (1880 px).

**Clips** (24): idle, walk, run, crouch_guard, jump_mobility, hurt, damage_fall, down, ko_fall, recovery_pose, victory_pose, dizzy, front_grab · atk_lp, atk_hp, atk_lk, atk_hk, atk_jk, atk_sweep · atk_palm, atk_upper, atk_rush, atk_flykick, atk_super. Orden de cada clip = izquierda a derecha en su fila; filas elegidas a ojo (TODO: VERIFICAR). Se usan 133 de los 219 cuadros; la lista de los que no se usan y por qué está en el encabezado del script. El agachado no usa el cuadro 51: su coleta sale naranja chillón (es el color del dibujo, no el borde) y es el cuadro que se queda en pantalla.

**Comandos** (PROVISIONALES; TODO: VERIFICAR jugando):
- P = Puño · K = Patada · →+P = Golpe fuerte · →+K = Patada fuerte · K en el aire = Patada Aérea · cubrirse + P de cerca = Agarre.
- Especiales: ↓↘→+P = Golpe de palma · →↓↘+P = Gancho ascendente (antiaéreo, invulnerable al inicio; alcance corto: a 70 px no llega, a 50 sí) · ↓↘→+K = Embestida (avanza) · ↓↙←+K = Barrida (baja, derriba) · →↓↘+K = Patada voladora (avanza, sube dibujada).
- Súper: ↓↘→↓↘→+P = Puñetazo de carrera (barra llena, con cinemática).
- **Sin proyectil**: las hojas fuente se llaman "sin efectos" y no traen energía dibujada; la palma es un golpe cercano. No se inventó un efecto.

**Daños** (base del char.json): puño 12, patada 16, golpe fuerte 20, patada fuerte 22, patada aérea 14, agarre 30, palma 20, gancho 26, embestida 22, barrida 18, patada voladora 20, súper 55. En el navegador contra Tobi, ya con el equilibrio 1.16, midieron 13, 18, 22, 25, 16, 34, 22, 29, 25, 20, 22 y 62: ella pega ×√1.16 y Tobi recibe ÷√0.918 (`charPow` en `engine/pg_sim.js`), así que el número exacto depende del rival. El tope de súper (60) se aplica al daño base (55), por eso la súper marca 62.

**Cajas de golpe** medidas del sprite: puño {46, −128, 32, 21} · patada {46, −98, 41, 30} · golpe fuerte {46, −126, 31, 22} · patada fuerte {46, −127, 36, 30} · patada aérea {46, −84, 47, 50} · agarre hold 69 · palma {6, −138, 63, 70} · gancho {−4, −160, 38, 107} · embestida {−9, −121, 59, 71} · barrida {47, −54, 65, 50} · patada voladora {46, −118, 47, 49} · súper {9, −127, 53, 53}. Palma, embestida y súper sobresalen poco de la guardia (el brazo es delgado o el pecho queda fijo), así que su caja es la franja del frente (regla `PROT_MIN`, como en el personaje maestro).

**Equilibrio**: m=1.0 → 32.9 %; m=1.16 → 50.0 % (CPU nivel 3, 3 semillas, 210 peleas suyas). Elegido 1.16 (`config.json › balance._docPeleadora2026_12_12`). En el torneo completo (`balance_roster.cjs . 3 3`, 3780 peleas) queda en 50 %. Agregarla cambia las semillas de todas las parejas: los demás se movieron hasta ±11 puntos (con ~210 peleas por personaje el ruido es ±3.5 puntos por sigma). No se recalibró a nadie más.

**Comprobado**:
- Navegador (`node tools/qa_20261106/peleadora_browser.cjs http://127.0.0.1:8000 <prefijo>`): los 12 golpes salen con su comando real y conectan; caminar, correr, agacharse, recibir golpe (`hurt`), mareo, K.O. (`ko_fall`) y victoria (`victory_pose`). Consola limpia.
- combo_audit: 619/628. Las 28 cadenas de la Peleadora completan; los 9 fallos son los mismos de antes (5 viejos + 4 del personaje maestro).
- feel_audit: ventajas iguales a su clase (puño +4/+1, patada +3/−1, golpe fuerte +3/−3, patada fuerte +2/−4, especiales +2/−5, gancho derriba/−14, barrida derriba/−8, súper +4/−14); 4/4 cadenas en MAX.
- Determinismo: Tobi contra La Tapia y La Tapia contra el personaje maestro, idénticos cuadro a cuadro contra el commit anterior; la Peleadora contra Tobi y contra el personaje maestro, dos corridas idénticas.
- `--check` al día (Pillow 13.0.0, el de este entorno): build_peleadora, build_personaje_maestro, build_joven_kof, build_fichas, integrar_semillas_20261211, build_garravas_final, build_personaje_complementario, sofi_vestia_carga, limpiar_atlas_cachorro, limpiar_lineas_atlas. Desactualizados que ya venían de antes (no se tocaron): integrar_entregas_20261106 (wasirris), build_frame_data (calavera, bigotes). `build_sofi_vestia_real` da DESACTUALIZADO con Pillow 13 y "al día" con Pillow 12.0.0 (es el falso aviso de la nota de Pillow 13, más abajo).
- `auditar_atlas.py --solo-usadas`: 157 hojas revisadas; las 4 de la Peleadora no salen en la lista de problemas (los 23 avisos son de otros personajes y ya estaban).
- `selector_perf.cjs`, comparado con el commit anterior en la misma máquina, 3 rondas cada uno: antes 55–57 fps, peor cuadro 100–117 ms; ahora 55–58 fps, peor cuadro 67–133 ms; abrir la selección 1.8–3.0 MB en los dos. La ficha 36 no cambia nada medible. El peor cuadro es ruidoso en este entorno.
- No están en este repo (no se corrieron): `tools/test_sim.js`, `tools/validate_data.py`, `tools/run_regression.sh`.

**Hallazgo del motor (todos los personajes, NO se cambió)**: al correr (estado DASH) el clip `run` no avanza: `engine/pg_sim.js`, rama `S.DASH`, no llama `advClip`. Todos corren congelados en el primer cuadro de su carrera (la prueba lo mide: el reloj del clip sigue en 1 después de 12 frames corriendo). Arreglarlo es una línea, pero toca la simulación (cambia `clipTime` durante la carrera); se deja para cuando lo apruebes.

**Debilidades conocidas** (TODO: VERIFICAR jugando):
- Animaciones, orden y cuadros de impacto elegidos a ojo.
- El atuendo cambia entre clips (así lo pidió el usuario).
- Nombre, ficha e historia PROVISIONALES.
- Nombres de los golpes PROVISIONALES: la entrega no nombra ninguno (el JSON y el LEEME solo traen coordenadas y grupos). Los normales llevan el nombre que usa el resto del elenco. Los especiales tienen nombres descriptivos puestos aquí, con la misma convención genérica: "Gancho ascendente" ya lo usan otros 19 personajes, "Patada voladora" 17, "Barrida" 3 y "Embestida" 2. Solo "Golpe de palma" y "Puñetazo de carrera" son nuevos. TODO: VERIFICAR con el usuario.
- Daños, empujes y avances = DISEÑO, no medidos de un juego.
- Las hojas se reducen con LANCZOS y el resultado depende de la versión de Pillow. Medido: con Pillow 12.0.0, `build_peleadora --check` da DESACTUALIZADO. Los datos de juego del char.json (cajas, pivotes, tiempos) salen idénticos; solo cambian los sha256 de las 4 hojas. Cambia entre 0.4 % y 1.7 % de los píxeles, todos de borde casi transparente (alfa ≤ 25 donde el color cambia mucho), y la diferencia visible máxima es 14/255 en pocos píxeles. `build_personaje_maestro` también da DESACTUALIZADO con Pillow 12 (golpes.png y char.json); ese no se analizó a fondo. Regenerar con Pillow 13.

**Herramientas nuevas de este día**: `tools/manifiesto_sha256.py` (regenera y comprueba `MANIFEST_SHA256.txt` desde `git ls-files`) y `tools/empaquetar_pc.py` (ZIP para PC con su propio manifiesto, comprobado extrayéndolo en limpio).

## 2026-12-12 — Semillas (poses extra) + Personaje maestro (nuevo, provisional)

### ZIPs recibidos (2026-12-11)
5 ZIPs; 3 eran duplicados exactos de entregas anteriores y no se reprocesaron:
- `villano_sprites_uniforme.zip` → byte-identical al zip de Don Garravas (ya integrado).
- `joven_kof_atlas.zip` → byte-identical a la entrega del 2026-12-03 (ya integrado).
- `diego_cancha_entrega_2.zip` → mismo contenido que el del 2026-11-15; solo trae una imagen `REVISION.png` nueva, archivada en `sources/entregas_2026-12-11/`.

### Semillas — poses extra (animaciones nuevas)
ZIP `semillas_animaciones_1.zip` (archivado con SHA-256). Script: `python3 -I tools/integrar_semillas_20261211.py` (`--check`).
- 3 clips nuevos: `dizzy` (8 cuadros, 8 fps, en bucle), `ko_fall` (8 cuadros, 10 fps, se queda en el último), `victory_pose` (8 cuadros, 8 fps, sin bucle).
- Hoja nueva `assets/combat/semillas/semillas_poses_extra.png` (8×3 celdas de 130×130); `semillas.char.json` actualizado.
- Clips anteriores (idle, walk, crouch_guard, damage_fall, run, etc.) sin cambio.

### Personaje maestro (nuevo, provisional)
ZIP `atlas_maestro_personaje.zip` (archivado con SHA-256). Script: `python3 -I tools/build_personaje_maestro.py` (`--check`).
Id interno: `personaje_maestro`. Nombre visible: **"Personaje nuevo" — PROVISIONAL** (el usuario no ha dado nombre definitivo).

**Limpieza del atlas** (venía con auras cortadas por la cuadrícula, manchas negras sólidas y piezas sueltas en la celda vecina):
- `desvanecer_cortes`: fade suave en el borde de cada celda, radio 24 px; protege el cuerpo (componente oscura más grande); la aura (píxeles brillantes o muy azules fuera del cuerpo) se desvanece por distancia (smoothstep).
- `restos_oscuros`: elimina manchas negras sólidas (≥150 px, max-RGB ≤6, borde ≥20 % vacío) + 2 px de orla oscura. Corrigió los frames 196, 202 y 203.
- `PEGADO`: piezas flotantes de un frame que tocan el borde de otro frame se reasignan al frame correcto (umbral 20 px de contacto). Devolvió los tops del aura del súper que aparecían bajo la fila de embestidas.
- `DESTELLO`: ráfagas de puño que cruzaban la cuadrícula se recortan a 60 px del borde izquierdo, fuera del cuerpo, y se mueven al frame anterior. Corrigió los pares 210→211, 211→212, 212→213 y 202→203.
- `PROT_MIN`: si una pose sobresale del idle menos del 2 % de su silueta, la caja de golpe se mide en la franja frontal. Se usó en `atk_rush[4]` (sobresale 19 px) y `atk_super[7]` (66 px).
- `FADE = 24`: banda de cross-fade del proyectil ensanchada de 8 a 24 px; borde más suave.

**Clips** (23, nombres reales del char.json):
- Movimiento y reacciones (13): idle, walk, run, crouch_guard, jump_mobility, hurt, damage_fall, down, ko_fall, recovery_pose, victory_pose, dizzy, front_grab (agarre).
- Normales (6): atk_lp (puño), atk_hp (golpe fuerte), atk_lk (patada), atk_hk (patada fuerte), atk_jk (patada aérea), atk_sweep (barrida).
- Especiales y súper (4): atk_proj (bola), atk_upper (gancho), atk_rush (embestida), atk_super (súper).

**Comandos** (PROVISIONALES, elegidos por analogía con el elenco; TODO: VERIFICAR jugando):
- P = Puño · K = Patada · →+P = Golpe fuerte · →+K = Patada fuerte · K en el aire = Patada Aérea.
- Agarre: cubrirse + P de cerca.
- Especiales: ↓↘→+P = Bola de energía (proyectil) · →↓↘+P = Gancho de energía (antiaéreo) · ↓↘→+K = Embestida de energía · ↓↙←+K = Barrida.
- Súper: ↓↘→↓↘→+P = Súper de energía (barra llena).

**Daños**: base del char.json: puño 12, patada 16, golpe fuerte 20, patada fuerte 22, patada aérea 14, agarre 30, bola 20, gancho 26, embestida 22, barrida 18, súper 55. En el navegador (`maestro_browser.cjs`) midieron 13, 17, 21, 23, 15, 31, 21, 27, 23, 19 y 57: el poder 1.08 se reparte (pega ×√m y recibe ÷√m, `charPow` en `engine/pg_sim.js`), así que el número exacto depende del rival.

**Hitboxes medidas del sprite**:
punch {47, −133, 34, 26} · kick {47, −100, 26, 31} · heavy_punch {47, −131, 34, 30} · heavy_kick {47, −130, 35, 34} · j_kick {47, −87, 29, 52} · agarre hold 70 · bola 46×64, spawn +127/−103 · gancho {−4, −177, 61, 125} · embestida {5, −123, 53, 66} · barrida {47, −29, 27, 25} · súper {5, −148, 70, 95}.

**Equilibrio**: m=1.0 → 41 %, m=1.08 → 50.2 % (torneo CPU nv.3, 3 semillas, 204 peleas). Se eligió 1.08. Detalle en `config.json › balance._docMaestro2026_12_11`.

**Combo audit**: 23/27 (27 cadenas del Personaje maestro; las 4 que fallan son normal→bola_energia, porque la bola arranca en el frame 6 con startup 12, dos frames más que el Joven. No es un error: es fiel al arte). Roster completo 591/600: 5 fallos ya existían (morado 1, gordo 2, el_paisa_sistem 1, personaje_complementario 1) y 4 son los del Personaje maestro.

**Nota Pillow 13**: `build_sofi_vestia_real --check` reporta DESACTUALIZADO (8999 px difieren) en este entorno (Pillow 13.0.0). Bajo Pillow 12.0.0 el mismo check da "al día". La causa es el modo de premultiplicación de LANCZOS en Pillow 13. Vestía no se regeneró: su char.json, FX y fx_library son idénticos. Este entorno también puede causar falsos DESACTUALIZADO en otros generadores que usan LANCZOS; verificar con la venv de Pillow 12 si hay dudas.

**Defectos conocidos** (visuales, TODO: VERIFICAR jugando):
- Halos gris/marrón alrededor de brazos, puños y gorra en algunos frames.
- Flecos rojo/amarillo en los frames de carrera.
- Huecos en el aura donde estaban los bloques azules del fondo.
- Piezas de resplandor sueltas frente a las manos en frames 184/185.
- El aura del súper sigue siendo rectangular (como dibujada), con bordes suaves.
- Banda translúcida al spawnar la bola (1–2 ticks aceptados).
- Frames, orden e índices de golpe elegidos a ojo (TODO: VERIFICAR).
- `hitAnim` reutiliza `azul_explosion`.
- Filas sin uso en el atlas (no se eliminan porque no estorban).
- Nombre, ficha e historia PROVISIONALES.

**Comprobado**: consola limpia (solo aviso de memoria de combates anteriores), todos los golpes en el navegador, dizzy/KO/victoria del Maestro y de Semillas. `--check` al día: build_personaje_maestro, integrar_semillas_20261211, build_fichas, build_joven_kof, build_garravas_final, build_personaje_complementario, sofi_vestia_carga, limpiar_atlas_cachorro, limpiar_lineas_atlas. Desactualizados que ya venían de antes (no se tocaron): integrar_entregas_20261106 (wasirris), build_frame_data (calavera, bigotes), integrar_frames_20261115 (diego_cancha, wasirris), build_reacciones_prototipo.

**Corrección (2026-12-12, después de entregar)**: la primera versión de esta entrada tenía datos escritos de memoria y salieron mal: la barrida decía ↓↓+K, los nombres de clips no eran los del char.json, la victoria de Semillas decía "en bucle" y los 9 fallos de combos decían "ya existían". Arriba ya están los datos verificados contra los archivos. El ZIP de PC de esa entrega llevaba el manifiesto del repo (806 entradas, 422 sin archivo dentro del ZIP); desde ahora el ZIP se arma con `tools/empaquetar_pc.py`, que escribe y comprueba su propio manifiesto.

## 2026-12-03 — Joven elegante (personaje nuevo, provisional)

Pedido del usuario: "También íntegras a este otro personaje" (ZIP `joven_kof_atlas_2.zip` y `joven_kof_atlas.zip`, 2026-12-03). Id nuevo `joven_kof`. El nombre visible **"Joven elegante" es PROVISIONAL**: sale del JSON de la entrega (`"character": "Joven elegante (KOF style)"`). Igual que El Gordo Tacos, se puede elegir (sello PROVISIONAL en la selección) y nunca sale como rival automático.

- Nuevo `tools/build_joven_kof.py` (`--check`). `joven_kof_atlas_2.zip` trae el atlas (8×31 celdas de 424×234) y `joven_kof_atlas.json` (31 animaciones con nombre, pivote y `label_es`). `joven_kof_atlas.zip` trae los cuadros sueltos (`frames/`), 31 GIF y 8 originales. Cada cuadro se recorta a su silueta y se arman 4 hojas con celda uniforme (base, suelo, golpes, largos): de 24.6 a 6.96 megapíxeles sin perder resolución. Alto en pantalla como el resto del elenco (idle de 150 px lógicos). Las dos fuentes están archivadas con SHA-256 en `sources/entregas_2026-12-03/`.
- 23 clips hechos con 21 de las 31 animaciones. Las otras 10 no tienen lugar en el motor: caminar atrás, backdash, agacharse, agachado quieto, guardia de pie, recibir golpe agachado, puño bajo, intro, burla y derrota. El motor usa un solo clip para caminar adelante y atrás y otro para agacharse y cubrirse, y no tiene normales agachado.
- Comandos. Los nombres son los `label_es` de la entrega, sin "Especial:", "Súper:" ni "de pie".
  - Normales: P = Puño débil · K = Patada débil · adelante+P = Puño fuerte · adelante+K = Patada fuerte · K en el aire = Patada en el aire (hay que cubrirse de pie).
  - Agarre: cubrirse + P de cerca = Agarre / lanzamiento.
  - Especiales: ↓↘→+P = Bola eléctrica (proyectil) · →↓↘+P = Uppercut eléctrico (antiaéreo, invulnerable al inicio) · ↓↘→+K = Embestida eléctrica · ↓↙←+K = Barrida agachado (baja, derriba).
  - Súper: ↓↘→↓↘→+P = Golpe relámpago (barra llena, con cinemática).
- La bola de los cuadros 5 y 6 del especial se separó del cuerpo y ahora es un proyectil que viaja: `assets/fx/joven_kof_fx.webp` y `joven_kof_bola` en `data/fx_library.json`. Al chocar usa la explosión azul que ya existía (`azul_explosion`; TODO: VERIFICAR si quieres otra).
- Los tiempos salen de los cuadros dibujados con las mismas fórmulas del resto del elenco. Daños, aturdimientos y empujes son de DISEÑO (TODO: VERIFICAR jugando). Las cajas de golpe se midieron del sprite.
- Equilibrio: sin ajuste ganaba 64 %. Con poder 0.86 gana 52 % (torneo de CPU nivel 3 con 3 semillas, 198 peleas suyas). Detalle en `config.json › balance._docJoven2026_12_03`. Ojo: con 1 semilla el mismo valor da 38 %, porque la muestra es chica.
- `tools/build_personaje_complementario.py` ahora reemplaza su entrada del roster en su lugar. Antes la movía al final, y con otro personaje detrás su `--check` nunca quedaba al día. Su salida no cambia.
- Regenerados: fichas del selector (`build_fichas.py`) y `data/offline_assets.json`.
- Comprobado:
  - Pelea en el navegador con consola limpia; cada golpe probado con script (la bola sale, viaja y pega).
  - combo_audit 568/573: el Joven 27/27; los 5 que fallan ya fallaban antes.
  - feel_audit igual al diseño.
  - Determinismo: Joven contra Tobi en los dos lados, dos corridas idénticas cuadro a cuadro.
  - arcade_bosses TODO OK.
  - `--check` al día: build_joven_kof, build_personaje_complementario, build_fichas, build_garravas_final, build_sofi_vestia_real, build_vestia_sofi, sofi_vestia_carga, limpiar_atlas_cachorro, limpiar_lineas_atlas.
- Desactualizados que ya venían de los commits remotos (no se tocaron): build_frame_data (calavera, bigotes), integrar_frames_20261115 (diego_cancha, wasirris), integrar_entregas_20261106 (wasirris), build_reacciones_prototipo (nadia).

## 2026-12-03 — Don Garravas: versión final del jefe

Pedido del usuario: "agrega la versión final de Don Garravas" (ZIP `villano_sprites_uniforme.zip`, 2026-12-02). Confirmado por el usuario: reemplaza el arte del **jefe final** (`garravas`) y su nombre visible pasa a ser **"Don Garravas"**. El id no cambia.

- Nuevo `tools/build_garravas_final.py` (`--check`): la hoja de la entrega (70 cuadros 266x156) es el atlas tal cual; arma los clips y mide las cajas de golpe del sprite. Golpes, daños, tiempos y comandos = los de antes. Fuente archivada con SHA-256 en `sources/entregas_2026-12-02/`; el Garravas anterior completo en `sources/garravas_anterior_2026-12-03/`.
- La hoja no trae nombres de animación: **los cuadros de cada clip se eligieron a ojo** (TODO: VERIFICAR jugando). Sin cuadros de carrera (corre con la caminata rápida) ni de mareo (respaldo del motor). Los cuadros 24-28 miran a la izquierda y no se usan.
- La patada normal pasa de baja a media (la patada dibujada es a media altura).
- Tamaño en pantalla igual que antes (idle de 147 px lógicos).
- Equilibrio: con el arte nuevo ganaba 67 % (el más fuerte); poder 0.893 → 0.82 = 56 % (antes del cambio: 64 %). Los mods de jefe del Arcade (×1.8 vida, ×1.3 daño) no cambian.
- Textos del Arcade: "enfrenta a Don Garravas", "¡Don Garravas ha caído!", "Don Garravas cayó.".
- Se quitaron sus hojas viejas que ya no usaba ningún clip (melee, result, combo); `data/offline_assets.json` y las fichas del selector regenerados.
- Comprobado: todos los `--check` al día; combo_audit 541/546 (igual que antes; Garravas 17/17); arcade_bosses TODO OK; bosses_check solo difiere en las peleas donde sale Garravas (esperado) y todo lo demás idéntico; determinismo de Garravas consigo mismo 3/3; pelea en el navegador con consola limpia y 87 texturas válidas.

## 2026-11-19 — Nombres corregidos

Pedido del usuario: corregir los nombres. Solo cambia el nombre que se ve; los ids internos (carpetas, partidas guardadas, campañas) quedan igual.

| id | Antes | Ahora |
|---|---|---|
| `luchador_v2` | Luchador V2 | Omar Harfuch |
| `gordo` | El Gordo Tacos | El Fanta |
| `personaje_complementario` | Nuevo (sin nombre) | El Gordo Tacos |
| `tatuado` | El Tatuado | Toker |
| `cartel` | El Cartel | El Brayan |

- `data/roster.json` (`name`) y `displayName` de cada `*.char.json`. El del personaje nuevo sale de `tools/build_personaje_complementario.py` (`NAME`), regenerado con el script (el atlas no cambió).
- Alias de URL (`?p1=`): `gordo_tacos`, `el_gordo_tacos` y `el_gordo` ahora llevan al personaje nuevo; se agregaron `el_fanta`, `fanta`, `toker`, `el_brayan`, `brayan` y `omar_harfuch`.
- Sin tocar (no se inventó nada): los apodos y expedientes de la referencia siguen con su arte — El Fanta conserva "Peso pesado" (reo 0888) y El Brayan "El patrón" (reo 0812); los golpes de El Fanta siguen llamándose "Taco Volador", etc. El Gordo Tacos sigue provisional: falta su ficha y su lugar en la historia.
- Comprobado: en la selección se ven los 5 nombres nuevos y ninguno viejo; los alias resuelven; todos los `--check` de generadores al día; `MANIFEST_SHA256.txt` actualizado.

## 2026-11-19 — Poder nivelado, CPU y jefes más accesibles, Sofi seleccionable, Modo Vestía con carga

Pedido del usuario: nivelar el poder de los personajes ("está muy difícil"), dejar a Sofi seleccionable y el Modo Vestía (modo bestia) como especial que se activa con carga.

### Lo medido primero
- `tools/qa_20261106/balance_roster.cjs` (nuevo): torneo todos contra todos con la simulación real (CPU difícil en los dos lados, 1056 peleas). **Antes: de 84 % a 0 % de victorias** (desviación 24.8 puntos).
- Causa (no era el daño, casi igual en todos: 12/16 por golpe): **alcance corto** (Semillas, El Aedillo, el personaje nuevo) o **kits mínimos** (Warriza, Wasita y Don Garras: 1 especial y ningún súper). Además había súpers de un solo golpe de 92–112 de 300.
- `tools/qa_20261106/dificultad.cjs` (nuevo): un "novato" (IA nivel 1) y un "intermedio" (la IA con los valores que tenía la CPU normal) contra cada nivel. **La CPU normal ya le ganaba al novato el 98–100 % desde antes de esta serie.**

### Equilibrio (`data/config.json › balance`, `engine/pg_sim.js`)
- Cada personaje tiene un **poder m**: pega ×√m y recibe ÷√m (en un intercambio la proporción es m_A/m_B, pero los golpes quedan con números normales: el puño básico va de 10 a 18). Aplica a golpes, proyectiles, agarres y daño en guardia.
- **Tope de súpers y ocultos**: 60 y 72 de daño total (todos sus golpes).
- Calibrado automático (`tools/qa_20261106/calibrar_balance.cjs`): torneos repetidos que acercan a cada uno al 50 %, quedándose con la mejor vuelta medida.
- **Resultado (CPU difícil): de 84–0 % a 64–39 %; desviación 24.8 → 6.8 puntos.** Con CPU normal (no calibrada ahí): 24.9 → 13.3.
- La lista de comandos muestra el daño real (con el equilibrio, contra un rival neutro).

| Personaje | Antes | Ahora |
|---|---|---|
| negrito_nito | 84 % | 59 % |
| cadena | 83 % | 58 % |
| bigotes | 81 % | 50 % |
| garravas | 80 % | 64 % |
| gasu_harlequin | 80 % | 55 % |
| gordo | 77 % | 50 % |
| personaje_08 | 75 % | 56 % |
| mateo | 72 % | 44 % |
| luchador_v2 | 72 % | 58 % |
| morado | 67 % | 41 % |
| carmesi | 66 % | 45 % |
| pocheche | 64 % | 48 % |
| sofi | 62 % | 50 % |
| cochibomba | 61 % | 52 % |
| morado_urbano | 58 % | 39 % |
| wasirris | 56 % | 59 % |
| tobi | 52 % | 39 % |
| nadia | 50 % | 55 % |
| calavera | 50 % | 42 % |
| mecanico | 45 % | 52 % |
| tatuado | 45 % | 45 % |
| pocheche_tijeras | 42 % | 48 % |
| cartel | 39 % | 55 % |
| el_paisa_sistem | 38 % | 53 % |
| valentina_niebla | 34 % | 39 % |
| regente | 31 % | 61 % |
| diego_cancha | 30 % | 47 % |
| semillas | 22 % | 52 % |
| personaje_complementario | 14 % | 53 % |
| el_aedillo | 11 % | 47 % |
| warriza_wasa | 5 % | 41 % |
| wasita | 5 % | 41 % |
| don_garras | 0 % | 53 % |

### Dificultad
- CPU (`data/config.json › ai.levels`, valor nuevo `punish` = cuánto castiga golpes fallados): normal react .48→.40, combos .5→.4, castigo .5→.3; difícil react .8→.62, combos .85→.7, castigo .9→.7, MAX .04→.03.
- Medido: el "intermedio" gana **72 %** contra la normal (antes ~50 %, era su propio nivel) y **25 %** contra la difícil; el "novato" **47 %** contra la fácil. Contra la normal el "novato" sigue perdiendo: esa referencia es más pasiva que cualquier persona; para empezar está la CPU fácil.
- **Jefes del Arcade**: sub-jefa Sofi ×2 vida ×2 daño → **×1.5 / ×1.3**; jefe final Garravas ×2.5 / ×1.7 → **×1.8 / ×1.3** (también en Equipos). `arcade_bosses.cjs` actualizado: TODO OK.

### Sofi seleccionable
- `data/roster.json`: sin `hidden` ni etiqueta SECRETA; aparece en la selección desde el primer arranque (verificado con el almacenamiento vacío). Su combate de sub-jefa en el Arcade sigue igual (con los modificadores nuevos).

### Modo Vestía con carga (`tools/sofi_vestia_carga.py`, `--check`, `--revert`)
- Antes se activaba **solo** a media vida. Ahora es un **súper**: ↓↘→↓↘→ + Patada con la **barra llena**, una vez por ronda (`engine/pg_sim.js`: un move `transformsInto` no se repite si ya está transformada). La CPU también puede usarlo.
- `autoTransform` queda guardado en `_autoTransformAntes` (para revertir). Arte, golpes y chispas no cambian.
- Pruebas: `vestia_carga.cjs` (nueva: sin barra no sale; con barra sí; no se repite; ya no se activa sola), y `vestia_test`, `vestia_seq` y `vestia_real` adaptadas a la activación con comando: se transforma y pelea con el moveset y las chispas Vestía.

### Pendiente / límites
- Todo el equilibrio se midió **con la IA**, no con personas: TODO: VERIFICAR jugando. Un personaje puede sentirse distinto en manos humanas (por ejemplo, el alcance pesa más contra la IA).
- Warriza, Wasita y Don Garras siguen teniendo un kit mínimo (sin arte para más golpes): se compensan con poder, no con movimientos.
- El Modo Vestía conecta 3 de sus 5 golpes de cerca (lanza al rival y los últimos pasan por debajo); ya ocurría antes.

## 2026-11-16 (3) — Cachorro (antes "Personaje 08"): hojas sin sombra ni cuadrícula · líneas sueltas del roster

Pedido del usuario: pulir los atlas, sobre todo el de 08, que en realidad se llama **Cachorro**; en algunas poses se veía la cuadrícula y tenía una sombra pintada.

### Nombre
- `data/roster.json` (`name`) y `displayName` del char.json: **Cachorro**. El id interno sigue siendo `personaje_08` (no cambian rutas, campañas ni guardados).

### Hojas de Cachorro (`tools/limpiar_atlas_cachorro.py`, `--check`)
- **Medido:** en `specials.png`, `personaje_08_hidden_specials.png` y `personaje_08_combo_sequences.png` había (1) una **silueta plana azul marino** detrás del personaje (en los agarres, el cuerpo del rival, que el juego ya dibuja) y (2) **líneas finas** del mismo azul y en tonos grises formando marcos dentro de las celdas (la cuadrícula). La base, golpes, resultados y poses nuevas estaban limpias.
- Los remolinos de energía usan **la misma paleta** azul (~26 tonos), así que no se podía borrar por color. Se separa por **forma**: interior sólido del azul (apertura de 5 px), píxel por píxel, salvo lo que esté a menos de 5 px de un brillo de energía; más tramos rectos largos y delgados oscuros o grises.
- Resultado: tramos de cuadrícula **392 → 9** en especiales, **18 → 0** en el oculto, **34 → 0** en combos; ~208 mil píxeles de sombra fuera.
- Dos cuadros que **solo** dibujaban la silueta del rival quedaron vacíos (`spinning_throw[8]` = final del agarre de comando y `combo_body_grab[17]`): en su animación se repite el cuadro anterior (el original queda en `_vaciados` dentro del clip).
- Originales intactos en `sources/atlas_originales_2026-11-16/` (`ORIGEN_SHA256.txt`); el script siempre parte de ellos.
- Las hojas se guardan en el **mismo formato** que su original (`tools/_png_formato.py`): las de paleta siguen en paleta y solo cambia el índice de los píxeles borrados. Comprobado: en las 7 hojas los únicos píxeles distintos al original son los borrados, y todas pesan igual o menos que antes (en RGBA pesaban hasta 3 veces más).

### Líneas sueltas en el resto del roster (`tools/limpiar_lineas_atlas.py`, `--check`)
- Auditoría nueva `tools/qa_20261106/auditar_atlas.py` (146 hojas). Regla prudente: se borra un tramo recto oscuro y delgado solo si está **suelto** (nada del dibujo a 2 px), junto con sus puntas difuminadas en la misma franja.
- Cambiaron 4 hojas: **Bigotes** (atlas y resultados), **Cartel** y **Carmesí**. Eran las rayas de "sombra de piso" pintadas bajo los pies en saltos y caídas, que en el juego **flotaban** con el personaje (el juego ya dibuja su propia sombra, que se achica con la altura).
- No se tocaron: hojas de otros generadores (las que llevan `sha256`, El Paisa y el personaje nuevo) ni las rayas pegadas a los pies en poses de pie.

### Verificado (salida real)
- Navegador (`tools/qa_20261106/cachorro_browser.cjs`): súper, especial de energía y agarre de comando de Cachorro con comandos reales, congelando en cuadros concretos: sin sombra ni cuadrícula y con los remolinos intactos. Sin errores de página. Evidencia: `qa/entrega_20261106/cachorro_atlas_limpio.jpg`.
- Generadores al día; las fichas del selector no cambiaron (el busto sale de la base, que no se tocó).

### Pendiente / límites
- Quedan 9 tramos en especiales de Cachorro: pegados al personaje o a los efectos; borrarlos arriesgaría cortar dibujo.
- La auditoría marca "color plano" en hojas de Diego y Regente: es su ropa negra, no una sombra; no se tocó.
- El personaje nuevo provisional tiene rayas de piso bajo los pies (63 tramos), pero su hoja sale de `tools/build_personaje_complementario.py`: hay que corregirlo ahí.

## 2026-11-16 (2) — APK de Android compilado y RETO BLUETOOTH (dos teléfonos)

Pedido del usuario: el juego con todas las mejoras, listo para Android, y la opción de retar por Bluetooth.

### APK (compilado aquí, verificado; NO probado en un teléfono)
- Proyecto nuevo `android/` (Gradle, AGP 8.7.3, compileSdk/targetSdk 35, minSdk 24 = Android 7). **No es el proyecto `ANDROID/` del usuario** (no está en el repo): `applicationId` nuevo `mx.legendofpresos.juego` y firma propia, así que se instala APARTE de cualquier versión anterior y no la actualiza.
- `MainActivity.java`: WebView a pantalla completa, horizontal, pantalla siempre encendida, modo inmersivo. Sirve el juego desde los assets del APK con origen `https://appassets.androidplatform.net/assets/` (equivalente a WebViewAssetLoader, sin dependencias externas: Maven Central respondía 429). Botón Atrás = Esc del juego. `AndroidBridge.playHaptic` = vibración nativa por tipo de golpe.
- `BtLink.java`: Bluetooth clásico RFCOMM. Anfitrión visible 120 s con socket inseguro (sin vinculación) y seguro a la vez; invitado: vinculados + búsqueda; conexión con reintento seguro; una línea JSON por mensaje; escritura en un hilo aparte. Permisos de "dispositivos cercanos" (Android 12+) o ubicación (Android 7–11), pedidos al usarlos.
- El juego NO se copia al repo: la tarea `copyGame` lo toma de la carpeta del proyecto en cada compilación (fuera: sources/ qa/ tools/ docs/ android/). Compilar: `ANDROID_HOME=… tools/build_android.sh`.
- Firma de PRUEBA guardada en `android/firma-prueba.keystore` (la llave debug estándar de Android, contraseña "android"): cualquier APK compilado después actualiza a este sin desinstalar. **No es secreta y no sirve para Play Store.**
- Verificado: `apksigner verify` OK; `aapt2 dump badging` (paquete, SDK y permisos); los **368 archivos del juego dentro del APK son idénticos** (SHA-256) a los del proyecto. Tamaño: 71.5 MB.
- **No se pudo ejecutar** en un emulador (este equipo no tiene virtualización `/dev/kvm`) ni en un teléfono.

### Reto Bluetooth (`engine/pg_net.js`, `engine/pg_game.js`, `engine/pg_frontend.js`)
- Menú › **Reto Bluetooth**: "Crear sala" (1P) o "Buscar rival" (2P) → **sala** con la estética del selector: cada quien elige su luchador, el anfitrión el escenario; "¡Listo!" en los dos → arrancan juntos con la semilla y las reglas del anfitrión.
- **Lockstep**: la simulación es determinista, así que cada teléfono simula la pelea completa y solo se mandan los botones de cada cuadro (un entero). Retardo de entrada: 3 cuadros (50 ms). Si la entrada del rival no ha llegado, se espera (no se adivina). Cada 60 cuadros se compara una huella del estado; si difiere, se corta la pelea y se avisa (no se oculta).
- En red la pausa NO congela (el otro seguiría esperando): ofrece seguir o abandonar. Desconexión o abandono: se corta y se avisa ("Tu rival abandonó el reto.", "Se perdió la conexión…"). Al terminar, resultado y de vuelta a la sala para la revancha.
- En el navegador (sin APK) el modo explica que necesita la app de Android: un navegador no puede conectar dos teléfonos por Bluetooth.
- Arreglado de paso: el menú ahora tiene 7 tarjetas; los títulos largos se achican solos hasta caber (medido en 6 tamaños de pantalla).

### Pruebas (salida real)
- `tools/qa_20261106/net_browser.cjs`: dos pestañas con el transporte de prueba (`game.html?net=test`), cada lado jugado por la IA a través de la red. Pelea COMPLETA: **1960 cuadros comparados, 0 distintos**; resultados coherentes (una vio "Perdiste 0–2" y la otra "¡Ganaste! 0–2"); aviso al desconectarse.
- `tools/qa_20261106/apk_bridge_browser.cjs`: los archivos EXTRAÍDOS del APK servidos en `/assets/game.html` (la misma ruta del WebView) + un `AndroidBridge` simulado que se comporta como `BtLink.java`. El juego usa el transporte "bt"; **3495 cuadros comparados, 0 distintos**; vibración llamada; Atrás en pelea abre la pausa del reto; abandono avisado.
- Regresión: menú→pelea (teléfono y PC), controles táctiles, entrega 2026-11-15, ocultos 12/12, combos 540/546, jefes OK, IA sin errores, generadores al día.

### Límites (honestos)
- **Bluetooth real sin probar**: falta probarlo con dos teléfonos. Puntos de riesgo: permisos según la marca, la búsqueda que algunos teléfonos limitan, la latencia real (si se siente "pesado" se sube el retardo de 3 cuadros) y teléfonos con versiones de WebView muy distintas (la huella avisaría de una desincronización).
- El reto es 1 contra 1 por rondas (no Equipos).
- En el transporte de prueba hubo esperas frecuentes porque las dos pestañas compartían la CPU de este equipo; no es una medición del Bluetooth.

## 2026-11-16 — Selector: fichas de ingreso, carrusel ligero y estética de Puente Grande / Guadalajara

Pedido del usuario: cartas y selector más profesionales, optimizados, fluidos, con estética de calle peligrosa y oscura, Jalisco, el penal de Puente Grande y el crimen organizado de la región.

### Lo que estaba mal (medido)
- **Cada carta descargaba el atlas completo de su personaje** para recortar una cara de ~38 px escalada a 112 (borrosa): **20.3 MB** al abrir la selección.
- **El carrusel reescribía 4 variables de estilo en las 33 cartas en cada cuadro** de desplazamiento (más perspectiva 3D, cartas solapadas con margen negativo y `filter` en cada cara).
- **La carta mostraba "ENERGÍA 1050 / 300"** con el campo `vida` del char.json, pero **el simulador no lo usa**: todos pelean con `fighters.hp` = 300. Era un dato falso.

### Cambios
- **`tools/build_fichas.py`** (nuevo, `--check`): una sola hoja `assets/ui/fichas.webp` (33 bustos 3:4, 257 KB) + `assets/ui/fichas.json`. El busto es la mitad superior de `portrait.body` (la silueta del idle ya medida), sin salirse de ella (nunca entra el cuadro vecino del atlas). Escalado nítido para pixel art (vecino más cercano a múltiplo entero, luego Lanczos). También genera `assets/ui/selector_fondo.webp` (13 KB): la calle del OXXO de Guadalajara, desenfocada y oscurecida de antemano (sin filtros CSS en el teléfono).
- **Carta = ficha de ingreso del CEFERESO**: regla de estatura de foto de filiación de fondo, busto, franja roja "CEFERESO · N.º de reo", placa negra con nombre y alias, sello solo si el roster dice PROVISIONAL o SECRETO, e **iconos de rasgos reales** leídos de sus datos (arrojadizo, antiaéreo, llave de comando, golpe bajo, oculto en MAX). Se quitó la "energía" falsa.
- **Carrusel** (`enableRosterRail`): desplazamiento nativo con imán al centro; solo cambian dos clases (`pg-center` / `pg-near`) en la carta del centro y sus vecinas. El expediente grande se actualiza cuando el carrusel se detiene (110 ms), no por cada carta que pasa. Las vistas previas ya no miden su lienzo en cada cuadro (`ResizeObserver`). Corregido: en Equipos/Torneo la carta del centro no se marcaba (se pintaba antes de que existieran las cartas).
- `setMug` (caras de Equipos, Torneo, VS, HUD de equipos) usa la misma hoja, encajando la celda sin deformarla.
- **Estética del selector**: fondo de calle de Guadalajara de noche con luz de sodio y líneas de monitor; cabecera "CEFERESO N.º 2 · PUENTE GRANDE, JALISCO"; expedientes 1P/2P con pestaña de color y cinta de peligro amarilla y negra; VS inclinado; barra inferior de asfalto con cinta de peligro.
- **No se usó ninguna insignia, logo ni nombre de una organización criminal real**: la ambientación es el penal, la calle y la región (Guadalajara, Jalisco), como en el resto del juego.

### Medido (`tools/qa_20261106/selector_perf.cjs`, Pixel 7 emulado; deslizar 2 s con CPU ×4 más lenta; varía entre corridas)
- Descarga al abrir la selección: **20.3 MB → 1.7–2.8 MB**. Hasta ver todas las caras: ~700 ms → ~90 ms.
- Deslizar: **50–52 fps → 58 fps**; recálculo de estilos **455–481 ms → 89–123 ms**. El peor cuadro sigue variando entre 33 y 67 ms en las dos versiones (es una medición ruidosa); no lo doy por resuelto.
- `menu_flow_browser.cjs` (teléfono y PC), `touch_browser.cjs` y las capturas de Selección, Equipos y Torneo: sin errores. Evidencia: `qa/entrega_20261106/selector_fichas_antes_despues.jpg`.

### Límites
- Los bustos salen del idle de cada personaje: los de pose muy abierta (Personaje 08, Mecánico) quedan más chicos en su ficha.
- Las cartas de Personaje 08 y otros sin perfil muestran "S/N" (sin número de reo): no se inventaron números.
- No probado en un Android físico.

## 2026-11-15 (2) — Controles táctiles v2, IA con comandos reales, menú y selección rehechos

Pedido del usuario: mejores controles para Android sin que los botones estorben, ajuste de escala, IA que haga combos y especiales, y un menú/selector más compacto, estético y fácil para empezar a pelear.

### Diagnóstico (capturas reales en un Pixel 7 emulado, horizontal 863×360)
- La arena ocupaba todo el ancho: el joystick y 7 botones en cuadrícula quedaban ENCIMA de los luchadores (un luchador contra la pared derecha quedaba bajo los botones). "Cajas" (depuración) visible para el jugador.
- Selección: arrancaba con 1P "Personaje 08" y 2P vacío; "Pelear" bloqueado hasta elegir los dos; la fila de 10 escenarios no cabía.
- Menú: descripciones cortadas ("Campaña · 6 co…").
- **Bug del lector de comandos** (motor): ↘ contaba como el primer → del DP. Un ↓↘↘↘→ (mantener ↘ un par de cuadros, lo normal con el pulgar o con palanca) salía como gancho en vez del especial de cuarto de círculo. Medido: antes ↓↘↘↘→+P = `uppercut`; ahora = `fireball`; →↓↘+P sigue siendo `uppercut`.
- **IA**: solo pulsaba el botón de atajo "especial", que siempre lanza el PRIMER especial de la lista (por eso la CPU casi solo hacía la Embestida); nunca hacía un súper por comando ni un oculto.

### Controles táctiles v2 (`engine/pg_touch.js`, `styles/game.css`)
- Joystick **flotante** (aparece donde apoyas el pulgar en la mitad izquierda; si el pulgar se pasa del borde, la base lo sigue) o fijo. 8 direcciones por sectores de 45° con **histéresis de 10°**: los ↓↘→ y →↓↘ salen limpios aunque el pulgar tiemble. Flechas que se iluminan con la dirección activa.
- Botones en **arco estilo arcade**: Puño, Patada, Especial y Súper grandes; Guardia junto al pulgar; MAX (Puño+Especial) y ROD (Puño+Patada) pequeños arriba. Etiquetas P/K/ESP/SÚP o A/B/C/D.
- **Deslizar**: un dedo que pasa de un botón a otro suelta el primero y pulsa el siguiente (encadenar sin levantar el pulgar). Multitáctil real (cada dedo, un botón).
- **Arena despejada** (por defecto): el render (`setSafe` en `engine/pg_render.js`) coloca y escala la arena ENTRE el joystick y los botones, apoyada abajo; el fondo del escenario se amplía alrededor del suelo para cubrir la pantalla (`artBounds`/`zoomBack` en `engine/pg_stage.js`). Opción "Inmersiva" = pantalla completa como antes. Solo dibujo: la simulación no cambia. En la pausa la arena ya no salta de tamaño.
- En táctil: Pausa como icono en la esquina; "Cajas" solo con teclado (F) o Entrenamiento.
- **Opciones › Controles** (pestaña nueva): Controles táctiles, Arena, Tamaño (70–140 %), Opacidad (30–100 %), Joystick flotante/fijo, Diestro/Zurdo, Etiquetas, Zona muerta, Restablecer; con **miniatura a escala** de tu pantalla que se actualiza al cambiar cada opción. Valores nuevos en `engine/pg_store.js`.

### Motor
- `engine/pg_sim.js`: el DP exige un → **puro** al inicio (arreglo del bug de arriba). Cambia la jugabilidad a propósito: ↘↓↘ ya no es atajo de DP.

### IA (`engine/pg_ai.js`, `data/config.json` ai.levels.combo/maxUse)
- **Ejecutor de comandos**: la CPU hace los movimientos reales del personaje (↓↘→, →↓↘, medias lunas, ↓↘→↓↘→) cuadro a cuadro, leídos de SUS datos (`inputs.*`).
- **Confirmación de golpe**: si su golpe conectó, cancela a especial (prefiere uno que derribe), y en difícil a súper o, en MAX, a oculto, respetando las reglas del juego (especial → súper solo en MAX). En guardia, a veces presiona con un especial.
- **MAX** con media barra (difícil), **juggle** (súper/oculto sobre el rival lanzado, en MAX), **antiaéreo** con su gancho real solo contra saltos de verdad, **castigo** de golpes fallados (solo después de que la fase activa del rival pasó sin conectar), zonificación con su arrojadizo real y entradas con su embestida.
- Medido con `tools/qa_20261106/ai_stats.cjs` (24 peleas CPU contra CPU, difícil). Antes → ahora:
  - especiales distintos usados: 7 → 31; por pelea: 1.9 → 6.4;
  - % de especiales que conectan (golpe o guardia): 44 % → 46 %;
  - súpers: 2 → 10; ocultos: 0 → 8; combos de 2+ golpes por minuto: 5.7 → 9.1.
  - El fácil casi no hace especiales (10.7/min, sin combos dirigidos).
  - Errores en dos iteraciones, corregidos antes de entregar: antiaéreo contra rivales que la propia CPU lanzó, "entrada" evaluada cada cuadro desde lejos, y castigo durante el ARRANQUE rival (dos CPU se castigaban en bucle).

### Menú principal y selección (`engine/pg_frontend.js`, capa final de `styles/game.css`)
- Menú v3: marca + **Pelea rápida** (tu último duelo; la primera vez Tobi contra un rival al azar; nunca deshabilitada) + 6 tarjetas de modo con icono SVG. Sin textos cortados en teléfono ni en PC. Medido: del menú a pelear en **3.3 s con un toque** (incluye la pantalla VS).
- Selección: las dos fichas empiezan llenas (Tobi + rival al azar) y **Pelear** queda listo y enfocado; tocar una carta cambia la ficha activa. Escenario en un selector compacto ‹ nombre ›. Botón "Al azar". En teléfono horizontal se ocultan la cabecera y las ayudas de teclado para dar espacio.

### Pruebas (salida real)
- `touch_browser.cjs` (toques reales por CDP en Pixel 7): arena despejada (paredes en x=157 y 616; joystick hasta 136; botones desde 643), ↓↘→+P con joystick = `fireball`, deslizar Puño→Patada OK.
- `menu_flow_browser.cjs` (teléfono y 1280×720): Pelea rápida → combate en 3.3 s; Versus → Pelear sin elegir nada → combate; escenario cambia; salir por Pausa → menú. Consola: solo el 404 de `sw.js`.
- `frames1115_browser.cjs`, `hidden_solo` 12/12, `combo_audit` 540/546 (sin cambios), `arcade_bosses` OK, `cpu_bouts` sin errores.
- Evidencia: `qa/entrega_20261106/controles_menu_antes_despues.jpg`, `opciones_controles.jpg`.

### No hecho / límites
- Probado en Chromium emulando un Pixel 7, **no en un Android físico**. Sin APK.
- En arena despejada los luchadores se ven más chicos (la arena mide ~490 de 863 px de ancho en ese teléfono); la opción Inmersiva lo revierte.
- El "Al azar" y el escenario de Pelea rápida usan `Math.random` en el menú (fuera de la simulación determinista).
- Las demás pantallas (Equipos, Torneo, Resultados) conservan su estilo anterior.

## 2026-11-15 — Sensación de combate: tiempos coherentes en especiales, multi-golpes, guardia y entrega "frames trabajadas"

Pedido del usuario: pulir combos, cancelaciones y que los cuadros del personaje y de los golpes concuerden, que cada impacto tenga reacción, incluyendo los especiales ocultos. Durante el trabajo llegó además el ZIP `frames_trabajadas_legend_of_presos.zip` (3 partes).

### Lo que se midió primero (herramienta nueva `tools/qa_20261106/feel_audit.cjs`, simulación real)
Por golpe de suelo: ventaja en golpe y en guardia, cuántos impactos conectan, y las cadenas que solo existen en MAX. Problemas reales encontrados:
- **157 golpes de 25 personajes** (casi todos los especiales, súpers y ocultos) seguían el reloj del clip: un especial de 3 poses a 15 fps duraba 12 frames en total. Resultado: **148 de 267 golpes quedaban a favor (≥0) en guardia**, incluidos **21 ganchos invulnerables "seguros"** (+4 en guardia). Visualmente: preparación y recuperación de 1 frame por pose.
- Golpes con varios impactos dibujados que pegaban una sola vez (p.ej. el puño de Personaje 08 dibuja 3 puños en las poses 2, 4 y 6).
- **Bug de guardia**: en un golpe BAJO de varios impactos, el 2º impacto bloqueado borraba el "agachado" del defensor y el 3º entraba aunque siguiera cubriéndose abajo.
- **Proyectil → súper en MAX no salía nunca**: el "contacto" que habilita la cancelación solo lo marcaba el cuerpo a cuerpo.

### Cambios
- **`data/frame_data.json` + `tools/build_frame_data.py`** (idempotente; `--check`; `--revert` deja los char.json byte a byte como estaban): pasa esos 157 golpes a tiempos explícitos (`frames` + `activeIdx`, el mismo sistema de los normales de `data/normals.json`). Clases de DISEÑO (TODO: VERIFICAR jugando): especial (8/3/16, −5 en guardia), especial lanzador o invulnerable (4/4/22, −14), especial bajo (7/3/18, −8), proyectil (10/2/16), súper (5/4/26, −14), oculto (5/4/30, −16). El arranque nunca baja de 2 frames por pose de preparación dibujada. hitstun/blockstun se calculan para la ventaja objetivo; derribos y lanzadores conservan su hitstun. Cada move guarda su definición anterior en `_clipTiming`. No cambian cajas, daño total, clips ni arte. Se saltan `sofi.modo_vestia` y `el_paisa_sistem.super` (los escriben sus propios generadores).
- Impactos no seguidos (`[2,4,6]`) → **multiHit**, uno por grupo, con el daño repartido (el total no sube): Personaje 08 puño y patada, patada de Wasirris.
- **Motor (`engine/pg_sim.js`)**:
  - en tiempos explícitos, `hitFrames` limita qué cuadros de la fase activa pegan (`[]` = solo lanza proyectil);
  - el proyectil se marca con `_spawned` (antes `moveFrame=-99`, que rompía los moves con tiempos explícitos);
  - la guardia agachada se conserva durante el bloqueo y, manteniendo Guardia, se puede cambiar alta/baja (como KOF);
  - si el proyectil conecta mientras su dueño sigue en el especial que lo lanzó, cuenta como contacto (cancelación a súper en MAX). Ventana: activo + 10 frames (`projectileCancelExtra`).
  - La caja de depuración (F) respeta `hitFrames`.
- `tools/qa_20261106/combo_audit.cjs`: especial ⇒ súper y X ⇒ oculto ahora se miden en MAX (es la regla del juego, `hit.superCancel="max"`). Antes se medían sin MAX y contaban como combos falsos: el gancho duraba tan poco que el súper salía DESPUÉS y alcanzaba al rival cayendo.

### Entrega "frames trabajadas" (2026-11-15)
- ZIP reconstruido de las partes 001+002+003 (la 003 llegó dos veces, idéntica). SHA-256 en `sources/entregas_2026-11-15/ORIGEN_SHA256.txt`. Se archivó **solo lo nuevo**: lo de Personaje 08 y la base/mareo/K.O./victoria de Wasirris es idéntico byte a byte a `sources/entregas_2026-11-06/`.
- `tools/integrar_frames_20261115.py` (idempotente, `--check`; después correr `build_frame_data.py`):
  - **Tobi y Diego Cancha**: `dizzy`, `ko_fall` y `victory_pose` de 8 cuadros (atlas `<id>_poses_extra.png`). Escala = alto del idle del atlas base / 520 px (lo que declara la entrega). Diego no tenía ni mareo ni K.O. propios. Lo anterior queda en `_prev`. `build_reacciones_prototipo.py` ya no pisa clips marcados `_entrega`.
  - **Wasirris, Sentencia Firme**: 16 cuadros, cuerpo + capa FX compuesta (atlas `wasirris_sentencia.png`, misma escala que sus poses del 06-11). Impacto en los cuadros 8-9 (el manifest marca el 8). Caja **medida** de la palma + destello del cuadro 8 (antes 150 px de ancho: pegaba a 220 px sin moverse; ahora avanza 78 px durante el dash dibujado en el sitio y conecta hasta 160). Se quitaron los FX sueltos del clip viejo de 6 cuadros (ahora vienen dibujados). Lo anterior en `_prev`.
- **Defecto de la fuente, no corregido**: en varias hojas el personaje cambia de tamaño entre cuadros. Diego `dizzy` 0-3 y `victory_pose` 0-3 son ~15 % más chicos que 4-7; en Tobi, `dizzy`/`victory_pose` 4 y 7 son más grandes. En bucle se nota como un "latido". Medidas en `python3 -I tools/integrar_frames_20261115.py --report`. Se arregla en el arte, no aquí.

### Resultado (salida real)
- `feel_audit.cjs`: golpes a favor en guardia **148 → 37 de 267** (los que quedan son casi todos jabs, +1 por diseño); ganchos seguros **21 → 0**; multi-golpe **18/18** conectan todos sus impactos; cadenas en MAX que combean **82/95 → 91/95**. Las 4 que faltan: barrida/embestida ⇒ súper (el rival queda tendido e intocable, como en KOF) y Mateo `tajo_descendente ⇒ ultimo_turno_ex` (lo genera un script que no está en el repo). Reporte completo en `qa/entrega_20261106/sensacion_combate_REPORTE.txt`.
- `combo_audit.cjs` con la regla real: **540/546, exactamente las mismas cadenas que antes** (sin regresiones; 0 referencias rotas).
- `hidden_solo.cjs`: **12/12** ocultos salen y pegan en MAX. `juggle_roster.cjs`: 28/31 (igual). `test_moves` El Paisa, `complementario_moves`, `arcade_bosses`: OK. `cpu_bouts` (Tobi, Wasirris, Diego, Nadia, Personaje 08 contra 3 rivales): todas terminan sin errores.
- Navegador (`tools/qa_20261106/frames1115_browser.cjs`): Sentencia Firme con comando real (↓↘→↓↘→+P), 92 de daño; mareo, K.O. y victoria nuevos de Tobi y Diego. Consola: solo el 404 conocido de `sw.js`. Evidencia: `qa/entrega_20261106/wasirris_sentencia_firme_en_juego.jpg`, `tobi_diego_mareo_ko_victoria_en_juego.jpg`.
- **La jugabilidad CAMBIA a propósito** (`determinism.cjs` ya no da idéntico): los especiales duran más y son castigables. El cambio de motor por sí solo (sin los datos nuevos) se verificó idéntico cuadro a cuadro en 6 peleas.
- Generadores al día: `build_frame_data`, `integrar_frames_20261115`, `integrar_entregas_20261106`, `build_reacciones_prototipo`, `build_sofi_vestia_real`, `build_personaje_complementario`, `build_vestia_sofi`.

## 2026-11-14 — Transformación de Sofi (Modo Vestía): recorte rehecho, sin cuadrícula

**El usuario reportó por segunda vez que al transformarse "se ve el grill". Tenía razón y la entrega anterior estaba mal.** Yo había revisado el atlas solo sobre fondo oscuro. Sobre fondo claro `sofi_vestia.png` mostraba: las líneas grises del borde de cada celda, restos del número de la esquina, agujeros en el traje y las botas, el aura como mancha sólida con hoyos, y los cuernos del frame de abajo (ver `qa/entrega_20261106/sofi_transformacion_ANTES_fondo_claro.jpg`).

**Causas, medidas en la hoja fuente:**
- Las celdas no forman una rejilla uniforme: las líneas verticales van cada ~206 px, y las horizontales están en 8, 213, 422, 609, 803, 1004 y 1235 (filas de 186 a 230 px). El script anterior cortaba cada 209 px desde 0.
- Borrar "los grises" por color no puede separar un brillo translúcido pintado sobre una cuadrícula, y además abría agujeros en el cuerpo.

**`tools/build_vestia_sofi.py` reescrito** (idempotente, `--check`; solo usa `sources/entregas_2026-11-07/sofi_modo_vestia_36f.png`):
- Detecta las líneas reales de celda y corta por dentro.
- **Cuerpo opaco** con su color original: lo más oscuro que el fondo, lo brillante que no es morado/magenta, y lo que eso encierra.
- **Huecos de fondo** (entre las piernas): solo si coinciden casi exacto con el tono del fondo y forman una zona de 60 px o más. Así las botas grises no se confunden con fondo.
- **Aura translúcida**: su alfa es cuánto se aleja del gris del fondo, con el color despremultiplicado.
- **Sombra y humo oscuro**: negro translúcido calculado sobre la luminancia suavizada al tamaño del cuadro, para que el patrón no pase.
- Borra el número de la esquina y los trozos sueltos que tocan el borde (vecinos).
- Mismo formato de salida (6x6, celda 180): el `char.json` y la simulación no cambian.

**Intento descartado:** un mate por dos fondos con la hoja transparente del usuario (`sofi_vestia_36f_transparente.png`). No sirve: esa hoja no es el arte sobre negro (sus colores son los de la hoja con cuadros y su alfa depende del brillo), y la falda y el traje salían semitransparentes.

**Verificación:** atlas completo sobre fondo claro y sobre rojo (`sofi_transformacion_fondo_claro.jpg`, `sofi_transformacion_fondo_rojo.jpg`) y secuencia dentro del juego frente al OXXO (`sofi_transformacion_en_juego.jpg`, `tools/qa_20261106/vestia_seq.cjs`): sin cuadrícula, líneas ni números; cuerpo sólido. Consola limpia salvo el 404 de `sw.js`.

**Límites que quedan:** la sombra del piso sale punteada porque así está dibujada en la fuente; el humo de los frames 26 a 31 queda como nube gris suave; en los frames 9 a 11 las medias muestran zonas claras que no pude confirmar si son rasgaduras del arte.

## 2026-11-13 (3) — Personaje nuevo (provisional) + estructura de historia entre combates

Respuestas del usuario: el ZIP es un personaje nuevo, el del overol naranja también, y de la historia "primero la estructura".

### Personaje nuevo del ZIP `ATLAS_MAESTRO_PERSONAJE_COMPLEMENTARIO` (33 jugables)
- Entra como **provisional** (id `personaje_complementario`, nombre de relleno "Nuevo (sin nombre)"): se puede elegir, pero no sale como rival automático. **Falta su nombre**, su ficha y su lugar en la historia.
- Lo genera `tools/build_personaje_complementario.py` (idempotente, `--check`): atlas de 90 cuadros (celdas 192, sin reescalar), `char.json` y alta en `data/roster.json`.
- **Tiene:** espera, caminar, correr, salto, guardia agachada, golpe recibido (3 poses), caída (5), derribado, levantarse (5), K.O. (7), festejo; puño, patada, patada alta, rodilla aérea, Embestida (↓↘→ + puño), Barrida baja que derriba (↓↙← + patada) y súper Descarga (↓↘→↓↘→ + puño, estallido en el sitio).
- **No tiene** (la fuente no trae esos cuadros, así que quedan desactivados o con el respaldo del motor): puño fuerte, puño aéreo, agarre y mareo.
- Cajas de golpe medidas del sprite con el método de El Paisa. Tres avisos: la rodilla aérea y la embestida no sobresalen de su pose previa, y su caja es la franja frontal del cuadro. Tiempos y daños de diseño: **TODO: VERIFICAR** jugando.
- La propia fuente avisa que 155 de sus 165 cuadros son generados y que el aura morada viene pegada al cuerpo. Aquí el aura solo se usa en el súper.
- Verificación:
  - `tools/qa_20261106/complementario_moves.cjs`: TODO OK. Cada golpe de comando conecta a su distancia y no pega fuera de alcance (el súper llega a 90 px).
  - `test_moves.cjs`: puño, patada, patada alta, barrida y rodilla aérea conectan. Su caso "super" falla porque coloca al rival a 120 px, fuera del alcance de este súper.
  - `cpu_bouts.cjs`: 12 peleas terminan sin errores; ganó 3 de 12 (entra flojo).
  - Navegador (`complementario_browser.cjs`): aparece en la selección, 94 texturas válidas, consola limpia.
  - Evidencia: `qa/entrega_20261106/personaje_nuevo_en_juego.jpg` y `personaje_nuevo_animaciones_fuente.jpg`.

### Historia entre combates: estructura lista, sin textos
- `data/story.json`: un capítulo por combate del Arcade (6), con `tag`, `title`, `sub` y `bg`. Hoy los 6 son **relleno marcado** (`placeholder: true`).
- Los de relleno **no se muestran** en el juego normal. Para verlos mientras se escriben: `game.html?story=draft`. Para publicar uno: escribir sus textos y borrar la línea `placeholder`.
- Pantalla de capítulo: `storyBeat` en `engine/pg_frontend.js`, con la estética de la intro; se avanza con Continuar, Enter o Esc. Enganche en `engine/pg_game.js` (`storyBeat`, `arcadeNextMatch`): sale antes del VS, una vez por combate (no se repite al reintentar), y si el combate se salta, su capítulo también. Equipos usa los mismos capítulos.
- Si `story.json` falta o está mal, el Arcade sigue igual.
- **No se escribió nada de la Toxi Familia:** no hay canon en el proyecto. La intro y el final siguen como estaban.
- Verificación (`tools/qa_20261106/story_browser.cjs`): en modo normal el Arcade va directo al VS; en borrador sale el capítulo 1 y Continuar lleva al VS. Consola limpia. `arcade_bosses.cjs` sigue en TODO OK. Evidencia: `qa/entrega_20261106/historia_capitulo_borrador.jpg`.

### Sin integrar
- **Personaje del overol naranja:** el usuario confirmó que es nuevo, pero solo hay una imagen de su hoja de golpes. Falta su atlas en ZIP y su nombre.

## 2026-11-13 (2) — Conectar y recibir golpes: auditoría + vibración del golpeado

**Qué ya hacía bien el motor.** La pose de impacto se dibuja exactamente durante los cuadros activos del golpe (`framePhase` en `engine/pg_sim.js`: preparación, impacto y recuperación se reparten sobre `startup/active/recovery`, sin depender de los fps del clip). No había desfase que corregir.

**Auditoría de poses** (`tools/qa_20261106/audit_poses.py`, resultado en `qa/entrega_20261106/auditoria_golpes_y_reacciones.txt`). De 32 jugables:
- 30 no tienen mareo propio y 22 no tienen caída de K.O. propia.
- 13 reciben el golpe con una sola pose (o con el respaldo del motor).
- 6 tienen menos de 3 poses distintas por golpe: Nadia, Garravas, Regente, Don Garras, Wasita y Warriza Wasa. En ellos el golpe es "pose neutra, impacto, pose neutra".
- Esto solo se arregla con arte por personaje. La hoja de referencia del usuario (overol naranja) pide 5 o 6 poses por golpe.

**Mejora para todos, sin arte nuevo: el golpeado vibra en la pausa de impacto.**
- `engine/pg_render.js` (`_spriteFor`): durante el `hitstop`, el sprite del que recibió el golpe se desplaza de lado a lado en frames alternos; el que pega queda quieto en la pose de impacto.
- Valores en `data/config.json`, `render.hitShake`: 3 px si recibió el golpe, 1.5 px si lo bloqueó, y se apaga en los últimos 4 frames. Respeta la calidad de efectos. Son de diseño: **TODO: VERIFICAR** jugando.
- Solo dibujo: la posición de la simulación no cambia. Jugabilidad idéntica cuadro a cuadro (`determinism.cjs`, Tobi contra Nadia y Sofi contra Garravas).
- Navegador (`tools/qa_20261106/hitshake_browser.cjs`): en 43 muestras con pausa de impacto el golpeado vibró en las 43 (máximo 3 px) y el atacante en ninguna; fuera de la pausa, nadie. No salió ningún bloqueo en la muestra, así que la variante de 1.5 px no se vio.

**Recibido y sin integrar** (`sources/entregas_2026-11-13/`, con SHA-256):
- `ATLAS_MAESTRO_PERSONAJE_COMPLEMENTARIO.zip`: 165 frames de un personaje robusto de chamarra negra y pantalón caqui. No coincide con nadie del roster y nada dice quién es.
- Hoja de golpes del personaje de overol naranja: su atlas no está en el repo y tampoco coincide con nadie.
- **Historia de la Toxi Familia:** no hay nada escrito en el repo. No se inventó; falta que el usuario la cuente.

## 2026-11-13 — Frames rescatados de la otra versión del repo (prototipo de la raíz)

**Qué se revisó.** El usuario pidió revisar los frames de las versiones de Manus y GPT. En el repo solo hay otra versión: el prototipo de la raíz ("Puente Grande · Arcade Club", `public/assets/characters/`, 20 personajes, 41 hojas). La rama `copilot/kin-of-presos2` es `main` sin `legend-of-presos/` y no trae nada propio. Ningún archivo dice de qué herramienta salió cada versión.

**Resultado de la comparación (41 hojas):**
- 7 hojas son idénticas píxel a píxel a los atlas del juego (Nadia, Regente, Semillas y Tobi; diferencia media menor a 2).
- Las hojas base de Bigotes, Cadena, Calavera, Cartel, Cochi, Gordo, Mecánico, Morado y Pocheche son el mismo paquete que el juego ya reempaquetó. Cadena, Calavera y Morado ya tienen sus hojas de especiales y K.O. Esto se revisó a ojo, no celda por celda.
- **Lo que sí faltaba:** hojas de reacciones (1448x1086) que el juego nunca integró.

**Integrado** con `tools/build_reacciones_prototipo.py` (idempotente, `--check`; corte por componentes en `tools/_seg_reacciones.py`):

| Personaje | Antes | Ahora (atlas `reacciones`) |
|---|---|---|
| Nadia | golpe 1 pose, caída 2 poses repetidas, levantada 3, sin K.O. propio | golpe 2, caída 4, derribada, levantada 6, K.O. 6 |
| Regente | caída 2 poses repetidas, levantada 3, sin K.O. propio | caída 3 poses distintas, derribado, levantada 6, K.O. 4 |
| Tobi | levantada 3, sin mareo ni K.O. propio | levantada 6, **mareo con estrellas** (4), K.O. 3 |

- Cada figura se llevó a la escala del atlas base del personaje (figura de pie de la hoja = alto del idle base).
- `recovery_pose` y `damage_fall` conservan su duración exacta (más poses, más fps), porque el motor mide la levantada con ese clip. Jugabilidad idéntica cuadro a cuadro en 5 peleas (`determinism.cjs`).
- Navegador (`tools/qa_20261106/reacciones_browser.cjs`): texturas válidas, consola limpia; se vieron en pelea el golpe y el K.O. de Nadia, y la levantada y el mareo de Tobi.
- Evidencia: `qa/entrega_20261106/reacciones_prototipo_clips.jpg` y `reacciones_prototipo_<id>.jpg` (hojas con cada figura numerada).

**No integrado, y por qué:**
- **Hoja "garravas/atlas_02" (bestia-rata):** el Garravas del juego es un hombre de gabardina y Don Garras va de traje. Ese arte no corresponde a ningún personaje del roster. Falta que el usuario diga de quién es.
- **Semillas:** sus figuras se tocan en vertical y el corte automático no es fiable; además ya tiene caída de 9 poses y levantada de 5.
- **Mateo:** la hoja es de su arte anterior (hoy usa el de El Sable).
- **Callejero, Oscuro, Don Gorrón, El Killer de la Fez 104 y El Moco:** no están en el roster. Meterlos es agregar personajes nuevos (golpes, cajas, nombres), no rescatar frames.
- **Tobi, filas 6 a 9** (aura de poder, barrida, puños con estela): varias figuras se tocan y habría que cortarlas a mano.
- La elección de poses es decisión de integración: **TODO: VERIFICAR** con el usuario (tabla `SPEC` del script).

## 2026-11-10 — Chispas de impacto del Modo Vestía (FX del usuario)

- Se usan los **43 FX morado/carmesí** del mismo ZIP (`POCHECHE_FX_PURPURA_CARMESI`). Son efectos sueltos de una sola hoja; `tools/build_sofi_vestia_real.py` toma 24 y arma 6 chispas: `vestia_impacto`, `vestia_zarpazo`, `vestia_garras`, `vestia_cruz`, `vestia_barrido` y `vestia_estallido`.
  - Página `assets/fx/sofi_vestia_fx.webp` (WebP sin pérdida, 1024x1294, 1.06 MB). Solo se carga si Sofi pelea.
  - Entradas `sofi_vestia_fx` y `vestia_*` en `data/fx_library.json`.
  - Tamaño relativo restaurado deshaciendo `content.scale`, como en los frames del personaje.
- **Cuándo salen**: cada golpe de Sofi declara `hitAnimVestia` en su char.json. La simulación la usa **solo si quien pega está transformada** (`engine/pg_sim.js`, chispa del golpe). La propia transformación (`modo_vestia`) usa `vestia_garras` como `hitAnim`.
  - Asignación: puño, Estrella y Giro → zarpazo · golpe fuerte y Empuje → garras · patada → impacto · patada media → cruz · Embestida (baja) → barrido · súper → estallido. **TODO: VERIFICAR** con el usuario.
- `engine/pg_loader.js` (`fxRefsOf`) carga también `hitAnimVestia`.
- Solo cambia el dibujo del FX: la jugabilidad sale idéntica cuadro a cuadro (Sofi contra Tobi, Garravas y Nadia, y Tobi contra Garravas, `determinism.cjs`). Sin transformación, el FX es el mismo objeto que antes.
- **Navegador** (`tools/qa_20261106/vestia_real.cjs`):
  - Se cargan las 6 chispas Vestía.
  - En una pelea de CPU contra CPU salieron cruz, zarpazo, impacto y garras.
  - Barrido y estallido existen, pero la CPU no hizo esos golpes en la muestra.
  - Consola limpia salvo el 404 de `sw.js`.
- Evidencia: `qa/entrega_20261106/sofi_vestia_chispas_escala.jpg` (cada chispa a escala del juego junto a Sofi transformada) y `qa/entrega_20261106/sofi_vestia_chispa_en_juego.jpg`.

## 2026-11-08 (2) — Jefes consolidados · Modo Vestía con arte real

### Jefe final: nunca se salta y también es jefe en Equipos
- **Bug (1 vs 1)**: si elegías a **Garravas**, la batalla del jefe final se filtraba ("el rival eres tú") y el Arcade terminaba en Nadia **sin jefe final**. Ahora el jefe final **nunca se salta**: se pelea el espejo Garravas vs Garravas, con sus mods. La sub-jefa sí se sigue saltando si juegas con Sofi (regla que ya existía).
- **Equipos**: el combate 6 (Mateo, Cochi Bombis, Garravas) no tenía nada de jefe. Nuevo campo `memberMods` en `data/campaigns.json`: **solo Garravas** recibe ×2.5 vida (750) y ×1.7 daño; Mateo y Cochi pelean normales. Esto corrige lo que se dejó en la entrada anterior ("no se tocó porque el mod afectaría a los 3"): ahora el motor admite modificadores **por integrante**.
- **Garravas en tu equipo**: antes se reemplazaba por otro luchador y el combate seguía diciendo "JEFE FINAL" sin jefe. Ahora el jefe se queda (espejo) y solo se reemplaza a los demás que coincidan.
- Motor (`engine/pg_sim.js`): `mods[lado].members[i]` (`modsOf`, `modFor`, `dmgMul`, `resetRound`; en Equipos el que entra nace con la vida de SU modificador). Sin `members` el objeto y el resultado quedan **idénticos** a antes. `engine/pg_game.js`: `copyBattle`/`arcadeStart`/`arcadeNextMatch`.
- Verificación:
  - `tools/qa_20261106/bosses_check.cjs`: TODO OK. 1 vs 1 y Equipos (sin mods, con mods de lado, sub-jefa) son idénticos cuadro a cuadro contra el motor anterior; `members` produce lo mismo que los mods de lado; en Equipos la vida máxima es Mateo 300, Cochi 300 y Garravas 750.
  - `tools/qa_20261106/arcade_bosses.cjs` corre las funciones reales de `pg_game.js`: TODO OK. Contra el código anterior falla el caso "eliges a Garravas", así que el bug existía de verdad.

### Modo Vestía de Sofi con arte REAL (atlas del usuario)
- **Fuente**: `POCHECHE_ATLAS_MASTER_GAME_READY.zip`. El nombre dice Pocheche, pero el usuario aclaró que es Sofi en Modo Vestía (se ve: cuernos, traje negro con rojo, garras). Trae 103 frames y 43 FX. Está archivado intacto en `sources/entregas_2026-11-08/` con SHA-256.
- **Reemplaza el recoloreado morado provisional**. Los 19 clips `*_vestia` (idle, caminar con 8 frames, correr, salto, guardia, golpe recibido, caída, derribado, levantarse, victoria, golpes, patadas, 4 especiales y súper) usan el atlas nuevo `assets/combat/sofi/sofi_vestia_real.png` (54 frames, celda 176). Se borraron `sofi_vestia_moveset.png` y `tools/build_sofi_vestia_moveset.py`.
- Lo genera **`tools/build_sofi_vestia_real.py`** (idempotente, `--check`). El script corrige problemas medidos en la fuente:
  1. **Escala por frame**: cada frame venía estirado a 220 px de alto, así que una pose agachada medía lo mismo que una de pie. Se deshace con su `content.scale` y una referencia de pie por secuencia. Resultado: de pie 112 px (igual que la base) y guardia agachada 88 px (la base mide 87).
  2. **Fondo blanco atrapado** entre las piernas y entre mechones en `hurt` y `kick` (7 791 y 2 853 píxeles casi blancos). Se borró.
  3. **Cuerpo nunca 100 % opaco** (alfa mediano entre 247 y 252 en varias hojas). Se subió a 255 con un factor de 1.01 a 1.03.
  4. **Ancla en las botas** y no en el centro de la caja, para que el pie de apoyo no patine en las patadas.
- **Sincronía con la simulación**: cada clip `*_vestia` conserva el número de frames y los fps de su clip base. Solo caminar y golpe recibido cambian, y esos no marcan golpes. Así el frame activo dibujado cae en el mismo tick que el golpe. Determinismo: Sofi contra Tobi, Garravas y Nadia sale idéntico cuadro a cuadro contra la versión anterior.
- **Legibilidad**: el único golpe bajo de Sofi (Embestida de cuernos, `guardType: low`) usa el barrido deslizante, para que se vea bajo. Los altos usan poses de pie.
- La asignación pose → golpe es decisión de integración (**TODO: VERIFICAR** con el usuario). La tabla está en `MAP` del script, con el nombre de cada frame fuente en `_src` del clip.
- **Navegador** (`tools/qa_20261106/vestia_real.cjs`, Sofi CPU vs Tobi CPU en OXXO):
  - Sofi se transforma y en la pelea se dibujaron 10 clips `*_vestia` distintos.
  - Las 20 texturas del atlas son válidas.
  - Consola limpia, salvo el 404 de `sw.js` (el archivo no existe en el repo).
  - Evidencia: `qa/entrega_20261106/sofi_vestia_real_en_juego.jpg` y `qa/entrega_20261106/sofi_vestia_real_vs_base.jpg`.
- **No usado**:
  - Los 43 FX de garras morado/carmesí. *(Se integraron el 2026-11-10 como chispas de impacto; ver arriba.)*
  - Las imágenes transparentes de la transformación de 36 frames que llegaron por el chat. Medido: en los frames 4 a 34 cerca de la mitad del cuerpo tiene alfa menor a 230, y el traje negro entre 60 y 97 %, así que se vería el fondo a través de Sofi. Se mantiene el recorte de la hoja de alta resolución. Detalle en `sources/entregas_2026-11-08/ORIGEN_SHA256.txt`.

## 2026-11-08 — Sofi: Modo Vestía pulido + persistente · jefe final

### Modo Vestía de Sofi — arreglos
- **Damero**: el recorte (`tools/build_vestia_sofi.py`) ahora hace una pasada final que quita el fondo de cuadros gris que se asomaba en los bordes. Frames limpios.
- **Escala**: el Modo Vestía se dibuja **~1.15× más grande** que la forma normal (antes medía igual y se veía chico). Para no romper la sincronía vista/simulación, la **hurtbox** también crece 1.15× en Modo Vestía (`engine/pg_sim.js`, `hurtboxOf`), así el sprite agrandado y la caja coinciden.
- **Duración**: la transformación pasa de ~2.4 s a **~3.3 s** (clip a 12 fps).

### Modo Vestía ahora es PERSISTENTE (pelea transformada)
- Antes era un ataque único que terminaba volviendo a su traje normal. Ahora, al terminar la secuencia (F01–F32, se quitaron los 4 frames de "volver a normal"), **Sofi queda transformada** (`f.transformed`) hasta el fin de la ronda.
- **Moveset morado**: `tools/build_sofi_vestia_moveset.py` recolorea el atlas base a morado/oscuro (`sofi_vestia_moveset.png`). El `char.json` gana los clips `*_vestia` y el render (`engine/pg_render.js`) los usa cuando `f.transformed`. Así **todas** sus animaciones (idle, caminar, golpes, especiales) se ven en Modo Vestía sin arte nuevo frame a frame — es un recoloreado determinista del arte existente.
- **Buff**: transformada pega **+20 %** de daño (`CFG.vestiaDamageMul`, DISEÑO). La hurtbox más grande la hace también más fácil de golpear (contrapeso).
- Aislado y determinista: `tools/qa_20261106/determinism.cjs` confirma que las peleas **sin Sofi** siguen idénticas cuadro a cuadro (el `transformed`/buff/hurtbox solo afecta a quien está transformado).
- `resetRound` recrea los luchadores → Sofi empieza cada ronda en su forma normal.
- Evidencia: `qa/entrega_20261106/sofi_modo_vestia_persistente.jpg`.

### Jefe final (garravas)
- La batalla del jefe final del Arcade (`data/campaigns.json`, `solo[5]`) gana `tag: "JEFE FINAL"` y `mods {hp: 2.5, damage: 1.7}`: ahora el jefe tiene **750 de vida (×2.5)** y pega más, por encima de la sub-jefa Sofi (×2/×2). Antes peleaba con vida/daño normal. Su kit ya estaba completo (17/17 cadenas de combo, juggle en MAX). En el modo equipos no se tocó (el mod afectaría a los 3 del equipo; 3v3 ya es el reto).

## 2026-11-07 (2) — Sofi: Modo Vestía (transformación automática a media vida)

### Modo Vestía (especial oculto que se auto-activa)
- Arte: 36 frames de la hoja del usuario (`sources/entregas_2026-11-07/sofi_modo_vestia_36f.png`, con SHA-256). Venían sobre un damero gris horneado; `tools/build_vestia_sofi.py` lo recorta (conservando el aura morada del personaje) y normaliza a la escala de Sofi (×0.61, figura cara-pies ≈ idle base). Resultado: `assets/combat/sofi/sofi_vestia.png` (atlas 6×6, celda 160, anclado a los pies).
- `char.json`: atlas `vestia` + clip `modo_vestia` (36 frames, 15 fps) + move `modo_vestia` (súper oculto: invulnerable durante activación+transformación idx0-15, golpea en el ataque de garras idx18-22 y el remate idx25-28, multi-golpe que lanza).
- **Activación automática a media vida**: flag `autoTransform` en el char.json (`{move:"modo_vestia", hpBelow:0.5}`). Nueva lógica en `engine/pg_sim.js` (buscar `autoTransform` / `ragePending`): cuando Sofi cae al 50% de vida o menos, ejecuta el Modo Vestía **una vez por ronda**, en el primer frame en que puede actuar (si está en hitstun/aire, espera). `resetRound` recrea los luchadores, así que se rearma cada ronda.
- **Aislado**: el cambio de motor solo actúa sobre luchadores con `autoTransform` (solo Sofi). Verificado con `tools/qa_20261106/determinism.cjs`: 3 peleas sin Sofi (tobi/mateo, el_paisa/p08, cadena/calavera) salen **idénticas cuadro a cuadro** entre el motor anterior y el nuevo.
- Verificado en navegador (escenario OXXO): Sofi se transforma sola a media vida, es invulnerable en la transformación, las garras + explosión conectan (combo de 2-3, lanza al rival) y vuelve a su traje normal al terminar. Consola limpia (salvo el aviso de `sw.js`). Evidencia: `qa/entrega_20261106/sofi_modo_vestia_secuencia.jpg`.
- Frame-data, caja y daños del move = **DISEÑO**, TODO: VERIFICAR jugando.

### Sofi es un personaje GENERADO
- `sofi.char.json` lo genera `tools/build_sofi.py` (no está en este repo). El Modo Vestía se añadió **a mano** sobre el char.json generado (marca `_vestia_added`). Si regeneras Sofi con tu `build_sofi.py`, reincorpora el bloque del Modo Vestía (atlas `vestia`, clip/move `modo_vestia`, `autoTransform`) a `tools/specs/sofi_spec.json`.

### Auditoría de los 2 ZIP (especiales.zip, especiales_2.zip): NO aportan
- `especiales.zip` (61 archivos): 48 son imágenes de QA/revisión (`*_review.png`, `e2e_*.png`, `*_hitboxes.png`, `*_secuencia_juego.png`, `*_superposicion_idle.png`) — reportes, no assets de juego. El resto son hojas fuente crudas (chroma key) de personajes **ya integrados** (Wasirris y su FX azul, jefes) + FX que el juego **ya tiene**.
- `especiales_2.zip` (14 archivos): hojas fuente de jefes/luchadores + FX. 0 coincidencias byte a byte con el juego (son las fuentes sin recortar).
- **Ningún ZIP contiene frames de Sofi ni assets nuevos que falten.** Según el criterio del usuario ("si no aportan mejoras, no"), no se integra nada de los ZIP.

### Frames normales de Sofi (hojas 16+12): no consolidados
- Las hojas normales SÍ se pueden recortar (fondo blanco + outline cerrado), pero son **poses sueltas de pelea sin etiquetar**. Sofi ya tiene todos sus clips; solo una pose (brazo al aire) es claramente de victoria y no alcanza para una animación. Mapear el resto a movimientos sería **inventar**, así que no se tocaron (el usuario pidió "sin inventar"). El Modo Vestía es la consolidación real de Sofi en esta entrega.

## 2026-11-07 — sistema de juggle (combos aéreos estilo KOF 2002)

El motor **ya tenía** el sistema de juggle: un move con `launcher` manda al rival al estado `LAUNCHED` (lo lanza al aire con `pushY`); seguir golpeándolo en el aire suma `juggle++` y el daño decae (`combo.juggleDecay`); al tocar el suelo se resetea. En modo MAX, el launcher se cancela a súper (regla KOF 2002, `hit.superCancel="max"`) y el súper (muchos multi-golpe) remata al rival en el aire.

Auditoría con `tools/qa_20261106/juggle_roster.cjs` (simulación real, cuenta golpes que conectan con el rival sin tocar el suelo):
- **Antes:** 25/28 personajes con launcher lograban juggle; 4 no tenían launcher.
- **Ahora:** 28/30 con launcher logran juggle. Varios hacen combos aéreos largos: el_aedillo 5, gordo y pocheche_tijeras 4, El Paisa / mateo / morado / carmesi 3.

**Habilitado el juggle en 3 personajes editables** (marcando su gancho ascendente como launcher; verificado que NO rompe sus combos — combo_audit 22/22, 7/7, 10/10):
- `semillas`: `uppercut` (Germinación) → launcher (pushY −11). Además su `seismic` (Barrida Sísmica) estaba marcada launcher con `pushY=0` (no lanzaba): corregida a `knockdown` (una barrida derriba, no lanza).
- `wasirris`: `pulso_analitico` → launcher (pushY −10), remata con su súper Sentencia Firme.
- `valentina_niebla`: `paso_fantasma` → launcher (pushY −10), remata con Manto de Niebla.

**El Paisa Sistem** ya tenía buen juggle (uppercut → súper multi-golpe = **3 impactos en el aire**); no necesitó cambios. Evidencia visual: `qa/entrega_20261106/el_paisa_juggle_aereo.jpg`.

**Pendientes (NO tocados — son personajes generados por scripts `build_*.py` que no están en este repo; editarlos a mano se perdería al regenerar):**
- `don_garras` (jefe provisional): tiene `uppercut` launcher pero sin súper rematador → su juggle necesitaría un seguimiento (salto+aéreo con buen timing, o un súper).
- `sofi` (secreta): su único launcher es el súper `super_festiva`; para juggle necesitaría un launcher no-súper (p.ej. marcar `embestida_cuernos`, que ya es knockdown). Validado en memoria que funciona; aplicarlo requiere su `tools/build_sofi.py`.
- `warriza_wasa`, `wasita` (jefes provisionales): kit reducido, sin gancho ascendente ni súper; no tienen launcher. Necesitarían un move nuevo o marcar uno existente vía su script.
- Reporte completo por personaje: `qa/entrega_20261106/juggle_REPORTE.txt`.

**Cómo se hace un juggle** (para la ficha de comandos / el jugador): activar MAX (Puño+Especial con barra), lanzar con el gancho ascendente (↓↘→+P / →↓↘+P según el personaje) y, en el aire, rematar con el súper (↓↘→↓↘→+P). Fuera de MAX el launcher derriba pero no encadena (fiel a KOF 2002).

Herramientas nuevas en `tools/qa_20261106/`: `juggle_roster.cjs`, `juggle_test.cjs`, `juggle_trace.cjs`, `compose_juggle.py`.

## 2026-11-06 (2) — auditoría de combos/cancelaciones y pulido de El Paisa

Auditoría OBJETIVA de combos, cancelaciones y especiales ocultos de TODO el roster con la simulación real (`engine/pg_sim.js` en Node, determinista). Herramientas nuevas en `tools/qa_20261106/`:
- `combo_audit.cjs`: por cada cadena declarada en `cancelInto`, mide si el 2º golpe conecta (daño real), probando varios timings y distancias.
- `hidden_solo.cjs`: ejecuta cada especial oculto con MAX y confirma que sale y pega.
- `paisa_gaps.cjs`: calidad de los combos de El Paisa (gap entre golpes, si conecta EN hitstun = combo real).
- `combo_trace.cjs` + `compose_combo.py`: generan la tira visual del combo.

**Resultado de la auditoría (el sistema ya estaba sano):**
- Combos/cancelaciones: **505/532 cadenas completan combo; 0 referencias rotas** en todo el roster. Las 27 restantes son por diseño: EX que exigen modo MAX (`_ex`, `contragolpe`, `tiempo_extra_ex`...) o cancelaciones tras un derribo (`tackle ⇒`, `barrida ⇒ super`).
- Especiales ocultos: **12/12 salen y pegan en MAX**, con 3–9 cuadros de animación, cinemática (congelamiento + zoom) e invulnerabilidad.
- Reporte por personaje: `qa/entrega_20261106/combos_cancelaciones_REPORTE.txt`.

**No se tocó el frame data de los 31 personajes existentes**: están validados y funcionan; ajustar su balance a ciegas (sin jugar en Android) sería inventar y arriesgar romperlo.

**Pulido de El Paisa Sistem** (único con frame data de diseño propio de esta entrega):
- `talon_giro`: `startup` 12→10 y `cancelFrames` [13,18]→[11,16], para que el jab (`punch`) lo enlace en combo. Antes `punch ⇒ talon_giro` no conectaba (el rival salía del hitstun antes de la patada); ahora es combo real. Medido con `combo_audit.cjs` y `paisa_gaps.cjs`.
- Tras el ajuste: **23 cadenas de El Paisa son combos reales (0 fallidas)**; las 4 `especial ⇒ súper` restantes requieren MAX (regla KOF 2002, igual para todo el roster).
- Cambio acotado: el diff toca SOLO `el_paisa_sistem.char.json` (vía su spec); ningún otro personaje ni `config.json` cambió.
- Evidencia visual: `qa/entrega_20261106/el_paisa_combo_jab_talon.jpg` (jab → cancela a talón → impacto, golpe a golpe); verificado también en el navegador real.
- El sistema de impacto ya existente (no modificado): hitstop por tipo (súper 14, cabeza 10, fuerte 7, ligero 5), temblor, destello, chispas, contragolpe y multi-golpe.

## 2026-11-06 — frames faltantes, El Paisa Sistem y 2 fondos

Generado por `tools/integrar_entregas_20261106.py` (idempotente; `--check` lo verifica). El arte fuente queda intacto en `sources/entregas_2026-11-06/`, con los SHA-256 de cada ZIP en `ORIGEN_SHA256.txt`.

### Wasirris
- Clips nuevos: `ko_fall` (8 cuadros, 10 fps, se queda tendido), `dizzy` (8, 8 fps, en bucle) y `victory_pose` (8, 8 fps).
- La victoria anterior (2 cuadros del atlas base, 79-80) se guarda en `clips.victory_pose._prev` para poder revertirla.
- Atlas extra `wasirris_poses_extra.png`: 8×3 celdas de 313 px. La entrega (celdas de 640) se reescaló ×0.48906 = idle del atlas base (254 px) / base de la entrega (520 px). Pie medido en y=601/640, ancla 0.939063.
- `portrait.clipBox.victory_pose` recalculado para la vista previa de victoria.

### Personaje 08
- Clips nuevos: `ko_fall` (8, 10 fps) y `victory_pose` (8, 8 fps). Antes no tenía victoria propia y el motor usaba `idle`.
- Atlas extra `personaje_08_poses_extra.png`: 8×2 celdas de 112 px, escala ×0.175 (idle 91 px / 520 px).
- **`dizzy` sigue faltando**: no venía en la entrega. El motor usa su respaldo (`hurt`, y si no, `idle`).
- `down`, el derribo sin K.O., **no se tocó**: sigue siendo el cuadro más bajo de `damage_fall`. Se podría usar el último cuadro de `ko_fall`, pero mezcla dos estilos de dibujo; queda como decisión del usuario.

### El Paisa Sistem (nuevo, `el_paisa_sistem`)
- Atlas `el_paisa_sistem_atlas.png` de 18×12 celdas de 120 px. Es una copia exacta de los 216 cuadros, sin reescalar. `_frameIndex` en el `char.json` dice qué cuadros son de cada animación.
- Anclas por cuadro (`el_paisa_sistem_atlas_anchors.json`): suelo en y=111/120 (según el LEEME). En los 27 cuadros aéreos el ancla va al pie dibujado, para no sumar dos veces la altura del salto.
- `renderScale` 1.6484 = 150 / alto del idle (91 px), la misma norma que el resto del roster (~150 px lógicos).
- Clips que pide el motor: idle, walk, run, crouch_guard, jump_mobility, hurt, damage_fall, down, recovery_pose, ko_fall (cae de frente), victory_pose y front_grab. De las 39 animaciones, 25 entran en clips del motor; las otras 14, que el motor no usa (agachado, rodadas, burla, entrada, etc.), se conservan como clips `extra_*`.
- **Sin `dizzy` propio**: el paquete no lo trae, así que usa el respaldo del motor.
- Golpes (frame data de **DISEÑO**, TODO: VERIFICAR jugando):
  - Normales con los tiempos de `data/normals.json`: Puño Ligero (P), Patada Ligera (K), Puño Fuerte (→+P), Patada Fuerte (→+K), Puño Aéreo y Patada Aérea.
  - Especiales: Embestida de Hombro (↓↘→+P), Uppercut (→↓↘+P, invulnerable y lanzador), Patada de Talón con Giro (↓↘→+K) y Barrida (↓↙←+K, baja, derriba).
  - Súper Combinado (↓↘→↓↘→+P): 4 golpes de 14.
  - Agarre (Guardia+P).
- Nombres de los golpes tomados del LEEME del paquete. Las cajas de golpe se **miden del sprite** en el cuadro de impacto (la extremidad que golpea, + 4 px). Revisión visual en `qa/entrega_20261106/el_paisa_cajas_de_golpe.jpg`.
- Entrada en `data/roster.json` como `playable` (no provisional).

### Escenarios
- "Oxxo — Guadalajara 2" (`oxxo_guadalajara_2`, índice 8) y "Pemex — Guadalajara 2" (`pemex_guadalajara_2`, índice 9).
  - Una sola imagen de 1260×540, copiada byte a byte de la que se adjuntó en el chat.
  - Tema, lluvia y piso mojado copiados de los Oxxo y Pemex que ya existían.
  - Sin halos de luz: no hubo medición.
- Se agregaron **al final** porque las campañas eligen escenario por índice: ningún combate de campaña cambia de escenario.
- Los escenarios Oxxo y Pemex anteriores (con capas y público) **no se tocaron**.

### Datos
- `data/offline_assets.json` regenerado con la misma regla de antes (todo `assets/` menos `icons/` y `.txt`): 302 → 309 entradas. Se verificó primero que esa regla reproducía exactamente la lista original.

### Pruebas ejecutadas (salida real en la entrega)
- **Jugabilidad intacta**: `tools/qa_20261106/determinism.cjs` compara el proyecto original contra el nuevo, CPU nivel 3 contra CPU nivel 3, en 5 peleas completas (wasirris/p08/tobi/calavera/mateo). Vida, posición, estado, golpe, barra, mareo, fase y ronda salieron **idénticos cuadro a cuadro**; solo cambia el clip dibujado (ahora sí se usan `dizzy`, `ko_fall` y `victory_pose`).
- **Golpes de El Paisa**: `test_moves.cjs` → los 12 movimientos salen con su comando y conectan en la simulación real. El súper mete 4 golpes (54 de daño con el decaimiento de combo) a 70–110 px.
- **Robustez**: `cpu_bouts.cjs` → 24 peleas de El Paisa contra 6 rivales, CPU contra CPU; todas terminan, sin errores.
- **Navegador** (Chromium sin pantalla, `run_match.cjs`/`ui_shots.cjs`):
  - K.O. con `ko_fall`, victoria con `victory_pose`, mareo de Wasirris, escenarios 8 y 9, ficha y pantalla de comandos de El Paisa.
  - Consola: solo el aviso de `sw.js` 404 (el archivo no venía en el ZIP). Capturas en `qa/entrega_20261106/`.
- Referencias cruzadas (atlas, clips, golpes y comandos de los 32 jugables; archivos de los 10 escenarios): sin referencias rotas.
- **NO ejecutadas**: `tools/test_sim.js`, `tools/validate_data.py` y `tools/run_regression.sh`, porque no venían en los ZIP. Tampoco se probó en Android.
