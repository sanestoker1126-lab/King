#!/usr/bin/env python3
"""Regenera MANIFEST_SHA256.txt con TODOS los archivos versionados de legend-of-presos/.

Uso:
  git add <archivos nuevos>                       # primero: solo cuenta lo que git conoce
  python3 -I tools/manifiesto_sha256.py           # reescribe el manifiesto
  python3 -I tools/manifiesto_sha256.py --check   # solo compara; código 1 si está desactualizado

Verificarlo a mano: sha256sum -c --quiet MANIFEST_SHA256.txt
"""
import hashlib
import pathlib
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
MAN = RAIZ / "MANIFEST_SHA256.txt"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def contenido():
    out = subprocess.run(["git", "ls-files", "-z"], cwd=RAIZ, capture_output=True, check=True).stdout
    rutas = sorted(r for r in out.decode("utf-8").split("\0")
                   if r and r != MAN.name and (RAIZ / r).is_file())
    return "".join(f"{sha(RAIZ / r)}  {r}\n" for r in rutas), len(rutas)


def por_ruta(texto):
    return {ruta: h for h, ruta in (l.split("  ", 1) for l in texto.splitlines() if "  " in l)}


def main():
    texto, n = contenido()
    if "--check" in sys.argv[1:]:
        actual = MAN.read_text(encoding="utf-8") if MAN.exists() else ""
        if actual == texto:
            print(f"MANIFEST_SHA256.txt al día ({n} archivos)")
            return 0
        viejo, nuevo = por_ruta(actual), por_ruta(texto)
        for r in sorted(set(viejo) | set(nuevo)):
            if viejo.get(r) != nuevo.get(r):
                print(("falta  " if r not in viejo else "sobra  " if r not in nuevo else "cambió ") + r)
        print("MANIFEST_SHA256.txt DESACTUALIZADO")
        return 1
    MAN.write_text(texto, encoding="utf-8")
    print(f"MANIFEST_SHA256.txt: {n} archivos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
