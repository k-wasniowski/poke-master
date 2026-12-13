from pathlib import Path

import pygame

from settings import (
    FPS,
    PREDKOSC_GRACZA,
    SKALA_GRACZA,
    SZEROKOSC,
    WYSOKOSC,
)

ARKUSZ_GRACZA = Path(__file__).parent / "assets" / "ash.png"
KOLUMNY = 4
WIERSZE = 4
# Kolejnosc wierszy w arkuszu: dol, lewo, prawo, gora.
KIERUNKI = {"dol": 0, "lewo": 1, "prawo": 2, "gora": 3}
KLATEK_NA_SEKUNDE = 8


class Gracz:
    def __init__(self, x, y):
        arkusz = pygame.image.load(ARKUSZ_GRACZA).convert_alpha()
        szer = arkusz.get_width() // KOLUMNY
        wys = arkusz.get_height() // WIERSZE
        rozmiar = (int(szer * SKALA_GRACZA), int(wys * SKALA_GRACZA))

        self.klatki = {}
        for nazwa, wiersz in KIERUNKI.items():
            self.klatki[nazwa] = [
                pygame.transform.scale(
                    arkusz.subsurface((kol * szer, wiersz * wys, szer, wys)), rozmiar
                )
                for kol in range(KOLUMNY)
            ]

        self.kierunek = "dol"
        self.numer_klatki = 0.0
        self.rect = pygame.Rect(x, y, *rozmiar)

    def update(self):
        klawisze = pygame.key.get_pressed()
        ruch_x = 0
        ruch_y = 0
        if klawisze[pygame.K_LEFT] or klawisze[pygame.K_a]:
            ruch_x -= PREDKOSC_GRACZA
            self.kierunek = "lewo"
        if klawisze[pygame.K_RIGHT] or klawisze[pygame.K_d]:
            ruch_x += PREDKOSC_GRACZA
            self.kierunek = "prawo"
        if klawisze[pygame.K_UP] or klawisze[pygame.K_w]:
            ruch_y -= PREDKOSC_GRACZA
            self.kierunek = "gora"
        if klawisze[pygame.K_DOWN] or klawisze[pygame.K_s]:
            ruch_y += PREDKOSC_GRACZA
            self.kierunek = "dol"

        self.rect.x += ruch_x
        self.rect.y += ruch_y

        if ruch_x or ruch_y:
            self.numer_klatki = (self.numer_klatki + KLATEK_NA_SEKUNDE / FPS) % KOLUMNY
        else:
            self.numer_klatki = 0.0

        # Gracz nie wychodzi poza ekran.
        self.rect.clamp_ip(pygame.Rect(0, 0, SZEROKOSC, WYSOKOSC))

    def draw(self, ekran):
        ekran.blit(self.klatki[self.kierunek][int(self.numer_klatki)], self.rect)
