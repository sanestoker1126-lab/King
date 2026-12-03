#!/usr/bin/env python3
"""DON GARRAVAS — versión final (entrega del usuario 2026-12-02: villano_sprites_uniforme.zip). Idempotente.
Uso (desde legend-of-presos/):  python3 -I tools/build_garravas_final.py [--check]

Pedido del usuario: "Agrega la versión final de Don Garravas, esta es su versión final". Confirmado por el usuario
(2026-12-03): reemplaza el arte del JEFE FINAL `garravas` y su nombre visible pasa a ser "Don Garravas". El id no cambia
(Arcade, Equipos, historia, balance y partidas guardadas lo siguen encontrando).

Fuente: 70 cuadros 266x156 en una hoja de 12x6 (pivote 133,152 = pie; todos a la misma altura de referencia, 137 px),
mirando a la DERECHA salvo los cuadros 24-28 (miran a la izquierda: no se usan). No trae nombres de animación: la
asignación de cuadros a clips de abajo se hizo A OJO mirando la hoja (TODO: VERIFICAR jugando).

Qué hace:
 - Archiva la fuente en sources/entregas_2026-12-02/ (SHA-256) y, una sola vez, el Garravas anterior (char.json + hojas)
   en sources/garravas_anterior_2026-12-03/ (de ahí parte siempre este script: no acumula cambios).
 - assets/combat/garravas/garravas_atlas.png = la hoja de la entrega tal cual (sin reescalar ni retocar).
 - char.json: clips nuevos; los golpes conservan TODO su diseño anterior (daño, tiempos, comandos, cancelaciones,
   cinemáticas, nombres); solo cambian clip, cuadros de impacto (activeIdx) y caja de golpe (MEDIDA del sprite, mismo
   método que tools/build_personaje_complementario.py). Se borran las hojas viejas que ya no usa ningún clip.
 - Tamaño: el idle mide en pantalla lo mismo que el Garravas anterior (147 px lógicos).
"""
import hashlib, io, json, math, os, shutil, sys, zipfile
import numpy as np
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
TOOL = "tools/build_garravas_final.py"
CID, NAME = "garravas", "Don Garravas"
UPLOAD_NAME = "villano_sprites_uniforme.zip"
SRC_ZIP = os.path.join(ROOT, "sources/entregas_2026-12-02", UPLOAD_NAME)
SRC_SHA = "4243997f7afdee0f04c25b8db9eb996b3cc9f75fcf36e081e84e3294456a63c2"
OLD_DIR = os.path.join(ROOT, "sources/garravas_anterior_2026-12-03")
DST = os.path.join(ROOT, "assets/combat", CID)
OLD_FILES = ["garravas.char.json", "garravas_atlas.png", "garravas_atlas_anchors.json", "garravas_combo_sequences.png",
             "garravas_combo_sequences_anchors.json", "garravas_melee_attacks.png", "garravas_melee_attacks_anchors.json",
             "garravas_result_poses.png", "garravas_result_poses_anchors.json"]
THR, TARGET_H = 40, 147          # alfa mínimo de silueta; alto lógico del idle (= el Garravas anterior)
CHECK = "--check" in sys.argv

