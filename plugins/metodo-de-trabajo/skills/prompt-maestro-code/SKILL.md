---
name: prompt-maestro-code
description: Úsala cuando el usuario diseña un trabajo en el chat para que lo ejecute Claude Code u otro agente. Arma un archivo PROMPT_CODE_TEMA.md con contexto, reglas, fuentes, fases y formato de cierre. Después revisa cada cierre que devuelve el agente y redacta el siguiente prompt corto, listo para pegar.
---

# Prompt maestro para Code

Cubre las dos puntas del circuito chat → agente → chat: el prompt maestro que el agente sigue al pie de la letra y la revisión de cada cierre que devuelve.

## Parte 1: el prompt maestro
Se guarda como `PROMPT_CODE_<TEMA>.md` dentro del proyecto. Usar la plantilla de `references/plantilla-prompt-maestro.md`, con estas secciones en orden:

1. **Contexto:** quién es el usuario en este trabajo, para quién es el entregable y qué pregunta responde.
2. **Reglas que no se negocian:** no inventar; etiquetas de origen; un solo origen por número; anonimización; estilo de redacción; qué archivos no se tocan.
3. **Fuentes:** ruta de cada fuente, SHA256 esperado y la regla de detenerse si no coincide.
4. **Registros:** decisiones, brechas y números, y en qué orden leerlos al retomar.
5. **Fases:** numeradas, cada una con objetivo, salidas versionadas y criterio de cierre. Ninguna empieza sin "autorizada".
6. **Formato de cierre:** qué se hizo / archivos / verificación / decisiones / pendientes / siguiente fase.
7. **Entregables:** nombres, carpeta destino, versiones (por ejemplo una con nombres y otra codificada) y generadores que los producen.

Antes de entregarlo: marcar lo que falte como pendiente en vez de suponerlo y preguntar lo ambiguo.

El mensaje de arranque para el agente queda en una línea:
> Lee completo `<ruta>/PROMPT_CODE_<TEMA>.md` y síguelo al pie de la letra.

Más el contexto que no esté en el archivo.

## Parte 2: revisar un cierre del agente
Cuando el usuario pegue el cierre de una fase:
1. Comprobar que trae todos los campos del formato y que la verificación tiene datos comprobables por separado.
2. Recalcular lo que se pueda desde el propio cierre (sumas, conteos, porcentajes) y señalar lo que no cuadra.
3. Separar lo que el agente decidió solo de lo que estaba autorizado.
4. Listar las preguntas que el usuario debe responder.
5. Redactar el siguiente prompt en un bloque de código:

```
Verifiqué tu cierre de la Fase N por separado: <valores>. Decisiones: 1. … 2. … Fase N+1 autorizada.
```

Si el prompt maestro cambió, la primera línea pide releerlo y dice qué cambió.

## Reanudar una sesión del agente
El prompt de reanudación pide leer en orden el prompt maestro y los registros, revisar `git log` y `git status`, y guiarse por los archivos.

## Errores frecuentes
- Prompt maestro sin criterio de cierre por fase: el agente no sabe cuándo parar.
- Reglas repartidas en varios mensajes en vez de estar en el archivo: se pierden al cambiar de sesión.
- Aprobar un cierre sin recalcular nada.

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
| AAAA-MM-DD | prompt-maestro-code | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
