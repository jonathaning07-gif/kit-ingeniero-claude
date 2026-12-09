---
name: diagnostico-sin-tocar
description: Úsala cuando el usuario pide revisar, auditar o diagnosticar un documento, una planilla, un código o una carpeta sin cambiar nada ("no corrijas nada todavía", "solo repórtame qué es verdad", "dime qué está mal y detente"). Revisa en modo solo lectura, clasifica cada hallazgo con su ubicación exacta y deja un único archivo de informe para que el usuario decida qué se corrige. No es para material de segunda mano como la respuesta de otra IA o el trabajo de un compañero (usar contraste-de-fuentes) ni para la pasada final antes de subir un documento (usar revision-de-entrega).
---

# Diagnóstico sin tocar

Una revisión que no cambia nada. Sirve antes de corregir, para que el usuario vea el estado real y decida.

## Reglas
1. **Solo lectura.** No se edita, mueve, renombra ni regenera ningún archivo. La única salida es el informe (más la fila en `APRENDIZAJES.md`), y se guarda fuera de la carpeta revisada.
2. **Alcance cerrado.** Se revisa lo que el usuario indicó. Si aparece algo fuera del alcance, se anota al final como "visto de paso", sin investigarlo.
3. **Ubicación exacta.** Cada hallazgo lleva archivo, línea, celda o página, más las primeras ocho palabras del fragmento para encontrarlo aunque cambie la numeración.
4. **Contra qué se comparó.** Cada hallazgo dice con qué fuente o sección se contrastó.
5. **Sin verificar se dice.** Lo que no se pudo comprobar queda marcado "sin verificar", con lo que faltaría para hacerlo.

## Pasos
1. Confirmar qué se revisa y contra qué (fuente, pauta, versión anterior, otro capítulo).
2. Recorrer por unidad (párrafo, celda, archivo) y clasificar cada una: **correcto**, **error**, **contradicción**, **sin respaldo**, **sin verificar**.
3. Escribir el informe. En la tabla van solo las unidades que no están correctas; las correctas se informan como total (`DIAGNOSTICO_<tema>_AAAA-MM-DD.md`):

| # | Ubicación | Primeras palabras | Clasificación | Comparado con | Detalle |
|---|---|---|---|---|---|

4. Dar la ruta del informe, los totales por clasificación y detenerse.

Equivalencias con otras skills: correcto = calza (contraste-de-fuentes); sin respaldo = POR CONFIRMAR (fases-con-puerta).

## Errores frecuentes
- Corregir "de paso" algo evidente. Se reporta, no se toca.
- Hallazgos sin ubicación ("hay cifras inconsistentes en el capítulo 3").
- Dar por correcto lo que no se comparó con nada.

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
| AAAA-MM-DD | diagnostico-sin-tocar | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
