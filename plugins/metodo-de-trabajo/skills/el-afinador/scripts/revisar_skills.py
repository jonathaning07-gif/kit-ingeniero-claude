#!/usr/bin/env python3
"""Revisión técnica de skills.

Uso:
    python revisar_skills.py CARPETA

Busca todos los SKILL.md bajo CARPETA y revisa: frontmatter con name y
description, que name coincida con la carpeta, name de 64 caracteres o menos
en minúsculas y guiones, description de 1.024 caracteres o menos y sin < >,
cuerpo de menos de 500 líneas, que los archivos citados en references/ y
scripts/ existan, y que los scripts .py compilen. Sale con código 1 si hay
errores.
"""
import re
import sys
from pathlib import Path


def revisar(skill_md):
    errores, avisos = [], []
    texto = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", texto, re.S)
    if not m:
        return ["sin frontmatter"], avisos
    front, cuerpo = m.group(1), m.group(2)
    campos = dict(re.findall(r"^(\w[\w-]*):\s*(.*)$", front, re.M))
    nombre, desc = campos.get("name", ""), campos.get("description", "")
    carpeta = skill_md.parent.name
    if not nombre:
        errores.append("falta name")
    elif nombre != carpeta:
        errores.append(f"name '{nombre}' no coincide con la carpeta '{carpeta}'")
    if nombre and (len(nombre) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nombre)):
        errores.append("name debe tener 64 caracteres o menos, en minúsculas, números y guiones")
    if not desc:
        errores.append("falta description")
    else:
        if len(desc) > 1024:
            errores.append(f"description de {len(desc)} caracteres (máximo 1.024)")
        if "<" in desc or ">" in desc:
            errores.append("description contiene < o >")
        if len(desc) < 80:
            avisos.append("description muy corta: puede no activarse")
    lineas = cuerpo.count("\n")
    if lineas >= 500:
        errores.append(f"cuerpo de {lineas} líneas (máximo recomendado 500)")
    elif lineas > 350:
        avisos.append(f"cuerpo de {lineas} líneas: conviene mover detalle a references/")
    for ref in sorted(set(re.findall(r"`?((?:references|scripts)/[\w./-]+)`?", cuerpo))):
        if not (skill_md.parent / ref).exists():
            errores.append(f"cita {ref}, que no existe")
    for py in skill_md.parent.glob("scripts/*.py"):
        try:
            compile(py.read_text(encoding="utf-8"), str(py), "exec")
        except SyntaxError as e:
            errores.append(f"{py.name} no compila: línea {e.lineno}, {e.msg}")
    return errores, avisos


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    skills = sorted(Path(sys.argv[1]).rglob("SKILL.md"))
    total_err = 0
    for s in skills:
        errores, avisos = revisar(s)
        estado = "OK " if not errores else "ERR"
        print(f"{estado} {s.parent.name}")
        for e in errores:
            print(f"     ERROR {e}")
        for w in avisos:
            print(f"     aviso {w}")
        total_err += len(errores)
    print(f"\n{len(skills)} skills revisadas · {total_err} error(es)")
    sys.exit(1 if total_err else 0)


if __name__ == "__main__":
    main()