# clip -> (índices de cuadro de la ENTREGA, fps, banderas). Elegidos a ojo (TODO: VERIFICAR):
CLIPS = {
    "idle":          ([0, 1, 2, 3, 2, 1], 8, {"loop": True}),
    "walk":          ([12, 13, 14, 15, 16, 17], 10, {"loop": True}),
    "run":           ([12, 13, 14, 15, 16, 17], 16, {"loop": True}),        # sin cuadros de carrera: caminata rápida
    "crouch_guard":  ([18], 8, {"loop": False}),
    "jump_mobility": ([20, 52, 52, 20], 12, {"loop": False}),
    "hurt":          ([48], 10, {"hold": True}),
    "damage_fall":   ([56, 57, 58], 10, {"loop": False}),
    "down":          ([58], 10, {"hold": True, "lying": True}),
    "ko_fall":       ([48, 56, 57, 69], 9, {"loop": False, "hold": True}),
    "recovery_pose": ([60, 59, 47], 10, {"loop": False}),
    "victory_pose":  ([53, 54, 55], 6, {"loop": False, "hold": True}),
    "front_grab":    ([36, 35, 35], 14, {"loop": False}),
    "atk_light":     ([4, 6, 4], 14, {"loop": False}),
    "atk_heavy":     ([37, 38, 39, 36], 14, {"loop": False}),
    "atk_kick":      ([4, 30, 4], 14, {"loop": False}),
    "atk_airp":      ([20, 21, 20], 14, {"loop": False}),
    "atk_airk":      ([20, 22, 20], 15, {"loop": False}),
    "atk_sp1":       ([5, 7, 9, 10, 11, 8], 15, {"loop": False}),
    "atk_upper":     ([18, 19, 51, 4], 15, {"loop": False}),
    "atk_kick2":     ([32, 33, 34, 31], 15, {"loop": False}),
    "atk_sweep":     ([47, 49, 49, 47], 14, {"loop": False}),
    "atk_sp2":       ([62, 63, 63, 62], 15, {"loop": False}),
    "atk_super":     ([39, 40, 41, 42, 43, 44, 45, 46], 16, {"loop": False}),
}
# move -> (cuadros de impacto en su clip, modo de medida). "" = lo que sobresale del frente del idle (a lo sumo 30 % del
# alto); "fx" = TODO lo que sobresale del idle (esfera de energía, sin tope de largo); "aura" = el cuerpo y el efecto enteros, del centro hacia el frente (esfera de energía y estallido).
HITS = {"punch": ([1, 1], ""), "heavy_punch": ([2, 2], ""), "kick": ([1, 1], ""), "j_punch": ([1, 1], ""),
        "j_kick": ([1, 1], ""), "fireball": ([3, 4], "fx"), "uppercut": ([1, 2], ""), "flying_special": ([1, 2], ""),
        "seismic": ([1, 2], ""), "salto_sombra": ([1, 2], "aura"), "super": ([4, 5], "aura")}
# el arte nuevo cambia la altura de algunos golpes: la guardia sigue a lo que se ve
GUARD = {"kick": "high"}   # antes "low" (patada baja); la patada de la entrega (cuadro 30) es a media altura
DROP = ("_clipTiming", "_timing", "hitFrames", "_normals", "_doc", "_measure")


def sha256b(b): return hashlib.sha256(b).hexdigest()
def bbox(a):
    m = a[..., 3] > THR; ys = np.nonzero(m.any(1))[0]; xs = np.nonzero(m.any(0))[0]
    return (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1) if len(ys) else None


def archive():
    """copia la fuente y el Garravas anterior a sources/ (solo la primera vez)"""
    if not os.path.exists(SRC_ZIP):
        sys.exit("falta la fuente %s (cópiala ahí: sha256 %s)" % (SRC_ZIP, SRC_SHA))
    if sha256b(open(SRC_ZIP, "rb").read()) != SRC_SHA: sys.exit("la fuente no coincide con su SHA-256")
    if not os.path.isdir(OLD_DIR):
        if CHECK: sys.exit("DESACTUALIZADO: falta el archivo del Garravas anterior")
        os.makedirs(OLD_DIR)
        for f in OLD_FILES:
            if os.path.exists(os.path.join(DST, f)): shutil.copy2(os.path.join(DST, f), os.path.join(OLD_DIR, f))


