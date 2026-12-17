"""Запуск: python zapusk.py — створює базу в памʼяті й показує роботу тригера та представлення."""
import sqlite3
from pathlib import Path

db = sqlite3.connect(":memory:")
db.executescript(Path(__file__).with_name("biblioteka.sql").read_text(encoding="utf-8"))
vstavky = Path(__file__).with_name("vstavky.sql")
if vstavky.exists():
    db.executescript(vstavky.read_text(encoding="utf-8"))

def pokazaty(zagolovok):
    print(zagolovok)
    for id_, nazva, avtor, stan in db.execute("SELECT * FROM stan_knyzhok"):
        print(f"  {id_}. {nazva} ({avtor}) — {stan}")

pokazaty("Початковий стан:")

print("\nСпроба видати книжку 2 (вона вже в Коваленко) Шевченку:")
try:
    db.execute("INSERT INTO vydachi (knyzhka_id, chytach_id) VALUES (2, 2)")
except sqlite3.DatabaseError as e:
    print("  ВІДХИЛЕНО тригером:", e)

print("\nКоваленко повертає книжку 2, після цього видача Шевченку проходить:")
db.execute("UPDATE vydachi SET data_povernennia = '2026-12-10' WHERE knyzhka_id = 2 AND data_povernennia IS NULL")
db.execute("INSERT INTO vydachi (knyzhka_id, chytach_id, data_vydachi) VALUES (2, 2, '2026-12-11')")
pokazaty("\nПідсумковий стан:")

print("\nПеревірка цілісності бази:")
print("  foreign_key_check:", db.execute("PRAGMA foreign_key_check").fetchall())
print("  integrity_check:  ", db.execute("PRAGMA integrity_check").fetchall())