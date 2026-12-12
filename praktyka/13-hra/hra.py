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


def nova_hra():
    """Початковий стан: гравець, ворог, монетка, рахунок, життя."""
    gravets = pygame.Rect(300, 400, 40, 40)
    vorog = pygame.Rect(0, 100, 30, 30)
    monetka = pygame.Rect(random.randint(0, SHYRYNA - 20), random.randint(0, VYSOTA - 20), 20, 20)
    return gravets, vorog, monetka, 4, 0, 3, False  # швидкість ворога, рахунок, життя, кінець


gravets, vorog, monetka, shvydkist, rakhunok, zhyttia, kinets = nova_hra()
SHVYDKIST_GRAVTSIA = 5

pratsiuie = True
while pratsiuie:
    # 1. ввід
    for podiia in pygame.event.get():
        if podiia.type == pygame.QUIT:
            pratsiuie = False
    klavishi = pygame.key.get_pressed()
    if kinets and klavishi[pygame.K_r]:
        gravets, vorog, monetka, shvydkist, rakhunok, zhyttia, kinets = nova_hra()

    # 2. оновити стан
    if not kinets:
        if klavishi[pygame.K_LEFT] or klavishi[pygame.K_a]:
            gravets.x -= SHVYDKIST_GRAVTSIA
        if klavishi[pygame.K_RIGHT] or klavishi[pygame.K_d]:
            gravets.x += SHVYDKIST_GRAVTSIA
        if klavishi[pygame.K_UP] or klavishi[pygame.K_w]:
            gravets.y -= SHVYDKIST_GRAVTSIA
        if klavishi[pygame.K_DOWN] or klavishi[pygame.K_s]:
            gravets.y += SHVYDKIST_GRAVTSIA
        gravets.clamp_ip(ekran.get_rect())  # не виходити за екран

        # ворог рухається сам і відбивається від країв (не залежить від клавіш)
        vorog.x += shvydkist
        if vorog.right > SHYRYNA or vorog.left < 0:
            shvydkist = -shvydkist

        # зіткнення з монеткою: +1 до рахунку, монетка з'являється деінде;
        # кожні 5 очок ворог швидшає
        if gravets.colliderect(monetka):
            rakhunok += 1
            monetka.topleft = (random.randint(0, SHYRYNA - 20), random.randint(0, VYSOTA - 20))
            if rakhunok % 5 == 0:
                shvydkist += 1 if shvydkist > 0 else -1

        # зіткнення з ворогом: -1 життя, ворог повертається на старт (щоб не знімати життя кожен кадр)
        if gravets.colliderect(vorog):
            zhyttia -= 1
            vorog.topleft = (0, random.randint(50, 300))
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
    hodynnyk.tick(60)

pygame.quit()