def build():
    with zipfile.ZipFile(SRC_ZIP) as z:
        meta = json.loads(z.read("villano_spritesheet_tamano_uniforme.json"))
        sheet_bytes = z.read("villano_spritesheet_tamano_uniforme.png")
    sheet = Image.open(io.BytesIO(sheet_bytes)).convert("RGBA"); A = np.array(sheet)
    CW, CH = meta["cell_width"], meta["cell_height"]; COLS, ROWS = meta["columns"], meta["rows"]
    AX, AY = meta["pivot_px"]
    fr = {f["index"]: f for f in meta["frames"]}
    cell = lambda i: fr[i]["row"] * COLS + fr[i]["col"]                     # índice de la entrega -> celda del atlas
    img = lambda i: A[fr[i]["y"]:fr[i]["y"] + CH, fr[i]["x"]:fr[i]["x"] + CW]
    old = json.load(open(os.path.join(OLD_DIR, "garravas.char.json"), encoding="utf-8"))
    normals = json.load(open(os.path.join(ROOT, "data/normals.json"), encoding="utf-8")); pad = normals.get("hitboxPad", 4)

    clips = {}
    for cname, (frs, fps, flags) in CLIPS.items():
        c = {"atlas": "base", "fps": fps}; c.update(flags); c["frames"] = [cell(i) for i in frs]
        c["_src"] = "cuadros %s de la entrega" % frs; clips[cname] = c
    ib = bbox(img(CLIPS["idle"][0][0])); body_h = ib[3] - ib[1]; rs = round(TARGET_H / body_h, 4)
    REACH = max(8, int(round(0.30 * body_h))); MAXH = int(round(0.40 * body_h)); warn = []

    def measure(clip, hit, mode):
        src = CLIPS[clip][0]; rb = bbox(img(CLIPS["idle"][0][0])); boxes = []   # lo que sobresale del idle
        for lf in range(hit[0], hit[1] + 1):
            a = img(src[lf]); b = bbox(a); m = a[..., 3] > THR
            if mode == "aura": x0, y0, x1, y1 = int(AX), b[1], b[2], b[3]
            else:
                xt = rb[2] if mode == "fx" else max(rb[2], b[2] - REACH); sub = m[b[1]:b[3], xt:b[2]]; ys, xs = np.nonzero(sub)
                if not len(ys):
                    warn.append("%s[%d]: no sobresale del cuadro 0; caja = franja frontal de %d px" % (clip, lf, REACH))
                    xt = b[2] - REACH; sub = m[b[1]:b[3], xt:b[2]]; ys, xs = np.nonzero(sub)
                ys = ys + b[1]; xs = xs + xt
                if ys.max() - ys.min() + 1 > MAXH:
                    tip = np.nonzero(m[b[1]:b[3], b[2] - 1])[0] + b[1]; cy = tip.mean(); keep = np.abs(ys - cy) <= MAXH / 2; ys, xs = ys[keep], xs[keep]
                x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
            boxes.append(((x0 - AX) * rs, (y0 - AY) * rs, (x1 - AX) * rs, (y1 - AY) * rs))
        x0 = min(b[0] for b in boxes); y0 = min(b[1] for b in boxes); x1 = max(b[2] for b in boxes); y1 = max(b[3] for b in boxes)
        hb = {"x": int(math.floor(x0)) - pad, "y": int(math.floor(y0)) - pad, "w": int(math.ceil(x1 - x0)) + 2 * pad, "h": int(math.ceil(y1 - y0)) + 2 * pad}
        if hb["h"] < 20: d = 20 - hb["h"]; hb["y"] -= d // 2; hb["h"] = 20
        if hb["w"] < 16: hb["w"] = 16
        return hb

    moves = {}
    for mname, om in old["moves"].items():
        mv = {k: v for k, v in om.items() if k not in DROP}
        if mname in HITS:
            hit, mode = HITS[mname]; n = len(CLIPS[mv["clip"]][0])
            if hit[1] >= n: sys.exit("%s: impacto fuera del clip" % mname)
            mv["activeIdx"] = hit; mv["hitbox"] = measure(mv["clip"], hit, mode)
            if mname in GUARD: mv["_guardAntes"] = om.get("guardType"); mv["guardType"] = GUARD[mname]
            mv["_measure"] = "%s: caja medida del sprite en %s%s + %d px; daño/tiempos = diseño anterior (TODO: VERIFICAR jugando)" % (TOOL, mv["clip"], hit, pad)
        moves[mname] = mv

    head = int(round(0.42 * body_h)); hx = int(round((ib[0] + ib[2]) / 2 - head / 2))
    f0 = fr[CLIPS["idle"][0][0]]; ox, oy = f0["x"], f0["y"]
    char = {
        "id": CID, "displayName": NAME,
        "source": "ZIP del usuario %s (sources/entregas_2026-12-02/, sha256 %s): 70 cuadros %dx%d, hoja %dx%d. Atlas = la hoja "
                  "tal cual." % (UPLOAD_NAME, SRC_SHA, CW, CH, COLS, ROWS),
        "_generated": "GENERADO por %s desde el Garravas anterior (sources/garravas_anterior_2026-12-03/): no editar a mano." % TOOL,
        "_hitbox_status": "Clips elegidos A OJO de una hoja sin nombres de animación; cajas MEDIDAS; daño, tiempos y comandos = los de "
                          "antes (diseño). Sin mareo propio (respaldo del motor). TODO: VERIFICAR jugando.",
        "frameSize": {"w": CW, "h": CH}, "anchor": {"x": round(AX / CW, 6), "y": round(AY / CH, 6)},
        "pivot_note": "pie en (%d, %d) según la entrega; frames miran a la DERECHA (24-28 miran a la izquierda: sin usar)" % (AX, AY),
        "pivotMode": "frame_bottom_center", "vida": old.get("vida", 1000), "renderScale": rs,
        "_renderScaleDoc": "alto del idle %d px -> %d px lógicos (igual que el Garravas anterior)" % (body_h, TARGET_H),
        "atlases": {"base": {"file": CID + "_atlas.png", "columns": COLS, "rows": ROWS, "anchor": {"x": round(AX / CW, 6), "y": round(AY / CH, 6)}}},
        "style": old["style"], "clips": clips, "inputs": old["inputs"], "moves": moves,
        "portrait": {"atlas": "base", "frame": cell(CLIPS["idle"][0][0]), "head": [ox + hx, oy + ib[1], head, head],
                     "body": [ox + ib[0], oy + ib[1], ib[2] - ib[0], body_h],
                     "_doc": "%s: body = silueta del idle[0]; head = cuadrado de 0.42 x alto en la parte alta." % TOOL},
    }
    return sheet, sheet_bytes, char, warn


