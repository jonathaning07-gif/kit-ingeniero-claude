# Cambios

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
