#!/usr/bin/env python3
"""Nota necesaria para llegar a una meta.

Ejemplos:
    python nota_necesaria.py --escala 1-7 --meta 4.0 \
        --nota "Informe 1:0.2:5.5" --nota "Informe 2:20%:6.1" --pendiente "Defensa:0.6"

    python nota_necesaria.py --escala 0-100 --meta 55 --nota "Escrito:0.6:100" --pendiente "Oral:0.4"

--nota       nombre:peso:nota   (evaluación ya rendida)
--pendiente  nombre:peso        (evaluación por rendir)
El peso acepta 0.2, 20 o 20%.
"""
import argparse
import sys


def peso(txt: str) -> float:
    txt = txt.strip().replace(",", ".")
    if txt.endswith("%"):
        return float(txt[:-1]) / 100
    v = float(txt)
    return v / 100 if v > 1 else v


def num(txt: str) -> float:
    return float(txt.strip().replace(",", "."))


def fmt(x: float, escala: str) -> str:
    return f"{x:.2f}".replace(".", ",") if escala == "1-7" else f"{x:.1f}".replace(".", ",")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--escala", choices=["1-7", "0-100"], default="1-7")
    ap.add_argument("--meta", type=str, required=True)
    ap.add_argument("--nota", action="append", default=[])
    ap.add_argument("--pendiente", action="append", default=[])
    a = ap.parse_args()

    minimo, maximo = (1.0, 7.0) if a.escala == "1-7" else (0.0, 100.0)
    meta = num(a.meta)

    rendidas = []
    for n in a.nota:
        partes = n.rsplit(":", 2)
        if len(partes) != 3:
            sys.exit(f"Formato inválido en --nota '{n}'. Usa nombre:peso:nota")
        rendidas.append((partes[0], peso(partes[1]), num(partes[2])))
    pendientes = []
    for p in a.pendiente:
        partes = p.rsplit(":", 1)
        if len(partes) != 2:
            sys.exit(f"Formato inválido en --pendiente '{p}'. Usa nombre:peso")
        pendientes.append((partes[0], peso(partes[1])))

    for nombre, _, nota in rendidas:
        if not minimo <= nota <= maximo:
            sys.exit(f"La nota de '{nombre}' ({nota}) está fuera de la escala {a.escala}.")

    p_rend = sum(w for _, w, _ in rendidas)
    p_pend = sum(w for _, w in pendientes)
    total = p_rend + p_pend
    if abs(total - 1) > 1e-6:
        print(f"AVISO: los pesos suman {total:.4f}, no 1. Revisa las ponderaciones del programa.\n")

    acumulado = sum(w * n for _, w, n in rendidas)
    print(f"Escala {a.escala} · meta {fmt(meta, a.escala)}")
    if p_rend:
        print(f"Promedio de lo rendido ({p_rend:.0%} del total): {fmt(acumulado / p_rend, a.escala)}")
    print(f"Puntos ya asegurados: {fmt(acumulado, a.escala)} de {fmt(meta, a.escala)}")

    if p_pend == 0:
        final = acumulado / total if total else 0
        print(f"No quedan evaluaciones. Nota final: {fmt(final, a.escala)} → {'cumple' if final >= meta else 'no cumple'} la meta.")
        return

    necesaria = (meta * total - acumulado) / p_pend
    nombres = ", ".join(n for n, _ in pendientes)
    if necesaria > maximo:
        print(f"\nIMPOSIBLE: harían falta {fmt(necesaria, a.escala)} en {nombres}, sobre el máximo {fmt(maximo, a.escala)}.")
    elif necesaria <= minimo:
        print(f"\nYA ASEGURADA: incluso con la nota mínima ({fmt(minimo, a.escala)}) en {nombres} se llega a la meta.")
        print("Revisa si el programa exige una nota mínima por componente.")
    else:
        print(f"\nNota necesaria pareja en {nombres}: {fmt(necesaria, a.escala)}")

    print("\nEscenarios (misma nota en todo lo pendiente):")
    paso = 0.5 if a.escala == "1-7" else 10
    x = minimo
    while x <= maximo + 1e-9:
        final = (acumulado + x * p_pend) / total
        marca = "✔" if final >= meta - 1e-9 else " "
        print(f"  {fmt(x, a.escala):>6} → final {fmt(final, a.escala)} {marca}")
        x += paso


if __name__ == "__main__":
    main()
