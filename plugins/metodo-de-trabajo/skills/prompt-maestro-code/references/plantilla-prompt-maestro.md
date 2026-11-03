# Plantilla de prompt maestro

```markdown
# <TÍTULO DEL TRABAJO> · INSTRUCCIÓN DE INICIO

## 1. CONTEXTO
- Quién soy en este trabajo: <rol>
- Para quién es el entregable: <destinatario>
- Pregunta que responde: <pregunta>

## 2. REGLAS QUE NO SE NEGOCIAN
1. No inventar. Lo que no tenga fuente va como POR CONFIRMAR.
2. Etiquetas de origen: OBSERVADO, DECLARADO, DOCUMENTAL, POR CONFIRMAR.
3. Un solo origen por número: todo valor vive en NUMEROS.md.
4. Personas por rol; terceros codificados (CLI-NNN).
5. Estilo: <persona gramatical, sin relleno, etc.>
6. No modificar: <rutas>

## 3. FUENTES
| Archivo | Ruta | SHA256 esperado |
|---|---|---|
| | | |
Si un SHA256 no coincide, detente y avisa.

## 4. REGISTROS
Leer al retomar, en este orden: DECISIONES.md, BRECHAS.md, NUMEROS.md.

## 5. FASES
### Fase 0 · Inventario
- Objetivo:
- Salidas:
- Cierre cuando:
### Fase 1 · <nombre>
- Objetivo:
- Salidas (versionadas):
- Cierre cuando:
Ninguna fase empieza sin "autorizada".

## 6. FORMATO DE CIERRE
Qué se hizo / Archivos / Verificación (hash, filas, sumas de control, porcentajes clave) / Decisiones / Pendientes / Siguiente fase.

## 7. ENTREGABLES
| Entregable | Carpeta | Versiones | Generador |
|---|---|---|---|
| | | | |
```
