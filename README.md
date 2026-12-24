# Handbook UI/UX do vibe kodowania

Wiesz, że strona ma wyglądać lepiej, ale nie wiesz, jak to nazwać? Tu znajdziesz nazwę, przykład i gotowy prompt.

![Strona główna handbooka](zrzuty-readme/start.jpg)

## Co jest w środku

- **251 haseł** w jedenastu rozdziałach. Każde mówi, co to jest, jak tego użyć, na co uważać i co wkleić do AI.
- **Galeria AI slopu**: 14 typowych wyników promptu „zrób mi nowoczesną stronę”, zrobionych celowo źle, z przełącznikiem na poprawkę w tym samym układzie i listą, co się zmieniło i dlaczego, listą kontrolną i promptem naprawczym. Przy większości także linki do publicznych szablonów z podpisem, czy cecha działa tam źle, czy dobrze.
- **275 przykładów z prawdziwych stron i szablonów**, od sklepu z oliwą po Stripe, opisanych przy hasłach, których dotyczą.
- **174 własne przykłady** w HTML i CSS, które można powiększyć i skopiować.
- **72 palety z rolami kolorów** i **348 kombinacji Sanzo Wady**, pokazane od razu na stronie, w panelu i w artykule.
- **Kolory 130 znanych marek** i biblioteka książek, kanałów, artykułów i filmów.

## Jak to wygląda

### Hasło: wyjaśnienie, prawdziwe przykłady, własny przykład i prompt

![Hasło o mega menu](zrzuty-readme/menu.jpg)

### Własne przykłady

Każdy kadr to działający kod, a nie obrazek.

![Galeria własnych przykładów](zrzuty-readme/przyklady.jpg)

### AI slop: przed i po

Numery pokazują miejsca, po których to widać. Firmy są wymyślone, a złe wersje zrobiliśmy celowo.

![Ta sama strona przed poprawką i po niej](zrzuty-readme/slop.jpg)

### Palety, które widać na stronie

![Palety z rolami kolorów](zrzuty-readme/palety.jpg)

Każdą paletę można przestawić, sprawdzić jej kontrast i skopiować jako zmienne CSS.

![Kombinacja Wady 303 na przykładowej stronie](zrzuty-readme/paleta-303.jpg)

![Kombinacje Sanzo Wady](zrzuty-readme/wada.jpg)

### Na telefonie

<img src="zrzuty-readme/telefon.jpg" width="300" alt="Handbook na telefonie">

## Uruchomienie

Potrzebny jest tylko Python 3.

```bash
git clone https://github.com/GrzegorzSzczepanek/Web-Design-Handbook.git
cd Web-Design-Handbook
python3 -m http.server 8000 -d site
```

Potem otwórz `http://localhost:8000`.

## Jak z tego korzystać

1. Zacznij od „Co chcesz zrobić?” na stronie głównej albo wpisz problem w wyszukiwarkę.
2. Obejrzyj prawdziwe strony i własny przykład, przeczytaj „Uważaj”.
3. Kliknij „Dodaj do mojego promptu” przy hasłach i palecie, które Ci pasują.
4. Skopiuj gotowy prompt i wklej go do swojego narzędzia.

## Zrzuty prawdziwych stron

W repozytorium są linki i opisy, bez zrzutów cudzych stron. Zrzuty zrobisz u siebie (potrzebny też Node.js i Pillow):

```bash
npm install && npx playwright install chromium
pip install pillow
npm run strony
```

Polecenie odwiedza strony z listy, zapisuje kadry w `site/img/` i buduje handbook na nowo. `npm run filmy` pobiera miniatury filmów. Część stron może się nie wczytać albo wyglądać już inaczej.

## Rozbudowa

| Miejsce | Co tam jest |
|---|---|
| `tresc/` | Rozdziały w Markdownie. To tutaj dopisujesz hasła. |
| `dane/przyklady.txt` | Lista prawdziwych przykładów: zrzut, hasła, opis. |
| `dane/` | Palety, kombinacje Wady, marki i zadania ze strony głównej. |
| `narzedzia/` | Skrypty do zrzutów. |
| `build.py` | Składa stronę (`site/`) i wersję do Obsidiana (`obsidian/`). |
| `site/index.html` | Wygląd i działanie handbooka, bez frameworka. |

Po zmianie treści uruchom `python3 build.py`. Format haseł opisuje [JAK-PISAC-HASLA.md](JAK-PISAC-HASLA.md). Obrazki własnych przykładów do Obsidiana robi `npm run przyklady`.

## Czego jeszcze brakuje

- Filmy są opisane na podstawie tytułów.
- 26 haseł opiera się na wiedzy ogólnej i nie ma źródeł.
- Część stylów historycznych, na przykład art déco i risografia, nie ma jeszcze prawdziwych przykładów.

## Źródła danych

- Dzieła w przykładach stylów historycznych: zbiory The Met, domena publiczna.
- Kombinacje Sanzo Wady: [mattdesl/dictionary-of-colour-combinations](https://github.com/mattdesl/dictionary-of-colour-combinations), licencja MIT.
- Kolory marek: [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md), licencja MIT. To analiza społeczności, a nie oficjalne księgi marek.
- Szablony w galerii AI slopu służą jako ilustracja konkretnej cechy. Nie oceniamy ich w całości i nie twierdzimy, że zrobiło je AI.
- Zrzuty tych szablonów trzeba zrobić ręcznie z podanych linków, bo `npm run strony` ich nie pobiera.
- Marki w naszych przykładach są wymyślone. Nazwy prawdziwych firm należą do ich właścicieli.
