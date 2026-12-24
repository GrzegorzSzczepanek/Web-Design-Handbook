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
Hasło może mieć kilka wersji tego samego ekranu. Strona pokaże przełącznik.
- ```` ```slop ````: wersja celowo zła.
- ```` ```demo ````: poprawka. Ten sam produkt, układ i typ ekranu, zmienia się tylko to, co psuje. Chatbot zostaje chatbotem. Poprawka ma wyglądać lepiej, a nie tylko inaczej.
- ```` ```krok n="1. Treść" ````: opcjonalny krok po drodze, gdy zmian jest dużo.
- ```` ```inny ````: opcjonalny projekt od zera, pokazywany jako „Inny kierunek”.

W wersjach slop i demo zaznacz te same miejsca tymi samymi numerami: `<i class="z" style="left:30px;top:40px">1</i>`. Pod „Co zmieniła poprawka i dlaczego:” opisz je listą numerowaną. Pytanie z linii `**Sprawdź:**` trafia na listę kontrolną, więc odpowiedź „tak” ma oznaczać slop.

Prawdziwe przykłady dopisuj w `dane/przyklady.txt` z nazwą od `sl-`. Opis zacznij od `- ` (zły wzorzec) albo `+ ` (ta sama cecha użyta dobrze) i napisz, czemu. Bierz publiczne szablony i strony firm, nigdy portfolio ani strony osób prywatnych. Oceniaj cechę, a nie autora, i nie pisz, że stronę zrobiło AI, jeśli źródło tego nie mówi.
