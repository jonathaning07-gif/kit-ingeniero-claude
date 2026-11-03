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
Al empezar, leer `APRENDIZAJES.md` en la raíz del proyecto, si existe, y aplicar las reglas de esta skill que tenga. Cada vez que el usuario corrija algo que hizo esta skill, agregar una fila:

```
| AAAA-MM-DD | prompt-maestro-code | proyecto o general | corrección del usuario, en sus palabras | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
