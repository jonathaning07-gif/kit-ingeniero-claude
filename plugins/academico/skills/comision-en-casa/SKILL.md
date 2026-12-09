---
name: comision-en-casa
description: Úsala cuando el usuario quiere prepararse para una defensa de tesis o título, una exposición, un examen, un certamen, un control o una ayudantía a partir de su documento, de la materia del curso o de transcripciones de clase, o cuando pide resolver ejercicios paso a paso para estudiar. Recorre el material capítulo por capítulo mientras el usuario pregunta y después simula la comisión con preguntas probables, evalúa sus respuestas y deja una hoja de repaso con la página que respalda cada respuesta.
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

## Variante ejercicios paso a paso
Para estudiar resolviendo: usar el método que enseña el curso (no otro más corto), leer dos veces los números que vienen en fotos, mostrar cada paso con su fórmula y verificar el resultado por un segundo camino. Las transcripciones de clase sirven como fuente de cómo lo resuelve el profesor.

## Reglas
- No inventar respuestas "que suenen bien". Si el documento no lo responde, se dice y se propone cómo contestarlo con honestidad ("es una extensión futura", "está fuera del alcance").
- Respuestas en el lenguaje del usuario, no en jerga que no podría defender.

## Aprendizaje
Cada uso de esta skill deja al menos una fila en `APRENDIZAJES.md`, en la raíz del proyecto.

1. **Al empezar:** leer `APRENDIZAJES.md` si existe y aplicar las reglas de esta skill que tenga.
2. **Durante el trabajo:** anotar en el momento, sin esperar al cierre, una fila por cada cosa que el usuario pida para corregir o completar el trabajo. Eso muestra lo que la skill debió hacer de entrada:
   - `[pedido]` el usuario pidió agregar, completar, ampliar o rehacer algo del tema ("falta la tabla de costos", "agrega las fuentes", "hazlo más corto"). La regla dice qué incluir o hacer desde el principio.
   - `[corrección]` el usuario cambió o rechazó algo que hizo la skill.
   - `[fricción]` faltó un dato, hubo que repetir un paso o la skill no cubría el caso.
   - `[acierto]` el usuario aprobó sin cambios algo que la skill decidió sin tener una regla para eso.
3. **Al cerrar:** repasar la sesión y anotar los pedidos que se hayan pasado. Si no hubo ninguno, dejar una fila `[uso] sin correcciones` con regla `—`. Así el afinador sabe qué skills se usan y cuáles funcionan bien.

```
| AAAA-MM-DD | comision-en-casa | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
