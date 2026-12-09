---
name: reescritura-con-voz
description: Úsala cuando el usuario reescribe o corrige un documento largo (tesis, memoria, informe en LaTeX o Word) párrafo a párrafo y dicta sus propias versiones ("aplica esta versión del párrafo", "te dicto las correcciones", "pasada de voz", "pásalo por mi perfil"). Aplica los cambios con cirugía mínima, protege cifras, citas y referencias con un guardián que compara contra una línea base, y mantiene un perfil de la voz del usuario a partir de lo que dicta.
---

# Reescritura con voz

Para que el documento final suene al autor y que ninguna cifra o cita cambie sin que él lo sepa.

## Antes de empezar
1. Confirmar la ruta del capítulo y crear una **línea base**: una copia del texto vigente (por ejemplo `base/`) que no se toca más.
2. Verificar contra las fuentes del proyecto los hechos de la unidad antes de mostrar cualquier texto.
3. Leer el perfil de voz (`VOZ_<AUTOR>.md`). Si no existe, crearlo con la plantilla de `references/perfil-de-voz.md`.
4. **Paso 0 de cada pasada:** listar los requisitos de la pauta o manual del curso y las correcciones que ya hizo el profesor, con archivo y página. Cada unidad se revisa contra ellos y las marcas de contenido obligatorio van antes que las de voz. Respetar dónde va cada cosa según la pauta (por ejemplo, la interpretación en Discusión y no en Resultados).

## Dinámica
1. Mostrar una unidad a la vez (párrafo o tanda de hasta tres), siempre y sin que el usuario lo pida, tal como se ve en el documento compilado: texto limpio sin comandos, negritas y cursivas como se imprimen y la página del PDF. Debajo, una tabla numerada que cita la frase exacta, con las observaciones separadas en **contenido** y **voz**.
2. Cuando el usuario entregue su versión: antes de aplicar, listar los formatos del original en esa unidad (negritas, cursivas, ecuaciones, separador de miles). Aplicarla textual, marcada (en LaTeX con `% CAMBIO`), conservando esos formatos salvo que diga otra cosa, y confirmar en el reporte cuáles se conservaron. Si la versión elimina una frase que tenía formato, preguntar dónde va.
3. **Hechos nuevos:** si la versión dictada trae un hecho, fecha o cifra que no estaba, verificarlo contra la fuente antes de aplicar. Si contradice los resultados u otro capítulo, retener toda la entrega y preguntar; no aplicarla a medias.
4. **Fuentes nuevas:** si el texto dictado nombra una fuente, proponer la cita y la entrada de referencia que le corresponden, sin aplicarlas, y decir dónde irían.
5. **Afirmaciones que cambian:** si un cambio modifica una afirmación (alcance, término, cifra), buscar esa misma afirmación en el resto del documento y proponer los ajustes. No abrir revisiones generales del proyecto sin preguntar: lo que aparezca fuera de la unidad se anota y se consulta.
6. **Cirugía mínima:** se cambia solo lo indicado. No mejorar redacción vecina ni reordenar.
7. Si una palabra dictada deja la frase peor o incoherente, decirlo en vez de arreglarla por cuenta propia.

## Guardián
Después de cada aplicación, correr `scripts/guardian.py` contra la línea base:

```
python scripts/guardian.py base/capitulo.tex capitulos/capitulo.tex
```

Compara tres conjuntos: cifras, citas (apellido + año, incluidas "s.f.") y referencias cruzadas (`\ref`, `\cite`, `\label`). Toda diferencia se muestra y solo se aprueba con un motivo escrito por el usuario. Las diferencias aprobadas se anotan para no volver a reportarlas.

## Pasada por el perfil
Cuando el usuario pide pasar un texto suyo por el perfil: aplicar solo las reglas [dictada] (las [aceptada] solo señalan) y mostrar los cambios sin aplicarlos, en una tabla numerada (dónde, antes, después, regla). El usuario responde por número qué se queda, qué se revierte y qué se ajusta. Lo que revierte o ajusta entra al perfil como caso [dictada]; pasa a regla con el segundo caso.

## Perfil de voz
Cada cambio dictado deja una regla con el antes y el después. Cada regla lleva su origen:
- **[dictada]** salió del usuario sin propuesta previa.
- **[aceptada]** la propuso otro (la IA o un revisor) y el usuario la aprobó.

Las [dictada] se usan para ajustar redacción en unidades nuevas; las [aceptada] solo para revisar, sin cambiar contenido. Elegir entre candidatos propuestos cuenta como [dictada]. Una regla necesita al menos dos casos; lo que sale de uno solo va a "decisiones puntuales" y no se aplica a otros capítulos.

Antes de confiar en el guardián, hacerlo fallar a propósito (incluidas dos averías que se compensan). Cada patrón nuevo que se le agrega lleva su avería de prueba.

## Cierre de unidad
Compilar y revisar el resultado. Reporte corto: aplicado, guardián, compilación, verificación, pendientes. Al cerrar un capítulo, respaldo.

## Errores frecuentes
- "Mejorar" la frase siguiente a la que se pidió cambiar.
- Cambiar un número al reescribir una oración ("1.344" que pasa a "más de 1.300").
- Marcar como [dictada] una regla que en realidad propuso la IA.
- Usar guiones largos de inciso cuando el autor no los usa.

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
| AAAA-MM-DD | reescritura-con-voz | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
