#!/usr/bin/env python3
"""Validador de archivos .drawio.

Uso:
    python validar_drawio.py archivo.drawio [--antes anterior.drawio]

Revisa: XML válido, páginas, casillas, aristas, aristas sin origen o destino,
enlaces internos rotos (data:page/id), superposiciones entre casillas de una
misma página, flechas animadas y, si se entrega --antes, textos de casillas
cambiados, casillas nuevas y aristas que cambiaron de origen o destino.
Sale con código 1 si encuentra errores (XML inválido, aristas sueltas o
enlaces rotos).
"""
import argparse
import base64
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET
import zlib
from html import unescape


def descomprimir(texto):
    datos = base64.b64decode(texto)
    return urllib.parse.unquote(zlib.decompress(datos, -15).decode("utf-8"))


def texto_plano(valor):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", unescape(valor or ""))).strip()


def cargar(ruta):
    raiz = ET.parse(ruta).getroot()
    paginas = []
    for d in raiz.iter("diagram"):
        modelo = d.find("mxGraphModel")
        if modelo is None and (d.text or "").strip():
            modelo = ET.fromstring(descomprimir(d.text.strip()))
        celdas = {}
        if modelo is not None:
            for nodo in modelo.iter():
                if nodo.tag == "mxCell" and nodo.get("id"):
                    celdas[nodo.get("id")] = {"nodo": nodo, "envoltorio": None}
                elif nodo.tag in ("UserObject", "object") and nodo.get("id"):
                    hijo = nodo.find("mxCell")
                    if hijo is not None:
                        celdas[nodo.get("id")] = {"nodo": hijo, "envoltorio": nodo}
        paginas.append({"id": d.get("id"), "nombre": d.get("name"), "celdas": celdas})
    return paginas


def info_celda(c):
    n, e = c["nodo"], c["envoltorio"]
    valor = (e.get("label") if e is not None else None) or n.get("value")
    g = n.find("mxGeometry")
    geo = None
    if g is not None and n.get("vertex") == "1":
        try:
            geo = tuple(float(g.get(k, 0)) for k in ("x", "y", "width", "height"))
        except ValueError:
            geo = None
    return {
        "texto": texto_plano(valor),
        "vertex": n.get("vertex") == "1",
        "edge": n.get("edge") == "1",
        "source": n.get("source"),
        "target": n.get("target"),
        "style": n.get("style") or "",
        "parent": n.get("parent"),
        "link": e.get("link") if e is not None else None,
        "geo": geo,
    }


def solapan(a, b, margen=2):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    return ax + margen < bx + bw and bx + margen < ax + aw and ay + margen < by + bh and by + margen < ay + ah


def analizar(paginas):
    ids_pagina = {p["id"] for p in paginas}
    r = {"paginas": len(paginas), "casillas": 0, "aristas": 0, "sueltas": [], "rotos": [],
         "solapes": [], "animadas": 0, "enlaces": 0, "textos": {}, "conex": {}}
    for p in paginas:
        infos = {cid: info_celda(c) for cid, c in p["celdas"].items()}
        contenedores = {i["parent"] for i in infos.values()}
        cajas = []
        for cid, i in infos.items():
            if i["vertex"]:
                r["casillas"] += 1
                r["textos"][(p["nombre"], cid)] = i["texto"]
                es_contenedor = cid in contenedores or "swimlane" in i["style"] or "group" in i["style"]
                if i["geo"] and not es_contenedor and i["geo"][2] > 0 and i["geo"][3] > 0:
                    cajas.append((cid, i))
            if i["edge"]:
                r["aristas"] += 1
                r["conex"][(p["nombre"], cid)] = (i["source"], i["target"])
                if not i["source"] or not i["target"]:
                    r["sueltas"].append((p["nombre"], cid))
                if "flowAnimation=1" in i["style"]:
                    r["animadas"] += 1
            if i["link"] and i["link"].startswith("data:page/id,"):
                r["enlaces"] += 1
                destino = i["link"].split(",", 1)[1]
                if destino not in ids_pagina:
                    r["rotos"].append((p["nombre"], i["texto"] or cid, destino))
        for k in range(len(cajas)):
            for m in range(k + 1, len(cajas)):
                (ia, a), (ib, b) = cajas[k], cajas[m]
                if a["parent"] == b["parent"] and solapan(a["geo"], b["geo"]):
                    r["solapes"].append((p["nombre"], a["texto"] or ia, b["texto"] or ib))
    return r


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("archivo")
    ap.add_argument("--antes")
    a = ap.parse_args()

    try:
        nuevo = analizar(cargar(a.archivo))
    except ET.ParseError as e:
        print(f"XML válido: NO ({e})")
        sys.exit(1)
    antes = analizar(cargar(a.antes)) if a.antes else None

    def fila(etq, clave, fn=lambda r, k: r[k]):
        v = fn(nuevo, clave)
        print(f"{etq:<32}{(str(fn(antes, clave)) + ' → ') if antes else ''}{v}")

    largo = lambda r, k: len(r[k])
    print("XML válido                      sí")
    fila("páginas", "paginas")
    fila("casillas", "casillas")
    fila("aristas", "aristas")
    fila("aristas sin origen o destino", "sueltas", largo)
    fila("enlaces internos", "enlaces")
    fila("enlaces rotos", "rotos", largo)
    fila("casillas superpuestas", "solapes", largo)
    fila("flechas animadas", "animadas")

    if antes:
        comunes = set(antes["textos"]) & set(nuevo["textos"])
        cambiados = [k for k in comunes if antes["textos"][k] != nuevo["textos"][k]]
        nuevas = set(nuevo["textos"]) - set(antes["textos"])
        quitadas = set(antes["textos"]) - set(nuevo["textos"])
        reconectadas = [k for k in set(antes["conex"]) & set(nuevo["conex"]) if antes["conex"][k] != nuevo["conex"][k]]
        print(f"{'textos de casillas cambiados':<32}{len(cambiados)}")
        print(f"{'casillas nuevas / eliminadas':<32}{len(nuevas)} / {len(quitadas)}")
        print(f"{'aristas reconectadas':<32}{len(reconectadas)}")
        for pag, cid in sorted(cambiados)[:30]:
            print(f"   texto cambiado [{pag}] {antes['textos'][(pag, cid)]!r} → {nuevo['textos'][(pag, cid)]!r}")
        for pag, cid in sorted(quitadas)[:30]:
            print(f"   eliminada [{pag}] {antes['textos'][(pag, cid)]!r}")

    for pag, cid in nuevo["sueltas"]:
        print(f"   ERROR arista sin origen o destino [{pag}] id={cid}")
    for pag, txt, dest in nuevo["rotos"]:
        print(f"   ERROR enlace roto [{pag}] '{txt}' → página {dest} no existe")
    for pag, t1, t2 in nuevo["solapes"][:30]:
        print(f"   AVISO superposición [{pag}] '{t1}' / '{t2}'")

    sys.exit(1 if nuevo["sueltas"] or nuevo["rotos"] else 0)


if __name__ == "__main__":
    main()
