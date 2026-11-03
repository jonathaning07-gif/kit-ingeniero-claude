#!/usr/bin/env python3
"""Guardián de reescritura.

Compara un texto base con su versión reescrita y reporta diferencias en tres
conjuntos: cifras, citas (apellido + año) y referencias cruzadas de LaTeX.

Uso:
    python guardian.py BASE NUEVO [--aprobadas aprobadas.txt]

Funciona con .tex, .md o .txt. Sale con código 1 si hay diferencias no
aprobadas, para poder usarlo en un flujo automático.

Archivo de aprobadas (opcional): una línea por diferencia aceptada, con el
formato "<conjunto>|<valor>|<motivo>", por ejemplo:
    cifras|2.688|cambio dictado en §6.2, la cifra correcta es 2.688
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

# Cifras: enteros con separador de miles, decimales con coma o punto, porcentajes
RE_CIFRA = re.compile(r"(?<![\w.,])\d{1,3}(?:[.\u202f ]\d{3})+(?:,\d+)?%?|(?<![\w.,])\d+(?:[.,]\d+)?%?")
# Citas tipo (Apellido, 2020), Apellido (2020), Apellido y Otro (2020), Apellido et al., 2020, s.f.
RE_CITA = re.compile(
    r"([A-ZÁÉÍÓÚÑ][\wáéíóúñü\-]+(?:\s+(?:y|&|and)\s+[A-ZÁÉÍÓÚÑ][\wáéíóúñü\-]+|\s+et al\.)?)"
    r"\s*[,(]\s*((?:19|20)\d{2}[a-z]?|s\.\s?f\.)"
)
RE_LATEX = re.compile(r"\\(ref|eqref|cite[tp]?|label|autoref|cref)\{([^}]*)\}")


def limpiar(texto: str) -> str:
    """Quita comentarios de LaTeX (% ...) para que no cuenten como cambio."""
    lineas = []
    for linea in texto.splitlines():
        linea = re.sub(r"(?<!\\)%.*$", "", linea)
        lineas.append(linea)
    return "\n".join(lineas)


def extraer(texto: str) -> dict:
    texto = limpiar(texto)
    sin_comandos = RE_LATEX.sub(" ", texto)
    cifras = Counter(m.group(0) for m in RE_CIFRA.finditer(sin_comandos))
    citas = Counter(f"{a.strip()} {b.replace(' ', '')}" for a, b in RE_CITA.findall(texto))
    latex = Counter(f"\\{c}{{{k.strip()}}}" for c, ks in RE_LATEX.findall(texto) for k in ks.split(","))
    return {"cifras": cifras, "citas": citas, "referencias": latex}


def leer_aprobadas(ruta):
    aprobadas = set()
    if ruta and Path(ruta).exists():
        for linea in Path(ruta).read_text(encoding="utf-8").splitlines():
            partes = linea.split("|")
            if len(partes) >= 2 and not linea.startswith("#"):
                aprobadas.add((partes[0].strip(), partes[1].strip()))
    return aprobadas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("base")
    ap.add_argument("nuevo")
    ap.add_argument("--aprobadas", help="archivo con diferencias ya aprobadas")
    a = ap.parse_args()

    base = extraer(Path(a.base).read_text(encoding="utf-8"))
    nuevo = extraer(Path(a.nuevo).read_text(encoding="utf-8"))
    aprobadas = leer_aprobadas(a.aprobadas)

    pendientes = 0
    for conjunto in ("cifras", "citas", "referencias"):
        quitadas = base[conjunto] - nuevo[conjunto]
        agregadas = nuevo[conjunto] - base[conjunto]
        filas = [("−", v, n) for v, n in sorted(quitadas.items())] + [("+", v, n) for v, n in sorted(agregadas.items())]
        filas_pend = [f for f in filas if (conjunto, f[1]) not in aprobadas]
        estado = "OK" if not filas_pend else f"{len(filas_pend)} diferencia(s)"
        print(f"[{conjunto}] base {sum(base[conjunto].values())} · nuevo {sum(nuevo[conjunto].values())} · {estado}")
        for signo, valor, n in filas:
            marca = " (aprobada)" if (conjunto, valor) in aprobadas else ""
            print(f"   {signo} {valor}  ×{n}{marca}")
        pendientes += len(filas_pend)

    print("\nRESULTADO:", "sin diferencias pendientes" if pendientes == 0 else f"{pendientes} diferencia(s) por aprobar")
    sys.exit(0 if pendientes == 0 else 1)


if __name__ == "__main__":
    main()
