#!/usr/bin/env python3
"""La Tapia (id calavera) con el arte NUEVO de la entrega Aabbc.zip (2026-12-12), hoja luchadora_calavera. Idempotente.

Uso (desde legend-of-presos/):
    python3 -I tools/integrar_tapia_20261212.py                 # escribe
    python3 -I tools/integrar_tapia_20261212.py --check         # solo verifica (sale con 1 si algo está desactualizado)
    python3 -I tools/integrar_tapia_20261212.py --preview DIR   # además deja en DIR tiras viejo/nuevo (no toca el repo)

Qué es la hoja nueva: 40 cuadros en 3 filas (12/15/13) de celdas de 336x300 (pies en y=285), SIN nombres de golpe (su JSON
dice "Falta confirmar qué movimiento es cada fila"). Es el MISMO contenido, cuadro por cuadro y en el mismo orden, que la
hoja vieja del juego assets/combat/calavera/calavera_combo_sequences.png (15x3 celdas de 160x144, filas de 12/15/13),
redibujado a más resolución. Esa hoja vieja es un reempaquetado de cuadros del atlas base y su char.json dice de qué clip
sale cada tramo (clips combo_jab_hopper_swing / combo_super_swing / combo_super_hopper, campo _sources). Así cada cuadro
nuevo tiene su cuadro base sin adivinar; el script además lo comprueba por silueta (ver AJUSTE).

Decisión del usuario (2026-12-12), "Cambiar sus golpes". Como la entrega no nombra golpes para La Tapia, NO se inventa
ninguno: sus golpes (nombres, comandos, tiempos, daños y cajas) quedan igual y solo cambia el DIBUJO de los que tienen
todos sus cuadros en la hoja nueva (ver CLIPS). Siguen con el arte de antes, porque la hoja nueva no los trae: Patada,
Patada fuerte, Corte Sepulcral, Ánima Carmesí, Barrida Sísmica, agarres, caminar, saltar, recibir golpe, K.O. y victoria.

AJUSTE: cada cuadro nuevo se pone ENCIMA de su cuadro base viejo: la escala (de x0.80 a x1.20 de 136/285) y el
desplazamiento (de -20 a 20 px del atlas viejo) que dan la mayor intersección de siluetas (FFT). Así el tamaño, el pivote y
las cajas de golpe (hechas para el dibujo viejo) siguen sirviendo y la simulación NO cambia (solo render). Si un cuadro base
tiene varios cuadros nuevos (la hoja repite tramos), se usa el de mayor coincidencia (IoU). Aborta si alguno elegido queda
por debajo de IOU_MIN. Pivote = el de los cuadros base (pies en la fila 136 de la celda de 160x144).

ELEGIR: cuadros base donde NO se usa el de mayor coincidencia, con su motivo (hoy solo el 51: el cuadro 12 trae la máscara
gris oscuro, distinta de todos los demás; se usa el 30, que la trae blanca).

HUECOS: la hoja nueva trae FONDO BLANCO SIN QUITAR, blanco opaco encerrado por el dibujo: entre mechones de la coleta,
entre coleta y cuello, entre brazo o pierna y el cuerpo, entre lenguas de fuego. En el juego se verían manchas blancas. Cada
zona de HUECOS (cuadro nuevo: [(x, y, tamaño)], px de su celda de 336x300) se hace transparente: la zona casi blanca conexa
que contiene ese píxel más 1 px de borde claro y gris. Criterio, medido zona por zona: blanco NEUTRO (R=G=B), a menudo
255,255,255 exacto, en un hueco entre partes del cuerpo, y transparente u oscuro en el dibujo viejo. NO se toca la cara de
calavera (blanca a propósito, con tinte, casi nunca 255 exacto) ni los brillos de efecto (núcleo lila del fuego y vetas del
fuego de Panteón Final, corte rosa de Ánima Roja, costillas del súper, chispas, estela de la patada aérea). Aborta si una
zona no existe o no mide lo esperado. TODO: VERIFICAR jugando: el núcleo blanco-lila del fuego del cuadro 20 se DEJÓ (está
junto a la mano que toca el piso); los blancos del cuadro 19 (Ánima Roja) se QUITARON (están en los huecos cabeza-brazo y
brazo-cintura, lejos de la mano de donde sale el poder).

Panteón Final usaba la hoja calavera_hidden_specials.png con el ancla del borde de abajo (y=1.0) aunque sus pies están en
la fila 133-135: se veía ~9 px (del atlas) por encima del piso. Con la hoja nueva queda en el piso como los demás cuadros.

Lo de antes queda en `_antes_2026_12_12.clips_de_moves` del char.json (move -> clip viejo); los clips y atlas viejos no se
borran. Para volver: poner esos clips en moves.<move>.clip.
"""
import hashlib, io, json, math, os, sys, zipfile
import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
TOOL = "tools/integrar_tapia_20261212.py"
ENTREGA = "2026-12-12"
SRC_ZIP = ("sources/entregas_2026-12-12b/Aabbc.zip", "e72a746ae50cb53d14d2600296b6ac03dd7fc659f4f1229b0512b3dcd76b16d9")
HOJA = "luchadora_calavera"
CID = "calavera"
COMBOS = ["combo_jab_hopper_swing", "combo_super_swing", "combo_super_hopper"]   # = filas 1, 2 y 3 de la hoja nueva
# move -> clip viejo que se redibuja (todos sus cuadros base están en la hoja nueva)
CLIPS = {"punch": "ref_punch", "heavy_punch": "atk_heavy", "j_punch": "atk_airp", "j_kick": "atk_airk",
         "uppercut": "atk_upper", "anima_roja": "atk_sp1", "super": "atk_super", "panteon_final": "hidden_special"}
