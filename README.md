# Stworki

Prosta gra 2D w Pygame, rozwijana krok po kroku.

## Wymagania

- Python 3.12 (inne wersje, np. 3.15, nie są wspierane)

Wersja jest zapisana w pliku `.python-version`. Czytają go m.in. `uv` i `pyenv`.

## Instalacja

W folderze projektu:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Uruchomienie

```powershell
.\.venv\Scripts\python.exe src\main.py
```

Sterowanie: strzałki lub W, A, S, D.

## Struktura

- `src/main.py` – pętla gry
- `src/settings.py` – stałe (rozmiar okna, prędkość, skala postaci)
- `src/player.py` – klasa `Gracz` (ruch, animacja, granice ekranu)
- `assets/` – grafiki (arkusz postaci `gracz.png`, 4 kolumny × 4 wiersze: dół, lewo, prawo, góra)
