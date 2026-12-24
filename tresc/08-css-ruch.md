# Nowoczesny CSS i ruch

Ten rozdział daje Ci nazwy narzędzi, które dzisiejszy CSS ma wbudowane, żeby AI nie dokładało bibliotek i JavaScriptu tam, gdzie wystarczy kilka linii stylu. Każde hasło mówi, jak szerokie jest wsparcie przeglądarek według danych projektu web-features z grudnia 2026. „Szeroko dostępne” znaczy, że funkcja działa we wszystkich głównych przeglądarkach od co najmniej 30 miesięcy. „Nowo dostępne” znaczy, że działa we wszystkich aktualnych wersjach, ale starsze telefony mogą jej nie znać, więc strona musi być używalna także bez niej.

## Architektura stylów

Te decyzje podejmij przed pierwszym komponentem, bo to one decydują, czy po dwudziestu poprawkach AI nadal da się coś zmienić.

### Warstwy kaskady (cascade layers, @layer)

Warstwa to nazwana grupa stylów z ustaloną z góry kolejnością ważności. Styl z późniejszej warstwy wygrywa ze stylem z wcześniejszej niezależnie od tego, jak skomplikowany był selektor. Dzięki temu poprawka w komponencie nie przegrywa z przypadkową regułą z resetu i nie potrzebujesz `!important`.

**Jak użyć:** Zadeklaruj kolejność w pierwszej linii CSS. Cztery lub pięć warstw wystarczy: reset, tokeny, baza, komponenty, wyjątki. Bibliotekę zewnętrzną zaimportuj do własnej, wczesnej warstwy. Wsparcie: szeroko dostępne od września 2024.

**Uważaj:** Style poza warstwami wygrywają ze wszystkimi warstwami. Jeśli AI dopisze regułę luzem na końcu pliku, omija cały porządek.

```css
@layer reset, tokeny, baza, komponenty, wyjatki;

@import url("biblioteka.css") layer(reset);

@layer komponenty {
  .btn { padding: 12px 20px; border-radius: 6px; }
}
@layer wyjatki {
  .btn { padding: 16px 28px; } /* wygrywa bez !important */
}
```

**Prompt:** Uporządkuj CSS tego projektu w warstwy: reset, tokeny, baza, komponenty, wyjątki. Zadeklaruj kolejność w pierwszej linii pliku [nazwa pliku]. Style z [biblioteka] zaimportuj do warstwy reset. Usuń wszystkie !important, które przestały być potrzebne, i wypisz te, które musiały zostać, z powodem. Nie zmieniaj wyglądu strony.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [MDN, Cascade layers](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Cascade_layers) (nieotwarte)

### Zmienne CSS i tokeny (custom properties, design tokens)

Zmienna CSS to wartość z nazwą, którą można nadpisać w dowolnym miejscu strony. Token to zmienna z rolą: nie „niebieski”, tylko „kolor akcji”. Gdy komponenty znają tylko role, zmiana całej palety to edycja kilku linii.

**Jak użyć:** Zrób dwa poziomy. Pierwszy to surowe wartości z palety, drugi to role: tło, powierzchnia, tekst, tekst drugorzędny, akcent, obramowanie, błąd. Komponenty używają wyłącznie ról. Dodaj też odstępy, promień i czasy ruchu. Wsparcie: szeroko dostępne od lat.

**Uważaj:** AI chętnie zakłada tokeny, a potem i tak wpisuje `#fff` w komponencie. Po każdej większej zmianie wyszukaj w plikach znak `#` poza plikiem tokenów.

```css
.strona {
  /* wartości */
  --atrament: #1c2430;  --kobalt: #1f4fa3;  --papier: #f6f7f9;
  /* role */
  --tlo: var(--papier);
  --tekst: var(--atrament);
  --akcja: var(--kobalt);
  --promien: 6px;
  --odstep-m: 16px;
}
.btn { background: var(--akcja); color: var(--tlo); border-radius: var(--promien); }
```

**Prompt:** Zbuduj plik tokens.css z dwoma poziomami: surowe wartości z mojej palety [kolory hex] oraz role (tło, powierzchnia, tekst, tekst drugorzędny, akcja, akcja przy najechaniu, obramowanie, błąd, sukces, focus). Dodaj skalę odstępów 4, 8, 12, 16, 24, 32, 48, 64, jeden promień i dwa czasy ruchu. Komponenty mogą używać tylko ról. Na końcu pokaż listę miejsc, w których w kodzie zostały wartości wpisane na sztywno.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [Evil Martians, OKLCH in CSS](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl)

### Zagnieżdżanie reguł (CSS nesting)

Style wariantów, stanów i dzieci możesz pisać wewnątrz reguły rodzica. Cały komponent jest wtedy w jednym bloku, więc zarówno Ty, jak i AI widzicie go w całości. Nie potrzebujesz już do tego Sassa.

**Jak użyć:** Zagnieżdżaj stany (`&:hover`), warianty (`&.duzy`) i zapytania o rozmiar. Trzymaj się jednego, najwyżej dwóch poziomów. Wsparcie: szeroko dostępne od czerwca 2026.

**Uważaj:** Zapis `&__tytul` znany z Sassa nie skleja nazw w zwykłym CSS. Głębokie zagnieżdżanie robi selektory, które trudno potem nadpisać.

```css
.karta {
  padding: 24px;
  & h3 { margin: 0 0 8px; }
  &:hover { border-color: var(--akcja); }
  &.wyrozniona { background: var(--akcja); color: white; }
  @media (width < 600px) { padding: 16px; }
}
```

**Prompt:** Przepisz style komponentu [nazwa] na natywne zagnieżdżanie CSS, bez Sassa. Jeden blok na komponent, najwyżej dwa poziomy zagnieżdżenia, stany i warianty zapisane przez &. Nie używaj sklejania nazw w stylu &__element. Zachowaj identyczny wygląd.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features)

### Selektor rodzica :has() (relational pseudo-class)

`:has()` pozwala ostylować element na podstawie tego, co ma w środku lub obok siebie. Karta wie, że ma zdjęcie, etykieta wie, że jej pole jest zaznaczone, a formularz wie, że jest w nim błąd. Wcześniej do każdego z tych przypadków potrzebny był JavaScript.

**Jak użyć:** Najlepsze zastosowania to wybór planu przez ukryte pole radio, podświetlenie grupy pola z błędem i inny układ karty, gdy brakuje zdjęcia. Wsparcie: szeroko dostępne od czerwca 2026.

**Uważaj:** Nie zaczynaj selektora od bardzo ogólnego elementu, jeśli warunek da się postawić bliżej. Trudniej to czytać i łatwo zahaczyć o elementy, o których nie pomyślałeś.

```demo fonts="Schibsted+Grotesk:wght@400;600;800"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f3efe4;color:#17231c;font:18px/1.4 "Schibsted Grotesk",sans-serif;padding:56px 64px;box-sizing:border-box}
h2{font-size:40px;font-weight:800;letter-spacing:-.02em;margin:0 0 6px}
.r>p{margin:0 0 34px;color:#53604f}
label{display:grid;grid-template-columns:34px 1fr auto;align-items:center;gap:6px 14px;padding:22px 26px;border:2px solid #cfcab9;border-radius:14px;margin-bottom:14px;cursor:pointer}
label b{font-size:23px}label span{grid-column:2;color:#53604f}
label em{font-style:normal;font-weight:800;font-size:25px;grid-row:1/3;grid-column:3}
input{accent-color:#e0582a;width:22px;height:22px;margin:0}
label:has(input:checked){background:#1e4d38;border-color:#1e4d38;color:#fff}
label:has(input:checked) span{color:#cfe3d3}
</style><div class="r"><h2>Ile razy w tygodniu?</h2><p>Kliknij plan. Kolor całej karty zmienia samo :has().</p>
<label><input type="radio" name="p"><b>Raz, w środę</b><span>Skrzynka warzyw na 2 osoby</span><em>59 zł</em></label>
<label><input type="radio" name="p" checked><b>Dwa razy</b><span>Środa i sobota, świeże zioła w cenie</span><em>105 zł</em></label>
<label><input type="radio" name="p"><b>Codziennie rano</b><span>Pieczywo i warzywa przed siódmą</span><em>240 zł</em></label></div>
```

```css
.plan:has(input:checked) { background: var(--akcja); color: white; }
.pole:has(:user-invalid) .blad { display: block; }
.karta:not(:has(img)) { grid-template-columns: 1fr; }
```

**Prompt:** Zrób wybór opcji [lista opcji] jako karty z ukrytym polem radio w środku. Zaznaczoną kartę ostyluj wyłącznie przez :has(input:checked), bez JavaScriptu. Cała karta ma być klikalna, fokus z klawiatury widoczny, a zaznaczenie czytelne nie tylko przez kolor.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features)

### Style w zasięgu (@scope)

`@scope` ogranicza reguły do fragmentu strony i potrafi też wskazać, gdzie ten fragment się kończy. Możesz więc napisać prosty selektor `h3` i mieć pewność, że nie zmieni nagłówków w innej sekcji. To natywny odpowiednik izolacji, którą dają CSS Modules.

**Jak użyć:** Przydaje się dla treści z edytora, osadzonych widżetów i jednorazowych sekcji landing page’a. Dolną granicę podaj po słowie `to`. Wsparcie: nowo dostępne od marca 2026, więc przy starszych urządzeniach zostań przy klasach.

**Uważaj:** Jeśli framework już izoluje style (Svelte, Vue, CSS Modules), `@scope` nic Ci nie dodaje.

```css
@scope (.artykul) to (.widzet) {
  h3 { font-size: 1.5rem; }
  a  { text-decoration-thickness: 2px; }
}
```

**Prompt:** Ostyluj treść artykułu z CMS-a w kontenerze [klasa] przez @scope, z dolną granicą na [klasa osadzonych widżetów]. Użyj prostych selektorów elementów. Dodaj wersję zapasową na klasach dla przeglądarek bez wsparcia, w bloku @supports.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [web.dev, Baseline 2026](https://web.dev/baseline/2026.md.txt)

### Właściwości logiczne (logical properties)

Zamiast „lewo, prawo, góra, dół” piszesz „początek i koniec wiersza” oraz „początek i koniec bloku”. Układ sam odwraca się w językach pisanych od prawej, a skróty takie jak `margin-inline` są krótsze niż dwie osobne reguły.

**Jak użyć:** `padding-inline` to boki, `padding-block` to góra i dół, `inline-size` to szerokość. Do wyśrodkowania kontenera wystarczy `margin-inline: auto`. Wsparcie: szeroko dostępne od marca 2024.

**Uważaj:** Nie mieszaj `margin-left` i `margin-inline-start` w jednym komponencie. Wygra ta reguła, która stoi później, i trudno to potem znaleźć.

```css
.kontener {
  max-inline-size: 1200px;
  margin-inline: auto;
  padding-inline: clamp(16px, 5vw, 64px);
  padding-block: 64px;
}
```

**Prompt:** Zamień w plikach [ścieżka] właściwości kierunkowe na logiczne: margin-inline, padding-block, inset-inline, border-inline-start, inline-size. Zostaw fizyczne tylko tam, gdzie chodzi o prawdziwy kierunek na ekranie, na przykład w cieniach i transformacjach. Wypisz te wyjątki.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features)

### Reset i style bazowe (CSS reset, base styles)

Przeglądarki dodają własne marginesy, rozmiary i zachowania. Mały reset usuwa te, które przeszkadzają, i ustawia kilka rozsądnych zasad dla całej strony. Dzięki temu komponenty zaczynają z tego samego miejsca.

**Jak użyć:** Wystarczy kilkanaście linii: `box-sizing`, zero marginesów, obrazy, które nie wychodzą poza kontener, pola dziedziczące krój pisma i widoczny fokus. Wsparcie: podstawowe reguły działają wszędzie, a `text-wrap: pretty` jest dodatkiem, bo Firefox go jeszcze nie ma.

**Uważaj:** Częsty błąd w resetach z internetu to `outline: none`. Usuwa on fokus osobom, które poruszają się klawiaturą.

```css
*, *::before, *::after { box-sizing: border-box; }
* { margin: 0; }
body { line-height: 1.55; min-height: 100svh; }
img, svg, video { display: block; max-width: 100%; height: auto; }
button, input, select, textarea { font: inherit; color: inherit; }
h1, h2, h3 { line-height: 1.1; text-wrap: balance; }
p { text-wrap: pretty; max-width: 68ch; }
:focus-visible { outline: 2px solid currentColor; outline-offset: 3px; }
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; }
}
```

