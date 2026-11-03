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
5. Si el material mezcla datos de varias personas (por ejemplo, una cuenta compartida), los datos de identidad de terceros no entran al perfil del usuario.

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
