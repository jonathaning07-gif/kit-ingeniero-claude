---
name: cuanto-me-falta
description: Úsala cuando el usuario pregunta qué nota necesita para aprobar o llegar a una meta, cuánto le falta en un ramo, cuál es su promedio o qué pasa si le va mal en una evaluación. Lee las ponderaciones del programa o pauta del curso, toma las notas que ya tiene y calcula la nota necesaria en lo que falta, con escenarios. Funciona en escala 1,0 a 7,0 o 0 a 100.
---

# ¿Cuánto me falta?

Cálculo de la nota necesaria con las reglas del curso, no con supuestos.

## Datos que se necesitan
1. **Ponderaciones** de cada evaluación. Sacarlas del programa, pauta o reglamento del curso que suba el usuario; si no está, pedirlo. No suponer ponderaciones.
2. **Notas obtenidas** hasta ahora.
3. **Meta:** nota de aprobación (en Chile suele ser 4,0 en escala 1 a 7) u otra que pida el usuario.
4. **Reglas especiales** del curso: notas mínimas por componente (por ejemplo, examen sobre 4,0), eximición, redondeo, nota de presentación. Buscarlas en el programa y preguntar si no aparecen.

## Cálculo
Usar `scripts/nota_necesaria.py`:

```
python scripts/nota_necesaria.py --escala 1-7 --meta 4.0 \
  --nota "Informe 1:0.20:5.5" --nota "Informe 2:0.20:6.1" \
  --pendiente "Defensa:0.60"
```

Cada `--nota` es `nombre:peso:nota`; cada `--pendiente` es `nombre:peso`. Los pesos pueden ir en decimal o en porcentaje; si no suman 1 (o 100), el script avisa.

El script entrega:
- Promedio ponderado actual (sobre lo ya evaluado).
- Nota necesaria pareja en lo que falta para llegar a la meta.
- Si es imposible (mayor que el máximo) o ya está asegurada (menor que el mínimo).
- Tabla de escenarios: nota final según la nota en lo pendiente.

## Cómo responder
1. La nota necesaria en una frase, primero.
2. Los supuestos usados (ponderaciones, redondeo, mínimos), con su fuente en el programa.
3. Los escenarios en una tabla corta.
4. Si hay una regla de mínimo por componente, aplicarla aparte: la nota necesaria nunca puede quedar bajo ese mínimo.

## Errores frecuentes
- Promediar sin ponderar.
- Ignorar una nota mínima por componente: se puede tener promedio 4,0 y reprobar igual.
- Redondear antes de tiempo. Se redondea solo la nota final y según la regla del curso.
- Mezclar escalas (porcentaje de logro con nota 1 a 7) sin convertir con la tabla de exigencia del curso.