**Prompt:** Napisz minimalny reset CSS, najwyżej 20 linii, dla projektu w [framework]. Ma ustawić box-sizing, wyzerować marginesy, zabezpieczyć obrazy przed wychodzeniem poza kontener, odziedziczyć font w formularzach, dodać widoczny :focus-visible i obsłużyć prefers-reduced-motion. Przy każdej regule dodaj krótki komentarz, po co jest. Umieść go w @layer reset.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features)

### Tailwind czy własny CSS (utility classes, component CSS)

Klasy narzędziowe, takie jak w Tailwindzie, przyspieszają pisanie i trzymają styl blisko znacznika. Własny CSS daje większą swobodę w nietypowych układach i czystszy HTML. AI zna oba podejścia, ale domyślny Tailwind ma rozpoznawalny wygląd, bo tysiące stron użyły tych samych wartości startowych.

**Jak użyć:** Wybierz Tailwind, gdy robisz aplikację z wieloma powtarzalnymi komponentami, i od razu podmień w motywie kolory, fonty, promienie i cienie. Wybierz własny CSS na tokenach, gdy robisz landing page z charakterem. W obu przypadkach miej jedno źródło tokenów.

**Uważaj:** Domyślny fiolet i indygo to ślad pierwszych przykładów Tailwind UI, które modele widziały tysiące razy. Jeśli widzisz `bg-indigo-500`, motyw nie został ustawiony.

```css
/* Tailwind 4: własne tokeny w CSS */
@import "tailwindcss";
@theme {
  --color-*: initial;            /* usuwa domyślną paletę */
  --color-papier: #f2f3f1;
  --color-grafit: #1e2a30;
  --color-sygnal: #f2b705;
  --font-naglowek: "Barlow Condensed", sans-serif;
  --radius-karta: 2px;
}
```

**Prompt:** Skonfiguruj Tailwind dla projektu [nazwa] tak, żeby domyślna paleta była wyłączona, a dostępne były tylko moje tokeny: [kolory], [fonty], [promień]. Dodaj do CLAUDE.md regułę, że nie wolno używać wartości w nawiasach kwadratowych ani kolorów spoza motywu bez pytania. Pokaż przykładowy przycisk i kartę na tych tokenach.

**Źródła:** [prg.sh, Why Your AI Keeps Building the Same Purple Gradient Website](https://prg.sh/ramblings/Why-Your-AI-Keeps-Building-the-Same-Purple-Gradient-Website)

## Układ

Prawie każdy układ na stronie zrobisz gridem, flexem i jednym zapytaniem kontenerowym, bez biblioteki i bez pięciu breakpointów.

### Siatka CSS (CSS grid, template areas)

Grid układa elementy w wierszach i kolumnach jednocześnie. Najbardziej czytelny jest zapis z nazwami obszarów, bo rysujesz układ tekstem i od razu widać, co gdzie stoi. Na telefonie zmieniasz sam rysunek, a HTML zostaje.

**Jak użyć:** Do sekcji landing page’a użyj 12 kolumn albo nazwanych obszarów. Dla asymetrii daj proporcje typu `5fr 7fr`. Na wąskim ekranie przepisz obszary na jedną kolumnę. Wsparcie: szeroko dostępne od lat.

**Uważaj:** Trzy równe karty w rzędzie to najbardziej zużyty układ stron z AI. Zmień szerokości, zdejmij ramkę z jednej karty albo daj jej podwójną wysokość.

```demo fonts="Anybody:wdth,wght@75..150,800|Instrument+Sans:wght@400;600"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;color:#141414;font:18px/1.4 "Instrument Sans",sans-serif;display:grid;grid-template:"t t z" 250px "a b z" 1fr / 1fr 1fr 350px}
.t{grid-area:t;background:#ffd21f;padding:40px}.t h2{font:800 58px/.95 Anybody,sans-serif;font-stretch:120%;margin:0}
.z{grid-area:z;background:#1746d1;color:#fff;display:flex;flex-direction:column;justify-content:flex-end;padding:34px;position:relative}
.z i{position:absolute;width:300px;height:300px;border-radius:50%;background:#ff6a3d;top:60px;left:90px}.z i+i{width:150px;height:150px;background:#ffd21f;top:250px;left:40px}
.z b{position:relative;font-size:24px;line-height:1.2}
.a{grid-area:a;padding:36px 40px}.b{grid-area:b;padding:36px 40px;background:#e9ecf8}
h3{font-size:25px;margin:0 0 10px;line-height:1.1}.a p,.b p{margin:0}
</style><div class="r"><div class="t"><h2>Festiwal rowerów cargo</h2></div><div class="z"><i></i><i></i><b>Tor testowy otwarty od dziewiątej</b></div><div class="a"><h3>Przyjedź z dziećmi</h3><p>Dwanaście modeli do sprawdzenia na placu, bez zapisów i bez kaucji.</p></div><div class="b"><h3>Przewieź pralkę</h3><p>O czternastej konkurs na najcięższy ładunek. Rekord to 187 kilogramów.</p></div></div>
```

```css
.sekcja {
  display: grid;
  gap: 24px;
  grid-template:
    "tytul tytul zdjecie"
    "opis  cta   zdjecie" / 1fr 1fr 350px;
}
.sekcja > h2 { grid-area: tytul; }
@media (width < 700px) {
  .sekcja { grid-template: "tytul" "zdjecie" "opis" "cta" / 1fr; }
}
```

**Prompt:** Ułóż sekcję [nazwa] na CSS grid z nazwanymi obszarami. Elementy: [lista]. Układ na desktopie ma być asymetryczny, z jednym dominującym polem na [element]. Na telefonie jedna kolumna w kolejności [kolejność]. Nie używaj trzech równych kart. Pokaż rysunek obszarów w komentarzu nad regułą.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [Impeccable, anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Podsiatka (subgrid)

Subgrid pozwala dzieciom zagnieżdżonego elementu trzymać się linii siatki rodzica. W praktyce rozwiązuje jeden irytujący problem: w rzędzie kart tytuły mają różną długość, więc opisy i przyciski zaczynają się na różnej wysokości.

**Jak użyć:** Każda karta zajmuje tyle wierszy, ile ma części, i ustawia `grid-template-rows: subgrid`. Wtedy tytuł, opis i przycisk wszystkich kart stoją na wspólnych liniach. Wsparcie: szeroko dostępne od marca 2026.

**Uważaj:** Karta musi zajmować dokładnie tyle wierszy, ile ma dzieci. Jeśli jednej brakuje opisu, zostaw pusty element albo ustaw wiersz ręcznie.

```demo fonts="Young+Serif|Figtree:wght@400;600"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#5b1a2b;color:#fff;font:17px/1.45 Figtree,sans-serif;padding:52px 56px;box-sizing:border-box}
h2{font:400 38px/1.1 "Young Serif",serif;margin:0 0 30px}
.g{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:auto auto auto auto;gap:0 20px}
.k{display:grid;grid-row:span 4;grid-template-rows:subgrid;background:#fbeee6;color:#3a0f1b;padding:24px;gap:12px;border-radius:4px}
.k h3{font:400 25px/1.15 "Young Serif",serif;margin:0}.k p{margin:0;border-top:2px solid #e3b9a5;padding-top:12px}
.k b{font-size:27px;border-top:2px solid #e3b9a5;padding-top:12px}.k span{background:#d9482b;color:#fff;padding:12px;text-align:center;font-weight:600;border-radius:3px;align-self:end}
</style><div class="r"><h2>Wspólne linie, różna długość tekstu</h2><div class="g">
<div class="k"><h3>Kurs chleba</h3><p>Jeden wieczór, jeden bochenek do domu.</p><b>180 zł</b><span>Zapisz się</span></div>
<div class="k"><h3>Weekend z ciastem francuskim dla cierpliwych</h3><p>Dwa dni wałkowania i składania. Wychodzisz z czterdziestoma rogalikami i planem, co z nimi zrobić.</p><b>640 zł</b><span>Zapisz się</span></div>
<div class="k"><h3>Zakwas od zera</h3><p>Prowadzimy Cię przez tydzień dokarmiania, a potem pieczemy razem.</p><b>220 zł</b><span>Zapisz się</span></div></div></div>
```

```css
.karty { display: grid; grid-template-columns: repeat(3, 1fr); gap: 0 20px; }
.karta {
  display: grid;
  grid-row: span 4;            /* tytuł, opis, cena, przycisk */
  grid-template-rows: subgrid;
  gap: 12px;
}
```

**Prompt:** Wyrównaj karty w sekcji [nazwa] przez subgrid, tak żeby tytuły, opisy, ceny i przyciski stały na wspólnych liniach mimo różnej długości tekstu. Każda karta ma [liczba] części. Przetestuj na bardzo długim polskim tytule i na karcie bez opisu.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features)

### Flexbox i odstępy (flexbox, gap)

Flex układa elementy w jednym kierunku i rozdziela wolne miejsce według ich zawartości. Sprawdza się w paskach nawigacji, grupach przycisków, wierszach list i wszędzie tam, gdzie elementy mają się zawijać.

**Jak użyć:** Odstępy dawaj przez `gap`, a nie marginesy. `margin-inline-start: auto` odpycha element na koniec paska. `flex-wrap: wrap` załatwia większość przypadków na telefonie. Wsparcie: szeroko dostępne, `gap` we flexie od października 2023.

**Uważaj:** Długi tekst potrafi rozepchnąć wiersz. Daj elementowi z tekstem `min-width: 0`, żeby mógł się zwęzić.

```css
.pasek { display: flex; flex-wrap: wrap; align-items: center; gap: 12px 24px; }
.pasek .koniec { margin-inline-start: auto; }

.wiersz { display: flex; gap: 16px; }
.wiersz .tekst { flex: 1; min-width: 0; }
```

**Prompt:** Zbuduj pasek [nawigacja, filtry, akcje] na flexboxie: elementy [lista], ostatni przycisk dosunięty do prawej, odstępy wyłącznie przez gap z tokenów. Na wąskim ekranie elementy mają się zawijać, a nie kurczyć poniżej 44 px wysokości. Sprawdź wiersz z bardzo długą nazwą.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features)

### Zapytania kontenerowe (container queries, cqi units)

Media query pyta o szerokość ekranu, a zapytanie kontenerowe o szerokość miejsca, w którym stoi komponent. Ta sama karta może więc być pozioma w szerokiej kolumnie i pionowa w wąskim panelu, bez osobnych wariantów.

**Jak użyć:** Ustaw `container-type: inline-size` na rodzicu, a w środku pisz `@container (width > 420px)`. Jednostka `cqi` to procent szerokości kontenera, przydatna do skalowania nagłówka. Wsparcie: szeroko dostępne od sierpnia 2025. Zapytania o style kontenera są nowo dostępne od maja 2026.

**Uważaj:** Element nie może pytać o własny rozmiar, tylko o rozmiar rodzica. Dlatego potrzebny jest zewnętrzny element, który pełni rolę kontenera.

```demo fonts="Rethink+Sans:wght@400;600;800"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#cfe6f5;color:#0c2740;font:17px/1.4 "Rethink Sans",sans-serif;padding:44px;box-sizing:border-box;display:grid;grid-template-columns:1fr 250px;gap:28px;align-items:start}
.s{container-type:inline-size}.s>small{display:block;font-size:16px;margin-bottom:10px;font-weight:600}
.k{background:#fff;border-radius:18px;overflow:hidden;display:grid}
.f{height:170px;background:linear-gradient(#ffb35c 0 45%,#ef6b4a 45% 62%,#174a6e 62%)}
.k div+div{padding:20px}.k h3{margin:0 0 8px;font-size:clamp(22px,6.4cqi,40px);line-height:1.05;font-weight:800}.k p{margin:0}
@container (width > 420px){.k{grid-template-columns:44% 1fr}.f{height:auto}.k div+div{padding:52px 34px}}
</style><div class="r"><div class="s"><small>Szeroka kolumna</small><div class="k"><div class="f"></div><div><h3>Zachód słońca z kajaka</h3><p>Trzy godziny na spokojnej wodzie. Sprzęt, przewodnik i herbata w cenie.</p></div></div></div>
<div class="s"><small>Wąski panel</small><div class="k"><div class="f"></div><div><h3>Zachód słońca z kajaka</h3><p>Trzy godziny na spokojnej wodzie. Sprzęt, przewodnik i herbata w cenie.</p></div></div></div></div>
```

