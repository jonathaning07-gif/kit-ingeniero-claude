---
name: el-afinador
description: Úsala cuando el usuario quiere revisar, mejorar o mantener sus skills, por ejemplo "afina mis skills", "qué aprendieron mis skills", "revisión mensual de skills", al cerrar un proyecto o cuando una skill no se activó o hizo algo mal. Junta las bitácoras APRENDIZAJES.md de los proyectos, detecta las correcciones que se repiten y propone cambios concretos a cada SKILL.md, con su evidencia, para que el usuario los apruebe. También revisa la salud técnica de las skills.
---

# El afinador

Las skills no aprenden solas. Las demás skills de este kit anotan en `APRENDIZAJES.md` lo que el usuario les corrige; esta skill lee esas anotaciones y propone qué cambiar en cada `SKILL.md`. El usuario decide qué se aplica.

## Pasos

### 1. Inventario
Listar las skills del usuario y dónde vive cada una:
- en su cuenta de Claude (se cambian con una propuesta de actualización),
- en una carpeta local (`~/.claude/skills/` o un proyecto),
- en un repositorio (se cambian con un commit o pull request y una versión nueva).

### 2. Recolectar
Pedir las carpetas de proyectos y correr:

```
python scripts/recolectar_aprendizajes.py <carpeta1> <carpeta2> ... --salida RESUMEN_APRENDIZAJES.md
```

Junta todas las filas de `APRENDIZAJES.md`, muestra cuántas veces se usó cada skill y cuántos pedidos, correcciones, fricciones y aciertos dejó, las agrupa por skill, cuenta en cuántos proyectos aparece cada regla y lista otros registros de aprendizaje que encuentre (perfiles de voz, retroalimentación acumulada, puntos débiles). El script agrupa por palabras parecidas; después, unir a mano las reglas que dicen lo mismo con otras palabras. Si no hay bitácoras, preguntar al usuario qué correcciones recuerda haber repetido y revisar sus conversaciones recientes si hay acceso.

### 3. Clasificar cada regla
| Señal | Qué hacer |
|---|---|
| `[pedido]` | Se trata como corrección. Si el mismo pedido se repite (2 o más proyectos o 3 o más veces), se propone que la skill lo haga de entrada: un paso nuevo o un elemento más en la entrega. |
| `[uso] sin correcciones` | No es candidata. Cuenta como uso: muestra qué skills se usan y cuáles funcionan sin cambios. |
| `[acierto]` | Confirma una forma de trabajar. Si se repite en 2 o más proyectos, se propone escribirla como regla para que no dependa del criterio de cada sesión. |
| Tipo "proyecto" | Se queda en la bitácora del proyecto. No toca la skill. |
| Tipo "general", una sola vez | Candidata débil. Se muestra, no se propone todavía, salvo que el usuario la pida. |
| Tipo "general", en 2 o más proyectos o 3 o más veces | Candidata fuerte. Se propone el cambio. |
| Contradice una regla existente de la skill | No se elige: se le pregunta al usuario cuál manda. |
| Skill instalada que no aparece en ninguna bitácora | Puede que no se active: revisar su `description`. |
| La skill no se activó cuando debía | Revisar su `description`, no el cuerpo. |
| Dos skills se activan para lo mismo | Afinar ambas descripciones para separar los casos. |

### 4. Proponer
Por cada skill con candidatas fuertes, un bloque con:
- **Evidencia:** las filas de la bitácora (fecha, proyecto, corrección).
- **Cambio:** un diff mínimo al `SKILL.md`, normalmente una regla nueva, un error frecuente nuevo o un ajuste de la descripción.
- **Versión:** de corrección (1.0.0 → 1.0.1) si solo mejora la redacción; menor (1.0.0 → 1.1.0) si agrega una regla o una sección.

Ver criterios de redacción en `references/criterios-de-cambio.md`.

### 5. Aplicar lo aprobado
Solo lo que el usuario apruebe, skill por skill:
- **Skill de la cuenta:** proponer la actualización con el `SKILL.md` completo (la propuesta reemplaza el archivo entero, así que lleva todo lo que se conserva).
- **Repositorio:** editar, subir la versión en el `plugin.json` y en el `marketplace.json`, agregar una entrada al `CHANGELOG.md` y hacer commit. Antes de publicar, buscar datos privados (nombres, clientes, rutas personales) en lo que cambió.
- Marcar en cada bitácora las filas incorporadas: `incorporada vX.Y.Z`.

### 6. Salud técnica
Correr:

```
python scripts/revisar_skills.py <carpeta de skills o del repositorio>
```

Revisa que el nombre coincida con la carpeta, los límites de nombre y descripción, el largo del cuerpo (menos de 500 líneas), que los archivos citados en `references/` y `scripts/` existan y que los scripts de Python compilen.

## Reglas
- Nunca cambiar una skill sin aprobación explícita.
- No borrar reglas que el usuario dictó; si quedan obsoletas, proponer reemplazarlas.
- Una skill más larga no es una skill mejor. Si el cuerpo se acerca a 500 líneas, mover detalle a `references/`.
- No meter en una skill pública nada que identifique al usuario, a su empresa o a sus clientes.
- Una regla por corrección repetida, escrita como instrucción, no como anécdota.

## Cierre
Qué se revisó (skills, proyectos, filas) / propuestas por skill / salud técnica / lo aplicado y sus versiones / pendientes.

## Cada cuánto
Sugerir una revisión al cerrar cada proyecto grande o una vez al mes. Si el usuario quiere, dejarla como tarea programada.

## Aprendizaje
Cada uso de esta skill (incluido el modo admin) deja al menos una fila en `APRENDIZAJES.md`, en la raíz del proyecto.

1. **Al empezar:** leer `APRENDIZAJES.md` si existe y aplicar las reglas de esta skill que tenga.
2. **Durante el trabajo:** anotar en el momento, sin esperar al cierre, una fila por cada cosa que el usuario pida para corregir o completar el trabajo. Eso muestra lo que la skill debió hacer de entrada:
   - `[pedido]` el usuario pidió agregar, completar, ampliar o rehacer algo del tema ("falta la tabla de costos", "agrega las fuentes", "hazlo más corto"). La regla dice qué incluir o hacer desde el principio.
   - `[corrección]` el usuario cambió o rechazó algo que hizo la skill.
   - `[fricción]` faltó un dato, hubo que repetir un paso o la skill no cubría el caso.
   - `[acierto]` el usuario aprobó sin cambios algo que la skill decidió sin tener una regla para eso.
3. **Al cerrar:** repasar la sesión y anotar los pedidos que se hayan pasado. Si no hubo ninguno, dejar una fila `[uso] sin correcciones` con regla `—`. Así el afinador sabe qué skills se usan y cuáles funcionan bien.

```
| AAAA-MM-DD | el-afinador | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
