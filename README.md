# ¿Cuánto cambia el acierto del 1X2 al añadir la racha?

Estudiamos si añadir los **puntos por partido de los últimos cinco encuentros** a la media de temporada de cada equipo ayuda a predecir el **1X2** (victoria local, empate o victoria visitante) en la primera división española, y si la aportación cambia según el tramo de jornadas. Usamos [European Soccer Database](https://www.kaggle.com/datasets/hugomathien/soccer).

**Resultado principal.** En validación, la mejor variante fue la regresión logística sin racha, con un **55,7 %** de acierto frente al **49,2 %** de la referencia. En los 280 partidos de evaluación de 2015/16, añadir la racha redujo el acierto del **55,0 % al 54,3 %**, sin una mejora consistente por tramo.

- [Exploración y preparación de los datos](01_exploracion.ipynb)
- [Comparación de modelos, análisis de errores y conclusiones](02_modelos.ipynb)

## Preparación

Descarga y descomprime el archivo de Kaggle. Desde este repositorio ejecuta con Python 3 (solo usa la biblioteca estándar):

```sh
python preparar.py ruta/a/database.sqlite partidos.csv
```

El resultado contiene 2.240 encuentros de las temporadas 2008/09 a 2015/16. Cada fila identifica el partido, su fecha, temporada, jornada y los equipos local y visitante mediante sus identificadores. Las cuatro medias se expresan en puntos por partido (entre 0 y 3). La etiqueta es 1 para victoria local, X para empate y 2 para victoria visitante.

La jornada oficial determina los tramos 11–20, 21–30 y 31–38. Para calcular el historial se usa la fecha real del encuentro, incluidos los resultados de las primeras jornadas. Se reinicia el historial cada temporada y se exige un mínimo de cinco partidos anteriores por equipo. Los resultados del mismo día se incorporan después de generar todas las predicciones de esa fecha.

## Protocolo de evaluación

Reservar 2015/16 para la evaluación final y usar las siete temporadas anteriores para desarrollo, validando siempre sobre fechas posteriores a las de entrenamiento. Comparar cuatro familias de modelos con y sin racha en los mismos partidos. Informar del cambio en porcentaje de aciertos, en puntos porcentuales, tanto globalmente como por tramo. Los identificadores y la etiqueta no entran como predictores.

## Cuaderno de exploración

Coloca la base en `data/database.sqlite`. Desde esta carpeta, instala las dependencias con `python -m pip install -r requirements.txt` y abre `01_exploracion.ipynb` en Jupyter o VS Code con el mismo intérprete. Ejecuta las celdas en orden. El cuaderno produce `desarrollo.csv` con 1.960 partidos y cuatro variables de puntos. Las filas están ordenadas por fecha. El proceso de preparación y exploración es determinista.

Para los locales, la diferencia absoluta media entre la racha y la media acumulada aumenta de 0,34 a 0,42 puntos por partido entre el primer tramo y el último.

## Para empezar la comparación

El archivo `desarrollo.csv` incluido en el repositorio contiene solo los partidos elegibles de 2008/09 a 2014/15. El cuaderno lo regenera desde SQLite. Leer `resultado` como categoría de tres clases. Utilizar como predictores iniciales `media_local` y `media_visitante`; en la segunda versión añadir `racha_local` y `racha_visitante`. Mantener la misma familia de modelo y los mismos partidos al comparar las dos versiones.

La media de temporada y la racha favorecen a equipos distintos en el 16,0 %, 23,3 % y 28,0 % de los encuentros de cada tramo, respectivamente. El cuaderno indica los denominadores y los límites de esta observación.

## Cuaderno de modelos y resultados

Abre `02_modelos.ipynb` desde la raíz y ejecuta sus celdas con las dependencias de `requirements.txt`. Usa `desarrollo.csv` y `esp_matches_1516.csv`, que pueden regenerarse desde SQLite con `preparar.py` y separarse por la columna `temporada`. El cuaderno produce `predicciones_validacion.csv` con los pronósticos por partido. Los modelos estocásticos usan la semilla 0.

La búsqueda de ajustes y la evaluación por tramos de los cuatro modelos usan solo desarrollo. Para 2015/16 se reproduce la comparación logística con los ajustes de la primera versión, que ya había mostrado el test. Esta evaluación se interpreta como retrospectiva.

En 2015/16 la racha corrigió dos errores y estropeó cuatro aciertos. El cuaderno incluye resultados por jornada, matrices de confusión y dos ejemplos de partidos.

## Uso de IA

Usamos Codex como herramienta complementaria para agilizar el trabajo. Nos ayudó a concretar la pregunta y a redactar, ejecutar y revisar código de preparación de datos, exploración y evaluación. También lo usamos para revisar la documentación y explicar los resultados a partir de las salidas de los cuadernos.
