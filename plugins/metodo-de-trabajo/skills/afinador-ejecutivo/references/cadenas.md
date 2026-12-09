# Cadenas de skills

Cada cadena indica qué produce cada eslabón para el siguiente. Si una skill no está instalada, el paso se hace con las reglas generales y se anota en el tablero.

## Levantamiento de procesos
| Encargo | Cadena | Pasa al siguiente |
|---|---|---|
| "Tuve una reunión, actualiza el flujo" | del-audio-al-drawio → cartografo-de-procesos (modo C) → validación | tabla de clasificación → .drawio con capa de propuesta → bloque de verificación |
| "Estandariza el flujo maestro" | cartografo-de-procesos (modo A) → validación | .drawio nuevo → verificación antes/después |
| "Ordena estas carpetas" o "migra este historial" | inventario-antes-de-mover | inventario → plan autorizado → copia verificada |
| "Arma el flujo desde este procedimiento" | contraste-de-fuentes → cartografo-de-procesos (modo B) → validación | fuente revisada → .drawio → verificación |

## Universidad
| Encargo | Cadena | Pasa al siguiente |
|---|---|---|
| "Resuelve esta tarea" | desarmador-de-enunciados → resolución → el-asesor-del-asesor (chequeo de rúbrica) | tabla de desarme → entrega en la plantilla → chequeo ítem por ítem |
| "Me llegó la corrección, mejora el informe" | el-asesor-del-asesor → reescritura-con-voz | matriz aprobada → texto aplicado con guardián |
| "Prepárame para la defensa" | comision-en-casa (estudio) → comision-en-casa (comisión) → hoja de repaso | puntos débiles → preguntas priorizadas |
| "¿Cuánto necesito?" | cuanto-me-falta | — |
| "Déjalo listo para entregar" | diagnostico-sin-tocar → reescritura-con-voz (lo aprobado) → revision-de-entrega | informe de hallazgos → texto aplicado con guardián → PDF revisado |
| "Arma la presentación de la defensa" | laminas-desde-documento → comision-en-casa (comisión) | .pptx con notas → preguntas sobre las láminas |

## Proyectos largos con agente
| Encargo | Cadena | Pasa al siguiente |
|---|---|---|
| "Arma el estudio completo" | prompt-maestro-code → fases-con-puerta (en el agente) → revisión de cada cierre | PROMPT_CODE_*.md → cierres por fase → siguiente prompt |
| "Me quedo sin contexto" | traspaso-de-sesion | documento de continuación |
| "Revisa lo que me dio otra IA" | contraste-de-fuentes | revisión con etiquetas |
| "Cambié algo, vuelve a correr todo" | regenerar-y-comparar → fases-con-puerta (cierre) | comparación con diferencias esperadas → cierre verificado |
| "Arma el anexo para que otro lo corra" | regenerar-y-comparar → anexo-reproducible → revision-de-entrega (si va dentro del documento) | salidas confirmadas → paquete probado en limpio → documento revisado |
| "Revisa este estudio sin tocar nada" | diagnostico-sin-tocar | informe único |

## Carrera
| Encargo | Cadena | Pasa al siguiente |
|---|---|---|
| "Terminé la práctica, actualiza mi CV" | cosecha-de-logros → correo-al-grano (carta de recomendación) | inventario con evidencias → borrador de correo |
| "Responde este correo" | correo-al-grano | — |
| "Presenta el informe a la gerencia" | laminas-desde-documento → correo-al-grano (envío) | .pptx con notas → mensaje de envío |

## Agentes
- `agente-de-entrega` corre la cadena de cierre de una entrega (diagnóstico, regeneración, anexo, revisión final, láminas) en su propio contexto y devuelve un tablero.
- `buscador-de-vacios` revisa skills contra fuentes externas y deja propuestas con URL; lo usa el modo admin.

## Cierre de cualquier cadena
Recoger las filas nuevas de `APRENDIZAJES.md` y, si hay reglas generales repetidas, sugerir una revisión con el afinador.
