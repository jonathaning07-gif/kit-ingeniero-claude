---
name: fases-con-puerta
description: Úsala para llevar un análisis, estudio o entregable largo por fases, con permiso explícito del usuario entre una fase y la siguiente. Verifica las fuentes por hash, lleva registros de decisiones, brechas y números, y cierra cada fase con datos que el usuario puede comprobar por su cuenta. Sirve para prácticas profesionales, tesis, informes técnicos y estudios con datos.
---

# Fases con puerta

Método para trabajos largos donde el usuario quiere controlar cada avance y verificar por su cuenta lo que se le entrega. Ningún paso de fase ocurre sin su autorización.

## Al empezar o retomar
1. Si existe un prompt maestro del proyecto (por ejemplo `PROMPT_*.md`), leerlo completo y seguirlo al pie de la letra. Si cambió desde la última lectura, releerlo y decir qué cambió.
2. Leer los registros en este orden: `DECISIONES.md`, `BRECHAS.md`, `NUMEROS.md`. Si no existen, crearlos con las plantillas de `references/plantillas-registros.md`.
3. Guiarse por los archivos, no por la memoria de la conversación.

## Reglas
1. **Una fase a la vez.** No se inicia la siguiente hasta que el usuario escriba que está autorizada. Si el usuario dice "haz todo seguido", se avanza sin pedir permiso entre fases y solo se detiene ante un bloqueo, una contradicción o una decisión que no se pueda deshacer; las decisiones tomadas quedan en `DECISIONES.md` para su revisión.
2. **Fuentes intactas.** Las fuentes no se modifican. Antes de usarlas, calcular su SHA256 y compararlo con el esperado; si no coincide, detenerse y avisar.
3. **Versiones.** Cada salida se versiona (v01, v02...). Una versión cerrada no se sobrescribe: antes de cambiarla, se copia a `historial/` y se verifica la copia por SHA256. Nunca borrar: lo que sobra se mueve a `historial/` o `_to_delete/`. En el cuerpo de un informe no se citan números de versión ni SHA256 completos: una frase explica qué es la huella y remite al anexo. Al cerrar el estudio, los archivos oficiales quedan sin sufijo de versión.
4. **Un solo origen por número.** Todo valor que aparece en un entregable está en `NUMEROS.md` con su origen y su cálculo. Los entregables se producen con generadores (scripts); si alguien editó un entregable a mano, ese cambio se pasa al generador para que no se pierda al regenerar. Toda cifra derivada lleva en su fila la regla exacta de cálculo (corte, borde del rango, si se redondea antes o después de comparar).
5. **No inventar.** Cada afirmación lleva etiqueta de origen. Por defecto: OBSERVADO (medido o visto), DECLARADO (lo dijo alguien), DOCUMENTAL (sale de un documento), SUPUESTO (siempre con su rango), LECTURA (juicio del analista), POR CONFIRMAR. Lo que falta va a `BRECHAS.md`. Las etiquetas en mayúscula van en los registros; en el texto del informe el peso se dice con palabras ("según declaró", "es una lectura propia", "es un supuesto; falta comprobarlo"), con una nota de método corta al inicio. Un dato de encuesta o cuestionario es DECLARADO y no reemplaza a uno medido.
6. **Anonimización.** Personas por rol; clientes o terceros codificados (por ejemplo CLI-001). Los mapas de códigos quedan solo en local y fuera del control de versiones. Los nombres reales no se escriben en archivos de trabajo: si el usuario necesita verlos, se muestran en pantalla sin guardarlos. Si pide una versión interna con nombres, es un archivo aparte, fuera del repositorio. Las respuestas de cuestionarios se reportan solo agregadas; con una muestra chica, revisar si alguien se puede reidentificar.
7. **Decisiones primero en el registro.** Cada decisión del usuario se anota en `DECISIONES.md` con fecha y código antes de aplicarse.
8. **Ambigüedad.** Si algo del enunciado, pauta o rúbrica es ambiguo, preguntar. No resolverlo por cuenta propia.
9. **Git solo con pedido.** Sin `git add`, commit ni push salvo que el usuario lo pida. Antes de un commit: revisar `.gitignore`, mostrar la lista de lo que entra y buscar nombres, mapas de códigos, montos, datos bancarios y archivos de más de 50 MB (git advierte sobre ese tamaño y GitHub rechaza más de 100 MB). Si algo sensible ya entró, avisar y proponer cómo sacarlo del historial.
10. **Instalar con permiso.** Si falta una librería o herramienta, decir cuál y esperar el visto bueno antes de instalarla.

## Cierre de fase
Antes del cierre, **verificación independiente:** un subagente que no escribió el entregable recalcula las cifras con su propio código, sin leer el generador del autor y sin tocar archivos. Revisa el valor de cada cifra y también su significado (unidad, universo, período, emparejamiento), a quién se atribuye y si el texto le da más peso del que tiene. Deja sus reparos en una tabla; lo que no calce se informa, no se corrige en silencio.

Formato fijo y corto:

- **Qué se hizo:**
- **Archivos:** rutas absolutas y versiones; el entregable queda descargable o copiado a la carpeta que el usuario indicó, sin esperar a que lo pida
- **Verificación:** datos que el usuario puede comprobar por separado: SHA256 de fuentes y salidas, filas, sumas de control, porcentajes clave, y el resultado de la verificación independiente
- **Decisiones:** aplicadas (con código) y propuestas pendientes
- **Pendientes:** preguntas concretas para el usuario
- **Siguiente fase:** qué se haría, sin empezarla

Cuando el usuario responda con sus propios valores de verificación, contrastarlos con los propios antes de seguir y decir si coinciden.

## Entregables regenerables
Al regenerar un entregable (pptx, docx, pdf): regenerar en una copia, correr el verificador y comparar con la versión anterior (con `regenerar-y-comparar` si está disponible); solo entonces reemplazar el archivo en la carpeta indicada (pedir que lo cierre si está abierto) y dar un reporte corto. La estructura de informe que suele pedirse (resumen de una página, tabla con gráfico y explicación, anexos, sensibilidad, cierre de estudio) está en `references/patron-informe.md`.

## Errores frecuentes
- Empezar la fase siguiente "para adelantar". No se hace sin autorización.
- Reportar "todo coincide" sin dar los valores que permiten comprobarlo.
- Corregir un número directamente en el informe y no en `NUMEROS.md` ni en el generador: la próxima regeneración lo revierte.
- Resolver una contradicción entre fuentes eligiendo una. Se registra en `BRECHAS.md` y se pregunta.
- Llevar datos a otra granularidad (anual a mensual, regional a comunal) sin declararlo, o usar una variable estimada como si fuera observada.
- Dar por buena una cifra porque el verificador comparó el valor, sin revisar qué significa.

## Ejemplo de respuesta del usuario que esta skill espera
> Verifiqué tu cierre de la Fase 2 por separado: SHA256 de la v02, 12.480 filas y la suma de control coinciden. Decisiones: 1. Se excluyen los registros sin fecha. 2. La jornada se toma de 8,4 horas. Fase 3 autorizada.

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
| AAAA-MM-DD | fases-con-puerta | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
