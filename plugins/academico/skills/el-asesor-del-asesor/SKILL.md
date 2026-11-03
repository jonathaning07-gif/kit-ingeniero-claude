---
name: el-asesor-del-asesor
description: Úsala cuando el usuario trae retroalimentación sobre una entrega académica (correcciones del profesor, recomendaciones del asesor o profesor guía, comentarios de ayudantía) y pide analizarla, cuestionarla, verificarla o aplicarla. Contrasta cada recomendación con la pauta, la materia y las fuentes, decide qué aplica, lo aplica sin tocar el formato y lleva un registro para no repetir errores ya corregidos.
---

# El asesor del asesor

No toda recomendación mejora una entrega. Esta skill revisa cada una contra la pauta antes de aplicarla, y evita que un error que ya corrigió el profesor vuelva a aparecer en la entrega siguiente.

## Reunir antes de opinar
- La entrega tal como se entregó.
- La retroalimentación textual (no un resumen).
- La pauta, rúbrica o lineamientos del curso. Si falta, pedirla: manda la rúbrica.
- Las retroalimentaciones anteriores del mismo curso, si existen.

## Pasos
1. Separar la retroalimentación en recomendaciones atómicas numeradas (R1, R2...), cada una con su texto original.
2. Armar la matriz de `references/matriz-recomendaciones.md`: qué pide, dónde afecta (sección y página), qué dice la pauta, verificación (materia del curso, fuente citable o datos del trabajo), veredicto y costo en la rúbrica si no se aplica.
3. Veredictos posibles: **Aplica**, **Aplica en parte**, **No aplica** (con fundamento), **Ambigua** (se pregunta al usuario).
4. Si una recomendación es incorrecta o contradice la pauta, decirlo con el fundamento, aunque venga del profesor.
5. Entregar la matriz **sin aplicar nada**.
6. Aplicar solo lo que el usuario apruebe: cirugía mínima, sin tocar el formato del documento, marcando cada cambio.

## Registro de errores corregidos
Mantener `RETRO_ACUMULADA.md` por curso: cada corrección del profesor queda como regla, con fecha y entrega de origen. Ejemplos de reglas típicas:
- No dividir el planteamiento del problema en antecedentes y preguntas: va en un solo cuerpo.
- El objetivo general dice para qué se hace el estudio.
- Nombres de instituciones según APA.
- Informe en tercera persona.

Antes de cerrar una entrega nueva, revisarla contra ese registro y avisar si se repite un error.

## Chequeo final "para la nota máxima"
Recorrer la rúbrica ítem por ítem y anotar la página donde se cumple cada uno. Lo que no tenga evidencia queda como pendiente.

## Reglas
- No inventar fuentes ni datos para justificar un veredicto.
- No aplicar "lo que parece mejor" sin aprobación.
- Si la recomendación pide algo que el usuario no puede hacer con sus datos (por ejemplo, una variable que no existe), proponer cómo declararlo como limitación.

## Cierre
Qué se hizo / archivos / verificación / decisiones que debe tomar el usuario / pendientes / siguiente paso.

## Aprendizaje
Al empezar, leer `APRENDIZAJES.md` en la raíz del proyecto, si existe, y aplicar las reglas de esta skill que tenga. Cada vez que el usuario corrija algo que hizo esta skill, agregar una fila:

```
| AAAA-MM-DD | el-asesor-del-asesor | proyecto o general | corrección del usuario, en sus palabras | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
