---
name: cosecha-de-logros
description: Úsala cuando el usuario quiere armar o actualizar su CV, su perfil de LinkedIn o su perfil profesional a partir de lo que hizo en una práctica, trabajo o proyecto, o cuando necesita pedir una carta de recomendación. Revisa los chats, documentos y entregables del proyecto, rescata solo lo que el usuario hizo y tiene respaldo, y lo convierte en líneas de CV y LinkedIn más la lista de lo que debe validar su jefatura.
---

# Cosecha de logros

Convertir el trabajo real en líneas de CV que el usuario pueda defender en una entrevista.

## Fuentes
Chats del proyecto, sus documentos y entregables, y lo que el usuario cuente. Antes de empezar, listar qué fuentes se revisaron y cuáles no se alcanzaron.

## Reglas
1. Solo entra lo que el usuario hizo y tiene respaldo: un entregable, un registro o algo que él confirme. Cada línea lleva su evidencia (archivo o chat, y fecha).
2. **No inventar métricas.** Un porcentaje o una cifra entra solo si sale de un archivo del proyecto; si no, la línea va sin cifra. Nunca reutilizar logros redactados para otra persona.
3. Lo que fue propuesta y no se implementó se escribe como propuesta ("propuso", "diseñó"), no como resultado.
4. Datos de la empresa o de clientes: solo lo que el usuario autorice publicar. Ante la duda, un nombre genérico ("una agencia de aduanas").
5. Cruzar fechas, cargos y nombres de títulos entre fuentes (CV, perfil, certificados). Las diferencias se listan sin elegir una, y se marcan las líneas desactualizadas o lo que falta en una fuente.
6. Si hay material de otras personas mezclado (cuentas compartidas, trabajos grupales), separar lo que es del usuario.

## Pasos
1. **Inventario:** tarea, herramienta o método, resultado y evidencia. Usar la tabla de `references/plantillas-cv.md`.
2. **Clasificar:** confirmado / a validar por la jefatura / propuesta.
3. **Redactar:**
   - De 3 a 5 líneas de CV por experiencia, con la fórmula verbo + qué + cómo + resultado con respaldo.
   - Resumen y experiencia para LinkedIn.
   - Lista de lo que conviene que la jefatura valide.
   - Si lo pide, el borrador del correo para solicitar una carta de recomendación, con los logros que la jefatura puede confirmar.
4. **Cierre:** tabla de evidencias y lo pendiente de confirmar.

## Errores frecuentes
- Inflar con adjetivos ("excepcional", "clave", "estratégico").
- Cifras sin fuente ("aumentó la productividad en 20 %").
- Atribuirse el resultado de un equipo sin decir cuál fue el aporte propio.
- Describir tareas ("encargado de...") en vez de lo que se logró.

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
| AAAA-MM-DD | cosecha-de-logros | proyecto o general | [tipo] lo que pasó, en palabras del usuario si las hay | regla deducida | pendiente |
```

- **proyecto:** vale solo para este trabajo (un color, un nombre, una convención del cliente).
- **general:** la skill debería hacerlo siempre así. No se aplica a la skill desde aquí: la revisa `el-afinador`.
- Si el archivo no existe, crearlo con el encabezado `| fecha | skill | tipo | lo que pasó | regla | estado |`.
- Si no hay carpeta de proyecto donde escribir, mostrar las filas al final para que el usuario las guarde.
- No inventar aprendizajes: cada fila sale de algo que pasó en esta sesión.

Al cerrar la sesión, mostrar las filas nuevas en una línea cada una.