def main():
    archive()
    sheet, sheet_bytes, char, warn = build()
    png = os.path.join(DST, CID + "_atlas.png"); cj = os.path.join(DST, CID + ".char.json"); rp = os.path.join(ROOT, "data/roster.json")
    old_png = open(png, "rb").read() if os.path.exists(png) else None
    data = old_png if old_png is not None and Image.open(io.BytesIO(old_png)).convert("RGBA").tobytes() == sheet.tobytes() \
        and Image.open(io.BytesIO(old_png)).size == sheet.size else sheet_bytes
    char["atlases"]["base"]["sha256"] = sha256b(data)
    ctxt = json.dumps(char, ensure_ascii=False, indent=2) + "\n"
    rtxt0 = open(rp, encoding="utf-8").read(); R = json.loads(rtxt0)
    for c in R["characters"]:
        if c["id"] == CID:
            c["name"] = NAME
            c["origen"] = "versión final del usuario (2026-12-02, %s); atlas y char.json de %s" % (UPLOAD_NAME, TOOL)
            c["notes"] = ("JEFE FINAL. Arte final del usuario (2026-12-02); nombre \"Don Garravas\" (usuario, 2026-12-03). Clips elegidos a ojo, "
                          "cajas medidas, daño/tiempos = diseño anterior: TODO: VERIFICAR jugando. GENERADO por %s: no editar a mano." % TOOL)
    rtxt = json.dumps(R, ensure_ascii=False, indent=1 if json.dumps(json.loads(rtxt0), ensure_ascii=False, indent=1) + "\n" == rtxt0 else 2) + "\n"
    stale = [f for f in OLD_FILES[2:] if os.path.exists(os.path.join(DST, f))]
    for w in warn: print("AVISO:", w)
    old_c = open(cj, encoding="utf-8").read() if os.path.exists(cj) else None
    if CHECK:
        ok = data == old_png and old_c == ctxt and json.loads(rtxt) == json.loads(rtxt0) and not stale
        print("al día" if ok else "DESACTUALIZADO"); sys.exit(0 if ok else 1)
    if data != old_png: open(png, "wb").write(data)
    if old_c != ctxt: open(cj, "w", encoding="utf-8").write(ctxt)
    if json.loads(rtxt) != json.loads(rtxt0): open(rp, "w", encoding="utf-8").write(rtxt)
    for f in stale: os.remove(os.path.join(DST, f))           # hojas viejas: quedan archivadas en sources/garravas_anterior_2026-12-03/
    print("%s: atlas %s, %d clips, renderScale %s, hojas viejas quitadas %d" % (CID, sheet.size, len(char["clips"]), char["renderScale"], len(stale)))
    for k, m in char["moves"].items():
        if "hitbox" in m: print("  %-15s %-10s impacto %s caja %s guardia %s" % (k, m["clip"], m["activeIdx"], m["hitbox"], m.get("guardType")))


if __name__ == "__main__":
    main()
