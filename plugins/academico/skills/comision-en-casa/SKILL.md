---
name: comision-en-casa
description: Úsala cuando el usuario quiere prepararse para una defensa de tesis o título, una exposición, un examen o un certamen a partir de su documento o de la materia del curso. Recorre el material capítulo por capítulo mientras el usuario pregunta y después simula la comisión con preguntas probables, evalúa sus respuestas y deja una hoja de repaso con la página que respalda cada respuesta.
---

# Comisión en casa

Ensayo de defensa o examen con preguntas probables y respuestas que se apoyan en el documento.

## Fuente
Trabajar sobre la última versión entregada del documento o la materia que suba el usuario. Confirmar cuál es antes de empezar. No responder con datos que no estén en esa fuente; si algo no está, decirlo.

## Modo estudio
1. Mostrar un capítulo o sección a la vez.
2. El usuario pregunta lo que no entiende; responder simple, con la página de respaldo.
3. Al cerrar cada capítulo: las preguntas que la comisión probablemente haría sobre él, cada una con respuesta de dos o tres líneas y su página.
4. Anotar en `PUNTOS_DEBILES.md` lo que costó o lo que el documento deja abierto.

## Modo comisión
1. Una pregunta a la vez, en el rol que corresponda (profesor guía, correferente, comisión externa).
2. Esperar la respuesta del usuario y evaluarla: qué estuvo bien, qué faltó y cómo responderla en 30 segundos.
3. Usar el banco de `references/banco-preguntas.md` y priorizar lo que está en `PUNTOS_DEBILES.md`.
4. Incluir preguntas incómodas: limitaciones, supuestos, por qué ese método, qué pasa si un resultado no es significativo, qué se haría distinto.

## Cierre
Hoja de repaso con:
- Las 10 a 15 preguntas más probables con respuesta corta y página.
- Las cifras clave con su origen en el documento.
- Los puntos que conviene reforzar.

Si hay presentación, revisar que cada lámina coincida con el documento: una cifra que difiere entre la lámina y el informe es la pregunta más fácil de la comisión.

## Variante certamen
Si la materia viene en PDF y las preguntas llegarán en imágenes o en el momento, preparar primero un índice de conceptos con su página para responder rápido y citar de dónde sale cada respuesta.

## Reglas
- No inventar respuestas "que suenen bien". Si el documento no lo responde, se dice y se propone cómo contestarlo con honestidad ("es una extensión futura", "está fuera del alcance").
- Respuestas en el lenguaje del usuario, no en jerga que no podría defender.

## Aprendizaje
Al empezar, leer `APRENDIZAJES.md` en la raíz del proyecto, si existe, y aplicar las reglas de esta skill que tenga. Cada vez que el usuario corrija algo que hizo esta skill, agregar una fila:

```
| AAAA-MM-DD | comision-en-casa | proyecto o general | corrección del usuario, en sus palabras | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