ATLAS = "aabbc_hd"
PREF = "aabbc_"
ANTES = "_antes_2026_12_12"
CELL_OLD, PIV_OLD = (160, 144), (80, 136)      # celda del atlas base y su pivote (anclas 0.5 / 0.944444)
PIES_NUEVO = (168, 285)                         # centro abajo de la celda nueva (pies_y del JSON)
ESC_MIN, ESC_MAX, ESC_PASO, DESP = 0.80, 1.20, 0.01, 20
IOU_MIN, IOU_AVISO = 0.65, 0.75
THR, MARGIN = 40, 2
# base -> (cuadro nuevo, motivo): cuando el de mayor coincidencia no sirve
ELEGIR = {51: (30, "el 12 (coincidencia 0.80) trae la máscara gris oscuro, distinta de todos los demás; el 30 (0.77) la trae blanca")}
# cuadro nuevo -> [(x, y, tamaño en px)] de fondo blanco sin quitar (ver HUECOS arriba)
HUECOS = {1: [(168, 48, 17)], 5: [(174, 54, 18)], 8: [(147, 52, 33)], 11: [(157, 144, 118), (121, 120, 17)],
          17: [(131, 58, 144), (95, 230, 16)], 18: [(235, 198, 188), (280, 66, 167), (225, 29, 61)],
          19: [(191, 126, 448), (194, 83, 335), (172, 149, 139)],
          22: [(208, 44, 272), (158, 50, 25), (177, 25, 20), (230, 50, 19), (233, 42, 18)], 23: [(226, 90, 45)],
          26: [(133, 108, 19)], 28: [(138, 64, 323)], 30: [(109, 112, 42), (100, 118, 26)], 34: [(166, 172, 60)],
          35: [(70, 72, 39)], 37: [(114, 62, 113), (129, 43, 37), (142, 30, 22)],
          38: [(143, 237, 152), (127, 260, 29), (154, 217, 28), (255, 200, 32)],
          40: [(194, 141, 558), (173, 99, 361), (82, 82, 271), (228, 134, 27)]}
BLANCO, BORDE_MIN, BORDE_SAT = 215, 150, 60     # casi blanco: canal mínimo > 215 y alfa > 200; borde: claro y gris
CHECK = "--check" in sys.argv
PREVIEW = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None


def sha256b(b): return hashlib.sha256(b).hexdigest()


def bbox(a, thr=THR):
    ys, xs = np.nonzero(a[..., 3] > thr)
    return (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1) if len(xs) else None


