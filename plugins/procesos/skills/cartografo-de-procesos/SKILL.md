---
name: cartografo-de-procesos
description: Úsala cuando el usuario pide crear, actualizar, estandarizar, comparar o revisar un flujograma en draw.io (diagrams.net), ya sea un flujo maestro de varias páginas enlazadas, un subproceso, un flujo nuevo a partir de un procedimiento escrito o una conversión a BPMN o Bizagi. Trabaja en tres modos (solo formato, crear desde una fuente, propuesta en capa aparte), no resume ni desordena, conserva IDs y enlaces y valida el archivo antes de entregarlo.
---

# Cartógrafo de procesos

Flujogramas .drawio de levantamiento de procesos: muchas páginas, enlaces entre ellas y un contenido que no se puede perder.

Si el proyecto tiene un estándar visual propio (por ejemplo `ESTANDAR_DRAWIO.md`), ese archivo manda sobre esta skill. Si no existe, usar `references/estandar-visual.md` y decirlo en el cierre.

## Primero, el modo
Decir en qué modo se trabaja antes de tocar el archivo:
- **Modo A, solo formato:** colores, tamaños, flechas, alineación, enlaces. El contenido, el orden y las conexiones quedan iguales.
- **Modo B, crear desde una fuente:** el flujo se arma desde un procedimiento escrito, una transcripción, la foto de un diagrama o un documento. Cada casilla sale de la fuente; lo que no está va como POR CONFIRMAR.
- **Modo C, propuesta en capa aparte:** los cambios de estructura (pasos nuevos, rombos, ramas, secuencias) van en una capa nueva ("APORTES · PROPUESTA"), cerca de su casilla ancla y conectados a ella. La capa base queda idéntica hasta que el usuario apruebe.

Si un pedido mezcla formato y estructura: el formato en modo A y la estructura en modo C.

## Reglas que no se negocian
1. Trabajar sobre el .drawio entregado, en su última versión. Si el usuario lo editó a mano, partir de su archivo y no de la versión anterior entregada.
2. **No resumir.** Si un procedimiento tiene 15 acciones, quedan 15 casillas. La página de inicio es la columna vertebral y solo muestra grandes procesos y derivaciones; el detalle va en cada página.
3. **No inventar** pasos, responsables, sistemas, documentos, tiempos ni conexiones. Lo dudoso queda como POR CONFIRMAR.
4. **No cambiar el orden por estética.** A → B → C sigue A → B → C, con su orientación.
5. Si se pide una zona, se toca solo esa zona.
6. Lo nuevo va al costado para que el usuario lo ubique, salvo que pida integrarlo.
7. Conservar IDs de página y de celda, nombres de pestañas y enlaces internos (`data:page/id,...`). Planillas o análisis pueden depender de esos IDs.
8. Los clasificadores (tipo de carga, vía, tipo de trámite) se dibujan como alternativas, no como etapas en secuencia.
9. Distinguir un paso de un documento: "generar factura" es un paso; la factura es un documento.

## Cómo se edita
Editar el XML con un script, nunca reconstruyendo el diagrama desde cero. Ver `references/edicion-xml.md` (páginas comprimidas, estilos, enlaces, tooltips, capas, animación de flechas). Versionar el archivo (v10, v11...) y no sobrescribir la entrega anterior.

## Comparar versiones o levantamientos
Con un flujo original (levantamiento de un área, diagrama de una jefatura, foto) y el maestro: revisar caso por caso, armar una tabla de diferencias (falta en el maestro / falta en el original / distinto) y generar un .drawio por caso solo si el usuario lo pide.

## Validación antes de entregar
Correr `scripts/validar_drawio.py` sobre el archivo anterior y el nuevo:

```
python scripts/validar_drawio.py nuevo.drawio --antes anterior.drawio
```

Revisa XML válido, páginas, aristas sin origen o destino, enlaces internos rotos, superposiciones de casillas, flechas animadas y textos cambiados. Pegar su bloque de verificación en el cierre, más una tabla de errores pendientes (página, casilla, error). Si hubo correcciones masivas (ortografía, colores), entregar una planilla de cambios casilla por casilla.

## Cierre
Qué se hizo / archivos / verificación / decisiones que debe validar el usuario / pendientes / siguiente paso. Si del trabajo sale una regla nueva para el estándar, proponer la versión siguiente del estándar en vez de aplicarla en silencio.

## Errores frecuentes
- Agrandar casillas sin escalar antes las posiciones: todo se monta. Primero escalar posiciones, después tamaños.
- "Ordenar" una página moviendo bloques que estaban bien.
- Cambiar el ID de una página al renombrarla: rompe los enlaces de otras páginas.
- Cruzar todo el diagrama con flechas hacia una entidad en una esquina. Mejor repetir la entidad al lado de cada casilla.
- Mover una casilla para arreglar una flecha, cuando bastaba con mover la flecha.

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
| AAAA-MM-DD | cartografo-de-procesos | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
