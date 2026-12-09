---
name: anexo-reproducible
description: Úsala cuando el usuario necesita entregar un paquete de código y datos que otra persona pueda ejecutar en su computador, por ejemplo el anexo de una tesis, un informe técnico o un estudio ("que el profesor lo pueda correr", "arma el anexo", "que funcione en otro PC"). Ordena rutas, dependencias, datos y un comando único, escribe el LEEME y lo prueba en una copia limpia antes de entregarlo.
---

# Anexo reproducible

Un paquete que funciona en otro computador sin que el autor esté presente.

## Requisitos del paquete
1. **Rutas relativas** a la raíz del paquete. Ninguna ruta del computador del autor.
2. **Dependencias fijadas:** archivo de versiones (por ejemplo `requirements.txt` o `renv.lock`) con comandos de instalación probados, y el archivo de proyecto del entorno si se usa uno.
3. **Datos incluidos:** los crudos originales tal como se descargaron y los intermedios necesarios para correr cualquier paso por separado, en cualquier orden. Cada base con su cita, su licencia y la constancia de que se puede redistribuir; si no se puede, instrucciones para obtenerla. Si los crudos tienen datos personales o confidenciales: paquete con todo el código, datos anonimizados o simulados y la lista de resultados que no se pueden reproducir sin los originales.
4. **Un comando único** que corre todo, y mensajes claros cuando falta un insumo ("falta datos/crudos/x.csv: ver LEEME, paso 2").
5. **LEEME paso a paso:** requisitos (versión del lenguaje y del sistema operativo, memoria, disco y tiempo aproximado), instalación, orden de ejecución, semillas, tabla de scripts con su entrada y su salida, y tabla de cada tabla o figura del documento con el script que la produce.
6. **Limpio:** sin notas internas en el código, las figuras ni los nombres de archivo; sin datos personales; con un archivo de licencia para el código y los datos propios; dentro del límite de tamaño que fije la entrega.

## Pasos
1. Inventario de scripts, datos y salidas, con qué produce qué.
2. Corregir rutas y dependencias en una copia, sin tocar el proyecto de trabajo.
3. Escribir el LEEME.
4. **Prueba en limpio:** copiar el paquete a un entorno virtual o contenedor nuevo, o a otro computador (una carpeta nueva en el mismo equipo hereda los paquetes ya instalados), instalar desde cero según el LEEME y correr el comando único. Comparar las salidas con las del documento entregado (ver `regenerar-y-comparar` si está disponible).
5. Si el usuario hace su propia prueba, cada hallazgo suyo se corrige en el paquete y se repite la prueba en limpio.
6. Cierre: ruta del zip, tamaño, SHA256, resultado de la prueba y pendientes.

## Errores frecuentes
- Probar en la misma carpeta del proyecto, donde todo "ya está".
- Incluir solo los datos intermedios y no la descarga original.
- Cifras fijas en el código que dejan de calzar cuando cambian los datos.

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
| AAAA-MM-DD | anexo-reproducible | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
