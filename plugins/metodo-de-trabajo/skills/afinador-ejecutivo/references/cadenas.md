# Cadenas de skills

Cada cadena indica qué produce cada eslabón para el siguiente. Si una skill no está instalada, el paso se hace con las reglas generales y se anota en el tablero.

## Levantamiento de procesos
| Encargo | Cadena | Pasa al siguiente |
|---|---|---|
| "Tuve una reunión, actualiza el flujo" | del-audio-al-drawio → cartografo-de-procesos (modo C) → validación | tabla de clasificación → .drawio con capa de propuesta → bloque de verificación |
| "Estandariza el flujo maestro" | cartografo-de-procesos (modo A) → validación | .drawio nuevo → verificación antes/después |
| "Arma el flujo desde este procedimiento" | contraste-de-fuentes → cartografo-de-procesos (modo B) → validación | fuente revisada → .drawio → verificación |

## Universidad
| Encargo | Cadena | Pasa al siguiente |
|---|---|---|
| "Resuelve esta tarea" | desarmador-de-enunciados → resolución → el-asesor-del-asesor (chequeo de rúbrica) | tabla de desarme → entrega en la plantilla → chequeo ítem por ítem |
| "Me llegó la corrección, mejora el informe" | el-asesor-del-asesor → reescritura-con-voz | matriz aprobada → texto aplicado con guardián |
| "Prepárame para la defensa" | comision-en-casa (estudio) → comision-en-casa (comisión) → hoja de repaso | puntos débiles → preguntas priorizadas |
| "¿Cuánto necesito?" | cuanto-me-falta | — |

## Proyectos largos con agente
| Encargo | Cadena | Pasa al siguiente |
|---|---|---|
| "Arma el estudio completo" | prompt-maestro-code → fases-con-puerta (en el agente) → revisión de cada cierre | PROMPT_CODE_*.md → cierres por fase → siguiente prompt |
| "Me quedo sin contexto" | traspaso-de-sesion | documento de continuación |
| "Revisa lo que me dio otra IA" | contraste-de-fuentes | revisión con etiquetas |

## Carrera
| Encargo | Cadena | Pasa al siguiente |
|---|---|---|
| "Terminé la práctica, actualiza mi CV" | cosecha-de-logros → correo-al-grano (carta de recomendación) | inventario con evidencias → borrador de correo |
| "Responde este correo" | correo-al-grano | — |

## Cierre de cualquier cadena
Recoger las filas nuevas de `APRENDIZAJES.md` y, si hay reglas generales repetidas, sugerir una revisión con el afinador.
