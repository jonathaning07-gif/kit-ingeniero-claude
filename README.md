# Kit del ingeniero para Claude

Veintiuna skills en español para estudiantes y profesionales de ingeniería que trabajan con Claude. Salen de meses de trabajo real: una tesis, una práctica profesional en levantamiento de procesos y muchos ramos de Ingeniería Civil Industrial.

Todas comparten tres principios:

- **No inventar.** Lo que no tiene fuente queda como POR CONFIRMAR.
- **Verificar.** Las cifras se recalculan y los cierres traen datos que se pueden comprobar.
- **El usuario decide.** Nada se aplica sin su visto bueno.

## Qué trae

### Método de trabajo (`metodo-de-trabajo`)
| Skill | Para qué sirve |
|---|---|
| `fases-con-puerta` | Llevar un estudio o entregable largo por fases, con permiso entre fases, fuentes verificadas por hash y registros de decisiones, brechas y números. |
| `contraste-de-fuentes` | Revisar material de segunda mano (otra IA, un compañero, un informe antiguo) antes de usarlo: etiquetas de origen, recálculo de cifras y contradicciones. |
| `diagnostico-sin-tocar` | Auditar un documento, planilla o código en modo solo lectura: cada hallazgo con su ubicación exacta y un único informe. |
| `regenerar-y-comparar` | Volver a correr un pipeline o generador con una lista cerrada de diferencias esperadas y criterios de comparación escritos. |
| `anexo-reproducible` | Armar un paquete de código y datos que otra persona pueda ejecutar con un comando, probado en una copia limpia. |
| `traspaso-de-sesion` | Respaldos verificados, documentos de traspaso cuando la sesión se queda sin contexto, sesiones en paralelo y modo ahorro. |
| `prompt-maestro-code` | Diseñar en el chat un `PROMPT_CODE_*.md` para que Claude Code lo ejecute por fases, y revisar cada cierre que devuelve. |
| `el-afinador` | Administrar las demás skills: junta lo que aprendieron en cada proyecto, detecta correcciones repetidas y propone cambios con evidencia. Incluye `recolectar_aprendizajes.py` y `revisar_skills.py`. |
| `afinador-ejecutivo` | Coordinar varias skills en cadena para un encargo completo (por ejemplo, reunión → flujo → validación) con un tablero, y hacer el mantenimiento programado: deja los cambios propuestos como pull request para aprobar. |

Además trae dos agentes:
| Agente | Para qué sirve |
|---|---|
| `agente-de-entrega` | Dejar lista una entrega completa: coordina diagnóstico, regeneración, anexo, revisión final y láminas, y lista lo que falta frente a la pauta. |
| `buscador-de-vacios` | Revisar skills contra fuentes externas y proponer qué les falta, con la URL de cada fuente. |

### Académico (`academico`)
| Skill | Para qué sirve |
|---|---|
| `el-asesor-del-asesor` | Cuestionar la retroalimentación del profesor contra la pauta, decidir qué aplica y no repetir errores ya corregidos. |
| `desarmador-de-enunciados` | Pasar de un enunciado (foto, PDF, correo) a un plan por ítems, resolverlo en el formato pedido y revisarlo contra la rúbrica. |
| `reescritura-con-voz` | Reescribir la tesis párrafo a párrafo con cirugía mínima, un guardián de cifras y citas, y un perfil de la voz del autor. Incluye `guardian.py`. |
| `revision-de-entrega` | Última pasada antes de entregar: remisiones, siglas, citas contra referencias, enlaces, formato, extensión y conversión a LaTeX. |
| `comision-en-casa` | Preparar la defensa o un examen: estudio por capítulo, simulación de comisión y hoja de repaso. |
| `cuanto-me-falta` | Calcular la nota necesaria con las ponderaciones del programa, en escala 1–7 o 0–100. Incluye `nota_necesaria.py`. |

### Procesos (`procesos`)
| Skill | Para qué sirve |
|---|---|
| `cartografo-de-procesos` | Crear y estandarizar flujogramas draw.io de muchas páginas sin resumir ni desordenar, con modos A/B/C, estándar visual y validación. Incluye `validar_drawio.py`. |
| `del-audio-al-drawio` | Llevar transcripciones de reuniones y entrevistas al flujo: qué ya estaba, qué aportó el entrevistado y qué propone el autor. |
| `inventario-antes-de-mover` | Ordenar carpetas o migrar un historial: inventario con motivo, plan autorizado, movimientos verificados por hash y nada borrado. |

### Carrera (`carrera`)
| Skill | Para qué sirve |
|---|---|
| `cosecha-de-logros` | Convertir lo que hiciste en una práctica o proyecto en líneas de CV y LinkedIn con respaldo, sin métricas inventadas. |
| `correo-al-grano` | Correos, WhatsApp y cartas para profesores, jefaturas y trámites, sin agregar de más. |
| `laminas-desde-documento` | Presentación de defensa o para la gerencia desde el documento entregado, con objetivos y cifras textuales y notas ajustadas a la duración. |

## Cómo aprenden
Una skill no se modifica sola. En este kit, cada skill deja en `APRENDIZAJES.md` (en la raíz de cada proyecto) al menos una fila por uso: cada cosa que el usuario pidió para corregir o completar el trabajo, las correcciones, las fricciones, los aciertos o un uso sin cambios, marcada como **proyecto** o **general**, y la lee al empezar la sesión siguiente. Cada cierto tiempo, `el-afinador` junta esas bitácoras, detecta lo que se repite en varios proyectos y propone cambios concretos a cada `SKILL.md`. Solo se aplica lo que el usuario aprueba, y cada cambio sube la versión del plugin.

`afinador-ejecutivo` puede hacer esa revisión como tarea programada: junta las bitácoras, revisa la salud técnica y deja las propuestas en un pull request. Nunca lo fusiona: eso lo decide el usuario.

```
| 2026-10-20 | cartografo-de-procesos | general | las cajas se montaron al agrandarlas | Escalar posiciones antes de agrandar casillas | pendiente |
```

## Instalación

### En Claude Code
```
/plugin marketplace add jonathaning07-gif/kit-ingeniero-claude
/plugin install academico@kit-ingeniero
```
Cambia `academico` por el grupo que quieras: `metodo-de-trabajo`, `academico`, `procesos` o `carrera`.

### En Claude (web, escritorio o móvil)
1. Descarga el `.zip` de la skill desde la carpeta [`descargas/`](descargas/).
2. En Claude, ve a **Customize → Skills** y sube el zip.
3. Actívala. Claude la usa sola cuando la tarea calza con su descripción.

Si tu plan es Team o Enterprise, puedes compartirla con tu equipo desde el mismo menú.

## Estructura
```
.claude-plugin/marketplace.json     catálogo del marketplace
plugins/<grupo>/.claude-plugin/     manifiesto de cada grupo
plugins/<grupo>/skills/<skill>/     SKILL.md, references/ y scripts/
descargas/                          un zip por skill, para subir a Claude
```

Cada skill sigue el formato abierto de Agent Skills: `SKILL.md` con nombre y descripción, instrucciones de menos de 500 líneas, y el detalle en `references/` y `scripts/`, que se cargan solo cuando hacen falta.

## Requisitos de los scripts
Python 3.8 o posterior, sin librerías externas.

## Contribuir
Si una skill no se activa cuando debería, o hace algo que no corresponde, abre un *issue* con el mensaje que usaste y lo que esperabas. Las mejoras se aceptan por *pull request*.

## Licencia
MIT. Ver [LICENSE](LICENSE).
