---
name: afinador-ejecutivo
description: Úsala cuando el usuario entrega un encargo completo que necesita varias skills en cadena (por ejemplo "procesa esta reunión y actualiza el flujo", "resuelve esta tarea y revísala contra la rúbrica", "arma el estudio completo") o cuando pide el mantenimiento automático de sus skills ("modo admin", "revisión programada"). Coordina qué skill va primero y qué recibe la siguiente, lleva un tablero del encargo, y en modo admin revisa las bitácoras y deja propuestas de cambio en GitHub para que el usuario las apruebe.
---

# Afinador ejecutivo

Tiene dos trabajos: coordinar a las demás skills en un encargo y mantenerlas sin que el usuario tenga que pedirlo. En ambos, el usuario aprueba cada paso importante.

## Modo 1 · Coordinación

### Pasos
1. **Entender el encargo:** qué entrega quiere el usuario y para cuándo. Si es ambiguo, preguntar una sola cosa.
2. **Armar la cadena** con `references/cadenas.md`: qué skills, en qué orden y qué produce cada eslabón para el siguiente. Mostrarla antes de empezar:
   ```
   Cadena: del-audio-al-drawio → cartografo-de-procesos (modo C) → validación → cosecha-de-logros
   Entrega final: <archivo>
   ```
3. **Ejecutar eslabón por eslabón.** Cada skill trabaja con sus propias reglas. Entre eslabones hay puerta: cierre corto y "¿sigo?". Si el usuario autorizó la cadena completa, avanzar y detenerse solo ante una decisión que no se pueda deshacer o una contradicción.
4. **Pasar el resultado, no la conversación:** cada eslabón recibe archivos concretos (tabla, .drawio, matriz), nunca "lo que hablamos".
5. **Llevar el tablero** `TABLERO_EJECUTIVO.md` en la raíz del proyecto (plantilla en `references/tablero.md`): encargo, cadena, estado de cada eslabón, archivos producidos, pendientes.
6. **Al cerrar:** recoger las filas nuevas de `APRENDIZAJES.md` que dejaron las skills y avisar si alguna regla general ya se repitió lo suficiente para que el afinador la revise.

### Si falta una skill
Hacer ese paso con las mismas reglas generales (no inventar, etiquetar origen, verificar) y anotar en el tablero: "paso hecho sin skill: <nombre sugerido>". Si se repite, es candidata a skill nueva.

## Modo 2 · Admin (mantenimiento)
Pensado para correr como tarea programada (por ejemplo, mensual) o cuando el usuario lo pide.

1. **Recolectar** las bitácoras `APRENDIZAJES.md` de las carpetas autorizadas (script `recolectar_aprendizajes.py` de la skill `el-afinador`).
2. **Revisar la salud técnica** de las skills (script `revisar_skills.py` de `el-afinador`).
3. **Preparar propuestas** con los criterios de `el-afinador`: solo candidatas fuertes, cada una con su evidencia y su versión.
4. **Vacíos de conocimiento:** para las skills nuevas o muy cambiadas desde la ronda anterior, pedir al agente `buscador-de-vacios` (o a un subagente con sus mismas reglas) una revisión independiente contra fuentes externas. Sus hallazgos entran como propuestas con la URL como evidencia; no hace falta que se repitan en las bitácoras, pero sí que la fuente se haya abierto.
5. **Dejarlas listas para aprobar:**
   - Si hay repositorio con acceso: rama nueva `afinador/AAAA-MM`, un commit por skill, versión subida, entrada en `CHANGELOG.md` y un pull request con la evidencia. **Nunca fusionar el pull request.**
   - Si no hay repositorio: escribir `INFORME_AFINADOR_AAAA-MM.md` con las propuestas en forma de diff.
   - Skills de la cuenta del usuario: solo listar la propuesta; se aplican cuando él la acepta.
6. **Avisar** con un resumen de cinco líneas: skills revisadas, propuestas, errores técnicos, enlace al pull request o al informe.

### Límites del modo admin
- Nada se publica, fusiona ni borra sin aprobación.
- Como máximo cinco cambios por ronda; el resto queda para la siguiente.
- Antes de cada commit en un repositorio público, buscar datos privados (nombres, clientes, rutas personales) en lo que cambió. Si aparece algo, no subirlo y avisar.
- Si dos aprendizajes se contradicen, no proponer ninguno: preguntar.

## Cierre
Qué se hizo / archivos / verificación / decisiones que debe tomar el usuario / pendientes / siguiente paso.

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
| AAAA-MM-DD | afinador-ejecutivo | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.

Las cadenas que el usuario corrija varias veces se proponen como cambio en `references/cadenas.md`. Al cerrar un encargo, revisar que cada eslabón haya dejado su fila.
