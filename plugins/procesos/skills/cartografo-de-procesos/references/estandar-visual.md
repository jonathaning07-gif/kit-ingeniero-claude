# Estándar visual por defecto

Se usa cuando el proyecto no tiene uno propio. Estética ejecutiva y sobria: sin neón, sin degradados ni sombras exageradas.

## Formas y tamaños
| Familia | Forma | Tamaño (px) |
|---|---|---|
| Inicio y fin reales | óvalo | 200 × 70 |
| Actividad | rectángulo | 260 × 80 |
| Actor o departamento | rectángulo redondeado | 260 × 80 |
| Decisión (solo la pregunta) | rombo | 200 × 110 |
| SI / NO / alternativas | caja pequeña independiente | 80 × 46 |
| Documento | forma de documento | 260 × 80 |
| Sistema o plataforma | rectángulo | 260 × 80 |
| Nota o explicación | rectángulo gris | 260 × 100 |
| Continuidad entre páginas | círculo con el mismo identificador en origen y destino | 60 × 60 |
| Navegación (VOLVER, INICIO, ABRIR SUBPROCESO) | botón pequeño gris, sin flechas de proceso | 140 × 36 |

Las casillas de una misma familia tienen el mismo tamaño y color en todo el archivo. Si el texto no cabe: primero salto de línea, después ajustar el texto, y solo al final subir un poco la altura.

## Paleta (relleno / borde)
| Familia | Relleno | Borde | Texto |
|---|---|---|---|
| Etapa principal | #334E68 | #243B53 | blanco |
| Hito (inicio, cierre, aprobación clave) | #183B4E | #B08D57 | blanco |
| Actividad | #DCEAF7 | #5B84B1 | negro |
| Actor o departamento | #F1D4D6 | #A95A63 | negro |
| Decisión | #E6DDF2 | #76579D | negro |
| SI / NO | #EAE4F2 | #8067A2 | negro |
| Documento y sistema | #EEF1F4 | #687580 | negro |
| Resultado o completado | #D9EEE8 | #3D8878 | negro |
| Advertencia, espera o excepción | #F5E8C8 | #A47C35 | negro |
| POR CONFIRMAR | #FFE0B2 | #E65100 | negro |
| Título de página | #FFF2CC | #D6B656 | negro, negrita |

## Conectores
- Ortogonales, con origen, destino y punta visible. No pasan detrás de casillas.
- La flecha toma el color del borde de la casilla de la que sale.
- Flechas que salen o llegan a un actor, entidad, cliente o almacén: punteadas y animadas. El flujo principal no se anima.
- Notas y advertencias se unen a su ancla con línea punteada 6 6, sin animación.
- Separación uniforme entre casillas de 60 a 80 px; alineación por el centro, no por el borde.
- Las ramas de un rombo quedan equilibradas.

## Navegación y control
- Botones VOLVER e INICIO en cada página de detalle.
- Página de inicio con bloque de control del documento: título, versión, fecha, autor (por cargo) y quién valida.
- Cada página con su estado: SIN VALIDAR, EN REVISIÓN o VALIDADO.
- Notas largas como tooltip de su casilla, con "ⓘ" al final del texto visible.
- Casillas de trazabilidad de fuentes (ORIGEN) en una capa oculta, no borradas.

## Prioridad cuando hay conflicto
1. Preservar contenido. 2. Lógica. 3. Conexiones. 4. Orden. 5. IDs y enlaces. 6. Superposiciones. 7. Alineación. 8. Tamaños. 9. Distancias. 10. Conectores. 11. Cruces. 12. Jerarquía visual. 13. Paleta. 14. Navegación. 15. Validación técnica.
