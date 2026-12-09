---
name: contraste-de-fuentes
description: Úsala cuando el usuario pega o adjunta material que no viene de una fuente primaria, como la respuesta de otra IA, el trabajo de un compañero, un informe antiguo, un HTML o una planilla, y hay que revisarlo antes de convertirlo en documento o dato de trabajo. Etiqueta el origen de cada dato, recalcula las cifras, detecta contradicciones y propone decisiones sin aplicarlas.
---

# Contraste de fuentes

Revisión de material de segunda mano antes de usarlo. Un mensaje que solo trae un adjunto o un texto pegado, sin instrucción, suele ser este caso.

## Reglas
1. No inventar datos. Lo que no tenga fuente queda como [NC] (no confirmado) con la indicación de dónde buscarlo.
2. Cada dato lleva su etiqueta de origen:
   - [USUARIO] lo dijo el usuario
   - [ARCHIVO] se vio en el archivo
   - [CHAT dd-mm-aaaa] atribuido a una conversación concreta
   - [MEM-IA] solo está en la memoria de otra IA (respaldo débil)
   - [NC] no confirmado
   - [CHEQUEO] verificación propia
3. Un solo origen por número. Si el mismo valor aparece con cifras distintas, se registra como contradicción y no se elige ninguna.
4. Si algo de un enunciado o rúbrica es ambiguo, se pregunta. Manda la rúbrica por sobre cualquier resumen.
5. Un archivo mencionado en un chat no prueba que exista ni que sea la versión final; un título aproximado (por ejemplo, el que recuerda otra IA) no sirve para ubicar ni borrar nada. Si un dato sale solo de un título o un listado, sin abrir el contenido, se dice.
6. **Procedencia de datos:** registrar la fecha real de descarga (no la de ejecución), la URL exacta y el nombre oficial de la base. El archivo crudo no se reemplaza; una re-descarga se compara celda a celda en una carpeta aparte.
7. Si el material mezcla datos de varias personas (por ejemplo, una cuenta compartida), los datos de identidad de terceros no entran al perfil del usuario.

## Pasos
1. Identificar qué es el material, de dónde viene y quién lo generó.
2. Cruzarlo con lo conocido (documentos del proyecto, memoria, entregas anteriores) y clasificar cada punto en: **calza**, **contradice**, **origen dudoso**, **falta**.
3. Recalcular todo lo recalculable y escribir el cálculo en una línea. Ver `references/chequeos-frecuentes.md`.
4. Proponer decisiones sin aplicarlas.
5. Si el material viene de otra IA y hace falta más, redactar el siguiente prompt en un bloque de código, corto y listo para pegar.
6. Cerrar con el formato fijo.

## Formato de cierre
**[Nombre de la revisión]**
- **Qué se hizo:**
- **Archivos:**
- **Verificación:** calzan / contradicen / origen dudoso / faltan / [CHEQUEO]
- **Decisiones (propuestas, no aplicadas):**
- **Pendientes del usuario:** numerados, cada uno como pregunta concreta
- **Siguiente paso:**

No escribir en documentos ni en memoria hasta que el usuario dé el visto bueno.

## Errores frecuentes
- Aceptar una cifra porque "suena bien". Toda cifra recalculable se recalcula.
- Corregir en silencio una contradicción. Se muestra y se pregunta.
- Tratar la memoria de otra IA como fuente. Es una pista, no una prueba.
- Atribuirle al usuario una recomendación que hizo la IA anterior.

## Ejemplo
Material: "136 retornos mensuales entre nov-2011 y ene-2024".
[CHEQUEO] De nov-2011 a ene-2024 hay 147 meses, es decir 147 precios y 146 retornos, no 136. El período o la cantidad está mal → contradicción abierta, preguntar cuál es el período real.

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
| AAAA-MM-DD | contraste-de-fuentes | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
