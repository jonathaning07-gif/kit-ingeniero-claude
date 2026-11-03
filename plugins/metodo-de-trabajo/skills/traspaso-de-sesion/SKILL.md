---
name: traspaso-de-sesion
description: Úsala cuando el usuario pide un respaldo del proyecto, avisa que la sesión se queda sin contexto, retoma un trabajo avanzado en una sesión nueva, trabaja con dos sesiones en paralelo sobre el mismo proyecto o pide modo ahorro por límite de uso. Arma respaldos verificados, documentos de traspaso para pegar en la sesión nueva y reglas de convivencia entre sesiones.
---

# Traspaso de sesión

Continuidad entre sesiones de trabajo sin perder estado ni pisar el trabajo de otra sesión.

## Respaldo
1. Un único `.zip` con la fecha en el nombre (`respaldo_<proyecto>_AAAA-MM-DD.zip`), en la raíz del proyecto.
2. Solo copiar: no mover ni borrar nada del proyecto.
3. Incluir un `MANIFIESTO.txt` con la lista de archivos, su tamaño y su SHA256.
4. Verificar que el zip abre y que su contenido coincide con el manifiesto.
5. Entregar la ruta del zip y el número de archivos.

## Documento de traspaso
Cuando la sesión se queda sin contexto, crear `<PROYECTO>_CONTINUACION.md` con la plantilla de `references/plantilla-continuacion.md` y mostrarlo completo para que el usuario lo pegue al inicio de la sesión nueva. Corto y operativo: estado con fecha y hora, archivos a leer en orden, decisiones y reglas vigentes, pendientes y la siguiente acción concreta.

## Retomar
1. Leer los archivos en el orden indicado antes de hacer nada.
2. Si el proyecto usa git, revisar `git log --oneline -15` y `git status`, y comparar con el último commit esperado.
3. Guiarse por los archivos, no por la memoria de la conversación.
4. Si otra sesión trabajó en paralelo, revisar qué cambió y decirlo antes de seguir.
5. Si el usuario dice que las instrucciones nuevas reemplazan a las pendientes, descartar las pendientes.

## Sesiones en paralelo
- Cada sesión declara al inicio qué carpetas y archivos puede modificar. Todo lo demás es solo lectura.
- No correr scripts que regeneren archivos que pertenecen a la otra sesión.
- Al terminar, cada sesión deja escrito qué tocó, para que la otra lo lea al retomar.

## Modo ahorro (límite de uso)
- No lanzar agentes ni tareas nuevas; dejar terminar las que ya corren.
- Sin imágenes ni capturas, salvo al cerrar un bloque grande.
- Reporte de cierre en cinco líneas como máximo.
- Si hay que cortar: escribir el informe con lo que hay, marcar "sin verificar" lo no comprobado, dar la ruta y detenerse.

## Errores frecuentes
- Respaldo que mueve archivos en vez de copiarlos.
- Traspaso largo y narrativo. Tiene que caber en una pantalla y ser accionable.
- Retomar "de memoria" y rehacer algo que la otra sesión ya hizo.
