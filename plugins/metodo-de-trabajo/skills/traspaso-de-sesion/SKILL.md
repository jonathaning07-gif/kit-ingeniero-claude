---
name: traspaso-de-sesion
description: Úsala cuando el usuario pide un respaldo del proyecto, avisa que la sesión se queda sin contexto, retoma un trabajo avanzado en una sesión nueva, trabaja con dos sesiones en paralelo sobre el mismo proyecto o pide modo ahorro por límite de uso. Arma respaldos verificados, documentos de traspaso para pegar en la sesión nueva y reglas de convivencia entre sesiones.
---

# Traspaso de sesión

Continuidad entre sesiones de trabajo sin perder estado ni pisar el trabajo de otra sesión.

## Respaldo
1. Un único `.zip` con la fecha en el nombre (`respaldo_<proyecto>_AAAA-MM-DD.zip`), en la raíz del proyecto. Si hay más de uno en el día, agregar la hora (`_HHMM`). El material pesado va en un zip aparte. Los respaldos anteriores no entran al zip nuevo y `respaldo_*.zip` va en `.gitignore`.
2. Solo copiar: no mover ni borrar nada del proyecto.
3. Incluir un `MANIFIESTO.txt` con la lista de archivos, su tamaño y su SHA256.
4. Verificar que el zip abre, que su contenido coincide con el manifiesto y que el proyecto funciona desde la copia: compilar o ejecutar desde lo extraído, sin el proyecto original, y contar páginas o salidas sin cifras fijas en el código.
5. Entregar la ruta del zip y el número de archivos.
6. El respaldo se arma con un script reutilizable que toma la fecha del día y deriva las rutas de su propia ubicación. Si algo cambia después del respaldo, se vuelve a correr al final, con los archivos nuevos (registros, perfiles, verificadores).

## Documento de traspaso
Cuando la sesión se queda sin contexto, crear `<PROYECTO>_CONTINUACION.md` con la plantilla de `references/plantilla-continuacion.md` y mostrarlo completo para que el usuario lo pegue al inicio de la sesión nueva. Corto y operativo: estado con fecha y hora, archivos a leer en orden, decisiones y reglas vigentes, pendientes y la siguiente acción concreta.

## Retomar
1. Leer los archivos en el orden indicado antes de hacer nada.
2. Si el proyecto usa git, revisar `git log --oneline -15` y `git status`, y comparar con el último commit esperado.
3. Guiarse por los archivos, no por la memoria de la conversación.
4. Si otra sesión trabajó en paralelo, revisar qué cambió y decirlo antes de seguir: correr los verificadores, compilar, buscar cambios aplicados a medias y textos propios que lo nuevo dejó desactualizados. Lo que la otra sesión ya hizo no se rehace.
5. Si el usuario dice que las instrucciones nuevas reemplazan a las pendientes, descartar las pendientes.

## Sesiones en paralelo
- Cada sesión declara al inicio qué carpetas y archivos puede modificar. Todo lo demás es solo lectura.
- No correr scripts que regeneren archivos que pertenecen a la otra sesión.
- Al terminar, cada sesión deja escrito qué tocó, para que la otra lo lea al retomar.

## Modo ahorro (límite de uso)
- No lanzar agentes ni tareas nuevas; dejar terminar las que ya corren.
- Sin imágenes ni capturas, salvo al cerrar un bloque grande.
- Leer extractos, no archivos completos. Las tablas largas se escriben a archivo y se muestra solo el resumen.
- Verificar solo lo nuevo (lo que tiene cifra o contenido cambiado), compilar una vez por sección y regenerar una sola vez al final.
- Mensajes intermedios de una línea; reporte de cierre en cinco líneas como máximo.
- Al retomar tras el límite, seguir desde el último punto limpio registrado.
- Si hay que cortar: escribir el informe con lo que hay, marcar "sin verificar" lo no comprobado, dar la ruta y detenerse.

## Errores frecuentes
- Respaldo que mueve archivos en vez de copiarlos.
- Traspaso largo y narrativo. Tiene que caber en una pantalla y ser accionable.
- Retomar "de memoria" y rehacer algo que la otra sesión ya hizo.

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
| AAAA-MM-DD | traspaso-de-sesion | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
