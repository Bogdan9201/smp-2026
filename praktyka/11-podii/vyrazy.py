import re
import tkinter as tk

ТОКЕН = re.compile(r"\s*(?:(\d+(?:[.,]\d+)?)|(.))")


class Pomylka(Exception):
    """Помилка у виразі, текст якої можна показати користувачу."""


def tokeny(ryadok):
    """Розбиває рядок на числа й знаки. Невідомий символ — помилка."""
    rezultat = []
    pozytsiia = 0
    ryadok = ryadok.rstrip()
    while pozytsiia < len(ryadok):
        zbih = ТОКЕН.match(ryadok, pozytsiia)
        chyslo, znak = zbih.groups()
        if chyslo is not None:
            rezultat.append(("ч", float(chyslo.replace(",", "."))))
        elif znak in "+-*/()":
            rezultat.append((znak, None))
        else:
            raise Pomylka(f"незрозумілий символ «{znak}»")
        pozytsiia = zbih.end()
    return rezultat


class Rozbirach:
    def __init__(self, tokeny_):
        self.t = tokeny_
        self.i = 0

    def pohlyanuty(self):
        return self.t[self.i][0] if self.i < len(self.t) else None

    def vzyaty(self):
        tok = self.t[self.i]
        self.i += 1
        return tok

    def vyraz(self):
        znach = self.dodanok()
        while self.pohlyanuty() in ("+", "-"):
            znak = self.vzyaty()[0]
            pravyi = self.dodanok()
            znach = znach + pravyi if znak == "+" else znach - pravyi
        return znach

    def dodanok(self):
        znach = self.mnozhnyk()
        while self.pohlyanuty() in ("*", "/"):
            znak = self.vzyaty()[0]
            pravyi = self.mnozhnyk()
            if znak == "*":
                znach *= pravyi
            else:
                if pravyi == 0:
                    raise Pomylka("на нуль ділити не можна")
                znach /= pravyi
        return znach

    def mnozhnyk(self):
        tok = self.pohlyanuty()
        if tok == "ч":
            return self.vzyaty()[1]
        if tok == "-":
            self.vzyaty()
            return -self.mnozhnyk()
        if tok == "(":
            self.vzyaty()
            znach = self.vyraz()
            if self.pohlyanuty() != ")":
                raise Pomylka("немає закривної дужки")
            self.vzyaty()
            return znach
        if tok is None:
            raise Pomylka("вираз обірвався: чекаю число або «(»")
        raise Pomylka(f"тут не може бути «{tok}»")


def obchyslyty(ryadok):
    """Повертає число. На будь-якій проблемі кидає Pomylka, а не інший виняток."""
    if not ryadok.strip():
        raise Pomylka("порожній вираз")
    rozbirach = Rozbirach(tokeny(ryadok))
    try:
        znach = rozbirach.vyraz()
    except RecursionError:
        raise Pomylka("забагато вкладених дужок")
    if rozbirach.i < len(rozbirach.t):
        tok = rozbirach.t[rozbirach.i][0]
        if tok == ")":
            raise Pomylka("зайва закривна дужка")
        raise Pomylka("після виразу зайве число" if tok == "ч" else f"після виразу зайве «{tok}»")
    if znach != znach or znach in (float("inf"), float("-inf")):
        raise Pomylka("число завелике")
    return znach


def formatuvaty(chyslo):
    if chyslo == int(chyslo) and abs(chyslo) < 1e15:
        return str(int(chyslo))
    return f"{chyslo:.10g}"


def main():
    vikno = tk.Tk()
    vikno.title("Вирази без eval")

    vvid = tk.StringVar()
    rez = tk.StringVar(value="—")
    taimer = {"id": None}

    tk.Label(vikno, text="Вираз:").grid(row=0, column=0, sticky="e", padx=8, pady=6)
    pole = tk.Entry(vikno, width=30, textvariable=vvid)
    pole.grid(row=0, column=1, padx=8)
    tk.Label(vikno, textvariable=rez, font=("Segoe UI", 16, "bold")).grid(
        row=2, column=0, columnspan=2, pady=6)

    def skasuvaty_taimer():
        if taimer["id"] is not None:
            vikno.after_cancel(taimer["id"])
            taimer["id"] = None

    def skynuty():
        taimer["id"] = None
        rez.set("—")

    def porakhuvaty(podiia=None):
        skasuvaty_taimer()
        try:
            rez.set(formatuvaty(obchyslyty(vvid.get())))
        except Pomylka as p:
            rez.set(str(p))
            taimer["id"] = vikno.after(3000, skynuty)

    def ochystyty(podiia=None):
        skasuvaty_taimer()
        pole.delete(0, "end")
        rez.set("—")

    tk.Button(vikno, text="Обчислити", command=porakhuvaty).grid(
        row=1, column=0, columnspan=2, pady=4)
    pole.bind("<Return>", porakhuvaty)
    vikno.bind("<Escape>", ochystyty)
    for litera in ("s", "S"):
        vikno.bind(f"<Control-{litera}>", porakhuvaty)
    pole.focus_set()
    vikno.mainloop()


if __name__ == "__main__":
    main()
