from pathlib import Path

import pygame

from settings import (
    FPS,
    PREDKOSC_GRACZA,
    SKALA_GRACZA,
    SZEROKOSC,
    WYSOKOSC,
)

ARKUSZ_GRACZA = Path(__file__).parent.parent / "assets" / "gracz.png"

# Plik gracz.png to jeden duzy obrazek z wieloma malymi obrazkami (klatkami)
# ulozonymi w siatce, jak tabliczka czekolady:
#
#   kolumna:    0     1     2     3
#   wiersz 0:  [ ]   [ ]   [ ]   [ ]   <- postac patrzy w dol
#   wiersz 1:  [ ]   [ ]   [ ]   [ ]   <- postac patrzy w lewo
#   wiersz 2:  [ ]   [ ]   [ ]   [ ]   <- postac patrzy w prawo
#   wiersz 3:  [ ]   [ ]   [ ]   [ ]   <- postac patrzy w gore
#
# Kazdy wiersz to inny kierunek, a kolumny to kolejne kroki chodzenia.
# Jesli postac patrzy w zla strone, zamien numery wierszy ponizej.
KOLUMNY = 4
WIERSZE = 4
KIERUNKI = {"dol": 0, "lewo": 1, "prawo": 2, "gora": 3}
KLATEK_NA_SEKUNDE = 8


class Gracz:
    def __init__(self, x, y):
        # 1. Wczytujemy caly duzy obrazek.
        arkusz = pygame.image.load(ARKUSZ_GRACZA).convert_alpha()

        # 2. Liczymy, jak duza jest jedna klatka:
        #    szerokosc calego obrazka dzielimy przez liczbe kolumn,
        #    a wysokosc przez liczbe wierszy.
        szer = arkusz.get_width() // KOLUMNY
        wys = arkusz.get_height() // WIERSZE

        # 3. Rozmiar postaci w grze (klatka pomnozona przez skale z settings.py).
        rozmiar = (int(szer * SKALA_GRACZA), int(wys * SKALA_GRACZA))

        # 4. Wycinamy klatki. Dla kazdego kierunku bierzemy jeden wiersz siatki.
        #    Klatka w kolumnie 'kol' i wierszu 'wiersz' zaczyna sie w punkcie:
        #    x = kol * szer,  y = wiersz * wys.
        #    Wynik to slownik, np. self.klatki["lewo"] to lista 4 obrazkow.
        self.klatki = {}
        for nazwa, wiersz in KIERUNKI.items():
            self.klatki[nazwa] = [
                pygame.transform.scale(
                    arkusz.subsurface((kol * szer, wiersz * wys, szer, wys)), rozmiar
                )
                for kol in range(KOLUMNY)
            ]

        # Na razie postac zawsze patrzy w dol.
        self.kierunek = "dol"
        # Numer aktualnej klatki animacji (0-3).
        self.numer_klatki = 0.0
        self.rect = pygame.Rect(x, y, *rozmiar)

    def update(self):
        klawisze = pygame.key.get_pressed()

        # TODO: ruch postaci
        if klawisze[pygame.K_LEFT] or klawisze[pygame.K_a]:
            pass
        if klawisze[pygame.K_RIGHT] or klawisze[pygame.K_d]:
            pass
        if klawisze[pygame.K_UP] or klawisze[pygame.K_w]:
            pass
        if klawisze[pygame.K_DOWN] or klawisze[pygame.K_s]:
            pass

        # TODO: animacja krokow

        # Gracz nie wychodzi poza ekran.
        self.rect.clamp_ip(pygame.Rect(0, 0, SZEROKOSC, WYSOKOSC))

    def draw(self, ekran):
        ekran.blit(self.klatki[self.kierunek][int(self.numer_klatki)], self.rect)
