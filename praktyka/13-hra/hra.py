"""Робота 13: проста гра «Лови монетки, уникай ворога».

Керування: стрілки або WASD. Гравець (зелений) збирає монетку (жовту) і тікає від ворога (червоний).
Зіткнення з монеткою: +1 до рахунку. Зіткнення з ворогом: -1 життя. На нулі життів — кінець гри, R — заново.

Потрібен pygame-ce:  python -m pip install pygame-ce
Запуск:     python praktyka/13-hra/hra.py
Перевірка:  python praktyka/13-hra/perevir.py
"""
import random

import pygame

SHYRYNA, VYSOTA = 640, 480

pygame.init()
ekran = pygame.display.set_mode((SHYRYNA, VYSOTA))
pygame.display.set_caption("Моя гра")
hodynnyk = pygame.time.Clock()
shryft = pygame.font.SysFont("arial", 24)


SHVYDKIST_GRAVTSIA = 300   # пікселів за СЕКУНДУ (⭐2: рух не залежить від FPS)
SHVYDKIST_VORHA = 240      # пікселів за секунду; ⭐1: росте кожні 5 очок


def nova_hra():
    """Початковий стан: гравець, ворог, монетка, рахунок, життя."""
    gravets = pygame.Rect(300, 400, 40, 40)
    vorog = pygame.Rect(0, 100, 30, 30)
    monetka = pygame.Rect(random.randint(0, SHYRYNA - 20), random.randint(0, VYSOTA - 20), 20, 20)
    # Rect зберігає цілі, тому справжні координати тримаємо окремо у float
    return gravets, vorog, monetka, [300.0, 400.0], 0.0, SHVYDKIST_VORHA, 0, 3, False


gravets, vorog, monetka, pozytsiia, vorog_x, shvydkist, rakhunok, zhyttia, kinets = nova_hra()
dt = 0.0

pratsiuie = True
while pratsiuie:
    # 1. ввід
    for podiia in pygame.event.get():
        if podiia.type == pygame.QUIT:
            pratsiuie = False
    klavishi = pygame.key.get_pressed()
    if kinets and klavishi[pygame.K_r]:
        gravets, vorog, monetka, pozytsiia, vorog_x, shvydkist, rakhunok, zhyttia, kinets = nova_hra()

    # 2. оновити стан
    if not kinets:
        krok = SHVYDKIST_GRAVTSIA * dt          # піксели = (піксели/с) × секунди
        if klavishi[pygame.K_LEFT] or klavishi[pygame.K_a]:
            pozytsiia[0] -= krok
        if klavishi[pygame.K_RIGHT] or klavishi[pygame.K_d]:
            pozytsiia[0] += krok
        if klavishi[pygame.K_UP] or klavishi[pygame.K_w]:
            pozytsiia[1] -= krok
        if klavishi[pygame.K_DOWN] or klavishi[pygame.K_s]:
            pozytsiia[1] += krok
        pozytsiia[0] = max(0, min(pozytsiia[0], SHYRYNA - gravets.width))   # не виходити за екран
        pozytsiia[1] = max(0, min(pozytsiia[1], VYSOTA - gravets.height))
        gravets.topleft = (round(pozytsiia[0]), round(pozytsiia[1]))

        # ворог рухається сам і відбивається від країв (не залежить від клавіш)
        vorog_x += shvydkist * dt
        if vorog_x + vorog.width > SHYRYNA or vorog_x < 0:
            shvydkist = -shvydkist
            vorog_x = max(0, min(vorog_x, SHYRYNA - vorog.width))
        vorog.x = round(vorog_x)

        # зіткнення з монеткою: +1 до рахунку, монетка з'являється деінде;
        # кожні 5 очок ворог швидшає
        if gravets.colliderect(monetka):
            rakhunok += 1
            monetka.topleft = (random.randint(0, SHYRYNA - 20), random.randint(0, VYSOTA - 20))
            if rakhunok % 5 == 0:                      # ⭐1: складність росте
                shvydkist += 40 if shvydkist > 0 else -40

        # зіткнення з ворогом: -1 життя, ворог повертається на старт (щоб не знімати життя кожен кадр)
        if gravets.colliderect(vorog):
            zhyttia -= 1
            vorog.y = random.randint(50, 300)
            vorog_x = 0.0
            shvydkist = abs(shvydkist)
            if zhyttia <= 0:
                kinets = True

    # 3. намалювати кадр
    ekran.fill((30, 30, 40))
    pygame.draw.rect(ekran, (80, 200, 120), gravets)
    pygame.draw.rect(ekran, (220, 60, 60), vorog)
    pygame.draw.rect(ekran, (240, 200, 40), monetka)
    ekran.blit(shryft.render(f"Рахунок: {rakhunok}   Життя: {zhyttia}", True, (255, 255, 255)), (10, 10))
    if kinets:
        tekst = shryft.render("Гру закінчено, R — заново", True, (255, 255, 255))
        ekran.blit(tekst, tekst.get_rect(center=(SHYRYNA // 2, VYSOTA // 2)))
    pygame.display.flip()

    # 4. темп
    dt = min(hodynnyk.tick(60) / 1000, 0.05)   # ⭐2: секунд від попереднього кадру

pygame.quit()
