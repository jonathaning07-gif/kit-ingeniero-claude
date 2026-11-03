---
name: reescritura-con-voz
description: Úsala cuando el usuario reescribe o corrige un documento largo (tesis, memoria, informe en LaTeX o Word) párrafo a párrafo y dicta sus propias versiones. Aplica los cambios con cirugía mínima, protege cifras, citas y referencias con un guardián que compara contra una línea base, y mantiene un perfil de la voz del usuario a partir de lo que dicta.
---

# Reescritura con voz

Para que el documento final suene al autor y que ninguna cifra o cita cambie sin que él lo sepa.

## Antes de empezar
1. Confirmar la ruta del capítulo y crear una **línea base**: una copia del texto vigente (por ejemplo `base/`) que no se toca más.
2. Verificar contra las fuentes del proyecto los hechos de la unidad antes de mostrar cualquier texto.
3. Leer el perfil de voz (`VOZ_<AUTOR>.md`). Si no existe, crearlo con la plantilla de `references/perfil-de-voz.md`.

## Dinámica
1. Mostrar una unidad a la vez (párrafo o tanda de hasta tres), tal como se ve en el documento compilado, numerada, con las observaciones separadas en **contenido** y **voz**.
2. Cuando el usuario entregue su versión: aplicarla textual, marcada (en LaTeX con `% CAMBIO`), conservando negritas, cursivas y ecuaciones del original salvo que diga otra cosa.
3. **Cirugía mínima:** se cambia solo lo indicado. No mejorar redacción vecina ni reordenar.
4. Si una palabra dictada deja la frase peor o incoherente, decirlo en vez de arreglarla por cuenta propia.

## Guardián
Después de cada aplicación, correr `scripts/guardian.py` contra la línea base:

```
python scripts/guardian.py base/capitulo.tex capitulos/capitulo.tex
```

Compara tres conjuntos: cifras, citas (apellido + año, incluidas "s.f.") y referencias cruzadas (`\ref`, `\cite`, `\label`). Toda diferencia se muestra y solo se aprueba con un motivo escrito por el usuario. Las diferencias aprobadas se anotan para no volver a reportarlas.

## Perfil de voz
Cada cambio dictado deja una regla con el antes y el después. Cada regla lleva su origen:
- **[dictada]** salió del usuario sin propuesta previa.
- **[aceptada]** la propuso otro (la IA o un revisor) y el usuario la aprobó.

Las [dictada] se usan para ajustar redacción en unidades nuevas; las [aceptada] solo para revisar, sin cambiar contenido.

## Cierre de unidad
Compilar y revisar el resultado. Reporte corto: aplicado, guardián, compilación, verificación, pendientes. Al cerrar un capítulo, respaldo.

## Errores frecuentes
- "Mejorar" la frase siguiente a la que se pidió cambiar.
- Cambiar un número al reescribir una oración ("1.344" que pasa a "más de 1.300").
- Marcar como [dictada] una regla que en realidad propuso la IA.
- Usar guiones largos de inciso cuando el autor no los usa.

## Aprendizaje
Al empezar, leer `APRENDIZAJES.md` en la raíz del proyecto, si existe, y aplicar las reglas de esta skill que tenga. Cada vez que el usuario corrija algo que hizo esta skill, agregar una fila:

```
| AAAA-MM-DD | reescritura-con-voz | proyecto o general | corrección del usuario, en sus palabras | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
