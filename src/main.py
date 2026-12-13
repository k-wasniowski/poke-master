import pygame

from player import Gracz
from settings import FPS, KOLOR_TLA, SZEROKOSC, TYTUL, WYSOKOSC


def main():
    # Uruchamiamy pygame - bez tego nic nie dziala.
    pygame.init()

    # Otwieramy okno gry. Na zmiennej 'ekran' bedziemy rysowac.
    ekran = pygame.display.set_mode((SZEROKOSC, WYSOKOSC))
    pygame.display.set_caption(TYTUL)

    # Zegar pilnuje, zeby gra nie dzialala za szybko.
    zegar = pygame.time.Clock()

    # Tworzymy gracza na srodku ekranu.
    # '//' to dzielenie bez reszty, np. 640 // 2 = 320.
    gracz = Gracz(SZEROKOSC // 2, WYSOKOSC // 2)

    # Gra to petla, ktora powtarza sie okolo 60 razy na sekunde.
    # Jeden obieg petli to jedna klatka, jak w filmie.
    # Petla dziala, dopoki 'dziala' ma wartosc True.
    dziala = True
    while dziala:
        # 1. Sprawdzamy, co zrobil uzytkownik (klawisze, mysz, zamkniecie okna).
        #    Jesli kliknal X, wylaczamy petle, a gra sie konczy.
        for zdarzenie in pygame.event.get():
            if zdarzenie.type == pygame.QUIT:
                dziala = False

        # 2. Gracz oblicza, co ma zrobic w tej klatce (np. ruch).
        gracz.update()

        # 3. Rysujemy. Najpierw zamalowujemy ekran kolorem tla,
        #    zeby zmazac poprzednia klatke, a potem rysujemy gracza.
        #    Gdyby zamalowanie bylo po rysowaniu gracza, postac by zniknela.
        ekran.fill(KOLOR_TLA)
        gracz.draw(ekran)

        # 4. Rysowanie odbywa sie "za kulisami". 'flip' pokazuje gotowy obraz w oknie.
        pygame.display.flip()

        # 5. Czekamy tyle, zeby gra miala dokladnie FPS klatek na sekunde.
        zegar.tick(FPS)

    # Petla sie skonczyla, wiec zamykamy pygame.
    pygame.quit()


# Ten kod uruchamia gre, gdy odpalasz ten plik (python src\main.py).
if __name__ == "__main__":
    main()
