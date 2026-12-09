#!/usr/bin/env python3
"""Recolecta las bitácoras APRENDIZAJES.md de varios proyectos.

Uso:
    python recolectar_aprendizajes.py CARPETA [CARPETA ...] [--salida RESUMEN.md]

Busca recursivamente APRENDIZAJES.md, lee las filas de tabla con el formato
| fecha | skill | tipo | corrección | regla | estado |
La cuarta columna puede empezar con [pedido], [corrección], [fricción], [acierto] o [uso];
sin etiqueta se trata como corrección. Genera una tabla de uso por skill y un
resumen por skill: cuántas veces y en cuántos proyectos aparece
cada regla, separando lo general de lo propio de cada proyecto. También lista
otros registros de aprendizaje (perfiles de voz, retroalimentación acumulada,
puntos débiles) para revisarlos a mano.
"""
import argparse
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

OTROS = ("VOZ_", "RETRO_ACUMULADA", "PUNTOS_DEBILES", "ESTANDAR", "NAPKIN")
IGNORAR = {".git", "node_modules", "__pycache__", ".venv", "venv"}


def normalizar(txt):
    txt = unicodedata.normalize("NFKD", txt.lower())
    txt = "".join(c for c in txt if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9 ]+", " ", txt).split()


def clave(regla):
    palabras = [p for p in normalizar(regla) if len(p) > 3]
    return " ".join(sorted(set(palabras))[:8])


ETIQUETA = re.compile(r"^\[\s*([^\]]+?)\s*\]\s*")
CLASES = {"pedido": "pedido", "correccion": "corrección", "friccion": "fricción", "acierto": "acierto", "uso": "uso"}


def clase(texto):
    m = ETIQUETA.match(texto)
    if not m:
        return "corrección", texto
    k = " ".join(normalizar(m.group(1)))
    return CLASES.get(k, "corrección"), texto[m.end():]


def recorrer(raiz):
    for p in Path(raiz).rglob("*"):
        if any(parte in IGNORAR for parte in p.parts):
            continue
        if p.is_file():
            yield p


def leer_filas(ruta):
    filas = []
    for linea in ruta.read_text(encoding="utf-8", errors="replace").splitlines():
        if not linea.strip().startswith("|"):
            continue
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        if len(celdas) < 5 or set(celdas[0]) <= set("-: ") or not re.match(r"\d{4}-\d{2}-\d{2}", celdas[0]):
            continue
        celdas += [""] * (6 - len(celdas))
        fecha, skill, tipo, correccion, regla, estado = celdas[:6]
        clase_fila, correccion = clase(correccion)
        filas.append({"fecha": fecha, "skill": skill, "tipo": tipo.lower(), "clase": clase_fila,
                      "correccion": correccion,
                      "regla": regla, "estado": estado or "pendiente"})
    return filas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("carpetas", nargs="+")
    ap.add_argument("--salida")
    a = ap.parse_args()

    por_skill = defaultdict(lambda: defaultdict(list))
    uso = defaultdict(lambda: defaultdict(int))
    proyectos_skill = defaultdict(set)
    otros, bitacoras = [], []
    for carpeta in a.carpetas:
        for p in recorrer(carpeta):
            if p.name == "APRENDIZAJES.md":
                bitacoras.append(p)
                rel = p.relative_to(carpeta)
                proyecto = rel.parts[0] if len(rel.parts) > 1 else Path(carpeta).resolve().name
                for f in leer_filas(p):
                    f["proyecto"] = proyecto
                    uso[f["skill"]][f["clase"]] += 1
                    proyectos_skill[f["skill"]].add(proyecto)
                    if f["clase"] == "uso" or (f["regla"] in ("", "—", "-") and f["clase"] not in ("corrección", "pedido")):
                        continue
                    por_skill[f["skill"]][clave(f["regla"] or f["correccion"])].append(f)
            elif p.suffix == ".md" and p.name.upper().startswith(OTROS):
                otros.append(p)

    out = ["# Resumen de aprendizajes", "",
           f"Bitácoras leídas: {len(bitacoras)} · otros registros: {len(otros)}", ""]
    if uso:
        out += ["## Uso por skill", "| Skill | Filas | Proyectos | Pedidos | Correcciones | Fricciones | Aciertos | Sin cambios |",
                "|---|---|---|---|---|---|---|---|"]
        for s in sorted(uso, key=lambda s: -sum(uso[s].values())):
            u = uso[s]
            out.append(f"| {s} | {sum(u.values())} | {len(proyectos_skill[s])} | {u['pedido']} | {u['corrección']} | {u['fricción']} "
                       f"| {u['acierto']} | {u['uso']} |")
        out.append("")
    for skill in sorted(por_skill):
        grupos = por_skill[skill]
        filas_tabla = []
        for _, filas in grupos.items():
            pend = [f for f in filas if not f["estado"].lower().startswith("incorporada")]
            if not pend:
                continue
            proyectos = sorted({f["proyecto"] for f in pend})
            general = any(f["tipo"].startswith("gen") for f in pend)
            solo_aciertos = all(f["clase"] == "acierto" for f in pend)
            if solo_aciertos:
                fuerte = general and len(proyectos) >= 2
            else:
                fuerte = general and (len(proyectos) >= 2 or len(pend) >= 3)
            nivel = "FUERTE" if fuerte else ("débil" if general else "proyecto")
            clases = "/".join(sorted({f["clase"] for f in pend}))
            filas_tabla.append((nivel, len(pend), f"[{clases}] " + (pend[-1]["regla"] or pend[-1]["correccion"]),
                                ", ".join(proyectos),
                                pend[-1]["fecha"]))
        orden = {"FUERTE": 0, "débil": 1, "proyecto": 2}
        filas_tabla.sort(key=lambda r: (orden[r[0]], -r[1]))
        if not filas_tabla:
            continue
        out.append(f"## {skill}")
        out += ["| Candidata | Veces | Regla | Proyectos | Última |", "|---|---|---|---|---|"]
        out += [f"| {n} | {v} | {r} | {p} | {u} |" for n, v, r, p, u in filas_tabla]
        out.append("")
    if otros:
        out += ["## Otros registros para revisar a mano"] + [f"- {p}" for p in sorted(otros)] + [""]
    if not bitacoras:
        out.append("No se encontraron archivos APRENDIZAJES.md en las carpetas indicadas.")

    texto = "\n".join(out)
    if a.salida:
        Path(a.salida).write_text(texto, encoding="utf-8")
        print(f"Resumen escrito en {a.salida}")
    print(texto)


if __name__ == "__main__":
    main()