def escalar(c, px, py, k):
    """escala x k (LANCZOS premultiplicado) dejando el pivote (px, py) EXACTO en un píxel entero (igual que
    tools/integrar_aabbc_20261212.py). Devuelve (img recortada a lo visible, PX, PY)."""
    P = 8; a = np.pad(c, ((P, P), (P, P), (0, 0))); px += P; py += P; H, W = a.shape[:2]
    X, Y = int(math.floor(px * k)), int(math.floor(py * k)); bx0, by0 = px - X / k, py - Y / k
    ow, oh = int((W - bx0) * k), int((H - by0) * k)
    im = Image.fromarray(a, "RGBA").convert("RGBa").resize((ow, oh), Image.LANCZOS, box=(bx0, by0, bx0 + ow / k, by0 + oh / k))
    o = np.array(im.convert("RGBA")); o[o[..., 3] < 8] = 0
    b = bbox(o, 0); return o[b[1]:b[3], b[0]:b[2]], X - b[0], Y - b[1]


def png_bytes(img, old_path):
    """Si los píxeles no cambiaron se conservan los bytes viejos (Pillow no garantiza bytes idénticos entre versiones)."""
    if os.path.exists(old_path):
        o = Image.open(old_path).convert("RGBA")
        if o.size == img.size and o.tobytes() == img.tobytes():
            return open(old_path, "rb").read()
    b = io.BytesIO(); img.save(b, format="PNG", optimize=True); return b.getvalue()


def offline_list(extra):
    out = set(extra)
    for r, _, fs in os.walk(os.path.join(ROOT, "assets")):
        for f in fs:
            rp = os.path.relpath(os.path.join(r, f), ROOT).replace(os.sep, "/")
            if not (rp.startswith("assets/icons/") or rp.endswith(".txt")): out.add(rp)
    return sorted(out)


def limpiar(n, c):
    """quita el fondo blanco sin quitar del cuadro nuevo n (HUECOS). Devuelve (copia, píxeles hechos transparentes)."""
    if n not in HUECOS: return c, 0
    c = c.copy(); ci = c.astype(int); mn = ci[..., :3].min(-1)
    wh = (ci[..., 3] > 200) & (mn > BLANCO); M = np.zeros(wh.shape, bool)
    for x, y, tam in HUECOS[n]:
        if not wh[y, x]: sys.exit("cuadro %d: (%d,%d) no es casi blanco; ¿cambió la hoja?" % (n, x, y))
        m = np.zeros(wh.shape, bool); m[y, x] = True; pila = [(y, x)]
        while pila:
            a, b = pila.pop()
            for u, v in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if 0 <= u < wh.shape[0] and 0 <= v < wh.shape[1] and wh[u, v] and not m[u, v]: m[u, v] = True; pila.append((u, v))
        if m.sum() != tam: sys.exit("cuadro %d: la zona de (%d,%d) mide %d px y se esperaban %d" % (n, x, y, m.sum(), tam))
        M |= m
    g = M.copy(); g[1:] |= M[:-1]; g[:-1] |= M[1:]; g[:, 1:] |= M[:, :-1]; g[:, :-1] |= M[:, 1:]
    M |= g & (ci[..., 3] > 0) & (mn > BORDE_MIN) & (ci[..., :3].max(-1) - mn < BORDE_SAT)
    c[M] = 0
    return c, int(M.sum())


def silueta(a): return (a[..., 3] > 100).astype(np.float64)


