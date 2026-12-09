---
name: del-audio-al-drawio
description: Úsala cuando el usuario trae transcripciones de reuniones, entrevistas o levantamientos en terreno (o notas, o el análisis de otra IA sobre ellas) y quiere llevar esa información a su flujograma de procesos en draw.io, Bizagi o BPMN. Clasifica cada dato por página y casilla del flujo, separa lo que ya estaba, lo que aportó el entrevistado y lo que propone el autor, y marca contradicciones.
---

# Del audio al draw.io

Paso previo a dibujar: ordenar lo que se dijo en una reunión para saber exactamente qué cambia en el flujo y dónde. El dibujo en sí lo hace la skill `cartografo-de-procesos`.

## Entradas
- Transcripciones o notas, con fecha y participantes por rol.
- El flujo vigente (.drawio) y su estándar de formato, si existe.
- Si hay un análisis previo de otra IA, se trata como fuente a verificar, no como verdad.

## Reglas
1. Solo se transcribe lo que se escucha con fiabilidad. No se fabrican transcripciones ni se completan frases.
2. Separar siempre tres cosas: lo que **ya estaba** en el flujo, el **aporte del entrevistado** y la **propuesta del autor**.
3. Personas por rol, no por nombre, si el entregable sale del equipo.
4. Las contradicciones entre entrevistados no se resuelven: se marcan para preguntar.
5. El flujo vigente no se modifica hasta que el usuario apruebe.

## Pasos
1. Leer el flujo y listar sus páginas y casillas (sin modificar).
2. Clasificar cada dato de la transcripción con la tabla de `references/tabla-clasificacion.md`: página, casilla existente o nueva, tipo, origen y cita corta o minuto.
3. Contrastar con el flujo: **confirma**, **contradice**, **nuevo** o **sin ubicación**.
4. Proponer los cambios por página.
5. Pasar a `cartografo-de-procesos` en modo C (capa de propuesta) para dibujarlos, probando primero con una página.
6. Cierre: tabla de cambios propuestos, contradicciones abiertas y preguntas para el próximo levantamiento.

## Preguntas que casi siempre faltan
- ¿Quién crea, modifica, autoriza y cierra este registro?
- ¿En qué sistema se hace y con qué permiso?
- ¿Qué pasa si se rechaza? ¿A quién se escala?
- ¿Cuánto demora y de qué depende?
- ¿Hay un orden obligatorio o "el que está listo se sube"?

## Errores frecuentes
- Convertir una opinión de un entrevistado en un paso oficial del proceso.
- Perder el minuto o la cita que respalda un cambio: después nadie sabe de dónde salió.
- Dibujar directo sobre la capa base.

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
| AAAA-MM-DD | del-audio-al-drawio | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
