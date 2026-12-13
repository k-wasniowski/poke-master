import pygame

from player import Gracz
from settings import FPS, KOLOR_TLA, SZEROKOSC, TYTUL, WYSOKOSC


def main():
    pygame.init()
    ekran = pygame.display.set_mode((SZEROKOSC, WYSOKOSC))
    pygame.display.set_caption(TYTUL)
    zegar = pygame.time.Clock()

    gracz = Gracz(SZEROKOSC // 2, WYSOKOSC // 2)

    dziala = True
    while dziala:
        for zdarzenie in pygame.event.get():
            if zdarzenie.type == pygame.QUIT:
                dziala = False

        gracz.update()

        ekran.fill(KOLOR_TLA)
        gracz.draw(ekran)
        pygame.display.flip()
        zegar.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
