"""⭐4. Своя мова опису рівнів: рівень — це ТЕКСТ (riven.txt), а не код.

  #  стіна      @  гравець      *  монетка      пробіл — порожньо

Запуск:  python praktyka/13-hra/hra_riven.py [інший_файл.txt]
Змінили riven.txt — змінився рівень, код чіпати не треба.
"""
import sys
from pathlib import Path

import pygame

KLITYNKA = 40
SHVYDKIST = 200   # пікселів за секунду


def prochytaty_riven(shliakh):
    """Перетворює текст на Rect-и клітинок. Повертає (стіни, монетки, гравець, ширина, висота)."""
    riadky = Path(shliakh).read_text(encoding="utf-8").splitlines()
    riadky = [r for r in riadky if r.strip() != "" or r == ""]   # порожні рядки лишаємо як порожні
    steny, monetky, gravets = [], [], None
    for ry, riadok in enumerate(riadky):
        for kx, symvol in enumerate(riadok):
            kletka = pygame.Rect(kx * KLITYNKA, ry * KLITYNKA, KLITYNKA, KLITYNKA)
            if symvol == "#":
                steny.append(kletka)
            elif symvol == "*":
                monetky.append(kletka.inflate(-20, -20))     # монетка менша за клітинку
            elif symvol == "@":
                gravets = kletka.inflate(-8, -8)             # трохи менший, щоб проходити в коридори
    if gravets is None:
        raise ValueError("У рівні немає гравця '@'")
    shyryna = max((len(r) for r in riadky), default=1) * KLITYNKA
    return steny, monetky, gravets, shyryna, len(riadky) * KLITYNKA


def rukh_po_osi(gravets, pozytsiia, os_, krok, steny):
    """Рухає гравця по одній осі й, якщо вперся в стіну, відсуває до її краю."""
    pozytsiia[os_] += krok
    gravets.topleft = (round(pozytsiia[0]), round(pozytsiia[1]))
    for stina in steny:
        if gravets.colliderect(stina):
            if os_ == 0:
                gravets.right, gravets.left = (stina.left, gravets.left) if krok > 0 else (gravets.right, stina.right)
            else:
                gravets.bottom, gravets.top = (stina.top, gravets.top) if krok > 0 else (gravets.bottom, stina.bottom)
            pozytsiia[0], pozytsiia[1] = gravets.topleft


def main():
    shliakh = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("riven.txt")
    steny, monetky, gravets, shyryna, vysota = prochytaty_riven(shliakh)
    pozytsiia = list(gravets.topleft)
    vsogo = len(monetky)
    rakhunok = 0

    pygame.init()
    ekran = pygame.display.set_mode((shyryna, vysota))
    pygame.display.set_caption("Рівень з тексту")
    hodynnyk = pygame.time.Clock()
    shryft = pygame.font.SysFont("arial", 24)
    dt = 0.0

    pratsiuie = True
    while pratsiuie:
        for podiia in pygame.event.get():
            if podiia.type == pygame.QUIT:
                pratsiuie = False
        klavishi = pygame.key.get_pressed()

        krok = SHVYDKIST * dt
        dx = (klavishi[pygame.K_RIGHT] or klavishi[pygame.K_d]) - (klavishi[pygame.K_LEFT] or klavishi[pygame.K_a])
        dy = (klavishi[pygame.K_DOWN] or klavishi[pygame.K_s]) - (klavishi[pygame.K_UP] or klavishi[pygame.K_w])
        if dx:
            rukh_po_osi(gravets, pozytsiia, 0, dx * krok, steny)
        if dy:
            rukh_po_osi(gravets, pozytsiia, 1, dy * krok, steny)

        # монетки зникають і дають очки
        zibrani = [m for m in monetky if gravets.colliderect(m)]
        for m in zibrani:
            monetky.remove(m)
            rakhunok += 1

        ekran.fill((30, 30, 40))
        for stina in steny:
            pygame.draw.rect(ekran, (90, 90, 130), stina)
        for m in monetky:
            pygame.draw.rect(ekran, (240, 200, 40), m)
        pygame.draw.rect(ekran, (80, 200, 120), gravets)
        tekst = f"Монетки: {rakhunok}/{vsogo}" + ("  — Рівень пройдено!" if not monetky else "")
        ekran.blit(shryft.render(tekst, True, (255, 255, 255)), (10, 6))
        pygame.display.flip()

        dt = min(hodynnyk.tick(60) / 1000, 0.05)

    pygame.quit()


if __name__ == "__main__":
    main()
