---
name: laminas-desde-documento
description: Úsala cuando el usuario necesita una presentación a partir de un documento ya hecho, por ejemplo la defensa de una tesis o memoria, la exposición de un informe de práctica o una presentación para la gerencia, con guion o notas del orador. Arma las láminas según los lineamientos del curso o de quien recibe, con el texto y las cifras del documento sin reescribirlos, las notas ajustadas a la duración y una verificación del resultado. No es para ensayar las preguntas de la comisión (comision-en-casa) ni para planificar una exposición desde un enunciado sin documento (desarmador-de-enunciados).
---

# Láminas desde el documento

La presentación sale del documento entregado, no de una versión nueva de él.

## Antes de empezar
1. Lineamientos: número de láminas, minutos, qué secciones van y cuáles pasan a anexos, formato pedido. Si hay una indicación del profesor o de la jefatura, manda esa.
2. Versión del documento que se presenta y guion del usuario, si existe.

## Reglas
1. **Textual donde importa:** objetivos y conclusiones se copian del documento, no se reescriben. Si no caben al tamaño mínimo, se dividen en dos láminas o el texto completo va en la nota, y se pregunta.
2. **Cifras con origen:** cada cifra de una lámina coincide con el documento o con su registro de números.
3. **Texto visible corto:** sin "§", sin "Tabla N" ni "Fuente:" dentro del cuerpo de la lámina; la fuente va en el pie o en la nota.
4. **Legible y accesible:** cuerpo de 24 pt o más en sala (18 pt solo en pies, fuentes o presentaciones por videoconferencia); las figuras se redibujan con los mismos datos si su texto queda más chico. Contraste de al menos 4,5:1 (3:1 en texto grande); nada se comunica solo con color, y se prueba en escala de grises. Cada lámina con un título distinto.
5. **Notas del orador:** se pegan tal cual desde el guion del usuario. Si no hay guion, se redactan desde el documento, marcadas como propuesta, y se espera el visto bueno. El total de palabras ronda duración × 0,9 × ritmo (ritmo de referencia: 130 a 150 palabras por minuto, más lento si hay muchas cifras), y cada nota cierra con una línea "Fuentes:".
6. **Anexos:** después de la lámina de cierre, renumerados y sin duplicados.
7. **Versiones:** la versión anterior se guarda en `historial/` antes de cada ronda de cambios.

## Pasos
1. Proponer la estructura (lámina por lámina, con su minuto) y esperar el visto bueno.
2. Armar la presentación y pegar las notas.
3. **Verificar:** renderizar todas las láminas a imagen y revisar texto cortado o montado; confirmar que solo cambiaron las láminas pedidas; contar palabras de las notas.
4. Si el usuario lo pide, exportar el guion a un documento aparte.
5. Cierre: ruta del archivo, láminas, minutos estimados, verificación y pendientes.

## Errores frecuentes
- "Mejorar" los objetivos o las conclusiones al pasarlos a la lámina.
- Una cifra que difiere entre la lámina y el documento.
- Cambiar una lámina que no se pidió tocar.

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
| AAAA-MM-DD | laminas-desde-documento | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
