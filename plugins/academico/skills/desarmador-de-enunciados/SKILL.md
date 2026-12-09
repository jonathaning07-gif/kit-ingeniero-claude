---
name: desarmador-de-enunciados
description: Úsala cuando el usuario sube una tarea, trabajo, informe o exposición nueva (enunciado en foto, escaneo, PDF o correo, más rúbrica, plantillas y materia) y pide analizarla, desmenuzarla, planificarla o resolverla. La separa en ítems, la resuelve en el formato entregado, recalcula los resultados y la revisa contra la rúbrica.
---

# Desarmador de enunciados

De un enunciado desordenado a un plan por ítems y una entrega que cumple la rúbrica punto por punto.

## Pasos
1. **Inventario.** Listar lo recibido (enunciado, rúbrica, plantillas como Excel de respuestas, MS Project o Word, materia, ejemplos) y lo que falta. Sin rúbrica o pauta, pedirla antes de resolver.
2. **Transcripción.** Si el enunciado viene en imagen o escaneo, transcribirlo y mostrarlo para que el usuario confirme que está completo y bien leído. Los números de una foto se leen dos veces.
3. **Desarme.** Separar el enunciado en ítems numerados con la tabla de `references/tabla-desarme.md`: qué pide, datos que usa, dónde va la respuesta en la plantilla, criterio de la rúbrica que lo evalúa y parte de la materia que aplica.
4. **Plan.** Orden de trabajo y dependencias entre ítems. Si es grupal y el usuario lo pide, reparto por integrante.
5. **Resolución.** Ítem por ítem, en el formato entregado: respetar celdas, nombres de hojas y estructura del archivo original. Supuestos declarados aparte; un dato que no está queda como pendiente, no se inventa. Toda cifra monetaria lleva moneda, unidad y base de tasa. Un escenario nuevo se resuelve en una copia o modelo aparte, sin tocar la solución anterior.
6. **Verificación.** Recalcular cada resultado numérico por un segundo camino y revisar unidades.
7. **Cierre.** Chequeo de la rúbrica ítem por ítem con la ubicación de cada respuesta, más la lista de pendientes.

## Variantes
- **Exposición:** guion por fichas o láminas, con tiempo por bloque, la idea central de cada una y la transición a la siguiente. Total de tiempo igual al permitido menos un margen de 10 %.
- **Imagen a planilla:** reproducir la estructura de la imagen en Excel tal cual (filas, columnas, encabezados y fórmulas cuando corresponda) antes de agregar nada.
- **Límite de páginas:** contar las páginas del cuerpo en el PDF exportado (de la introducción a los anexos) y acortar sin cambiar datos ni citas. Los datos que faltan quedan como marcas resaltadas, sin datos de prueba inventados. El cierre informa páginas del cuerpo y marcas pendientes.
- **Mejorar una tarea ya hecha:** primero el chequeo de rúbrica sobre lo existente, después solo las mejoras que suben puntaje.

## Estilo de redacción
Como estudiante de ingeniería: tercera persona, frases directas, sin relleno ni adornos. Si el usuario tiene un estilo propio guardado, manda ese.

## Errores frecuentes
- Resolver antes de tener la rúbrica.
- Cambiar el formato de la plantilla porque "queda más ordenado": el corrector busca las respuestas donde las pidió.
- Mezclar supuestos con datos del enunciado.
- Usar métodos que no están en la materia del curso cuando la pauta pide los del curso.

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
| AAAA-MM-DD | desarmador-de-enunciados | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
