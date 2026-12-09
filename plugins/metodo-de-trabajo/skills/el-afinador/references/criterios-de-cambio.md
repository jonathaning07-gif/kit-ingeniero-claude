# Criterios para cambiar una skill

## Dónde va cada tipo de aprendizaje
| Aprendizaje | Dónde va en el SKILL.md |
|---|---|
| "Siempre hace X y no debe" | Sección **Errores frecuentes** |
| "Debe hacer siempre Y" | Sección **Reglas** |
| "Siempre le pido lo mismo para completar" (`[pedido]` repetido) | Sección **Pasos** o **Entrega**: hacerlo de entrada |
| "Le faltó un paso" | Sección **Pasos**, en su lugar del orden |
| "No se activó cuando pedí Z" | `description`: agregar la frase o el caso que el usuario usa |
| "Se activó cuando no correspondía" | `description`: acotar el caso o decir cuándo no usarla |
| Detalle largo (tablas, plantillas, códigos) | Archivo nuevo en `references/`, citado desde el SKILL.md |

## Cómo redactar la regla
- Como instrucción, en presente: "Conservar el ID de la página al renombrarla."
- Con el porqué, si no es obvio: "...porque otras páginas enlazan a ese ID."
- Sin nombres de proyectos, clientes ni personas.
- Una regla por línea.

## Ejemplo de propuesta
```
Skill: cartografo-de-procesos (1.0.0 → 1.1.0)
Evidencia:
  2026-10-02 · proyecto A · "otra vez me agrandaste las cajas y se montaron"
  2026-10-20 · proyecto B · "las cajas quedaron unas sobre otras al cambiar el tamaño"
Cambio (Errores frecuentes):
+ - Cambiar el tamaño de casillas sin escalar antes las posiciones de toda la página.
```

## Descripciones que se activan bien
- Empiezan con "Úsala cuando..." y nombran las frases o situaciones reales del usuario.
- Dicen qué entrega la skill en una frase.
- No pasan de 1.024 caracteres ni usan los símbolos < y >.

## Cuándo NO cambiar
- La corrección fue por un dato del proyecto, no por cómo trabaja la skill.
- Pasó una vez y el usuario no la ve como patrón.
- El cambio contradice otra regla que el usuario dictó: preguntar primero.
