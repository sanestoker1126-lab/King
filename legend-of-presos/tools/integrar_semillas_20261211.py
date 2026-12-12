#!/usr/bin/env python3
"""Integra la entrega del usuario del 2026-12-11 para Semillas: mareo (dizzy), caída de K.O. (ko_fall) y festejo (victory_pose).

Uso, desde la raíz del proyecto:
    python3 -I tools/integrar_semillas_20261211.py           # escribe
    python3 -I tools/integrar_semillas_20261211.py --check   # solo verifica (sale con 1 si algo está desactualizado)

Fuente: sources/entregas_2026-12-11/semillas_animaciones_1.zip (se verifica su SHA-256; se lee sin extraer).
Mismo formato y el mismo método que tools/integrar_frames_20261115.py usó con Tobi y Diego Cancha:
  - 3 hojas de 8 cuadros en celdas de 640 px -> atlas assets/combat/semillas/semillas_poses_extra.png (24 cuadros, 8 x 3).
  - Escala = alto del idle del atlas base / 520 px (el manifest dice "altura_referencia_pose_de_pie_px": 520).
  - Pie MEDIDO: mediana del borde inferior de la silueta (alfa > 40) de los 24 cuadros.
  - Clips dizzy / ko_fall / victory_pose con los fps del manifest. El clip anterior queda en `_prev` (victory_pose era el
    cuadro 45 del atlas base; dizzy y ko_fall no existían). Los clips llevan `_entrega: "2026-12-11"`.
  - portrait.clipBox.victory_pose medido del festejo nuevo; data/offline_assets.json con la misma regla de siempre
    (todo assets/ menos icons/ y .txt).
Idempotente: si los píxeles no cambian se conservan los bytes del PNG.
"""
import hashlib
import io
import json
import os
import statistics
import sys
import zipfile

from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
TOOL = "tools/integrar_semillas_20261211.py"
CID = "semillas"
ENTREGA = "2026-12-11"
SRC_ZIP = ("sources/entregas_2026-12-11/semillas_animaciones_1.zip", "ea742ff61674a561a4d2cb84fd06b448ff04e4787d654a62b9bfc93b76b39552")
ZDIR = "entregas/semillas/"
THR = 40
STAND_H = 520            # manifest: altura_referencia_pose_de_pie_px
SRC_CELL = 640
COLS = 8
ROWS = [("dizzy", "semillas__dizzy.png"), ("ko_fall", "semillas__ko_fall.png"), ("victory_pose", "semillas__victory_pose.png")]
CHECK = "--check" in sys.argv
DST = os.path.join(ROOT, "assets", "combat", CID)


def bbox(img):
    return img.getchannel("A").point(lambda v: 255 if v > THR else 0).getbbox()


def png_bytes(img, old_path):
    """Si los píxeles no cambiaron se conservan los bytes viejos (Pillow no garantiza bytes idénticos entre versiones)."""
    if os.path.exists(old_path):
        o = Image.open(old_path).convert("RGBA")
        if o.size == img.size and o.tobytes() == img.tobytes():
            return open(old_path, "rb").read()
    b = io.BytesIO()
    img.save(b, format="PNG", optimize=True)
    return b.getvalue()


