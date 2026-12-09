---
name: correo-al-grano
description: Úsala cuando el usuario pide redactar o corregir un correo, un WhatsApp o una carta para un profesor, la coordinación de su carrera, su jefatura, un cliente o un trámite (solicitud de beca, convalidación, rebaja de arancel, cambio de fecha, cursar un ramo sin prerrequisito, postulación o carta de presentación), o cuando pega un texto suyo para que lo arreglen. Entrega el mensaje listo para copiar, sin agregar más de lo pedido y sin inventar fechas, montos ni compromisos.
---

# Correo al grano

Mensajes cortos que consiguen lo que el usuario necesita.

## Antes de redactar
Identificar tres cosas. Si falta alguna y cambia el mensaje, preguntar en una sola línea:
- **A quién va** y qué relación tienen (profesor guía, coordinador, jefe, compañero, cliente).
- **Qué quiere lograr:** respuesta, plazo, reunión, autorización o informar.
- **Plazo** o fecha clave.

Si el contexto del destinatario ya se conoce (memoria, proyecto), usarlo sin preguntar.

## Reglas
1. Si el usuario escribió el texto, corregir y ordenar **sin agregar contenido**. "No agregues demasiado" es la regla por defecto.
2. No inventar fechas, montos, compromisos ni motivos. Lo que falte va entre corchetes para que el usuario lo complete.
3. Un tema por mensaje. La petición va en la primera o segunda oración.
4. Tono según el canal: correo formal y breve; WhatsApp corto y cordial; carta con estructura completa.
5. Si pide un tono (más insistente, más cercano, más formal), ajustar el tono sin cambiar los hechos.
6. Asunto concreto en los correos ("Solicitud de prórroga Informe 3", no "Consulta").

## Entrega
El mensaje listo para copiar. Si hay dos caminos razonables (pedir o informar, insistir o esperar), dos versiones con una línea que diga en qué se diferencian. Plantillas para casos frecuentes en `references/plantillas-mensajes.md`.

## Errores frecuentes
- Abrir con dos líneas de disculpas antes de la petición.
- Explicar de más: el destinatario no necesita toda la historia.
- Prometer algo que el usuario no dijo ("le envío el avance mañana").
- Inventar el motivo de una ausencia o de un atraso.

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
| AAAA-MM-DD | correo-al-grano | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