def ajustar(nuevo, viejo):
    """(IoU, escala relativa, dx, dy): escala del cuadro nuevo (x S0 = 136/285) y desplazamiento entero (px del atlas viejo)
    con la mayor intersección de siluetas. Con escala s y desplazamiento d, el punto PIES_NUEVO cae en PIV_OLD + d."""
    S0 = PIV_OLD[1] / PIES_NUEVO[1]; O = silueta(viejo); P = 64
    Op = np.zeros((CELL_OLD[1] + 2 * P, CELL_OLD[0] + 2 * P)); Op[P:P + CELL_OLD[1], P:P + CELL_OLD[0]] = O; FO = np.fft.rfft2(Op)
    im = Image.fromarray(nuevo, "RGBA"); best = None
    for s in np.arange(ESC_MIN, ESC_MAX + ESC_PASO / 2, ESC_PASO):
        k = s * S0; w, h = int(round(nuevo.shape[1] * k)), int(round(nuevo.shape[0] * k))
        N = silueta(np.asarray(im.resize((w, h), Image.BILINEAR)))
        ox, oy = int(round(PIV_OLD[0] - PIES_NUEVO[0] * k)), int(round(PIV_OLD[1] - PIES_NUEVO[1] * k))
        Np = np.zeros_like(Op); x0, y0 = P + ox, P + oy
        xa, ya, xb, yb = max(0, x0), max(0, y0), min(Np.shape[1], x0 + w), min(Np.shape[0], y0 + h)
        Np[ya:yb, xa:xb] = N[ya - y0:yb - y0, xa - x0:xb - x0]
        I = np.fft.irfft2(FO * np.conj(np.fft.rfft2(Np)), s=Op.shape)              # I[dy, dx] = sum O(y+dy, x+dx) N(y, x)
        I = np.roll(np.roll(I, DESP, 0), DESP, 1)[:2 * DESP + 1, :2 * DESP + 1]
        iy, ix = np.unravel_index(np.argmax(I), I.shape); inter = I[iy, ix]
        iou = inter / (O.sum() + N.sum() - inter)
        if best is None or iou > best[0] + 1e-12: best = (float(iou), round(float(s), 2), int(ix - DESP), int(iy - DESP))
    return best


