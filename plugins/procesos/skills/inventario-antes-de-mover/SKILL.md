---
name: inventario-antes-de-mover
description: Úsala cuando el usuario quiere ordenar carpetas (Documentos, Descargas, Escritorio, un proyecto), migrar un historial de chats o archivos a otro lugar, limpiar duplicados o reorganizar un repositorio de documentos. Primero hace un inventario con clasificación y motivo, después un plan que el usuario autoriza, y solo entonces mueve, sin borrar nada hasta verificar.
---

# Inventario antes de mover

Ordenar sin perder nada: nada se mueve sin inventario ni se borra sin verificación.

## Pasos
1. **Inventario.** Una tabla con cada elemento: ruta o título, tipo, fecha, tamaño, clasificación propuesta, destino, motivo y **base de la decisión** (si se leyó el contenido o solo el nombre). Para muchos elementos, por lotes.
2. **Duplicados.** Por nombre y por contenido (hash). Un duplicado se marca, no se borra. Antes de calcular hashes, detectar los archivos de nube que están solo en línea (calcularlos los descarga y ocupa disco) y preguntar.
3. **Plan.** Estructura de carpetas de destino y lista de movimientos. Marcar los destinos con rutas de más de 250 caracteres (en Windows y Office el límite es 260; en OneDrive, 400) y acortarlos antes. El usuario lo revisa y autoriza, por lote si es largo.
4. **Copiar.** Solo lo autorizado, sin renombrar salvo que el plan lo diga, conservando las fechas de archivos y carpetas (en Windows, con robocopy: primero `/L` para solo listar y después `/COPY:DAT /DCOPY:DAT`). Registrar cada movimiento (origen, destino, hash).
5. **Verificar.** Contar y comparar hashes entre origen y destino, y revisar las fechas en una muestra. Recién entonces el original pasa a `_to_delete/`.
6. **Cierre.** Lo movido, lo pendiente y una carpeta `_to_delete/` con lo que el usuario puede borrar después de revisar.

## Reglas
- No borrar nada. Lo que sobra va a `_to_delete/` y lo borra el usuario.
- Un elemento clasificado solo por su nombre se marca así; si la decisión importa, se abre.
- Un título aproximado o recordado no sirve para ubicar ni descartar un archivo.
- Si algo no calza en ninguna categoría, queda en "por decidir" y se pregunta.

## Errores frecuentes
- Mover todo de una vez porque "se ve claro".
- Tratar dos archivos con el mismo nombre como iguales sin comparar su contenido.
- Perder la fecha original al copiar.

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
| AAAA-MM-DD | inventario-antes-de-mover | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
