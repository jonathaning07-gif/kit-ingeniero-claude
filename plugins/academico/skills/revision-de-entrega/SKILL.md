---
name: revision-de-entrega
description: Úsala antes de entregar un documento académico o técnico (tesis, memoria, informe en LaTeX o Word, PDF final), cuando el usuario pide una revisión final, una pasada de formato o APA, convertir tablas o texto de Word o Excel a LaTeX, o dejarlo listo para subir. Revisa remisiones rotas, siglas, términos definidos, citas contra referencias, enlaces, formatos y extensión, y reporta sin aplicar hasta que el usuario lo apruebe.
---

# Revisión de entrega

La última pasada antes de subir el documento. Primero se reporta; se aplica con el visto bueno.

## Qué se revisa
1. **Remisiones y compilación:** ninguna "??" ni referencia a una tabla, figura o sección que no existe. En LaTeX, compilar desde cero (borrar .aux y .bbl) en la secuencia LaTeX → biber o bibtex → LaTeX → LaTeX, y buscar en .log y .blg: `undefined`, `Label(s) may have changed`, `Rerun` y `Overfull \hbox` (informar cada uno con su tamaño y página).
2. **Citas y referencias:** cada cita tiene su entrada y cada entrada se cita. Cada DOI o URL abre al autor y título correctos.
3. **Siglas:** definidas en su primera aparición en el texto y otra vez en el resumen, nunca en un título; dentro de un paréntesis van entre corchetes; después, solo la sigla. Si una sigla se usa menos de tres veces, no se abrevia (norma APA).
4. **Términos definidos:** se usan siempre igual en todo el texto.
5. **Números, tablas y figuras:** si la norma es APA, palabras de cero a nueve y cifras desde 10, pero siempre cifras con unidades, porcentajes, estadísticos y fechas. Tablas y figuras numeradas en el orden en que se mencionan, cada una nombrada en el texto antes de aparecer, con el número en negrita, el título en cursiva y las siglas definidas en su nota.
6. **Formato según el manual del curso:** negritas (por ejemplo, en encabezados de tablas sí y dentro de párrafos no), cursivas en extranjerismos, decimales y miles según la norma pedida, guiones de rango.
7. **Extensión:** páginas del cuerpo según la pauta (de la introducción a los anexos, en el PDF exportado).
8. **Metadatos y nombre del archivo:** sin "borrador" ni versiones de trabajo; nombre según lo que pida la entrega.

## Conversión a LaTeX
También sirve a mitad del proyecto, no solo antes de entregar. Al pasar tablas, fórmulas o texto desde Word o Excel: las cifras se copian del archivo fuente sin volver a redondear, se conserva la estructura de la tabla y se compila para revisar que no cambió nada. Se informa qué se convirtió y cómo se comprobó.

## Pasos
1. Confirmar la versión del documento y el manual o pauta que manda.
2. Revisar los ocho puntos y escribir una tabla: ubicación (página y primeras palabras), problema, corrección propuesta.
3. Esperar el visto bueno. Aplicar solo lo aprobado, compilar de nuevo y confirmar que no aparecieron problemas nuevos.
4. Cierre: lo aplicado, lo que quedó pendiente y la ruta del PDF final.

## Errores frecuentes
- Corregir el formato y, de paso, cambiar redacción.
- Dar por buena una referencia sin abrir su enlace.
- Revisar el fuente y no el PDF que se va a entregar.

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
| AAAA-MM-DD | revision-de-entrega | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
