"""Genera una fila por partido de liga usando solo resultados de fechas anteriores."""
import argparse
import csv
import sqlite3
from collections import defaultdict
from itertools import groupby
from pathlib import Path

QUERY = """
SELECT m.id, substr(m.date, 1, 10), m.season, m.stage,
       m.home_team_api_id, m.away_team_api_id, m.home_team_goal, m.away_team_goal
FROM Match AS m JOIN League AS l ON l.id = m.league_id
WHERE l.name = 'Spain LIGA BBVA'
ORDER BY m.date, m.id
"""
COLUMNS = [
    "partido", "fecha", "temporada", "jornada", "local", "visitante",
    "media_local", "media_visitante", "racha_local", "racha_visitante", "resultado"
]


def preparar(conexion):
    historial = defaultdict(list)
    for fecha, partidos in groupby(conexion.execute(QUERY), key=lambda fila: fila[1]):
        pendientes = []
        for partido, _, temporada, jornada, local, visitante, gl, gv in partidos:
            puntos_local = historial[temporada, local]
            puntos_visitante = historial[temporada, visitante]
            resultado = "1" if gl > gv else "2" if gl < gv else "X"
            if jornada >= 11 and min(len(puntos_local), len(puntos_visitante)) >= 5:
                yield [
                    partido, fecha, temporada, jornada, local, visitante,
                    sum(puntos_local) / len(puntos_local),
                    sum(puntos_visitante) / len(puntos_visitante),
                    sum(puntos_local[-5:]) / 5, sum(puntos_visitante[-5:]) / 5,
                    resultado,
                ]
            puntos = {"1": (3, 0), "X": (1, 1), "2": (0, 3)}[resultado]
            pendientes.extend([(puntos_local, puntos[0]), (puntos_visitante, puntos[1])])
        for historial_equipo, puntos in pendientes:
            historial_equipo.append(puntos)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("salida", type=Path)
    args = parser.parse_args()
    with sqlite3.connect(args.base.resolve().as_uri() + "?mode=ro", uri=True) as db:
        with args.salida.open("w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(COLUMNS)
            escritor.writerows(preparar(db))
