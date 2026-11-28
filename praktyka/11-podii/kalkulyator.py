import tkinter as tk

vikno = tk.Tk()
vikno.title("Калькулятор")

zna_a = tk.StringVar()
zna_b = tk.StringVar()
operatsiia = tk.StringVar(value="+")
rez = tk.StringVar(value="—")
poperedno = tk.StringVar(value="")

tk.Label(vikno, text="Перше:").grid(row=0, column=0, sticky="e", padx=8, pady=4)
pole_a = tk.Entry(vikno, width=14, textvariable=zna_a)
pole_a.grid(row=0, column=1, padx=8)

tk.Label(vikno, text="Друге:").grid(row=1, column=0, sticky="e", padx=8, pady=4)
pole_b = tk.Entry(vikno, width=14, textvariable=zna_b)
pole_b.grid(row=1, column=1, padx=8)

ramka = tk.Frame(vikno)
ramka.grid(row=2, column=0, columnspan=2)
for znak in ("+", "−", "×", "÷"):
    tk.Radiobutton(ramka, text=znak, variable=operatsiia, value=znak).pack(side="left", padx=4)

rezultat = tk.Label(vikno, textvariable=rez, font=("Segoe UI", 16, "bold"))
rezultat.grid(row=4, column=0, columnspan=2, pady=6)

tk.Label(vikno, textvariable=poperedno, fg="gray").grid(row=5, column=0, columnspan=2, pady=(0, 6))

taimer = {"id": None}   # ідентифікатор запланованого after (⭐3)


class Pomylka(Exception):
    """Помилка введення, текст якої можна показати користувачу."""


def formatuvaty(chyslo):
    """Ціле число показуємо без «.0»."""
    if chyslo == int(chyslo) and abs(chyslo) < 1e15:
        return str(int(chyslo))
    return f"{chyslo:.10g}"


def rakhunok():
    """Читає поля й повертає текст результату. На помилці кидає Pomylka."""
    try:
        a = float(zna_a.get().replace(",", "."))
        b = float(zna_b.get().replace(",", "."))
    except ValueError:
        raise Pomylka("це не число")
    znak = operatsiia.get()
    try:
        if znak == "+":
            r = a + b
        elif znak == "−":
            r = a - b
        elif znak == "×":
            r = a * b
        else:
            r = a / b
    except ZeroDivisionError:
        raise Pomylka("на нуль ділити не можна")
    if r != r or r in (float("inf"), float("-inf")):
        raise Pomylka("число завелике або не визначене")
    return formatuvaty(r)


def skasuvaty_taimer():
    if taimer["id"] is not None:
        vikno.after_cancel(taimer["id"])
        taimer["id"] = None


def skynuty_pomylku():
    """Викликається годинником через 3 секунди після помилки (⭐3)."""
    taimer["id"] = None
    rez.set("—")


def porakhuvaty(podiia=None):
    """Одна функція — і для кнопки (без аргументів), і для Enter та Ctrl+S (з подією)."""
    skasuvaty_taimer()
    try:
        rez.set(rakhunok())
    except Pomylka as p:
        rez.set(str(p))
        taimer["id"] = vikno.after(3000, skynuty_pomylku)


def peredperehliad(*_):
    """⭐1: працює щоразу, коли змінюється поле чи операція — без кнопки."""
    try:
        poperedno.set("≈ " + rakhunok())
    except Pomylka:
        poperedno.set("")


def ochystyty(podiia=None):
    skasuvaty_taimer()
    pole_a.delete(0, "end")
    pole_b.delete(0, "end")
    rez.set("—")
    pole_a.focus_set()


def vyity(podiia=None):
    vikno.destroy()


tk.Button(vikno, text="Порахувати", command=porakhuvaty).grid(row=3, column=0, columnspan=2, pady=4)

# Enter у кожному полі — та сама функція, що й у кнопки
pole_a.bind("<Return>", porakhuvaty)
pole_b.bind("<Return>", porakhuvaty)
# Esc — на вікні, щоб працювало з будь-якого поля
vikno.bind("<Escape>", ochystyty)
# ⭐2: гарячі клавіші; і мала, і велика літера — інакше Caps Lock ламає скорочення
for litera in ("s", "S"):
    vikno.bind(f"<Control-{litera}>", porakhuvaty)
for litera in ("q", "Q"):
    vikno.bind(f"<Control-{litera}>", vyity)

# ⭐1: стежимо за змінами полів і операції
zna_a.trace_add("write", peredperehliad)
zna_b.trace_add("write", peredperehliad)
operatsiia.trace_add("write", peredperehliad)

pole_a.focus_set()
vikno.mainloop()