def main():
    zb = open(os.path.join(ROOT, SRC_ZIP[0]), "rb").read()
    if sha256b(zb) != SRC_ZIP[1]: sys.exit("%s: SHA-256 distinto del archivado" % SRC_ZIP[0])
    z = zipfile.ZipFile(io.BytesIO(zb))
    J = json.loads(z.read(HOJA + "_atlas_animaciones.json"))
    S = np.asarray(Image.open(io.BytesIO(z.read(J["spritesheet"]))).convert("RGBA"))
    if (J["celda"]["ancho"], J["celda"]["alto"], J["celda"]["pies_y"]) != (336, 300, PIES_NUEVO[1]): sys.exit("celda inesperada")
    dst = os.path.join(ROOT, "assets/combat", CID); cpath = os.path.join(dst, CID + ".char.json")
    cd = json.loads(open(cpath, encoding="utf-8").read())
    # ---- idempotente: volver a lo de antes y quitar lo de este script
    if ANTES in cd:
        for mv, clip in cd[ANTES]["clips_de_moves"].items(): cd["moves"][mv]["clip"] = clip
    for k in [k for k in cd["clips"] if k.startswith(PREF)]: del cd["clips"][k]
    cd["atlases"].pop(ATLAS, None)
    antes = {mv: cd["moves"][mv]["clip"] for mv in CLIPS}
    if antes != CLIPS: sys.exit("los moves no usan los clips esperados: %s" % antes)

    # ---- cuadro nuevo -> cuadro base (de los _sources de la hoja vieja de combos)
    filas = sorted(J["animaciones"], key=lambda a: a["fila"])
    if [len(a["frames"]) for a in filas] != [12, 15, 13]: sys.exit("filas de la hoja nueva inesperadas")
    pares = []
    for fila, combo in zip(filas, COMBOS):
        base = [f for s in cd["clips"][combo]["_sources"] for f in s["frames"]]
        if len(base) != len(fila["frames"]): sys.exit("%s: %d cuadros base y %d nuevos" % (combo, len(base), len(fila["frames"])))
        if cd["clips"][combo]["atlas"] != "combo_sequences" or any(s["atlas"] != "base" for s in cd["clips"][combo]["_sources"]):
            sys.exit("%s: se esperaba atlas combo_sequences con _sources del atlas base" % combo)
        pares += [(f, b) for f, b in zip(fila["frames"], base)]
    at = cd["atlases"]["base"]; fw, fh = cd["frameSize"]["w"], cd["frameSize"]["h"]
    if (fw, fh) != CELL_OLD: sys.exit("celda base inesperada")
    B = np.asarray(Image.open(os.path.join(dst, at["file"])).convert("RGBA"))
    AN = json.load(open(os.path.join(dst, at["anchorsFile"]), encoding="utf-8"))["anchors"]

    def vieja(b): x, y = (b % at["columns"]) * fw, (b // at["columns"]) * fh; return B[y:y + fh, x:x + fw]

    def nueva(f): return S[f["y"]:f["y"] + f["h"], f["x"]:f["x"] + f["w"]]

    # ---- cuadros base que hacen falta (clip -> cuadros base)
    def base_de(clip):
        c = cd["clips"][clip]
        if c["atlas"] == "base": return list(c["frames"])
        src = c.get("_source") or {}
        if src.get("atlas") == "base" and len(src.get("frames", [])) == len(c["frames"]): return list(src["frames"])
        sys.exit("%s: no se sabe de qué cuadros base sale" % clip)
    necesarios = sorted({b for clip in CLIPS.values() for b in base_de(clip)})
    cand = {}
    for f, b in pares: cand.setdefault(b, []).append(f)
    falta = [b for b in necesarios if b not in cand]
    if falta: sys.exit("cuadros base sin cuadro nuevo: %s" % falta)
    for b in necesarios:
        if (round(AN[b]["x"] * fw, 3), round(AN[b]["y"] * fh, 3)) != PIV_OLD: sys.exit("base %d: ancla distinta de %s" % (b, PIV_OLD))

    # ---- ajuste y elección
    eleg, tabla, avisos, notas = {}, [], [], []
    for b in necesarios:
        r = [(ajustar(nueva(f), vieja(b)), f["frame"], f) for f in cand[b]]
        for (iou, s, dx, dy), n, _ in r: tabla.append((b, n, iou, s, dx, dy))
        if b in ELEGIR:
            sel = [t for t in r if t[1] == ELEGIR[b][0]]
            if not sel: sys.exit("base %d: el cuadro %d de ELEGIR no es candidato" % (b, ELEGIR[b][0]))
            (iou, s, dx, dy), n, f = sel[0]; notas.append("base %d <- cuadro %d elegido a mano: %s" % (b, n, ELEGIR[b][1]))
        else:
            (iou, s, dx, dy), n, f = max(r, key=lambda t: t[0][0])
        if iou < IOU_MIN: sys.exit("base %d: el cuadro nuevo elegido (%d) solo coincide %.2f" % (b, n, iou))
        if iou < IOU_AVISO: avisos.append("base %d <- cuadro %d: coincidencia baja (%.2f); revisar en la tira" % (b, n, iou))
        eleg[b] = (n, f, iou, s, dx, dy)
    sobran = sorted(set(HUECOS) - {e[0] for e in eleg.values()})
    if sobran: sys.exit("HUECOS de cuadros que no se usan: %s" % sobran)

    # ---- colocar: el punto del cuadro nuevo que cae en el pivote viejo, escalado con pivote exacto (ya sin HUECOS)
    S0 = PIV_OLD[1] / PIES_NUEVO[1]; FR, QUIT = {}, {}
    for b, (n, f, iou, s, dx, dy) in eleg.items():
        k = s * S0; ox, oy = int(round(PIV_OLD[0] - PIES_NUEVO[0] * k)), int(round(PIV_OLD[1] - PIES_NUEVO[1] * k))
        px, py = (PIV_OLD[0] - ox - dx) / k, (PIV_OLD[1] - oy - dy) / k
        limpio, QUIT[b] = limpiar(n, nueva(f))
        FR[b] = escalar(limpio, px, py, k)
    L = max(FR[b][1] for b in necesarios) + MARGIN; R = max(FR[b][0].shape[1] - FR[b][1] for b in necesarios) + MARGIN
    T = max(FR[b][2] for b in necesarios) + MARGIN; Bt = max(0, max(FR[b][0].shape[0] - FR[b][2] for b in necesarios)) + MARGIN
    cw, ch = L + R, T + Bt; n = len(necesarios); cols = max(1, int(round(math.sqrt(n * ch / cw)))); rows = (n + cols - 1) // cols
    sheet = np.zeros((rows * ch, cols * cw, 4), np.uint8); idx = {}
    for j, b in enumerate(necesarios):
        o, PX, PY = FR[b]; y0, x0 = (j // cols) * ch + T - PY, (j % cols) * cw + L - PX
        sheet[y0:y0 + o.shape[0], x0:x0 + o.shape[1]] = o; idx[b] = j
    img = Image.fromarray(sheet, "RGBA"); ppath = os.path.join(dst, "%s_aabbc_hd.png" % CID); pdata = png_bytes(img, ppath)
    cd["atlases"][ATLAS] = {
        "file": os.path.basename(ppath), "columns": cols, "rows": rows, "cell": {"w": cw, "h": ch},
        "anchor": {"x": round(L / cw, 6), "y": round(T / ch, 6)}, "sha256": sha256b(pdata),
        "source": "%s: cuadros de %s (Aabbc.zip, celdas 336x300) puestos encima de su cuadro del atlas base (escala y "
                  "desplazamiento por coincidencia de silueta; el cuadro y la coincidencia de cada uno están en _src de sus "
                  "clips). Mismo tamaño y pivote que el atlas base. El fondo blanco que la hoja no quitó (HUECOS del "
                  "script) se hizo transparente." % (TOOL, HOJA)}

    def src(b):
        n, _, iou, s, dx, dy = eleg[b]
        return "base %d <- nuevo %d (x%.2f %+d %+d, IoU %.2f%s%s)" % (
            b, n, s, dx, dy, iou, "; elegido a mano" if b in ELEGIR else "",
            "; %d px de fondo blanco quitados" % QUIT[b] if QUIT[b] else "")
    for mv, clip in CLIPS.items():
        c = cd["clips"][clip]; bs = base_de(clip)
        cd["clips"][PREF + clip] = {
            "atlas": ATLAS, "fps": c["fps"], "loop": c.get("loop", False), "frames": [idx[b] for b in bs],
            "_src": [src(b) for b in bs],
            "_entrega": ENTREGA,
            "_doc": "%s: %s redibujado con la hoja %s (Aabbc.zip); mismos cuadros, orden y fps que %s." % (TOOL, clip, HOJA, clip)}
        cd["moves"][mv]["clip"] = PREF + clip
    cd["_golpes_aabbc"] = ("%s (entrega %s, Aabbc.zip / %s): atlas %s y clips %s* los escribe ese script y cambia moves.<move>.clip "
                           "de %s; no editar a mano. Solo cambia el DIBUJO (decisión del usuario \"Cambiar sus golpes\"; la entrega no "
                           "nombra golpes): nombres, comandos, tiempos, daños y cajas quedan igual. TODO: VERIFICAR jugando."
                           % (TOOL, ENTREGA, HOJA, ATLAS, PREF, ", ".join(CLIPS)))
    cd[ANTES] = {"_doc": "clip de cada move ANTES de %s. Para volver: poner estos clips en moves.<move>.clip (los clips y "
                         "atlas viejos siguen en el archivo)." % TOOL, "clips_de_moves": antes}
    files = {ppath: pdata, cpath: (json.dumps(cd, indent=2, ensure_ascii=False) + "\n").encode("utf-8")}
    op = os.path.join(ROOT, "data/offline_assets.json")
    files[op] = (json.dumps(offline_list([os.path.relpath(ppath, ROOT).replace(os.sep, "/")]), indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    writes = []
    for p, data in files.items():
        old = open(p, "rb").read() if os.path.exists(p) else None
        if p == op and old is not None and json.loads(old) == json.loads(data): continue
        if old != data: writes.append(p)

    print("hoja %s: %dx%d, celda %dx%d, %d cuadros (%d cols)" % (os.path.basename(ppath), img.size[0], img.size[1], cw, ch, n, cols))
    print("coincidencia de silueta (IoU) de cada cuadro nuevo con su cuadro base; * = elegido:")
    for b, nn, iou, s, dx, dy in tabla:
        print("  base %2d <- nuevo %2d  IoU %.3f  escala x%.2f  desplazamiento %+3d %+3d %s" % (b, nn, iou, s, dx, dy, "*" if eleg[b][0] == nn else ""))
    for a in notas: print("  NOTA:", a)
    for a in avisos: print("  AVISO:", a)
    print("fondo blanco quitado: %d zonas en %d cuadros, %d px de la hoja nueva" % (
        sum(len(v) for v in HUECOS.values()), len(HUECOS), sum(QUIT.values())))
    for mv, clip in CLIPS.items(): print("  %-14s %-17s -> %s%s" % (mv, cd["moves"][mv].get("name"), PREF, clip))
    if PREVIEW: preview(cd, img, B, at, fw, fh)
    if CHECK:
        print("al día" if not writes else "DESACTUALIZADO: " + ", ".join(os.path.relpath(w, ROOT) for w in writes)); sys.exit(1 if writes else 0)
    for p in writes:
        with open(p, "wb") as fh_: fh_.write(files[p])
    print("escritos:", ", ".join(os.path.relpath(w, ROOT) for w in writes) if writes else "(nada; ya estaba al día)")


def preview(cd, img, B, at, fw, fh):
    """por clip: fila de arriba el dibujo viejo, abajo el nuevo, cada uno con su pivote (cruz) y el piso (rojo); la caja
    de golpe del move en su cuadro de impacto, igual en los dos"""
    os.makedirs(PREVIEW, exist_ok=True); A = cd["atlases"][ATLAS]; cw, ch = A["cell"]["w"], A["cell"]["h"]
    rs = cd["renderScale"]; Z = 3; W, H, PX, PY = 200, 170, 100, 150
    HS = np.asarray(Image.open(os.path.join(ROOT, "assets/combat", CID, cd["atlases"]["hidden_special"]["file"])).convert("RGBA"))

    def celda_vieja(clip, i):
        c = cd["clips"][clip]; a = cd["atlases"][c["atlas"]]; fr = c["frames"][i]
        cw0 = (a.get("cell") or {}).get("w", fw); ch0 = (a.get("cell") or {}).get("h", fh)
        src = B if c["atlas"] == "base" else HS
        x, y = (fr % a["columns"]) * cw0, (fr // a["columns"]) * ch0
        anc = a.get("anchor") or cd["anchor"]
        if a.get("anchorsFile"):
            anc = json.load(open(os.path.join(ROOT, "assets/combat", CID, a["anchorsFile"]), encoding="utf-8"))["anchors"][fr]
        return Image.fromarray(src[y:y + ch0, x:x + cw0]), anc["x"] * cw0, anc["y"] * ch0

    def celda_nueva(clip, i):
        fr = cd["clips"][PREF + clip]["frames"][i]; x, y = (fr % A["columns"]) * cw, (fr // A["columns"]) * ch
        return img.crop((x, y, x + cw, y + ch)), A["anchor"]["x"] * cw, A["anchor"]["y"] * ch
    for mv, clip in CLIPS.items():
        m = cd["moves"][mv]; n = len(cd["clips"][clip]["frames"]); hb = m.get("hitbox"); ai = (m.get("activeIdx") or [None])[0]
        can = Image.new("RGBA", (W * n, H * 2), (128, 128, 128, 255)); d = ImageDraw.Draw(can)
        for fila, fun in ((0, celda_vieja), (1, celda_nueva)):
            for i in range(n):
                im, ax, ay = fun(clip, i); can.alpha_composite(im, (int(i * W + PX - ax), int(fila * H + PY - ay)))
                d.line([(i * W, fila * H + PY), (i * W + W - 1, fila * H + PY)], fill=(255, 0, 0, 255))
                d.line([(i * W + PX - 5, fila * H + PY), (i * W + PX + 5, fila * H + PY)], fill=(0, 255, 255, 255), width=2)
                d.line([(i * W + PX, fila * H + PY - 5), (i * W + PX, fila * H + PY + 5)], fill=(0, 255, 255, 255), width=2)
                if hb and i == ai:
                    d.rectangle([i * W + PX + hb["x"] / rs, fila * H + PY + hb["y"] / rs, i * W + PX + (hb["x"] + hb["w"]) / rs,
                                 fila * H + PY + (hb["y"] + hb["h"]) / rs], outline=(255, 0, 0, 255), width=1)
                d.text((i * W + 3, fila * H + 3), ("viejo " if fila == 0 else "nuevo ") + str(i), fill=(255, 255, 0, 255))
        can = can.resize((can.width * Z // 2, can.height * Z // 2), Image.NEAREST)
        can.convert("RGB").save(os.path.join(PREVIEW, "tapia_%s_%s.png" % (mv, clip)))


if __name__ == "__main__":
    main()
