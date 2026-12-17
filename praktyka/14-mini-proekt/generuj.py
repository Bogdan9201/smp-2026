"""Генерує vstavky.sql з knyzhky.csv. Запуск: python generuj.py"""
import csv
from pathlib import Path

tut = Path(__file__).parent


def q(tekst):
    """Екранує лапки для SQL: O'Reilly -> 'O''Reilly'."""
    return "'" + tekst.replace("'", "''") + "'"


with open(tut / "knyzhky.csv", encoding="utf-8", newline="") as f:
    ryadky = list(csv.DictReader(f))

znachennia = [
    f"    ({q(r['nazva'])}, {q(r['avtor'])}, {int(r['rik'])})" for r in ryadky
]
sql = (
    "-- Згенеровано generuj.py з knyzhky.csv. Не редагуйте вручну.\n"
    "INSERT INTO knyzhky (nazva, avtor, rik) VALUES\n"
    + ",\n".join(znachennia)
    + ";\n"
)
(tut / "vstavky.sql").write_text(sql, encoding="utf-8")
print(f"Записано {len(ryadky)} книжок у vstavky.sql")