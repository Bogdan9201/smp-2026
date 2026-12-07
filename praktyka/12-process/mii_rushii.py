import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass

# When — подія; If — умова (або None); Then / Else — список дій.
# На кожну подію — рівно ОДНЕ правило з If/Else, тож конфлікту, як у E з роботи, немає.
PRAVYLA = [
    {"nazva": "R1", "when": "читач просить книжку",
     "if": lambda s: s["вільних"] == 0,
     "then": [("повідомити", "Вільних примірників немає: запис у чергу"), ("у_чергу", None)],
     "else": [("подія", "перевіряється читач")]},
    {"nazva": "R2", "when": "перевіряється читач",
     "if": lambda s: s["прострочено"] > 0,
     "then": [("повідомити", "Відмова: є прострочені книжки")],
     "else": [("подія", "перевіряється ліміт")]},
    {"nazva": "R3", "when": "перевіряється ліміт",
     "if": lambda s: s["на_руках"] >= 5,
     "then": [("повідомити", "Відмова: ліміт вичерпано")],
     "else": [("видати", None), ("повідомити", "Видано, повернути через 14 днів")]},
    {"nazva": "R4", "when": "минуло 12 днів",
     "if": lambda s: s["не_повернуто"],
     "then": [("повідомити", "Нагадування читачу про повернення")],
     "else": []},
    {"nazva": "R5", "when": "читач повернув книжку",
     "if": lambda s: s["черга"] > 0,
     "then": [("повернути", None), ("повідомити", "Книжка вільна: повідомлено першого в черзі")],
     "else": [("повернути", None), ("повідомити", "Примірник повернено у фонд")]},
]

TEKST_PRAVYL = """R1  When читач просить книжку   If вільних примірників немає  Then запис у чергу       Else перевірити читача
R2  When перевіряється читач   If є прострочені книжки          Then відмова              Else перевірити ліміт
R3  When перевіряється ліміт   If на руках уже 5 книжок         Then відмова              Else видати книжку
R4  When минуло 12 днів        If книжку не повернуто           Then нагадування          Else —
R5  When читач повернув книжку If є черга на цю книжку          Then повідомити першого   Else у фонд"""


class Biblioteka:
    def __init__(self, vilnykh=1, prostrocheno=0, na_rukakh=0, cherha=0):
        self.s = {"вільних": vilnykh, "прострочено": prostrocheno, "на_руках": na_rukakh,
                  "черга": cherha, "не_повернуто": False}
        self.povidomlennia = []

    def diia(self, shcho, obiekt):
        s = self.s

        def vydaty():
            s["вільних"] -= 1
            s["на_руках"] += 1
            s["не_повернуто"] = True

        def povernuty():
            s["на_руках"] -= 1
            s["не_повернуто"] = False
            if s["черга"] == 0:
                s["вільних"] += 1

        {"повідомити": lambda: self.povidomlennia.append(obiekt),
         "у_чергу": lambda: s.__setitem__("черга", s["черга"] + 1),
         "видати": vydaty,
         "повернути": povernuty,
         "подія": lambda: self.podiia(obiekt)}[shcho]()

    def podiia(self, nazva):
        for p in PRAVYLA:  # усі правила з цією подією — по черзі
            if p["when"] != nazva:
                continue
            gilka = p["then"] if p["if"] is None or p["if"](self.s) else p["else"]
            for shcho, obiekt in gilka:
                self.diia(shcho, obiekt)

    def stan(self):
        s = self.s
        return (f"вільних: {s['вільних']}, на руках: {s['на_руках']}, у черзі: {s['черга']}; "
                f"повідомлення: {self.povidomlennia or '—'}")


def sproba1():  # звичайна видача
    b = Biblioteka(vilnykh=2)
    b.podiia("читач просить книжку")
    return b


def sproba2():  # відмова через борг
    b = Biblioteka(vilnykh=2, prostrocheno=1)
    b.podiia("читач просить книжку")
    return b


def sproba3():  # немає примірників → черга; потім повернення з чергою
    b = Biblioteka(vilnykh=0, na_rukakh=1, cherha=0)
    b.podiia("читач просить книжку")
    b.podiia("читач повернув книжку")
    return b


def sproba4():  # ліміт 5 книжок
    b = Biblioteka(vilnykh=3, na_rukakh=5)
    b.podiia("читач просить книжку")
    return b


def sproba5():  # видали, минуло 12 днів → нагадування
    b = Biblioteka(vilnykh=1)
    b.podiia("читач просить книжку")
    b.podiia("минуло 12 днів")
    return b


SPROBY = [
    ("1", "вільна книжка, боргів немає, на руках 0", sproba1),
    ("2", "є вільна книжка, але в читача є борг", sproba2),
    ("3", "вільних немає → черга; потім хтось повертає книжку", sproba3),
    ("4", "на руках уже 5 книжок", sproba4),
    ("5", "видали книжку, минуло 12 днів", sproba5),
]


def na_kozhnu_podiiu_odne_pravylo():
    """Перевірка «немає конфлікту»: на кожну подію реагує не більше одного правила."""
    podii = [p["when"] for p in PRAVYLA]
    return len(podii) == len(set(podii))


if __name__ == "__main__":
    print("Мої правила:\n")
    print(TEKST_PRAVYL, "\n")
    for nomer, opys, f in SPROBY:
        print(f"{nomer}  {opys}\n   → {f().stan()}\n")
    print("Конфлікту правил немає (одна подія — одне правило):", na_kozhnu_podiiu_odne_pravylo())
