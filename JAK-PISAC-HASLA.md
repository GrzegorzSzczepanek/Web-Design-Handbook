# Jak pisać hasła

## Rozdział tresc/NN-nazwa.md
# Tytuł rozdziału
(1 akapit wstępu)
## Sekcja
(1 zdanie)
### Polska nazwa (english term, second term)
Akapit: co to jest i dlaczego działa.

**Jak użyć:** konkret z liczbami.

**Przykłady:** prawdziwe strony lub produkty, tylko gdy to wiadomo.

**Uważaj:** typowy błąd, w tym ślad AI slopu.

```demo fonts="Barlow:wght@400;700|Space Mono"
<style>…</style><div class="r">…</div>
```

```css
(kod, jeśli przydatny)
```

**Prompt:** jeden gotowy akapit z [polami w nawiasach].

**Źródła:** [Tytuł](https://…) · [Tytuł](https://…)

Na końcu rozdziału: `## Filmy i wykłady` i `## Czytaj dalej`, wiersze `- [Tytuł](url) | autor/kanał | po co`.
Nazwy haseł unikalne w skali książki. Nawias w ### zawsze na końcu i bez zagnieżdżonych nawiasów.

## Blok demo
Żywy przykład HTML+CSS, renderowany w Shadow DOM w ramce 960x600 px (skalowanej w dół), potem zrzucany do JPG dla Obsidiana. Korzeń `.r{width:960px;height:600px;overflow:hidden;position:relative}`. Bez JS, bez zewnętrznych obrazków (CSS, gradient, inline SVG). Tylko krótkie klasy, bez reguł na html/body/:root (zmienne dawaj na .r). Tekst min. 15 px w tej skali, polski, wiarygodny (wymyślone marki, żadnych zmyślonych opinii prawdziwych firm). Fonty tylko z Google Fonts przez atrybut fonts (składnia css2: `Nazwa:wght@400;700|Druga Nazwa`). Bez id w SVG kolidujących między demami. Pusta linia w bloku demo i kodu dozwolona. Ma wyglądać jak praca dobrego studia, każde demo inaczej, a nie jak szablon.

Atrybut `wsk="..."` w linii otwierającej dodaje nad przykładem krótką wskazówkę, na przykład co przewinąć i na co patrzeć.

## Blok slop (przed i po)
Hasło może mieć dwa przykłady: ```` ```slop ```` z celowo złą wersją i ```` ```demo ```` z tą samą treścią po poprawce. Strona pokaże wtedy przełącznik. W wersji slop zaznacz miejsca znacznikami `<i class="z" style="left:30px;top:40px">1</i>` i opisz je pod „Po czym poznać:” listą numerowaną. Pytanie z linii `**Sprawdź:**` trafia na listę kontrolną, więc odpowiedź „tak” ma oznaczać slop. Prawdziwe przykłady dopisuj w `dane/przyklady.txt` z nazwą od `sl-`. Bierz publiczne szablony i strony firm, nigdy portfolio ani strony osób prywatnych. Opisz widoczną cechę, nie oceniaj autora i nie pisz, że stronę zrobiło AI, jeśli źródło tego nie mówi.
