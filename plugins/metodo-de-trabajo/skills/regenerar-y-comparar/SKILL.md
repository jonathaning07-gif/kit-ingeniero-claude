---
name: regenerar-y-comparar
description: Úsala cuando hay que volver a correr un pipeline, un cuaderno, un script o un generador de informes y comprobar que el resultado no cambió más de lo esperado, por ejemplo "vuelve a correr todo", "regenera el informe" o "¿cambió algo?" después de cambiar una librería, corregir un paso, re-descargar datos o mover el proyecto. Fija antes la lista de diferencias esperadas, toma una foto del estado previo, compara por tipo de salida con criterios escritos y se detiene ante cualquier diferencia no prevista.
---

# Regenerar y comparar

Regenerar sin perder el control de qué cambió.

## Antes de regenerar
1. **Lista cerrada de diferencias esperadas**, escrita y aprobada por el usuario (por ejemplo, "cambia la fecha del pie y la versión de la librería").
2. **Foto del estado previo:** copia de las salidas actuales en una carpeta aparte, con su SHA256.
3. **Semilla:** verificar que los procesos aleatorios tienen la semilla fijada y anotada. Si no la tienen, declararlo y comparar con tolerancia.
4. Si basta con regenerar una parte (un cuaderno, una tabla), regenerar solo esa.

## Criterios de comparación
Quedan escritos en el comparador, no en la conversación:

| Tipo de salida | Criterio |
|---|---|
| Tablas y resultados publicados (texto o cifras ya redondeadas) | Iguales exactos |
| Números en coma flotante | \|nuevo − previo\| ≤ atol + rtol·\|previo\|, con atol y rtol escritos por columna; atol obligatorio si el valor puede ser 0 |
| Figuras | RMS de la diferencia de píxeles (escala 0–255) bajo un umbral declarado; guardar la imagen de diferencias |
| Texto de sistema (fechas, rutas, advertencias) | Ruido aceptado |
| Cualquier número de resultado | Si cambia fuera de su tolerancia, se detiene todo. Sin tolerancia declarada, la tolerancia es 0 |

Redondear una sola vez, desde el valor completo, nunca un valor ya redondeado.

## Pasos
1. Regenerar en una copia o rama, sin tocar los archivos entregados.
2. Comparar con el comparador y listar cada diferencia con su criterio.
3. Si aparece una diferencia que no está en la lista esperada: detenerse, mostrarla y esperar la decisión del usuario.
4. Cierre: diferencias esperadas encontradas, diferencias no esperadas (debería ser cero), SHA256 nuevos.

## Errores frecuentes
- Comparar "a ojo" o solo el número de filas.
- Aceptar una diferencia nueva porque "es chica".
- Reemplazar los archivos oficiales antes de terminar la comparación.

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
| AAAA-MM-DD | regenerar-y-comparar | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
