# Plantillas de registros

Copiar cada bloque a su archivo al iniciar el proyecto.

## DECISIONES.md

```markdown
# Decisiones

| Código | Fecha | Decisión | Motivo | Quién decide | Afecta a |
|---|---|---|---|---|---|
| D-01 | AAAA-MM-DD | | | usuario | |
```

Reglas: una fila por decisión; no se borran filas; si una decisión se revierte, se agrega una nueva fila que la reemplaza y lo dice.

## BRECHAS.md

```markdown
# Brechas

| Código | Fecha | Qué falta o qué no calza | Dónde se buscaría | Estado |
|---|---|---|---|---|
| B-01 | AAAA-MM-DD | | | abierta |
```

Estados: abierta, en consulta, cerrada (con la decisión o fuente que la cerró).

## NUMEROS.md

```markdown
# Números

| Código | Valor | Unidad | Origen (archivo, hoja, celda o script) | Cálculo | Usado en |
|---|---|---|---|---|---|
| N-01 | | | | | |
```

Regla: si un número aparece en un entregable y no está aquí, es un error.

## Registro de versiones (opcional)

```markdown
| Versión | Fecha | SHA256 (16 primeros) | Cambio |
|---|---|---|---|
| v01 | | | creación |
```

Este registro no se modifica nunca, solo se agregan filas.
