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
Al empezar, leer `APRENDIZAJES.md` en la raíz del proyecto, si existe, y aplicar las reglas de esta skill que tenga. Cada vez que el usuario corrija algo que hizo esta skill, agregar una fila:

```
| AAAA-MM-DD | del-audio-al-drawio | proyecto o general | corrección del usuario, en sus palabras | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