def idle_height(cd):
    base = cd["atlases"]["base"]
    fw, fh = cd["frameSize"]["w"], cd["frameSize"]["h"]
    atlas = Image.open(os.path.join(DST, base["file"])).convert("RGBA")
    i = cd["clips"]["idle"]["frames"][0]
    x, y = (i % base["columns"]) * fw, (i // base["columns"]) * fh
    b = bbox(atlas.crop((x, y, x + fw, y + fh)))
    return b[3] - b[1]


def offline_list(extra):
    out = set(extra)
    for r, _, fs in os.walk(os.path.join(ROOT, "assets")):
        for f in fs:
            rp = os.path.relpath(os.path.join(r, f), ROOT).replace(os.sep, "/")
            if not (rp.startswith("assets/icons/") or rp.endswith(".txt")):
                out.add(rp)
    return sorted(out)


def main():
    zp = os.path.join(ROOT, SRC_ZIP[0])
    zb = open(zp, "rb").read()
    if hashlib.sha256(zb).hexdigest() != SRC_ZIP[1]:
        raise SystemExit(f"{SRC_ZIP[0]}: SHA-256 distinto del archivado")
    z = zipfile.ZipFile(io.BytesIO(zb))
    man = json.loads(z.read(ZDIR + "manifest.json"))
    desc = {e["clip"]: e for e in man["entregas"]}
    if man["parametros_tecnicos"]["celda_px"] != [SRC_CELL, SRC_CELL]:
        raise SystemExit("celda de la entrega inesperada")

    cpath = os.path.join(DST, CID + ".char.json")
    txt0 = open(cpath, encoding="utf-8").read()
    cd = json.loads(txt0)
    h_idle = idle_height(cd)
    out_cell = int(round(SRC_CELL * h_idle / STAND_H))
    s_eff = out_cell / SRC_CELL
    total = sum(desc[c]["cuadros"] for c, _ in ROWS)
    nrows = (total + COLS - 1) // COLS
    out = Image.new("RGBA", (COLS * out_cell, nrows * out_cell), (0, 0, 0, 0))
    idx, k, bottoms, heights = {}, 0, [], {}
    for clip, fname in ROWS:
        n = desc[clip]["cuadros"]
        sheet = Image.open(io.BytesIO(z.read(ZDIR + fname))).convert("RGBA")
        if sheet.size != (n * SRC_CELL, SRC_CELL):
            raise SystemExit(f"{fname}: tamaño {sheet.size} inesperado")
        idx[clip], heights[clip] = [], []
        for i in range(n):
            fr = sheet.crop((i * SRC_CELL, 0, (i + 1) * SRC_CELL, SRC_CELL))
            b0 = bbox(fr)
            bottoms.append(b0[3])
            heights[clip].append(b0[3] - b0[1])
            sm = fr.resize((out_cell, out_cell), Image.LANCZOS)
            out.alpha_composite(sm, ((k % COLS) * out_cell, (k // COLS) * out_cell))
            idx[clip].append(k)
            k += 1
    feet = statistics.median_low(bottoms)
    anchor_y = round(feet / SRC_CELL, 6)
    apath = os.path.join(DST, CID + "_poses_extra.png")
    adata = png_bytes(out, apath)
    cd["atlases"]["poses_extra"] = {
        "file": CID + "_poses_extra.png", "columns": COLS, "rows": nrows, "cell": {"w": out_cell, "h": out_cell},
        "anchor": {"x": 0.5, "y": anchor_y}, "sha256": hashlib.sha256(adata).hexdigest(),
        "source": (f"{TOOL}: entrega {SRC_ZIP[0]} (celdas 640) reescalada x{s_eff:.5f} = alto del idle del atlas base "
                   f"({h_idle} px) / {STAND_H} px; pie medido en y={feet}/640. Arte GENERATIVO con revisión artística pendiente "
                   f"(ver manifest.json de la entrega)."),
    }

    def set_clip(clip, c):
        prev = cd["clips"].get(clip)
        c["_entrega"] = ENTREGA
        c["_doc"] = f"Entrega {ENTREGA}. " + " ".join(desc[clip]["descripcion"])
        if prev is not None and prev.get("_entrega") == ENTREGA:     # ya aplicado: se conserva lo de antes (si había)
            prev = prev.get("_prev")
        if prev is not None:
            c["_prev"] = prev
        cd["clips"][clip] = c

    set_clip("dizzy", {"atlas": "poses_extra", "fps": desc["dizzy"]["fps_sugerido"], "loop": True, "frames": idx["dizzy"]})
    set_clip("ko_fall", {"atlas": "poses_extra", "fps": desc["ko_fall"]["fps_sugerido"], "loop": False, "hold": True, "frames": idx["ko_fall"]})
    set_clip("victory_pose", {"atlas": "poses_extra", "fps": desc["victory_pose"]["fps_sugerido"], "loop": False, "frames": idx["victory_pose"]})
    # caja del festejo para el retrato de victoria (px del atlas nuevo, desde el ancla)
    l = r = t = 0
    ay = anchor_y * out_cell
    for i in idx["victory_pose"]:
        x, y = (i % COLS) * out_cell, (i // COLS) * out_cell
        b = bbox(out.crop((x, y, x + out_cell, y + out_cell)))
        l, r, t = max(l, out_cell * 0.5 - b[0]), max(r, b[2] - out_cell * 0.5), max(t, ay - b[1])
    cd.setdefault("portrait", {}).setdefault("clipBox", {})["victory_pose"] = {"l": int(-(-l // 1)), "r": int(-(-r // 1)), "t": int(-(-t // 1))}

    files = {apath: adata, cpath: (json.dumps(cd, indent=2, ensure_ascii=False) + "\n").encode("utf-8")}
    op = os.path.join(ROOT, "data", "offline_assets.json")
    files[op] = (json.dumps(offline_list([os.path.relpath(apath, ROOT).replace(os.sep, "/")]), indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    writes = []
    for path, data in files.items():
        old = open(path, "rb").read() if os.path.exists(path) else None
        if path == op and old is not None and json.loads(old) == json.loads(data):
            continue
        if old != data:
            writes.append(path)
    print(f"{CID}: escala x{s_eff:.5f} (idle {h_idle} px / {STAND_H}), celda {out_cell}, pie y={feet}/640 -> ancla {anchor_y}")
    print("  altos de la fuente por cuadro:", heights)
    if CHECK:
        print("al día" if not writes else "DESACTUALIZADO: " + ", ".join(os.path.relpath(w, ROOT) for w in writes))
        sys.exit(1 if writes else 0)
    for path in writes:
        with open(path, "wb") as fh:
            fh.write(files[path])
    print("escritos:", ", ".join(os.path.relpath(w, ROOT) for w in writes) if writes else "(nada; ya estaba al día)")


if __name__ == "__main__":
    main()
