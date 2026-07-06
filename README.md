# Analizador de Logs en Python

Script que analiza un archivo de logs de texto (`.txt` o `.log`) y genera un resumen en consola con el total de eventos, el conteo por severidad (INFO/WARNING/ERROR), las líneas mal formateadas y las líneas sin fecha válida.

## Uso

```bash
python pythonAnalizaL.py
```

El programa pide la ruta del archivo de logs a analizar y muestra el resumen directamente en consola.

## Formato de línea esperado

```
[SEVERIDAD] YYYY-MM-DD mensaje
```

- `SEVERIDAD`: INFO, WARNING o ERROR (obligatorio).
- Fecha: opcional, pero si aparece debe tener formato `YYYY-MM-DD` y ser una fecha real del calendario.
- Mensaje: obligatorio; sin mensaje la línea se considera incompleta.

## Reglas de validación (decisiones del desarrollador)

- Una línea sin severidad válida entre corchetes se cuenta como **mal formateada**.
- Una línea vacía se cuenta como **mal formateada**.
- Una línea con severidad pero sin mensaje se cuenta como **mal formateada**.
- Una línea con severidad y mensaje, pero sin fecha o con fecha inválida, se cuenta como **evento válido** y además se suma al contador de **líneas sin fecha válida**.
- La validez de la fecha se comprueba con `datetime.strptime`, no solo con el formato de texto, para descartar fechas imposibles (ej. `2025-13-40`).

## Archivos de prueba incluidos

- `log_bueno.log`: 7 líneas, todas bien formadas (severidad + fecha válida + mensaje).
- `log_malo.log`: 8 líneas con distintos errores intencionales — línea sin fecha, fecha con formato correcto pero inexistente en el calendario, línea vacía, línea sin mensaje, severidad inválida (`[DEBUG]`) y línea con solo la severidad.

## Resultados esperados vs. obtenidos

| Archivo | Eventos válidos | INFO / WARNING / ERROR | Mal formateadas | Sin fecha válida |
|---|---|---|---|---|
| log_bueno.log | 7 | 3 / 2 / 2 | 0 | 0 |
| log_malo.log | 4 | 1 / 2 / 1 | 4 | 2 |

Ambos resultados coincidieron con lo calculado manualmente antes de ejecutar el script.

## Documentación adicional

Ver `reflexion_tecnica.docx` para el detalle de qué partes del código fueron apoyadas por IA (Claude), qué decisiones fueron propias del desarrollador, y un ejemplo concreto de una sugerencia de la IA que fue corregida tras las pruebas.

## Uso de IA

Se usó Claude como apoyo para proponer la expresión regular inicial, la estructura de funciones y explicar `datetime.strptime`. Las reglas de validación, el manejo de casos borde y la decisión final del comportamiento del programa fueron definidas por el desarrollador.

