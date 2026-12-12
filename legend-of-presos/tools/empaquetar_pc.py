#!/usr/bin/env python3
"""Arma el ZIP para jugar en PC (sin APK), con su PROPIO MANIFEST_SHA256.txt.

Uso: python3 -I tools/empaquetar_pc.py <salida.zip>

Dentro va la carpeta Legend_of_Presos/ con lo que el juego carga: los archivos de la raíz
para jugar, la lista offline (data/offline_assets.json), engine/*.js, data/*.json, styles/**
y assets/icons/**. El manifiesto del ZIP cubre exactamente lo que va dentro (el del repo
también lista docs/, tools/, sources/... que no van) y se comprueba extrayendo el ZIP en
limpio: cada hash debe coincidir y no puede sobrar ni faltar ningún archivo.
"""
import hashlib
import json
import pathlib
import sys
import tempfile
import time
import zipfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
TOP = "Legend_of_Presos"
DE_RAIZ = ["COMO_JUGAR.txt", "JUGAR_Mac.command", "JUGAR_Windows.bat", "game.html",
           "index.html", "jugar_Linux.sh", "manifest.webmanifest"]
PATRONES = ["engine/*.js", "data/*.json", "styles/**/*", "assets/icons/**/*"]


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def archivos():
    rel = set(DE_RAIZ) | set(json.loads((RAIZ / "data/offline_assets.json").read_text(encoding="utf-8")))
    for pat in PATRONES:
        rel |= {p.relative_to(RAIZ).as_posix() for p in RAIZ.glob(pat) if p.is_file()}
    faltan = sorted(r for r in rel if not (RAIZ / r).is_file())
    if faltan:
        sys.exit("No existen: " + ", ".join(faltan[:20]))
    return sorted(rel)


def comprobar(salida):
    with tempfile.TemporaryDirectory() as t:
        with zipfile.ZipFile(salida) as z:
            if z.testzip() is not None:
                sys.exit("ZIP dañado")
            z.extractall(t)
        base = pathlib.Path(t) / TOP
        esperado = {r: h for h, r in (l.split("  ", 1) for l in
                    (base / "MANIFEST_SHA256.txt").read_text(encoding="utf-8").splitlines())}
        presentes = {p.relative_to(base).as_posix() for p in base.rglob("*") if p.is_file()}
        presentes.discard("MANIFEST_SHA256.txt")
        malos = sorted(r for r, h in esperado.items() if r in presentes and sha(base / r) != h)
        dif = sorted(presentes ^ set(esperado))
        if malos or dif:
            sys.exit(f"El manifiesto del ZIP no cuadra: hash distinto {malos[:5]}, sobran/faltan {dif[:5]}")
        return len(esperado)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    salida = pathlib.Path(sys.argv[1]).resolve()
    rel = archivos()
    manifiesto = "".join(f"{sha(RAIZ / r)}  {r}\n" for r in rel)
    with zipfile.ZipFile(salida, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for r in rel:
            z.write(RAIZ / r, f"{TOP}/{r}")
        info = zipfile.ZipInfo(f"{TOP}/MANIFEST_SHA256.txt", time.localtime()[:6])
        info.external_attr = 0o644 << 16
        info.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(info, manifiesto)
    n = comprobar(salida)
    print(f"{salida.name}: {n} archivos + manifiesto, {salida.stat().st_size / 1e6:.1f} MB; "
          "manifiesto comprobado desde una extracción limpia")


if __name__ == "__main__":
    main()
