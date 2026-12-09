# Cambios

## 1.4.0 · 2026-12-08
Cruce de las skills con el historial de trabajo (sesiones de Claude Code de septiembre a diciembre de 2026, memoria y resúmenes de chats anteriores). Cada cambio responde a pedidos que el usuario repitió para corregir o completar el trabajo.

Skills nuevas:
- `diagnostico-sin-tocar` (metodo-de-trabajo): auditoría de solo lectura con ubicación exacta y un único informe.
- `regenerar-y-comparar` (metodo-de-trabajo): lista cerrada de diferencias esperadas, foto previa y criterios de comparación por tipo de salida.
- `anexo-reproducible` (metodo-de-trabajo): paquete ejecutable por otra persona, probado en una copia limpia.
- `revision-de-entrega` (academico): revisión final antes de entregar y conversión a LaTeX sin cambiar cifras.
- `laminas-desde-documento` (carrera): presentaciones desde el documento entregado, con notas ajustadas a la duración.
- `inventario-antes-de-mover` (procesos): ordenar o migrar con inventario, plan autorizado y verificación, sin borrar.

Skills actualizadas:
- `fases-con-puerta`: verificación independiente antes de cada cierre (valor y significado), etiquetas SUPUESTO y LECTURA, etiquetas solo en registros y peso dicho con palabras en el informe, historial de versiones verificado por hash, regla de cálculo en cada cifra, git e instalaciones solo con permiso, modo "todo seguido", ruta del entregable en el cierre y `references/patron-informe.md`.
- `traspaso-de-sesion`: respaldo con hora, script reutilizable y prueba desde la copia; retomar después de una sesión paralela; modo ahorro ampliado.
- `reescritura-con-voz`: paso 0 con la pauta, unidad como en el PDF con tabla de marcas, formatos listados antes de aplicar, verificación de hechos y fuentes nuevas, propagación de afirmaciones, pasada por el perfil y prueba del guardián. En el perfil, dos decisiones que se contradicen se dejan ambas y se avisa (antes se reemplazaba la anterior).
- `contraste-de-fuentes`: archivos y títulos citados en chats no prueban nada; procedencia de datos descargados.
- `comision-en-casa`: variante de ejercicios paso a paso y nuevos disparadores (control, ayudantía, transcripciones de clase).
- `desarmador-de-enunciados`: moneda y unidad en toda cifra, escenarios en copia aparte y variante de límite de páginas.
- `cosecha-de-logros`: cruce de fechas y cargos entre fuentes.
- `correo-al-grano`: disparadores para solicitudes académicas formales y postulaciones.
- `el-afinador`: el recolector también lista archivos `napkin.md`.

Agentes nuevos (metodo-de-trabajo, carpeta `agents/`):
- `agente-de-entrega`: coordina en su propio contexto la cadena de cierre (diagnóstico, regenerar y comparar, anexo, revisión final, láminas), lista los vacíos de la entrega frente a la pauta y devuelve un tablero.
- `buscador-de-vacios`: revisor independiente que contrasta skills con fuentes externas y propone cambios con URL. El modo admin del afinador ejecutivo lo usa como paso 4.

Revisión independiente de las skills nuevas contra fuentes externas (APA 7, guías de reproducibilidad de AEA y The Turing Way, numpy y matplotlib, WCAG y guías de accesibilidad, documentación de robocopy, OneDrive y GitHub):
- regenerar-y-comparar: tolerancias atol/rtol por columna, RMS para figuras, semillas y fin de la contradicción entre filas.
- anexo-reproducible: licencias y disponibilidad de datos, datos confidenciales, requisitos de cómputo, tabla resultado → script y prueba en un entorno nuevo.
- revision-de-entrega: compilación de LaTeX desde cero y avisos del log, reglas APA de siglas, números, tablas y figuras.
- laminas-desde-documento: cuerpo de 24 pt en sala, contraste 4,5:1, ritmo de 130 a 150 palabras por minuto y qué hacer si no cabe o no hay guion.
- inventario-antes-de-mover: copiar, verificar y recién entonces retirar el original; fechas con robocopy, rutas largas y archivos solo en línea.
- diagnostico-sin-tocar y laminas-desde-documento: descripciones que las separan de contraste-de-fuentes, revision-de-entrega, comision-en-casa y desarmador-de-enunciados.
- fases-con-puerta, traspaso-de-sesion y reescritura-con-voz: ajustes de coherencia con las skills nuevas.
- afinador-ejecutivo: cadenas nuevas con las seis skills y paso de vacíos de conocimiento en el modo admin.

- Versiones: metodo-de-trabajo 1.4.0, academico 1.3.0, procesos 1.3.0, carrera 1.2.0.

## 1.3.0 · 2026-12-08
- Las 15 skills aprenden en cada uso: la sección **Aprendizaje** ahora deja al menos una fila por sesión en `APRENDIZAJES.md`, con tipo `[pedido]` (cada cosa que el usuario pidió para corregir o completar el trabajo), `[corrección]`, `[fricción]`, `[acierto]` o `[uso] sin correcciones`, y crea el archivo si no existe. Se agregó la sección a cuanto-me-falta, correo-al-grano, cosecha-de-logros, contraste-de-fuentes, traspaso-de-sesion y el-afinador.
- `el-afinador`: trata los pedidos repetidos como algo que la skill debe hacer de entrada; clasifica aciertos y usos sin cambios; una skill que no aparece en ninguna bitácora se revisa por su `description`.
- `recolectar_aprendizajes.py`: lee la etiqueta de tipo (las filas sin etiqueta cuentan como corrección), agrega la tabla **Uso por skill** y solo propone un acierto como regla si se repite en 2 o más proyectos.
- Versiones: metodo-de-trabajo 1.3.0, academico 1.2.0, procesos 1.2.0, carrera 1.1.0.

## 1.2.0 · 2026-11-03
- Nueva skill `afinador-ejecutivo` (metodo-de-trabajo): coordina skills en cadena con un tablero por encargo (`references/cadenas.md`, `references/tablero.md`) y tiene un modo admin para el mantenimiento programado, que deja las propuestas en un pull request sin fusionarlo.

## 1.1.0 · 2026-11-03
- Nueva skill `el-afinador` (metodo-de-trabajo): junta las bitácoras de aprendizaje, detecta correcciones repetidas y propone cambios a las skills con evidencia. Incluye `recolectar_aprendizajes.py` y `revisar_skills.py`.
- Sección **Aprendizaje** en las skills complejas: fases-con-puerta, prompt-maestro-code, desarmador-de-enunciados, el-asesor-del-asesor, reescritura-con-voz, comision-en-casa, cartografo-de-procesos y del-audio-al-drawio. Anotan en `APRENDIZAJES.md` lo que el usuario les corrige y lo leen al empezar.

## 1.0.0 · 2026-11-03
- Primera versión: 13 skills en cuatro plugins (metodo-de-trabajo, academico, procesos, carrera).
