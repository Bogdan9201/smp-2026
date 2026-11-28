"""Робота 11: калькулятор з подіями.

Події: command кнопки, <Return> у полях, <Escape> на вікні, <Control-q> на вікні.
"""
import tkinter as tk

vikno = tk.Tk()
vikno.title("Калькулятор")

tk.Label(vikno, text="Перше:").grid(row=0, column=0, sticky="e", padx=8, pady=4)
pole_a = tk.Entry(vikno, width=14)
pole_a.grid(row=0, column=1, padx=8)

tk.Label(vikno, text="Друге:").grid(row=1, column=0, sticky="e", padx=8, pady=4)
pole_b = tk.Entry(vikno, width=14)
pole_b.grid(row=1, column=1, padx=8)

operatsiia = tk.StringVar(value="+")
ramka = tk.Frame(vikno)
ramka.grid(row=2, column=0, columnspan=2)
for znak in ("+", "−", "×", "÷"):
    tk.Radiobutton(ramka, text=znak, variable=operatsiia, value=znak).pack(side="left", padx=4)

rez = tk.StringVar(value="—")
rezultat = tk.Label(vikno, textvariable=rez, font=("Segoe UI", 16, "bold"))
rezultat.grid(row=4, column=0, columnspan=2, pady=6)


def formatuvaty(chyslo):
    """Ціле число показуємо без «.0»."""
    if chyslo == int(chyslo) and abs(chyslo) < 1e15:
        return str(int(chyslo))
    return f"{chyslo:.10g}"


def porakhuvaty(podiia=None):
    """Одна функція — і для кнопки (без аргументів), і для Enter (з подією)."""
    try:
        a = float(pole_a.get().replace(",", "."))
        b = float(pole_b.get().replace(",", "."))
    except ValueError:
        rez.set("це не число")
        return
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
        rez.set("на нуль ділити не можна")
        return
    if r != r or r in (float("inf"), float("-inf")):
        rez.set("число завелике або не визначене")
        return
    rez.set(formatuvaty(r))


def ochystyty(podiia=None):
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
# Esc і Ctrl+Q — на вікні, щоб працювали з будь-якого поля
vikno.bind("<Escape>", ochystyty)
vikno.bind("<Control-q>", vyity)

pole_a.focus_set()
vikno.mainloop()
