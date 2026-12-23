# Git – podstawy pracy z projektem

Git zapisuje historię zmian w projekcie, jak zapisy w grze: zawsze możesz wrócić do wcześniejszego stanu. GitHub to miejsce w internecie, gdzie trzymamy kopię projektu i lista zadań (issues).

Wszystkie polecenia wpisujesz w terminalu, w folderze projektu (`stworki`).

## Podstawowe pojęcia

| Słowo | Znaczenie |
|---|---|
| repozytorium (repo) | folder projektu razem z historią zmian |
| commit | zapisany punkt w historii, jak "save" w grze, z krótkim opisem |
| branch (gałąź) | osobna wersja projektu, w której pracujesz bez psucia głównej |
| `main` | główna gałąź, w której ma być zawsze działająca gra |
| issue | zadanie do zrobienia, zapisane na GitHubie |

## Pierwsze pobranie projektu

```powershell
git clone https://github.com/k-wasniowski/poke-master.git
cd poke-master
```

## Codzienna praca – krok po kroku

### 1. Zobacz, co się zmieniło

```powershell
git status
```

To polecenie możesz wpisywać tak często, jak chcesz. Niczego nie psuje. Pokazuje, na której jesteś gałęzi i które pliki się zmieniły.

### 2. Zacznij zadanie na własnej gałęzi

Dla każdego zadania (issue) robisz osobną gałąź. Nazwij ją tak, żeby było wiadomo, o co chodzi:

```powershell
git switch main
git pull
git switch -c zadanie-03-trawa
```

- `git pull` pobiera najnowsze zmiany z GitHuba.
- `git switch -c nazwa` tworzy nową gałąź i od razu na nią przechodzi.

### 3. Pracuj, uruchamiaj grę, zmieniaj kod

Zmieniasz pliki w edytorze jak zwykle.

### 4. Zapisz zmiany (commit)

```powershell
git add .
git commit -m "Dodaje kepe trawy"
```

- `git add .` wybiera wszystkie zmienione pliki do zapisu.
- `git commit -m "opis"` zapisuje je razem z krótkim opisem tego, co zrobiłeś.

Dobry opis mówi, **co** zostało zrobione, np. "Dodaje kepe trawy" albo "Postac chodzi we wszystkie strony". Zły opis to "zmiany" albo "poprawki".

Commity rób często, po każdej małej rzeczy, która działa.

### 5. Wyślij zmiany na GitHub

Za pierwszym razem dla nowej gałęzi:

```powershell
git push -u origin zadanie-03-trawa
```

Później wystarczy samo:

```powershell
git push
```

### 6. Zakończ zadanie

Na stronie projektu na GitHubie pojawi się przycisk **Compare & pull request**. Kliknij go, opisz krótko, co zrobiłeś, i poproś o przejrzenie. Po zatwierdzeniu zmiany trafiają do `main`.

Jeśli w opisie wpiszesz `Closes #3` (numer swojego issue), GitHub sam zamknie zadanie po wprowadzeniu zmian.

## Przydatne polecenia

| Polecenie | Co robi |
|---|---|
| `git status` | pokazuje stan projektu |
| `git log --oneline` | lista ostatnich commitów (wyjście: `q`) |
| `git diff` | pokazuje, co dokładnie zmieniłeś w plikach |
| `git branch` | lista gałęzi (gwiazdka oznacza bieżącą) |
| `git switch nazwa` | przechodzi na inną gałąź |
| `git pull` | pobiera zmiany z GitHuba |

## Gdy coś pójdzie nie tak

- **Zmieniłem plik i chcę wrócić do ostatniego zapisu:**
  ```powershell
  git restore nazwa_pliku.py
  ```
  Uwaga: to **kasuje** Twoje niezapisane zmiany w tym pliku. Najpierw sprawdź `git status`.
- **Dodałem plik do zapisu przez pomyłkę** (jeszcze przed `commit`):
  ```powershell
  git restore --staged nazwa_pliku.py
  ```
- **Git nie pozwala przejść na inną gałąź, bo mam niezapisane zmiany:** zrób commit albo zapytaj, co dalej.
- **Wszystko się plącze i nie wiem, co zrobić:** zostaw wszystko tak, jak jest, i zapytaj kogoś doświadczonego. Pliki zwykle da się uratować, o ile nic się już nie robi na siłę.

**Nie używaj bez pytania** poleceń `git reset --hard` i `git push --force`. Mogą bezpowrotnie skasować pracę, swoją i cudzą.

## Pliki, których nie dodajemy do repozytorium

W pliku `.gitignore` są wypisane rzeczy, które git ma pomijać, np. folder `.venv` (środowisko Pythona) i `__pycache__`. Nie trzeba ich ręcznie omijać, git robi to sam.

## Mini ściąga

```powershell
git switch main
git pull
git switch -c zadanie-XX-nazwa
# ... praca ...
git add .
git commit -m "Opis tego, co zrobilem"
git push -u origin zadanie-XX-nazwa
# potem Pull Request na GitHubie
```