```css
.miejsce { container-type: inline-size; }
.karta { display: grid; }
.karta h3 { font-size: clamp(1.25rem, 6cqi, 2.5rem); }
@container (width > 420px) {
  .karta { grid-template-columns: 2fr 3fr; }
}
```

**Prompt:** Zrób komponent [karta produktu, wpis, oferta], który sam dopasowuje układ do szerokości miejsca, w którym stoi, przez container queries, a nie media queries. Poniżej 420 px pionowo, powyżej poziomo. Pokaż go w trzech miejscach naraz: w szerokiej sekcji, w siatce trzech kolumn i w bocznym panelu 280 px.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [web.dev, Baseline digest, maj 2026](https://web.dev/blog/baseline-digest-may-2026)

### Układ bez breakpointów (intrinsic layout, auto-fit minmax)

Zamiast mówić przeglądarce, co ma się stać przy 768 pikselach, mówisz jej, ile miejsca element potrzebuje. Resztę policzy sama. Taki układ działa też na szerokościach, których nie sprawdziłeś.

**Jak użyć:** Do kart użyj `repeat(auto-fit, minmax(min(100%, 280px), 1fr))`. Fragment `min(100%, 280px)` chroni przed wychodzeniem poza ekran telefonu. Dwie kolumny, które same się składają, zrobisz flexem z `flex: 1 1 320px`. Wsparcie: szeroko dostępne.

**Uważaj:** `auto-fit` rozciąga ostatnie elementy na całą szerokość. Jeśli jeden samotny kafel nie ma się rozciągać, użyj `auto-fill`.

```css
.karty {
  display: grid;
  gap: 24px;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr));
}
.dwie { display: flex; flex-wrap: wrap; gap: 32px; }
.dwie > * { flex: 1 1 320px; }
```

**Prompt:** Przepisz układ sekcji [nazwa] tak, żeby działał bez media queries: karty na auto-fit z minimalną szerokością [280] px, a para tekst i obraz na flexie, który sam się składa. Sprawdź szerokości 320, 480, 700, 1024 i 1440 px i pokaż zrzuty. Nic nie może wychodzić poza ekran w poziomie.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [Kevin Powell, Breakpoint-Free CSS Grid Layouts](https://www.youtube.com/watch?v=bj0Z_GncIwY) (nieotwarte)

### Przyklejone elementy (sticky positioning)

Element `sticky` przewija się normalnie, aż dojdzie do krawędzi, i tam się zatrzymuje na czas trwania swojej sekcji. Dzięki temu nagłówek planu, spis treści albo opis obok zmieniających się zdjęć zostaje w polu widzenia.

**Jak użyć:** Daj `position: sticky` i `top` z zapasem na górny pasek. W siatce dodaj `align-self: start`, bo inaczej element rozciągnie się na całą wysokość i nie będzie miał po czym jechać. Na landing page’u użyj go do sekcji „opis stoi, kroki jadą”. Wsparcie: szeroko dostępne od marca 2022.

**Uważaj:** Gdy sticky nie działa, winny jest zwykle rodzic z `overflow: hidden`. Zamień go na `overflow: clip`. Pamiętaj też, że przyklejony pasek nie może zasłaniać elementu z fokusem, tego wymaga WCAG 2.2.

```demo fonts="Gabarito:wght@400;600;800"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#1b2f1f;color:#f2f6dc;font:18px/1.45 Gabarito,sans-serif;display:grid;grid-template-columns:380px 1fr}
.l{padding:56px 40px;background:#c9e265;color:#1b2f1f}.l h2{font-size:46px;line-height:1;margin:0 0 16px;font-weight:800}
.p{padding:0 48px;overflow:hidden}.t{animation:j 12s ease-in-out infinite}
.t div{height:200px;border-bottom:2px solid #4a6a4c;padding-top:40px;box-sizing:border-box}.t b{font-size:29px;display:block;margin-bottom:6px}.t p{margin:0;color:#c5d5b3}
@keyframes j{0%,12%{transform:none}50%,62%{transform:translateY(-400px)}100%{transform:none}}
@media(prefers-reduced-motion:reduce){.t{animation:none}}
</style><div class="r"><div class="l"><h2>Od nasionka do słoika</h2>Ten panel stoi w miejscu, dopóki kroki po prawej się nie skończą.</div><div class="p"><div class="t">
<div><b>Marzec: wysiew</b><p>Pomidory ruszają na parapecie, osiem tygodni przed ogrodem.</p></div><div><b>Maj: przesadzanie</b><p>Po zimnych ogrodnikach, w pochmurny dzień.</p></div><div><b>Lipiec: zbiory</b><p>Zrywasz rano, kiedy owoce są jeszcze chłodne.</p></div><div><b>Sierpień: słoiki</b><p>Dwanaście kilogramów daje około dwudziestu przecierów.</p></div><div><b>Październik: kompost</b><p>Łodygi wracają do ziemi.</p></div></div></div></div>
```

```css
.kroki { display: grid; grid-template-columns: 1fr 2fr; gap: 48px; }
.kroki .opis { position: sticky; top: 96px; align-self: start; }
html { scroll-padding-top: 96px; }
```

**Prompt:** Zrób sekcję [jak to działa], w której po lewej stoi przyklejony tytuł i krótki opis, a po prawej przewija się [liczba] kroków. Użyj position: sticky, bez JavaScriptu. Na telefonie zwykła jedna kolumna. Ustaw scroll-padding, żeby górny pasek nie zasłaniał kotwic ani elementów z fokusem.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [W3C, What's New in WCAG 2.2](https://w3.org/WAI/standards-guidelines/wcag/new-in-22/)

### Wyskakujące okienka przy elemencie (anchor positioning, popover API)

Atrybut `popover` daje menu lub dymek, który sam pojawia się nad resztą strony i zamyka się po kliknięciu obok albo klawiszem Esc. Pozycjonowanie względem kotwicy przyczepia go do przycisku i przerzuca na drugą stronę, gdy brakuje miejsca. Razem zastępują całe biblioteki do dymków.

**Jak użyć:** Połącz przycisk z okienkiem przez `popovertarget`. Pozycję ustaw przez `position-area`, a zapas przez `position-try-fallbacks`. Wsparcie: popover jest nowo dostępny od stycznia 2025, anchor positioning dopiero od 8 grudnia 2026, więc dodaj zwykłą pozycję zapasową.

**Uważaj:** Popover nie dodaje znaczenia dla czytników ekranu. Menu nadal potrzebuje listy linków albo właściwej roli. Nie chowaj ważnych informacji w dymku widocznym tylko po najechaniu.

```demo fonts="Onest:wght@400;600;800"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#e8e4f0;color:#241a38;font:18px/1.4 Onest,sans-serif}
.o{position:absolute;left:70px;top:70px;width:820px;height:460px;background:#fff;border-radius:20px}
.o h2{margin:36px 40px 4px;font-size:32px;font-weight:800}.o p{margin:0 40px;color:#655a7b}
.b{position:absolute;right:40px;top:44px;background:#241a38;color:#fff;padding:14px 22px;border-radius:10px;font-weight:600}
.m{position:absolute;right:40px;top:108px;width:300px;background:#fff;border-radius:14px;padding:10px;box-shadow:0 18px 50px #241a3840,0 0 0 1px #241a3814;transform-origin:85% 0;animation:o 5s cubic-bezier(.2,.9,.3,1) infinite}
.m span{display:flex;justify-content:space-between;padding:13px 14px;border-radius:8px}.m span:first-child{background:#ffe27a;font-weight:600}.m em{font-style:normal;color:#655a7b}
.w{margin:54px 40px;width:360px;display:grid;gap:18px}.w i{height:20px;background:#ece8f3;border-radius:6px}.w i:nth-child(2){width:80%}.w i:nth-child(3){width:55%}
@keyframes o{0%,78%{opacity:1;transform:none}84%,92%{opacity:0;transform:scale(.94) translateY(-6px)}97%,100%{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){.m{animation:none}}
</style><div class="r"><div class="o"><h2>Raport za listopad</h2><p>Gotowy do wysłania</p><div class="b">Udostępnij</div><div class="w"><i></i><i></i><i></i><i></i></div><div class="m"><span>Kopiuj link <em>Ctrl+C</em></span><span>Pobierz PDF</span><span>Wyślij mailem</span><span>Zaproś osobę</span></div></div></div>
```

```html
<button popovertarget="menu" style="anchor-name: --udostepnij">Udostępnij</button>
<div id="menu" popover class="menu">…</div>
<style>
.menu {
  position-anchor: --udostepnij;
  position-area: bottom span-left;
  position-try-fallbacks: flip-block, flip-inline;
  margin: 8px 0 0; inset: auto;
}
</style>
```

**Prompt:** Zrób menu [nazwa] na natywnym popover API i anchor positioning, bez biblioteki. Pozycje: [lista]. Menu ma się przerzucać na drugą stronę przy krawędzi ekranu, zamykać przez Esc i kliknięcie obok, a fokus ma wracać na przycisk. Dla przeglądarek bez anchor positioning dodaj w @supports prostą pozycję zapasową.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [MDN, Using the Popover API](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API/Using) (nieotwarte)

### Natywne okno dialogowe (dialog element, modal)

Element `<dialog>` otwarty jako modalny blokuje resztę strony, zatrzymuje fokus w środku i zamyka się klawiszem Esc. To, co dawniej wymagało biblioteki, dostajesz z przeglądarki razem z dostępnością.

**Jak użyć:** Otwieraj przez `showModal()`, a w środku daj `<form method="dialog">`, żeby przyciski zamykały okno bez dodatkowego kodu. Tło stylujesz przez `::backdrop`. Wsparcie: szeroko dostępne od września 2024. Atrybut `closedby`, czyli zamykanie kliknięciem obok, jest nowo dostępny od 14 grudnia 2026.

**Uważaj:** Okno dialogowe to przerwanie pracy. Do potwierdzenia usunięcia lepsze jest „Cofnij”, a do szczegółów rozwinięcie w miejscu albo panel boczny.

```demo fonts="Hanken+Grotesk:wght@400;600;800"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#0f3b46;color:#0e2329;font:18px/1.45 "Hanken Grotesk",sans-serif}
.t{position:absolute;inset:0;padding:44px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px;opacity:.35}.t i{background:#5fb3bd;border-radius:10px}
.d{position:absolute;left:220px;top:110px;width:520px;background:#fffdf6;border-radius:16px;padding:36px;box-sizing:border-box;animation:w 6s cubic-bezier(.2,.8,.2,1) infinite}
h2{margin:0 0 10px;font-size:31px;line-height:1.1;font-weight:800}p{margin:0 0 22px}
.f{border:2px solid #0e2329;border-radius:8px;padding:13px 16px;margin-bottom:24px;background:#fff}
.b{display:flex;gap:12px}.b span{padding:14px 22px;border-radius:8px;font-weight:600}.b span:first-child{background:#f0653a;color:#1d0b04}.b span+span{border:2px solid #b9c4c2}
@keyframes w{0%,82%{opacity:1;transform:none}87%,93%{opacity:0;transform:translateY(16px) scale(.98)}98%,100%{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){.d{animation:none}}
</style><div class="r"><div class="t"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="d"><h2>Nazwij nowy album</h2><p>Nazwę zobaczą osoby, którym wyślesz link. Zmienisz ją w każdej chwili.</p><div class="f">Bieszczady, wrzesień</div><div class="b"><span>Utwórz album</span><span>Anuluj</span></div></div></div>
```

```html
<button onclick="album.showModal()">Nowy album</button>
<dialog id="album" closedby="any" aria-labelledby="tytul">
  <form method="dialog">
    <h2 id="tytul">Nazwij nowy album</h2>
    <label>Nazwa <input name="nazwa" required autofocus></label>
    <button value="ok">Utwórz album</button>
    <button value="nie" formnovalidate>Anuluj</button>
  </form>
</dialog>
<style>dialog::backdrop { background: rgb(15 59 70 / .7); }</style>
```

**Prompt:** Zamień okno [nazwa] na natywny element dialog z showModal(). Ma mieć tytuł powiązany przez aria-labelledby, fokus na pierwszym polu, zamykanie przez Esc i kliknięcie w tło oraz powrót fokusu na przycisk otwierający. Najpierw jednak oceń, czy to w ogóle powinien być modal, czy lepiej rozwinąć treść w miejscu, i uzasadnij jednym zdaniem.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [Chrome, What's new in web UI](https://developer.chrome.com/blog/new-in-web-ui-io26)

## Kolor i tekst

Sześć funkcji, które zastępują ręczne dobieranie odcieni, osobny plik dla ciemnego motywu i listę rozmiarów fontu.

### Jasny i ciemny motyw w jednej linii (light-dark function, color-scheme)

`light-dark()` przyjmuje dwa kolory i sam wybiera właściwy zależnie od motywu. Obie wartości stoją obok siebie, więc nie da się zmienić jednej i zapomnieć o drugiej.

**Jak użyć:** Ustaw `color-scheme: light dark`, a potem wpisz pary kolorów w tokenach. Przełącznik motywu zmienia tylko `color-scheme`. Przy okazji ciemne stają się też paski przewijania i pola formularzy. Wsparcie: szeroko dostępne od listopada 2026.

**Uważaj:** Ciemny motyw to nie odwrócenie jasnego. Obniż nasycenie akcentu, a wyższe powierzchnie rób jaśniejsze, bo cienie na ciemnym tle prawie znikają.

```demo fonts="Albert+Sans:wght@400;600;800"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;font:18px/1.45 "Albert Sans",sans-serif;display:grid;grid-template-columns:1fr 1fr}
.m{background:light-dark(#f7f4ec,#16191c);color:light-dark(#23201a,#ece8dd);padding:52px 44px}.j{color-scheme:light}.c{color-scheme:dark}
.m h2{font-size:36px;line-height:1.05;margin:0 0 28px;font-weight:800}
.k{background:light-dark(#fff,#22272b);border-radius:14px;padding:22px 24px;margin-bottom:14px;display:grid;grid-template-columns:1fr auto;gap:2px 12px}
.k span{color:light-dark(#6c6558,#a9a498)}.k b{font-size:21px}.k em{font-style:normal;font-weight:800;font-size:23px;grid-row:1/3;grid-column:2;align-self:center;color:light-dark(#a33c12,#ffab85)}
.b{display:inline-block;margin-top:14px;background:light-dark(#a33c12,#ffab85);color:light-dark(#fff,#2b1005);padding:15px 26px;border-radius:10px;font-weight:600}
</style><div class="r"><div class="m j"><h2>Kasa na dziś</h2><div class="k"><b>Piekarnia</b><span>Chleb i dwie bułki</span><em>14,20</em></div><div class="k"><b>Bilet miesięczny</b><span>Odnowi się 23 stycznia</span><em>119,00</em></div><div class="b">Dodaj wydatek</div></div><div class="m c"><h2>Kasa na dziś</h2><div class="k"><b>Piekarnia</b><span>Chleb i dwie bułki</span><em>14,20</em></div><div class="k"><b>Bilet miesięczny</b><span>Odnowi się 23 stycznia</span><em>119,00</em></div><div class="b">Dodaj wydatek</div></div></div>
```

```css
:root {
  color-scheme: light dark;
  --tlo:    light-dark(#f7f4ec, #16191c);
  --karta:  light-dark(#ffffff, #22272b);
  --tekst:  light-dark(#23201a, #ece8dd);
  --akcent: light-dark(#a33c12, #ffab85);
}
:root[data-motyw="jasny"]  { color-scheme: light; }
:root[data-motyw="ciemny"] { color-scheme: dark; }
```

**Prompt:** Dodaj ciemny motyw przez light-dark() w pliku tokenów, bez osobnego bloku prefers-color-scheme. Zaprojektuj go z tej samej palety [kolory]: tło ciemne, ale nie czarne, wyższe powierzchnie jaśniejsze, akcent rozjaśniony i mniej nasycony. Policz kontrast każdej pary tekst i tło w obu motywach i pokaż tabelę. Dodaj przełącznik z trzema stanami: jasny, ciemny, systemowy.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [web.dev, Color themes with Baseline CSS features](https://web.dev/articles/baseline-in-action-color-theme)

### Odcienie liczone z jednego koloru (color-mix, relative color syntax)

Zamiast wybierać osobno kolor przycisku, jego stanu po najechaniu, obramowania i jasnego tła, podajesz jeden kolor, a resztę liczy przeglądarka. `color-mix()` miesza dwa kolory, a składnia względna pozwala zmienić samą jasność, nasycenie albo barwę.

**Jak użyć:** Licz w przestrzeni `oklch` lub `oklab`, bo zmiana jasności wygląda wtedy równo dla różnych barw. Stan po najechaniu to jasność niższa o około 0,06, a tło komunikatu to 10 do 15% akcentu w kolorze tła. Wsparcie: `color-mix()` szeroko dostępne od listopada 2025, składnia względna nowo dostępna od września 2024.

**Uważaj:** Policzony kolor nie gwarantuje kontrastu. Sprawdź tekst na każdym odcieniu, na którym naprawdę stoi.

```demo fonts="Red+Hat+Display:wght@500;800"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;--a:#0b7a75;background:#fff;color:#12211f;font:500 17px/1.35 "Red Hat Display",sans-serif;display:grid;grid-template-rows:230px 1fr}
.g{background:var(--a);color:#fff;padding:40px 48px;display:flex;justify-content:space-between;align-items:flex-end}.g h2{font-size:44px;line-height:1;margin:0;font-weight:800;width:480px}.g b{font-size:27px}
.s{display:grid;grid-template-columns:repeat(6,1fr)}.s div{padding:24px 16px;display:flex;flex-direction:column;justify-content:flex-end;gap:4px}.s b{font-size:19px;line-height:1.15;font-weight:800}
.s div:nth-child(1){background:color-mix(in oklab,var(--a) 10%,white)}
.s div:nth-child(2){background:color-mix(in oklab,var(--a) 30%,white)}
.s div:nth-child(3){background:oklch(from var(--a) calc(l + .2) c h)}
.s div:nth-child(4){background:oklch(from var(--a) calc(l - .12) c h);color:#fff}
.s div:nth-child(5){background:color-mix(in oklab,var(--a) 35%,black);color:#fff}
.s div:nth-child(6){background:oklch(from var(--a) calc(l + .2) calc(c + .08) calc(h + 230))}
</style><div class="r"><div class="g"><h2>Jeden kolor, cała rodzina</h2><b>#0b7a75</b></div><div class="s"><div><b>Tło komunikatu</b>10% w bieli</div><div><b>Obramowanie</b>30% w bieli</div><div><b>Jaśniejszy</b>jasność +0,2</div><div><b>Najechanie</b>jasność −0,12</div><div><b>Tekst</b>35% w czerni</div><div><b>Kontra</b>barwa +230°</div></div></div>
```

```css
:root {
  --akcent: #0b7a75;
  --akcent-hover: oklch(from var(--akcent) calc(l - 0.06) c h);
  --akcent-tlo:   color-mix(in oklab, var(--akcent) 12%, white);
  --akcent-ramka: color-mix(in oklab, var(--akcent) 30%, white);
  --akcent-szklo: oklch(from var(--akcent) l c h / 0.2);
}
```

**Prompt:** Z jednego koloru akcentu [hex] wylicz w CSS stany: najechanie, wciśnięcie, obramowanie, tło komunikatu i kolor fokusu. Użyj oklch(from …) i color-mix w oklab, bez wpisywania kolejnych hexów. Policz kontrast tekstu na każdym z nich i popraw te, które nie mają 4,5:1. Dodaj wartości zapasowe hex dla starszych przeglądarek.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [web.dev, Color themes with Baseline CSS features](https://web.dev/articles/baseline-in-action-color-theme) · [Evil Martians, OKLCH in CSS](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl)

### Ładne łamanie wierszy (text-wrap balance, text-wrap pretty)

`balance` wyrównuje długość wierszy w nagłówku, więc w ostatnim nie zostaje jedno samotne słowo. `pretty` robi podobną rzecz ostrożniej w akapitach. Dwie linie CSS, a strona od razu wygląda na złożoną, a nie wylaną.

**Jak użyć:** `balance` na nagłówki i krótkie podpisy, `pretty` na akapity. W polskim dodatkowo wstaw twardą spację po jednoliterowych „i”, „w”, „z”, „o”, bo CSS sam tego nie zrobi. Wsparcie: `balance` szeroko dostępne od listopada 2026. `pretty` działa w Chrome, Edge i Safari, a Firefox go pomija i nic się nie psuje.

**Uważaj:** Nie ustawiaj `balance` na długich akapitach. Przeglądarki ograniczają liczbę wierszy, dla których to liczą, a tekst robi się sztucznie wąski.

```demo fonts="Familjen+Grotesk:wght@400;700"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f7c7d4;color:#3b0a1c;font:19px/1.4 "Familjen Grotesk",sans-serif;display:grid;grid-template-rows:1fr 1fr}
.w{padding:44px 60px;display:grid;grid-template-columns:150px 1fr;gap:30px;align-items:center}.w+.w{background:#3b0a1c;color:#f7c7d4}
.w h2{font-size:52px;line-height:1.02;margin:0;letter-spacing:-.02em;font-weight:700}.b h2{text-wrap:balance}.a h2{text-wrap:wrap}
</style><div class="r"><div class="w a"><span>Domyślnie zostaje jedno słowo</span><h2>Naprawiamy stare radia, żeby grały jeszcze trzydzieści lat</h2></div><div class="w b"><span>text-wrap: balance</span><h2>Naprawiamy stare radia, żeby grały jeszcze trzydzieści lat</h2></div></div>
```

```css
h1, h2, h3, figcaption { text-wrap: balance; }
p, li { text-wrap: pretty; }
```

**Prompt:** Popraw łamanie tekstu na stronie: text-wrap: balance na nagłówkach, pretty na akapitach, twarde spacje po polskich jednoliterowych spójnikach i przyimkach oraz między liczbą a jednostką. Spacje dodawaj funkcją przy renderowaniu, a nie ręcznie w treści. Pokaż nagłówek hero na szerokościach 360, 768 i 1280 px.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [MDN, text-wrap](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap) (nieotwarte)

### Płynne rozmiary (clamp, fluid type)

`clamp()` ma trzy wartości: minimum, rozmiar płynny i maksimum. Nagłówek rośnie razem z ekranem, ale nigdy nie jest za mały ani za duży, więc nie musisz ustawiać go osobno na pięciu szerokościach.

**Jak użyć:** Środkową wartość zbuduj z `rem` i `vw`, na przykład `1.5rem + 3vw`. Dzięki części w `rem` tekst nadal reaguje na powiększenie. Maksimum nie powinno przekraczać 2,5 raza minimum, wtedy powiększanie tekstu do 200% spełnia WCAG 1.4.4. Wsparcie: szeroko dostępne od stycznia 2023.

**Uważaj:** Rozmiar podany tylko w `vw` nie powiększa się przy zoomie i jest błędem dostępności. Tekst akapitu nie musi być płynny, wystarczy stałe 16 do 19 px.

```demo fonts="Big+Shoulders:wght@800|Public+Sans:wght@400;600"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#ff5a1f;color:#1c0700;font:600 17px/1.3 "Public Sans",sans-serif;padding:44px 48px;box-sizing:border-box;display:flex;gap:26px;align-items:flex-end}
.e{container-type:inline-size;background:#fff3e8;border-radius:10px;padding:20px;height:400px;box-sizing:border-box}.e:nth-child(2){width:180px}.e:nth-child(3){width:250px}.e:nth-child(4){flex:1}
.e h2{font:800 clamp(42px,8px + 26cqi,105px)/.88 "Big Shoulders",sans-serif;margin:0 0 14px;text-transform:uppercase}.e p{margin:0;font-weight:400}
.n{position:absolute;left:48px;top:40px;font-size:25px}
</style><div class="r"><div class="n">Ten sam nagłówek, jedna reguła</div><div class="e"><h2>Kino nocne</h2><p>42 px, minimum</p></div><div class="e"><h2>Kino nocne</h2><p>rośnie z miejscem</p></div><div class="e"><h2>Kino nocne</h2><p>105 px, maksimum, czyli 2,5 raza więcej niż minimum</p></div></div>
```

```css
:root {
  --h1: clamp(2.25rem, 1.4rem + 3.6vw, 4.5rem);
  --h2: clamp(1.75rem, 1.3rem + 1.8vw, 2.75rem);
  --odstep-sekcji: clamp(3rem, 2rem + 5vw, 7rem);
}
```

**Prompt:** Ustaw płynną skalę typografii przez clamp() dla ekranów od 360 do 1280 px: h1 od [36] do [72] px, h2 od [28] do [44], tekst stały [18] px. Część płynna ma zawierać rem, maksimum nie może przekraczać 2,5 raza minimum. Tak samo ustaw odstępy między sekcjami. Pokaż tabelę rozmiarów dla 360, 768 i 1280 px i sprawdź powiększenie do 200%.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [Smashing Magazine, Addressing Accessibility Concerns With Using Fluid Type](https://smashingmagazine.com/2023/11/addressing-accessibility-concerns-fluid-type)

### Przycinanie światła nad i pod tekstem (text-box, leading trim)

Każda linia tekstu ma nad literami i pod nimi niewidzialny zapas. Przez niego tekst w przycisku wygląda na przesunięty, a odstęp nad nagłówkiem jest większy, niż wpisałeś. `text-box` ucina ten zapas do wysokości wielkich liter i linii bazowej.

**Jak użyć:** Zapis `text-box: trim-both cap alphabetic` daj na przyciski, etykiety i duże nagłówki. Potem ustaw równy padding ze wszystkich stron. Wsparcie: nowo dostępne od sierpnia 2026. Bez wsparcia odstęp będzie po prostu nieco większy.

**Uważaj:** Polskie Ż, Ś i Ó wystają ponad wysokość wielkich liter. Zostaw im miejsce, czyli nie łącz przycinania z `overflow: hidden`.

```demo fonts="Unbounded:wght@600;800|Golos+Text:wght@400;600"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#dfe8d8;color:#10240f;font:18px/1.4 "Golos Text",sans-serif;display:grid;grid-template-columns:1fr 1fr;align-items:center;justify-items:center}
.k{text-align:center}.t{font:800 68px/1.3 Unbounded,sans-serif;background:#2c5e2a;color:#fff;padding:28px;border-radius:10px;margin-bottom:26px;display:inline-block}
.k+.k .t{text-box:trim-both cap alphabetic}.k p{margin:0;width:330px;margin:auto}
</style><div class="r"><div class="k"><div class="t">Mapa</div><p>Padding 28 px z każdej strony, a góra i dół wyglądają na większe.</p></div><div class="k"><div class="t">Mapa</div><p>Ten sam padding po przycięciu. Odstępy są naprawdę równe.</p></div></div>
```

```css
.btn, .etykieta, h1 { text-box: trim-both cap alphabetic; }
.btn { padding: 16px 24px; }
```

**Prompt:** Popraw optyczne wyrównanie tekstu w przyciskach, etykietach i nagłówku hero przez text-box: trim-both cap alphabetic. Zrekompensuj padding tak, żeby przyciski nadal miały co najmniej 44 px wysokości, także w przeglądarkach bez tej właściwości. Sprawdź napisy z polskimi znakami Ż, Ś i Ó.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [Chrome, What's new in web UI](https://developer.chrome.com/blog/new-in-web-ui-io26)

### Pola rosnące z treścią (field-sizing)

Pole tekstowe, które samo rośnie w miarę pisania, wymagało dotąd JavaScriptu. Teraz wystarczy jedna właściwość. Użytkownik widzi całą wiadomość, a formularz nie zaczyna od wielkiej pustej ramki.

**Jak użyć:** Daj `field-sizing: content` na `textarea`, a `min-height` i `max-height` ustaw w jednostce `lh`, czyli w wysokości linii. Działa też na `select` i krótkie pola w zdaniu. Wsparcie: nowo dostępne od czerwca 2026. Starsza przeglądarka pokaże zwykłe pole.

**Uważaj:** Bez `max-height` długi tekst wypchnie przycisk wysyłania poza ekran.

```css
textarea {
  field-sizing: content;
  min-height: 3lh;
  max-height: 12lh;
  width: 100%;
}
select { field-sizing: content; }
```

**Prompt:** Zmień pole [wiadomość] tak, żeby rosło razem z tekstem przez field-sizing: content, od 3 do 12 wierszy, a potem się przewijało. Usuń skrypt, który robił to wcześniej. Przycisk wysyłania ma być zawsze widoczny na telefonie, także przy otwartej klawiaturze.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [MDN, field-sizing](https://developer.mozilla.org/en-US/docs/Web/CSS/field-sizing) (nieotwarte)

## Ruch

Ruch ma wyjaśniać, co się stało, i trwać krótko. Jeden dopracowany moment na stronie robi większe wrażenie niż animacja przy każdej sekcji.

### Czasy i krzywe ruchu (duration, easing)

Czas mówi, jak długo coś trwa, a krzywa, jak przyspiesza i hamuje. Krzywa `ease-out` startuje szybko i zwalnia, więc interfejs sprawia wrażenie, że zareagował od razu. Ruch liniowy wygląda mechanicznie i pasuje tylko do rzeczy, które kręcą się w kółko.

**Jak użyć:** Drobna reakcja około 100 ms, zmiana stanu 150 do 200 ms, okno lub panel 200 do 300 ms. Znikanie powinno być trochę krótsze niż pojawianie się. Zapisz dwa czasy i jedną lub dwie krzywe w tokenach. Wsparcie: szeroko dostępne.

**Uważaj:** `transition: all 0.3s ease` to typowy ślad kodu z AI. Animuje rzeczy, o których nie wiesz, i używa słabej, domyślnej krzywej. Wypisz konkretne właściwości.

```demo fonts="DM+Mono:wght@400;500|Sora:wght@600"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#10243e;color:#e9f1fa;font:500 18px/1.3 "DM Mono",monospace;padding:46px 56px;box-sizing:border-box}
h2{font:600 34px/1.1 Sora,sans-serif;margin:0 0 30px}
.w{display:grid;grid-template-columns:250px 1fr;align-items:center;height:96px;border-top:1px solid #35506f}
.s{position:relative;height:44px}.s:before{content:"";position:absolute;left:22px;right:22px;top:21px;height:2px;background:#35506f}
.s i{position:absolute;left:0;top:0;width:44px;height:44px;border-radius:50%;background:#ffcf4a;animation:p 3.2s infinite}
.w:nth-child(3) i{background:#ff8a6b}.w:nth-child(4) i{background:#7fe0c3}.w:nth-child(5) i{background:#b9a5ff}
.w:nth-child(2) i{animation-timing-function:linear}.w:nth-child(3) i{animation-timing-function:ease-in}.w:nth-child(4) i{animation-timing-function:cubic-bezier(.16,1,.3,1)}.w:nth-child(5) i{animation-timing-function:cubic-bezier(.76,0,.24,1)}
@keyframes p{0%{left:calc(30% - 22px)}35%,60%{left:calc(100% - 44px)}61%{left:0;opacity:0}70%,100%{left:calc(30% - 22px);opacity:1}}
@media(prefers-reduced-motion:reduce){.s i{animation:none;left:60%}}
</style><div class="r"><h2>Ta sama droga i czas, inny charakter</h2><div class="w">linear<div class="s"><i></i></div></div><div class="w">ease-in<div class="s"><i></i></div></div><div class="w">mocne ease-out<div class="s"><i></i></div></div><div class="w">ease-in-out<div class="s"><i></i></div></div></div>
```

```css
:root {
  --szybko: 150ms;
  --normalnie: 250ms;
  --wyjscie: cubic-bezier(.16, 1, .3, 1);   /* pojawianie i reakcje */
  --przejazd: cubic-bezier(.76, 0, .24, 1); /* ruch z miejsca na miejsce */
}
.panel { transition: transform var(--normalnie) var(--wyjscie), opacity var(--szybko) linear; }
```

**Prompt:** Uporządkuj animacje w projekcie [nazwa]. Zdefiniuj w tokenach dwa czasy (150 i 250 ms) i dwie krzywe: mocne ease-out do pojawiania się i ease-in-out do przesunięć. Zamień wszystkie transition: all na konkretne właściwości, najlepiej tylko transform i opacity. Wypisz animacje dłuższe niż 300 ms i zaproponuj, które usunąć.

**Źródła:** [NN/g, Animation Duration](https://nngroup.com/articles/animation-duration) · [Emil Kowalski, Great Animations](https://emilkowal.ski/ui/great-animations)

### Wciśnięcie przycisku (press feedback, active state)

Przycisk, który lekko się kurczy lub opada pod palcem, potwierdza kliknięcie, zanim odpowie serwer. To najtańsza animacja na stronie i jedna z najbardziej odczuwalnych, zwłaszcza na telefonie, gdzie nie ma najechania.

**Jak użyć:** `transform: scale(.97)` w stanie `:active`, około 100 ms. W stylu z twardym cieniem przesuń przycisk o wielkość cienia i cień schowaj. Wsparcie: szeroko dostępne.

**Uważaj:** Nie zmieniaj rozmiaru przez `padding` ani `width`, bo poruszy się wszystko obok. Sam efekt najechania nie wystarczy, bo na ekranie dotykowym go nie widać.

```demo fonts="Lexend:wght@500;800"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#ffe14d;color:#17130a;font:500 18px/1.35 Lexend,sans-serif;display:grid;grid-template-columns:1fr 1fr;align-items:center;justify-items:center}
.k{text-align:center}.b{display:inline-block;font-weight:800;font-size:31px;padding:26px 44px;border-radius:14px;background:#17130a;color:#fff;animation:a 2.6s ease-out infinite;margin-bottom:34px}
.t{background:#ff6b4a;color:#17130a;border:4px solid #17130a;border-radius:0;box-shadow:9px 9px 0 #17130a;animation-name:b}
p{margin:0 auto;width:300px}
@keyframes a{0%,40%{transform:none}46%,54%{transform:scale(.95)}62%,100%{transform:none}}
@keyframes b{0%,40%{transform:none;box-shadow:9px 9px 0 #17130a}46%,54%{transform:translate(9px,9px);box-shadow:0 0 0 #17130a}62%,100%{transform:none;box-shadow:9px 9px 0 #17130a}}
@media(prefers-reduced-motion:reduce){.b{animation:none}}
</style><div class="r"><div class="k"><div class="b">Zamów kuriera</div><p>Miękko: skala i krótki powrót</p></div><div class="k"><div class="b t">Biorę bilet</div><p>Twardo: przycisk wpada we własny cień</p></div></div>
```

```css
.btn { transition: transform 100ms ease-out; }
.btn:active { transform: scale(.97); }

.btn-twardy { box-shadow: 4px 4px 0 #17130a; transition: transform 100ms, box-shadow 100ms; }
.btn-twardy:active { transform: translate(4px, 4px); box-shadow: 0 0 0 #17130a; }
```

**Prompt:** Dodaj wszystkim przyciskom reakcję na wciśnięcie: scale(.97) przez 100 ms w :active. Główne CTA ma mieć twardy cień [kolor] i przy wciśnięciu wpadać w niego. Po kliknięciu wysyłania przycisk zmienia się w stan ładowania bez zmiany szerokości i blokuje drugie kliknięcie. Uwzględnij prefers-reduced-motion.

**Źródła:** [Emil Kowalski, 7 Practical Animation Tips](https://emilkowal.ski/ui/7-practical-animation-tips)

### Wejście z kaskadą (staggered entrance)

Elementy pojawiają się jeden po drugim z małym opóźnieniem, w kolejności, w jakiej mają być czytane. Jedno takie wejście po załadowaniu strony ustawia ton całości i prowadzi wzrok do przycisku.

**Jak użyć:** Opóźnienie 40 do 80 ms między elementami, przesunięcie 12 do 20 px, całość gotowa przed upływem około 600 ms. Najwyżej pięć lub sześć elementów. Kolejność licz przez zmienną albo `sibling-index()`, które jest nowo dostępne od sierpnia 2026.

**Uważaj:** Ta sama animacja przy przewijaniu każdej sekcji to jeden z najłatwiejszych do rozpoznania śladów szablonu AI. Główny nagłówek powinien być widoczny od razu, bo NN/g odradza jego animowanie.

```demo fonts="Gloock|Work+Sans:wght@400;600"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#23395b;color:#fff7ea;font:19px/1.45 "Work Sans",sans-serif;padding:60px 64px;box-sizing:border-box}
h2{font:400 62px/1 Gloock,serif;margin:0 0 34px;width:640px}
.l{display:grid;gap:12px;width:560px}.l div{display:flex;justify-content:space-between;border-bottom:1px solid #6f86a8;padding:14px 0;animation:w 5s cubic-bezier(.16,1,.3,1) infinite;animation-delay:calc(var(--i)*70ms)}.l b{font-weight:600}
.s{position:absolute;right:-130px;bottom:-120px;width:360px;height:360px;border-radius:50%;background:#ef8354;box-shadow:-90px -40px 0 -60px #f7c59f}
@keyframes w{0%,78%{opacity:1;transform:none}80%,84%{opacity:0;transform:translateY(18px)}98%,100%{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){.l div{animation:none}}
</style><div class="r"><div class="s"></div><h2>Kolacja, na którą się czeka</h2><div class="l"><div style="--i:0"><b>Żur z borowikami</b>32 zł</div><div style="--i:1"><b>Pstrąg z masłem i koprem</b>58 zł</div><div style="--i:2"><b>Kopytka z palonym masłem</b>41 zł</div><div style="--i:3"><b>Sernik z porzeczką</b>26 zł</div></div></div>
```

```css
@media (prefers-reduced-motion: no-preference) {
  .wejscie > * {
    animation: wejdz 450ms cubic-bezier(.16, 1, .3, 1) both;
    animation-delay: calc(var(--i, 0) * 60ms); /* albo (sibling-index() - 1) * 60ms */
  }
}
@keyframes wejdz { from { opacity: 0; transform: translateY(16px); } }
```

**Prompt:** Zaprojektuj jedno wejście strony po załadowaniu dla sekcji hero: [elementy w kolejności], opóźnienie 60 ms, przesunięcie 16 px, krzywa mocne ease-out, całość do 600 ms. Nagłówek widoczny od pierwszej klatki. Usuń wszystkie pozostałe animacje pojawiania się przy przewijaniu. Przy prefers-reduced-motion treść jest widoczna od razu.

**Źródła:** [Claude Cookbook, Prompting for frontend aesthetics](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics) · [NN/g, Homepage Design Principles](https://nngroup.com/articles/homepage-design-principles/) · [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features)

### Animacja pojawienia się elementu (starting-style, allow-discrete)

Element, który wskakuje do strony z `display: none`, nie miał dotąd stanu początkowego, więc przejście nie działało. `@starting-style` ten stan podaje. Dymki, okna i komunikaty mogą się dzięki temu płynnie pojawiać i znikać bez JavaScriptu.

**Jak użyć:** Ustaw stan otwarty, stan zamknięty i `@starting-style` ze stanem przed otwarciem. Do przejścia dopisz `display` i `overlay` z `allow-discrete`, żeby działało też zamykanie. Wsparcie: nowo dostępne od sierpnia 2024. Starsza przeglądarka pokaże element od razu.

**Uważaj:** Nie zaczynaj od `scale(0)`, bo element wygląda, jakby wziął się znikąd. Startuj od 0,95 i ustaw `transform-origin` przy przycisku, który go otworzył.

```demo fonts="Bricolage+Grotesque:wght@500;800"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#d8d3ff;color:#1a1440;font:500 19px/1.4 "Bricolage Grotesque",sans-serif}
.r:before{content:"";position:absolute;left:300px;top:46px;width:360px;height:640px;border-radius:46px;background:#1a1440}
.e{position:absolute;left:312px;top:58px;width:336px;height:560px;border-radius:36px;background:#f6f4ff;padding:34px 24px;box-sizing:border-box}
.e h2{font-size:29px;margin:0 0 18px;font-weight:800}.e i{display:block;height:74px;border-radius:14px;background:#e3deff;margin-bottom:12px}
.k{position:absolute;left:326px;bottom:56px;width:308px;background:#1f7a4d;color:#fff;border-radius:16px;padding:18px 20px;box-sizing:border-box;display:flex;justify-content:space-between;animation:k 4.5s cubic-bezier(.16,1,.3,1) infinite}
.k u{font-weight:800}
.o{position:absolute;left:52px;top:220px;width:200px}.o+.o{left:708px}.o b{display:block;font-size:24px;line-height:1.1;margin-bottom:6px}
@keyframes k{0%,64%{opacity:1;transform:none}70%,78%{opacity:0;transform:translateY(28px) scale(.96)}90%,100%{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){.k{animation:none}}
</style><div class="r"><div class="o"><b>Przed</b>przesunięty o 28 px, skala 0,96, niewidoczny</div><div class="o"><b>Po</b>na miejscu, z przyciskiem cofania</div><div class="e"><h2>Zadania</h2><i></i><i></i><i></i></div><div class="k">Usunięto zadanie <u>Cofnij</u></div></div>
```

```css
.dymek {
  opacity: 0; transform: translateY(8px) scale(.96);
  transition: opacity 180ms, transform 180ms cubic-bezier(.16,1,.3,1),
              display 180ms allow-discrete, overlay 180ms allow-discrete;
}
.dymek:popover-open { opacity: 1; transform: none; }
@starting-style {
  .dymek:popover-open { opacity: 0; transform: translateY(8px) scale(.96); }
}
```

**Prompt:** Dodaj płynne otwieranie i zamykanie elementu [menu, okno, komunikat] przez @starting-style i transition-behavior: allow-discrete, bez biblioteki. Otwarcie 200 ms, zamknięcie 150 ms, start ze skali 0,96 i z punktu przy przycisku. Bez wsparcia element ma się po prostu pojawić.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [Emil Kowalski, 7 Practical Animation Tips](https://emilkowal.ski/ui/7-practical-animation-tips) · [MDN, @starting-style](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@starting-style) (nieotwarte)

### Przejścia między widokami (view transitions)

Przeglądarka robi zdjęcie strony przed zmianą i po niej, a potem animuje różnicę. Gdy nadasz tej samej rzeczy nazwę w obu widokach, miniatura płynnie urośnie do dużego zdjęcia. Użytkownik widzi, skąd przyszedł.

**Jak użyć:** W aplikacji jednostronicowej owiń zmianę w `document.startViewTransition()`. W zwykłym serwisie z wieloma stronami wystarczy linia CSS. Nadaj `view-transition-name` jednemu, najwyżej dwóm elementom. Wsparcie: w obrębie jednej strony nowo dostępne od października 2025, między stronami od 8 grudnia 2026.

**Uważaj:** Nazwa musi być unikalna w danym widoku. Dwie karty z tą samą nazwą psują całe przejście. Bez wsparcia strona po prostu przechodzi normalnie.

```demo fonts="Bitter:wght@400;700"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f1ede2;color:#2a2016;font:18px/1.45 Bitter,serif}
.g{position:absolute;inset:0;padding:48px;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:220px 1fr;gap:20px}
.g div{background:#c9bfa5;border-radius:8px}.g div:nth-child(2){background:#8aa29e}.g div:nth-child(3){background:#db7f67}.g p{margin:0}.g b{display:block;font-size:22px}
.z{position:absolute;left:48px;top:48px;width:274px;height:220px;border-radius:8px;background:radial-gradient(circle at 68% 30%,#ffd98a 0 34px,transparent 35px),linear-gradient(165deg,transparent 58%,#27453f 58.3%),linear-gradient(195deg,transparent 52%,#3f6b5f 52.3%),#e9a45c;animation:z 6s cubic-bezier(.6,0,.2,1) infinite}
.o{position:absolute;left:48px;right:48px;bottom:0;height:150px;background:#f1ede2;animation:o 6s infinite;opacity:0}.o b{font-size:38px;line-height:1.1;display:block;padding-top:20px}
.t{position:absolute;inset:0;background:#f1ede2;opacity:0;animation:o 6s infinite}
@keyframes z{0%,25%{width:274px;height:220px;border-radius:8px}42%,80%{width:864px;height:390px;border-radius:0}97%,100%{width:274px;height:220px;border-radius:8px}}
@keyframes o{0%,27%{opacity:0}40%,80%{opacity:1}92%,100%{opacity:0}}
@media(prefers-reduced-motion:reduce){.z,.o,.t{animation:none}}
</style><div class="r"><div class="g"><div></div><div></div><div></div><p><b>Szlak o świcie</b>4 godziny, 11 km</p><p><b>Nad stawami</b>2 godziny, 6 km</p><p><b>Czerwone skały</b>5 godzin, 14 km</p></div><div class="t"></div><div class="z"></div><div class="o"><b>Szlak o świcie</b>Miniatura z listy urosła do nagłówka strony trasy.</div></div>
```

```css
/* między zwykłymi podstronami */
@view-transition { navigation: auto; }

.trasa-otwarta img { view-transition-name: zdjecie-trasy; }
::view-transition-group(zdjecie-trasy) {
  animation-duration: 300ms;
  animation-timing-function: cubic-bezier(.6, 0, .2, 1);
}
@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*) { animation: none; }
}
```

**Prompt:** Dodaj View Transitions między listą [nazwa] a stroną szczegółów w [framework]. Wspólny element to [zdjęcie], reszta przechodzi krótkim przenikaniem. Czas 300 ms. Nazwę view-transition-name nadaj tylko klikniętej karcie, żeby była unikalna. Bez wsparcia nawigacja ma działać normalnie, przy ograniczonym ruchu bez animacji.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [Chrome, What's new in web UI](https://developer.chrome.com/blog/new-in-web-ui-io26)

### Animacja sterowana przewijaniem (scroll-driven animations)

Postęp animacji zależy od miejsca na stronie, a nie od zegara. Pasek postępu artykułu, zmieniający się nagłówek czy obraz, który rośnie wraz z przewijaniem, robisz samym CSS. Liczy to przeglądarka, więc ruch nie przycina tak jak przy skryptach.

**Jak użyć:** `animation-timeline: scroll()` śledzi całą stronę, a `view()` moment, w którym element wchodzi w kadr. Zakres ustaw przez `animation-range`. Animuj tylko `transform`, `opacity` i `clip-path`. Wsparcie: nowo dostępne od października 2026, więc zawsze w bloku `@supports`.

**Uważaj:** Nie przejmuj przewijania od użytkownika. Strona ma jechać tak szybko, jak chce palec, a treść musi być czytelna także bez animacji.

```demo fonts="Literata:wght@400;700"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fbfaf6;color:#20242b;font:21px/1.6 Literata,serif}
.p{position:absolute;left:0;top:0;height:12px;width:100%;background:#d7263d;transform-origin:0 0;transform:scaleX(.35);animation:p 9s linear infinite;z-index:2}
.t{padding:60px 190px;animation:t 9s linear infinite}.t h2{font-size:46px;line-height:1.1;margin:0 0 18px}.t p{margin:0 0 20px}
.f{height:240px;margin:0 -90px 24px;background:linear-gradient(#f4b942 0 40%,#e2711d 40% 60%,#1b3a4b 60%);animation:f 9s linear infinite}
@keyframes p{0%{transform:scaleX(.12)}50%{transform:scaleX(.9)}100%{transform:scaleX(.12)}}
@keyframes t{0%,100%{transform:none}50%{transform:translateY(-330px)}}
@keyframes f{0%,100%{clip-path:inset(0 90px round 20px)}50%{clip-path:inset(0)}}
@media(prefers-reduced-motion:reduce){.p,.t,.f{animation:none}}
</style><div class="r"><div class="p"></div><div class="t"><h2>Dlaczego latarnie gasną o drugiej</h2><p>Pasek u góry pokazuje, ile artykułu masz za sobą, a zdjęcie poszerza się, gdy wjeżdża w kadr.</p><div class="f"></div><p>Miasto oszczędza prąd, ale mieszkańcy wracający z nocnej zmiany idą po ciemku. Rozmawialiśmy z tymi, którzy znają tę godzinę najlepiej.</p><p>Najciemniej jest przy pętli autobusowej, gdzie ostatni kurs kończy się za kwadrans druga.</p></div></div>
```

```css
@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .postep { transform-origin: 0 0; animation: rosnij linear; animation-timeline: scroll(root); }
    .zdjecie { animation: otworz linear both; animation-timeline: view(); animation-range: entry 0% cover 40%; }
  }
}
@keyframes rosnij { from { transform: scaleX(0); } }
@keyframes otworz { from { clip-path: inset(0 12% round 20px); } }
```

**Prompt:** Dodaj w CSS animację sterowaną przewijaniem dla [pasek postępu, zdjęcie w sekcji]: animation-timeline view(), zakres od wejścia w kadr do 40% wysokości, tylko transform i clip-path. Całość w @supports i w prefers-reduced-motion: no-preference. Bez wsparcia element ma od razu wyglądać jak w stanie końcowym. Nie zmieniaj prędkości ani kierunku przewijania.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [MDN, CSS scroll-driven animations](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations) (nieotwarte)

### Sprężyna w CSS (linear easing, spring)

Funkcja `linear()` przyjmuje listę punktów i rysuje z nich dowolną krzywą, także taką, która przelatuje poza cel i wraca. Tak robi się naturalną sprężynę bez biblioteki. Ruch wygląda jak rzecz z masą, a nie jak suwak.

**Jak użyć:** Punkty wygeneruj w narzędziu albo poproś o nie AI, zapisz jako token i używaj oszczędnie: przełącznik, dodanie do koszyka, nagroda. Krzywa z przykładu przelatuje poza cel o około 16%, czyli wyraźnie. W spokojniejszym interfejsie celuj w 5 do 10%. Wsparcie: szeroko dostępne od czerwca 2026.

**Uważaj:** Mocne odbijanie wszystkiego wygląda infantylnie i jest wymieniane wśród śladów kodu z AI. W narzędziach do pracy wybierz zwykłe hamowanie.

```demo fonts="Baloo+2:wght@500;800"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#7ed3c1;color:#0d3b33;font:500 21px/1.3 "Baloo 2",sans-serif;display:grid;grid-template-columns:1fr 1fr;align-items:center;justify-items:center}
.p{width:250px;height:130px;border-radius:70px;background:#0d3b33;padding:12px;box-sizing:border-box;margin:0 auto 26px}.p i{display:block;width:106px;height:106px;border-radius:50%;background:#fff3c9;transform:translateX(120px);animation:p 3.6s infinite}
.k{text-align:center}.k b{display:block;font-size:29px;font-weight:800}
.k:nth-child(1) i{animation-timing-function:ease-out}
.k:nth-child(2) i{background:#ff7f50;animation-timing-function:linear(0,.009,.035 2.1%,.141,.281 6.7%,.723 12.9%,.938 16.7%,1.017,1.077,1.121,1.149 24.3%,1.159,1.163,1.161,1.154 29.9%,1.129 32.8%,1.051 39.6%,1.017 43.1%,.991,.977 51%,.974 53.8%,.975 57.1%,.997 69.8%,1.003 76.9%,1.004 83.8%,1)}
@keyframes p{0%,30%{transform:translateX(120px)}55%,72%{transform:none}97%,100%{transform:translateX(120px)}}
@media(prefers-reduced-motion:reduce){.p i{animation:none}}
</style><div class="r"><div class="k"><div class="p"><i></i></div><b>Zwykłe hamowanie</b>Spokojne, do narzędzi</div><div class="k"><div class="p"><i></i></div><b>Sprężyna z linear()</b>Przelatuje i wraca, do zabawy</div></div>
```

```css
:root {
  --sprezyna: linear(0, .009, .035 2.1%, .141, .281 6.7%, .723 12.9%, .938 16.7%,
    1.017, 1.077, 1.121, 1.149 24.3%, 1.163, 1.154 29.9%, 1.051 39.6%,
    .991, .974 53.8%, .997 69.8%, 1.004 83.8%, 1);
}
.przelacznik i { transition: transform 500ms var(--sprezyna); }
.przelacznik:has(:checked) i { transform: translateX(24px); }
```

**Prompt:** Przygotuj token krzywej sprężynowej jako linear() z przeskokiem około [8]% i czasem [450] ms. Użyj go tylko w [przełącznik, dodanie do ulubionych]. Reszta interfejsu zostaje przy zwykłym ease-out. Przy prefers-reduced-motion stan ma się zmieniać bez ruchu.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features) · [Chrome, What's new in web UI](https://developer.chrome.com/blog/new-in-web-ui-io26) · [Impeccable, anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Płynący pas (marquee, logo belt)

Pas powtarza ten sam rząd elementów i przesuwa go bez końca. Pokazuje dużo znaków klientów na małej wysokości albo działa jako głośny przerywnik między sekcjami. Evil Martians widzieli taki pas z logo na około połowie badanych stron narzędzi dla firm.

**Jak użyć:** Wstaw treść dwa razy i przesuń całość o połowę szerokości, wtedy pętla nie ma szwu. Pełny obieg 20 do 40 sekund. Zatrzymuj pas po najechaniu i fokusie, a kopię ukryj przed czytnikami przez `aria-hidden`. Wsparcie: szeroko dostępne.

**Uważaj:** Ruch trwający dłużej niż pięć sekund potrzebuje możliwości zatrzymania. Przy sześciu logo lepszy jest nieruchomy rząd, bo pas udaje, że jest ich więcej.

```demo fonts="Rubik+Mono+One|Rubik:wght@400;600"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;color:#111;font:20px/1.45 Rubik,sans-serif}
.p{display:flex;width:max-content;font:400 66px/1 "Rubik Mono One",sans-serif;padding:26px 0;background:#e6ff3f;animation:m 24s linear infinite}.p span{padding-right:44px;white-space:nowrap}
.p.d{background:#f23c8c;color:#fff;animation-direction:reverse;transform:translateX(-20%)}
.k{transform:rotate(-4deg) translate(-20px,70px);width:1040px}
.t{position:absolute;left:60px;bottom:48px;width:520px}.t b{display:block;font-size:34px;line-height:1.1;margin-bottom:8px}
@keyframes m{to{transform:translateX(-50%)}}
@media(prefers-reduced-motion:reduce){.p{animation:none}}
</style><div class="r"><div class="k"><div class="p"><span>Winyle</span><span>Kasety</span><span>Kawa</span><span>Winyle</span><span>Kasety</span><span>Kawa</span></div><div class="p d"><span>Sobota od 10</span><span>Sobota od 10</span><span>Sobota od 10</span><span>Sobota od 10</span></div></div><div class="t"><b>Giełda płyt na dziedzińcu</b>Czterdziestu wystawców, dwa gramofony do odsłuchu i kolejka po drożdżówki.</div></div>
```

```css
.pas { overflow: clip; }
.pas > div { display: flex; width: max-content; animation: pas 30s linear infinite; }
.pas:hover > div, .pas:focus-within > div { animation-play-state: paused; }
@keyframes pas { to { transform: translateX(-50%); } } /* treść wstawiona 2 razy */
@media (prefers-reduced-motion: reduce) {
  .pas { overflow-x: auto; }
  .pas > div { animation: none; }
}
```

**Prompt:** Zrób pas [logo klientów, hasło] w czystym CSS: treść powtórzona dwa razy, druga kopia z aria-hidden, obieg 30 s, zatrzymanie po najechaniu i fokusie oraz widoczny przycisk pauzy. Logo w jednym kolorze i o wyrównanej wysokości optycznej. Przy ograniczonym ruchu pas ma się dać przewijać ręcznie.

**Źródła:** [Evil Martians, We studied 100 dev tool landing pages](https://evilmartians.com/chronicles/we-studied-100-devtool-landing-pages-here-is-what-actually-works-in-2025) · [NN/g, Homepage Design Principles](https://nngroup.com/articles/homepage-design-principles/)

### Odsłanianie kształtem (clip-path reveal, mask)

`clip-path` wycina z elementu widoczny kształt, a zmianę tego kształtu można animować. Zdjęcie odsłania się jak kurtyna albo rosnące koło, a miejsce w układzie jest zajęte od początku, więc nic nie skacze. Maska robi to samo z miękką krawędzią.

**Jak użyć:** `inset()` do kurtyny, `circle()` do odsłaniania z punktu, `polygon()` do skosów. Kształt początkowy i końcowy musi być tego samego typu i mieć tyle samo punktów. Czas 400 do 700 ms, bo to ruch dużej powierzchni i jednorazowy moment. Wsparcie: `clip-path` szeroko dostępne od lipca 2023, maski od czerwca 2026.

**Uważaj:** Ucięty obszar nie reaguje na kliknięcia i ucina też obrys fokusu. Nie zostawiaj wycięcia na elementach interaktywnych po zakończeniu animacji.

```demo fonts="Syne:wght@600;800"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f4d9c6;color:#2b1210;font:600 19px/1.4 Syne,sans-serif}
.d,.n{position:absolute;inset:0;padding:60px 64px;box-sizing:border-box}
h2{font-size:66px;line-height:.98;margin:0 0 20px;font-weight:800;width:800px}p{margin:0;width:380px}
.d:after,.n:after{content:"";position:absolute;right:90px;bottom:70px;width:210px;height:210px;border-radius:50%;background:#e4572e}
.n{background:#1c1b3a;color:#f0e6ff;clip-path:circle(210px at 760px 420px);animation:c 7s cubic-bezier(.7,0,.2,1) infinite}
.n:after{background:#f6e27f;box-shadow:inset -46px 10px 0 #1c1b3a;}
@keyframes c{0%,20%{clip-path:circle(210px at 760px 420px)}45%,70%{clip-path:circle(1000px at 760px 420px)}95%,100%{clip-path:circle(210px at 760px 420px)}}
@media(prefers-reduced-motion:reduce){.n{animation:none}}
</style><div class="r"><div class="d"><h2>Obserwatorium na dachu</h2><p>W dzień oglądamy plamy na Słońcu przez filtr.</p></div><div class="n"><h2>Obserwatorium na dachu</h2><p>W nocy czekamy, aż chmury odsłonią Saturna.</p></div></div>
```

```css
.zdjecie { animation: kurtyna 600ms cubic-bezier(.7, 0, .2, 1) both; }
@keyframes kurtyna {
  from { clip-path: inset(0 100% 0 0); }
  to   { clip-path: inset(0); }
}
.zanika { mask-image: linear-gradient(to right, transparent, black 8% 92%, transparent); }
@media (prefers-reduced-motion: reduce) { .zdjecie { animation: none; } }
```

**Prompt:** Odsłoń [zdjęcie w hero, zmianę motywu] przez clip-path: [kurtyna od lewej, rosnące koło z miejsca przycisku], 600 ms, raz po załadowaniu. Miejsce na element ma być zarezerwowane od początku, bez przesuwania układu. Po animacji usuń wycięcie, żeby nie obcinało fokusu. Przy ograniczonym ruchu pokaż od razu stan końcowy.

**Źródła:** [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features)

### Najechanie na kartę (card hover)

Reakcja karty na kursor mówi, że da się ją kliknąć i co się wtedy pokaże. Najlepiej działa zmiana jednej rzeczy związanej z treścią: zdjęcie lekko się przybliża, pojawia się cena, zmienia się kolor pola.

**Jak użyć:** Wybierz jeden efekt i trwanie 150 do 250 ms. Zdjęcie powiększaj o 3 do 5% wewnątrz kadru. Regułę zamknij w `@media (hover: hover)`, żeby na telefonie stan nie zostawał po dotknięciu. Ten sam efekt daj na `:focus-visible`. Wsparcie: szeroko dostępne.

**Uważaj:** Podnoszenie każdej karty o 4 px z rozmytym cieniem to domyślny odruch AI. Jeśli karta nie jest klikalna, nie powinna reagować wcale.

```demo fonts="Outfit:wght@400;600;800"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#eef0ea;color:#1c221c;font:18px/1.4 Outfit,sans-serif;padding:52px;box-sizing:border-box;display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.k{display:flex;flex-direction:column}.f{height:330px;overflow:hidden;margin-bottom:16px;position:relative}.f i{position:absolute;inset:0}
.k:nth-child(1) i{background:radial-gradient(ellipse 80px 130px at 50% 56%,#f2ede0 98%,transparent),#b65f3a}
.k:nth-child(2) i{background:radial-gradient(ellipse 110px 60px at 50% 66%,#dfe9ec 98%,transparent),radial-gradient(ellipse 40px 90px at 50% 40%,#dfe9ec 98%,transparent),#2f5d73;animation:z 4s ease-out infinite}
.k:nth-child(3) i{background:radial-gradient(circle 95px at 50% 56%,#2d2a26 98%,transparent),#d8b54a}
b{font-size:24px;font-weight:600}.c{position:absolute;left:0;right:0;bottom:0;background:#1c221c;color:#fff;padding:14px 18px;font-weight:600;animation:c 4s cubic-bezier(.16,1,.3,1) infinite}
.u{position:absolute;left:560px;top:300px;width:34px;filter:drop-shadow(0 2px 3px #0006);animation:u 4s ease-in-out infinite}
@keyframes z{0%,55%{transform:scale(1.06)}65%,85%{transform:none}95%,100%{transform:scale(1.06)}}
@keyframes c{0%,55%{transform:none}65%,85%{transform:translateY(100%)}95%,100%{transform:none}}
@keyframes u{0%,55%{transform:none}65%,85%{transform:translate(60px,240px)}95%,100%{transform:none}}
@media(prefers-reduced-motion:reduce){.f i,.c,.u{animation:none}}
</style><div class="r"><div class="k"><div class="f"><i></i></div><b>Wazon Glina</b>Toczony ręcznie</div><div class="k"><div class="f"><i></i><div class="c">289 zł, zostały 3 sztuki</div></div><b>Karafka Zatoka</b>Szkło dmuchane</div><div class="k"><div class="f"><i></i></div><b>Misa Wulkan</b>Czarna kamionka</div><svg class="u" viewBox="0 0 20 28"><path d="M1 1v21l5-5 4 10 4-2-4-9h8z" fill="#fff" stroke="#111" stroke-width="1.6"/></svg></div>
```

```css
.karta .kadr { overflow: clip; }
.karta img { transition: transform 250ms ease-out; }
.karta .cena { transform: translateY(100%); transition: transform 200ms cubic-bezier(.16,1,.3,1); }
@media (hover: hover) {
  .karta:hover img { transform: scale(1.04); }
  .karta:hover .cena { transform: none; }
}
.karta:focus-visible .cena { transform: none; }
@media (hover: none) { .karta .cena { transform: none; } }
```

**Prompt:** Zaprojektuj reakcję karty [produkt, projekt, wpis] na najechanie: jeden efekt związany z treścią, [przybliżenie zdjęcia o 4% i wysunięcie ceny]. Bez unoszenia i rozmytego cienia. Reguły w @media (hover: hover), ten sam efekt przy fokusie z klawiatury, a na ekranach dotykowych dodatkowa informacja widoczna na stałe.

**Źródła:** [NN/g, Animation Duration](https://nngroup.com/articles/animation-duration) · [Emil Kowalski, Great Animations](https://emilkowal.ski/ui/great-animations)

### Ruch tekstu (kinetic typography, text reveal)

Słowa wjeżdżają zza krawędzi, zmieniają się w miejscu albo rosną w grubość. Tekst w ruchu przyciąga wzrok mocniej niż obraz, dlatego nadaje się na jedno zdanie, które ma zostać w głowie.

**Jak użyć:** Animuj całe wyrazy lub wiersze, a nie pojedyncze litery. Podmieniane słowo pokaż na co najmniej dwie sekundy, w stałej szerokości. Pełne zdanie musi być w HTML, żeby czytnik i wyszukiwarka je widziały. Animowanie grubości wymaga fontu zmiennego. Wsparcie: podstawowe techniki szeroko dostępne.

**Uważaj:** Efekt pisania na maszynie spowalnia czytanie i jest mocno zużyty. NN/g odradza animowanie głównego nagłówka, więc ruch zostaw jednemu słowu, a sens zdania w części nieruchomej.

```demo fonts="Archivo:wdth,wght@62..125,100..900"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#00563f;color:#f7f3df;font:500 21px/1.4 Archivo,sans-serif;padding:64px;box-sizing:border-box}
h2{font:900 104px/1 Archivo,sans-serif;font-stretch:80%;letter-spacing:-.02em;margin:0 0 34px}
.o{display:block;height:114px;overflow:hidden}.o span{display:block;color:#ff9ec7;animation:s 9s cubic-bezier(.7,0,.2,1) infinite}.o i{display:block;height:114px;line-height:114px;font-style:normal}
p{margin:0;width:470px}
@keyframes s{0%,24%{transform:none}33%,57%{transform:translateY(-114px)}66%,90%{transform:translateY(-228px)}100%{transform:translateY(-342px)}}
@media(prefers-reduced-motion:reduce){.o span{animation:none}}
</style><div class="r"><h2>Szyjemy namioty na<span class="o"><span><i>śnieg</i><i>pustynię</i><i>wesele</i><i>śnieg</i></span></span></h2><p>Każde słowo stoi ponad dwie sekundy, a zdanie ma sens także wtedy, gdy ruch jest wyłączony.</p></div>
```

```css
.slowo { display: inline-block; height: 1.1em; overflow: clip; vertical-align: bottom; }
.slowo > span { display: block; animation: zmiana 9s cubic-bezier(.7,0,.2,1) infinite; }
.slowo i { display: block; height: 1.1em; font-style: normal; }
/* ostatnie słowo powtarza pierwsze, żeby pętla nie miała szwu */
@keyframes zmiana {
  0%, 24% { transform: none; }
  33%, 57% { transform: translateY(-1.1em); }
  66%, 90% { transform: translateY(-2.2em); }
  100% { transform: translateY(-3.3em); }
}
@media (prefers-reduced-motion: reduce) { .slowo > span { animation: none; } }
```

**Prompt:** W nagłówku [zdanie] podmieniaj w miejscu jedno słowo na [lista 3 słów], każde widoczne ponad 2 sekundy, bez zmiany szerokości i bez efektu pisania na maszynie. Dla czytników ekranu podaj jedno pełne zdanie, a animowaną część ukryj przez aria-hidden. Dodaj możliwość zatrzymania i wersję nieruchomą dla ograniczonego ruchu.

**Źródła:** [NN/g, Homepage Design Principles](https://nngroup.com/articles/homepage-design-principles/) · [Webflow, 8 web design trends to watch in 2026](https://webflow.com/blog/web-design-trends-2026)

### Kiedy nie animować (reduced motion, animation restraint)

Animacja kosztuje czas użytkownika za każdym razem, gdy ją widzi. To, co zachwyca przy pierwszej wizycie, przy setnym użyciu jest przeszkodą. Część osób źle znosi ruch na ekranie i ustawia w systemie jego ograniczenie.

**Jak użyć:** Zadaj trzy pytania. Czy ruch mówi coś, czego nie widać bez niego? Jak często użytkownik go zobaczy? Czy może go przerwać? Nie animuj akcji z klawiatury i rzeczy powtarzanych wiele razy dziennie. Przy ograniczonym ruchu zostaw zmianę koloru lub przenikanie, a usuń przesuwanie. Wsparcie `prefers-reduced-motion`: szeroko dostępne od lipca 2022.

**Uważaj:** Animowanie szerokości, wysokości i marginesów zmusza przeglądarkę do przeliczania układu i szarpie na słabszych telefonach. Zostań przy `transform` i `opacity`.

```demo fonts="Atkinson+Hyperlegible+Next:wght@400;600;800"
<style>
.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;color:#1a1a1a;font:18px/1.4 "Atkinson Hyperlegible Next",sans-serif;display:grid;grid-template-columns:1fr 1fr}
.h{padding:48px 44px;background:#ffd9d2}.h+.h{background:#d6ecd9}h2{font-size:32px;line-height:1.1;margin:0 0 26px;font-weight:800}
.k{background:#fff;border-radius:12px;padding:18px 20px;margin-bottom:14px;display:flex;justify-content:space-between;align-items:center}.k b{font-size:20px}
.a .k{animation:x 2.4s ease-in-out infinite}.a .k:nth-child(3){animation-delay:-.6s}.a .k:nth-child(4){animation-delay:-1.2s}.a .k:nth-child(5){animation-delay:-1.8s}
.s{width:26px;height:26px;border-radius:50%;border:2px solid #1a1a1a;box-sizing:border-box}.b .k:nth-child(3) .s{border:0;background:#1d7a3e;animation:o 4s infinite}
.b .k:nth-child(3){animation:t 4s infinite}
p{margin:22px 0 0}
@keyframes x{0%,100%{transform:none}50%{transform:translateY(-9px) rotate(-1.2deg)}}
@keyframes o{0%,70%,82%,100%{opacity:1}75%{opacity:.2}}@keyframes t{0%,70%,85%,100%{background:#fff}76%{background:#bfe6c8}}
@media(prefers-reduced-motion:reduce){.k,.s{animation:none!important}}
</style><div class="r"><div class="h a"><h2>Wszystko się rusza</h2><div class="k"><b>Zadzwonić do hurtowni</b><span class="s"></span></div><div class="k"><b>Wysłać fakturę</b><span class="s"></span></div><div class="k"><b>Odebrać paczkę</b><span class="s"></span></div><div class="k"><b>Kupić bilety</b><span class="s"></span></div><p>Nie wiadomo, gdzie patrzeć i co się zmieniło.</p></div><div class="h b"><h2>Rusza się to, co kliknąłeś</h2><div class="k"><b>Zadzwonić do hurtowni</b><span class="s"></span></div><div class="k"><b>Wysłać fakturę</b><span class="s"></span></div><div class="k"><b>Odebrać paczkę</b><span class="s"></span></div><div class="k"><b>Kupić bilety</b><span class="s"></span></div><p>Jedna krótka zmiana potwierdza jedną akcję.</p></div></div>
```

```css
/* najpierw wersja bez ruchu, ruch jako dodatek */
.panel { transition: opacity 150ms; }
@media (prefers-reduced-motion: no-preference) {
  .panel { transition: opacity 150ms, transform 250ms cubic-bezier(.16, 1, .3, 1); }
  .panel[data-zamkniety] { transform: translateY(12px); }
}
```

**Prompt:** Zrób przegląd ruchu na stronie [adres lub pliki]. Dla każdej animacji podaj: co wyjaśnia, jak często użytkownik ją widzi, ile trwa, jakie właściwości zmienia i co robi przy prefers-reduced-motion. Usuń te, które nic nie wyjaśniają, oraz wszystkie animacje akcji z klawiatury. Zostaw najwyżej jeden pokazowy moment. Resztę oprzyj na transform i opacity.

**Źródła:** [Emil Kowalski, Great Animations](https://emilkowal.ski/ui/great-animations) · [NN/g, Animation Duration](https://nngroup.com/articles/animation-duration) · [web-features, dane o wsparciu przeglądarek](https://www.npmjs.com/package/web-features)

## Filmy i wykłady

- [The best new CSS of 2026](https://www.youtube.com/watch?v=4tChe14slMs) | Kevin Powell | przegląd nowości CSS z 2026 roku
- [Use new CSS without breaking anything](https://www.youtube.com/watch?v=kKJvsLV1mkw) | Kevin Powell | jak bezpiecznie używać nowych funkcji
- [How to make AI-built websites actually look good](https://www.youtube.com/watch?v=QgX6vq4cYV8) | Kevin Powell | poprawianie wyglądu stron zrobionych z AI
- [A responsive card with no media queries](https://www.youtube.com/watch?v=HvJV6b8Cr0w) | Kevin Powell | karta dopasowująca się bez breakpointów
- [No more clamp() magic numbers](https://www.youtube.com/watch?v=bLB90QwRki4) | Kevin Powell | prostsze płynne rozmiary
- [Flexbox or grid - How to decide?](https://www.youtube.com/watch?v=3elGSZSWTbM) | Kevin Powell | wybór między flexem a gridem
- [Learn CSS Grid the easy way](https://www.youtube.com/watch?v=rg7Fvvl3taU) | Kevin Powell | podstawy siatki
- [Breakpoint-Free CSS Grid Layouts](https://www.youtube.com/watch?v=bj0Z_GncIwY) | Kevin Powell | siatki bez breakpointów
- [Build smarter color systems with relative colors](https://www.youtube.com/watch?v=vGfTyHPWZLE) | Kevin Powell | odcienie liczone z jednego koloru
- [CSS animations to bring your site to life](https://www.youtube.com/watch?v=ZSNiSdB8Ens) | Kevin Powell | animacje w czystym CSS
- [Recreating GTA6's awesome scroll effect](https://www.youtube.com/watch?v=Fi1MvM7whzg) | Kevin Powell | efekt sterowany przewijaniem krok po kroku
- [The Easy Way to Do Web Animations](https://www.youtube.com/watch?v=hZh-CiPt91w) | Sajid | wprowadzenie do animacji na stronach
- [5 CSS Tips & Tricks for better Responsive Web Design](https://www.youtube.com/watch?v=2IV08sP9m3U) | Coding2GO | krótkie wskazówki do układów responsywnych
- [10 CSS Pro Tips - Code this, NOT that!](https://www.youtube.com/watch?v=Qhaz36TZG5Y) | Fireship | szybki przegląd lepszych nawyków

## Czytaj dalej

- [What's new in web UI](https://developer.chrome.com/blog/new-in-web-ui-io26) | Chrome for Developers | nowości interfejsowe z 2026 roku razem ze wsparciem
- [Baseline 2026](https://web.dev/baseline/2026.md.txt) | web.dev | lista funkcji, które w tym roku działają już wszędzie
- [Color themes with Baseline CSS features](https://web.dev/articles/baseline-in-action-color-theme) | web.dev | motyw kolorystyczny z jednego koloru bazowego
- [Great Animations](https://emilkowal.ski/ui/great-animations) | Emil Kowalski | zasady dobrego ruchu w interfejsie
- [7 Practical Animation Tips](https://emilkowal.ski/ui/7-practical-animation-tips) | Emil Kowalski | siedem poprawek do zrobienia od razu
- [Animation Duration](https://nngroup.com/articles/animation-duration) | NN/g | ile powinny trwać animacje
- [Smart layout patterns with modern CSS](https://kevinpowell.co/talks/smart-layout-patterns) (nieotwarte) | Kevin Powell | materiały z wykładu o układach
