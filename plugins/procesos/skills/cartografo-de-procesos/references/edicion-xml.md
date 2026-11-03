# Edición del XML de draw.io

Un `.drawio` es XML: `<mxfile>` contiene una `<diagram>` por página. Cada página tiene un `<mxGraphModel>` con celdas `<mxCell>`.

## Páginas comprimidas
Algunas versiones guardan el contenido de `<diagram>` comprimido (texto en base64). Para leerlo:

```python
import base64, zlib, urllib.parse
def descomprimir(texto):
    datos = base64.b64decode(texto)
    xml = zlib.decompress(datos, -15).decode("utf-8")
    return urllib.parse.unquote(xml)

def comprimir(xml):
    datos = urllib.parse.quote(xml, safe="~()*!.'")
    c = zlib.compressobj(9, zlib.DEFLATED, -15)
    return base64.b64encode(c.compress(datos.encode()) + c.flush()).decode()
```

Se puede guardar sin comprimir: draw.io abre igual el `<mxGraphModel>` directo dentro de `<diagram>`.

## Celdas
- Casilla: `<mxCell id="..." value="Texto" style="..." vertex="1" parent="1"><mxGeometry x y width height as="geometry"/></mxCell>`
- Flecha: `<mxCell id="..." style="..." edge="1" source="idOrigen" target="idDestino" parent="1">`
- `parent` indica la capa. La capa base suele ser `id="1"`. Una capa nueva es una celda con `parent="0"` y sin `vertex`.

## Estilos útiles
| Efecto | Estilo |
|---|---|
| Rombo | `rhombus;whiteSpace=wrap;html=1;` |
| Rectángulo redondeado | `rounded=1;whiteSpace=wrap;html=1;` |
| Documento | `shape=document;whiteSpace=wrap;html=1;boundedLbl=1;` |
| Óvalo | `ellipse;whiteSpace=wrap;html=1;` |
| Colores | `fillColor=#DCEAF7;strokeColor=#5B84B1;fontColor=#000000;` |
| Flecha ortogonal | `edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;` |
| Flecha punteada | `dashed=1;dashPattern=6 6;` |
| Flecha animada | `flowAnimation=1;` |

## Enlaces y tooltips
Para que una casilla tenga enlace o tooltip, se envuelve en `<UserObject>`:

```xml
<UserObject id="abc" label="TRÁMITE BL" link="data:page/id,ID_DE_LA_PAGINA" tooltip="Nota larga aquí">
  <mxCell style="..." vertex="1" parent="1"><mxGeometry .../></mxCell>
</UserObject>
```

El ID de la página es el atributo `id` de su `<diagram>`. Renombrar la pestaña no cambia el ID; cambiar el ID rompe los enlaces.

## Escalar una página sin que se monte
Para pasar casillas de 220 × 70 a 260 × 80: primero multiplicar las coordenadas `x` e `y` de todas las celdas (por ejemplo × 1,18 y × 1,14), y después cambiar `width` y `height`. Mantener el centro de cada casilla.

## Reglas al escribir
- Leer con `xml.etree.ElementTree` o `lxml`, modificar por ID y escribir. Nunca regenerar la página completa.
- Conservar el orden de las celdas cuando sea posible (influye en qué queda encima).
- Validar al final con `scripts/validar_drawio.py`.
