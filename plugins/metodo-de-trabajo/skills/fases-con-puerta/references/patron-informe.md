# Patrón de informe y cierre de estudio

## Informe
- **Resumen ejecutivo de una página** con los tres hallazgos principales, cada uno en una o dos frases con su número y su peso dicho con palabras. Sin pruebas estadísticas, códigos de escenario ni jerga: lo debe entender una lectora no técnica.
- **Cada tabla con su gráfico** y una explicación corta debajo que diga qué muestra y qué no.
- **Cada método se explica en una frase la primera vez** que aparece ("la mediana es el valor que deja la mitad de los casos a cada lado").
- **Detalle a anexos:** el cuerpo lleva una frase y la remisión al anexo.
- **Conclusiones** con su cifra y solo lo demostrado.
- Revisar el PDF página a página después del último cambio.

## Sensibilidad
- Cada resultado se da en el escenario base y en los escenarios que lo cambian. Si una conclusión se invierte entre escenarios, se dice.
- Una muestra chica se describe, pero no se compara.
- Lo parcial se rotula ("indicativo", "cota inferior") y esa advertencia acompaña a la cifra también en los resúmenes.
- Las filas fuera de la ventana del diseño se reportan aparte, no se descartan en silencio.

## Versiones para distintos lectores
Si el usuario las pide: informe técnico, resumen de una página y anexo académico, generados desde los mismos registros.

## Cierre de estudio
- `INDICE_ESTUDIO.md`: cada script, salida, cuaderno e informe con su SHA256 y la fase que lo generó.
- En los registros, marcar qué secciones están vigentes y cuáles son historial.
- `ESTADO_CIERRE.md`: solo hechos (qué quedó, dónde, qué falta), sin narración.
