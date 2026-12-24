# Style wizualne: klasyka i druk

Dwadzieścia stylów, które wyrosły z plakatu, książki, gazety i rzemiosła. Każdy ma żywe demo pierwszego ekranu, listę cech i prompt z konkretnymi wartościami. Traktuj styl jak zestaw ograniczeń: wybierz jeden, zapisz jego reguły w DESIGN.md i trzymaj się ich do stopki. Strona wygląda jak szablon najczęściej wtedy, gdy miesza po trochu z kilku stylów i żadnego nie doprowadza do końca.

## Porządek i siatka

Te style budują wrażenie rzeczowości: układ i typografia robią całą robotę, a ozdoby są zbędne.

### Styl szwajcarski (Swiss style, International Typographic Style)

Powstał w Szwajcarii w połowie XX wieku, głównie w Zurychu i Bazylei. Projektanci tacy jak Josef Müller-Brockmann uznali, że projekt ma przekazywać informację, a nie osobowość autora. Stąd siatka kolumn, bezszeryfowy krój, tekst wyrównany do lewej i mocny kontrast wielkości. Działa, bo oko od razu widzi, co jest najważniejsze i gdzie szukać reszty.

**Jak użyć:** Ustaw siatkę 12 kolumn i trzymaj wszystko przy tych samych krawędziach. Weź jeden krój w dwóch grubościach, nagłówek 6 do 8 razy większy od tekstu, interlinia nagłówka 0,9 do 1. Kolory: biel, czerń i jedna pełna barwa. Zostaw duże puste pole po jednej stronie, bo asymetria jest tu ważniejsza niż wypełnienie.

**Przykłady:** Pasuje do instytucji kultury, architektury, transportu, konferencji i narzędzi. Słabiej do marek, które mają być czułe, zabawne albo domowe.

**Uważaj:** Samo „białe tło i Helvetica” to jeszcze nie styl szwajcarski. Bez wyraźnej siatki i odważnej skali wychodzi pusty szablon.

```demo fonts="Archivo:wdth,wght@100,400;100,600;100,800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;color:#0a0a0a;font:400 16px/1.4 Archivo,sans-serif}.n{position:absolute;left:40px;right:40px;top:26px;display:grid;grid-template-columns:repeat(4,1fr);border-top:4px solid #0a0a0a;padding-top:10px;font-weight:600}h1{position:absolute;left:36px;top:92px;margin:0;font:800 142px/.86 Archivo;letter-spacing:-.05em}.s{position:absolute;right:0;top:92px;width:373px;height:508px;background:#e3001b;overflow:hidden}.s i{position:absolute;border:26px solid #fff;border-radius:50%}.t{position:absolute;left:40px;bottom:40px;width:250px;margin:0}.b{position:absolute;left:310px;bottom:40px;background:#0a0a0a;color:#fff;padding:15px 20px;font-weight:600}</style><div class="r"><div class="n"><span>Kolej Miejska</span><span>Rozkład</span><span>Bilety</span><span>Mapa sieci</span></div><div class="s"><i style="width:520px;height:520px;left:60px;top:60px"></i><i style="width:380px;height:380px;left:130px;top:130px"></i><i style="width:240px;height:240px;left:200px;top:200px"></i><i style="width:100px;height:100px;left:270px;top:270px;background:#fff"></i></div><h1>Co<br>osiem<br>minut</h1><p class="t">Nowa linia łączy dworzec, rynek i politechnikę. Pierwszy kurs o 4:52.</p><span class="b">Sprawdź swój przystanek</span></div>
```

**Prompt:** Zaprojektuj pierwszy ekran strony [firma/temat] w stylu Swiss International Typographic Style. Siatka 12 kolumn, wszystko wyrównane do lewej, gruba linia 4 px u góry. Jeden krój: Archivo 800 w nagłówku (clamp 64 do 150 px, line-height 0.88, letter-spacing -0.05em) i Archivo 400/600 w tekście 16 px. Kolory tylko #FFFFFF, #0A0A0A i #E3001B jako jedno duże pole po prawej z geometryczną grafiką wynikającą z tematu. Bez cieni, zaokrągleń, gradientów i kart. CTA: czarny prostokąt z tekstem [akcja].

**Źródła:** [Untitled UI, UI design books](https://www.untitledui.com/blog/ui-design-books) · [Wikipedia, International Typographic Style](https://en.wikipedia.org/wiki/International_Typographic_Style) (nieotwarte)

### Minimalizm z dużą bielą (minimalism, generous whitespace)

Minimalizm w sieci nie polega na małej liczbie elementów, tylko na tym, że każdy pozostawiony ma powód. Pusta przestrzeń kieruje wzrok na jeden obiekt i podnosi jego odczuwaną wartość. Badanie zespołu YouTube UX pokazało, że wysoka złożoność wizualna obniża ocenę urody strony, nawet gdy układ jest znajomy.

**Jak użyć:** Jeden obiekt, jedno zdanie i jedna akcja na ekran. Odstępy między sekcjami 120 do 200 px na komputerze. Tekst 17 do 18 px w kolumnie do 60 znaków, dwa odcienie szarości i jeden akcent. Obiekt musi być naprawdę dobry: zdjęcie produktu, render albo zrzut.

**Przykłady:** Strony produktów Apple stawiają pojedynczy przedmiot na pustym tle. Styl pasuje do sprzętu, kosmetyków, architektury i portfolio z mocnymi pracami. Nie pasuje, gdy masz dużo ofert do porównania albo brak dobrych zdjęć.

**Uważaj:** Mała szara czcionka na bieli jest nieczytelna, a nie elegancka. Trzymaj kontrast co najmniej 4,5:1.

```demo fonts="Figtree:wght@400;500;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fafafa;color:#1b1c1e;font:400 17px/1.5 Figtree,sans-serif}.n{display:flex;gap:34px;padding:30px 48px;align-items:center}.n b{margin-right:auto;font-weight:600;font-size:19px}.o{position:absolute;left:350px;top:96px;width:260px;height:350px}.c{position:absolute;left:48px;bottom:44px;width:360px}h1{margin:0 0 6px;font:500 34px/1.1 Figtree;letter-spacing:-.025em}p{margin:0;color:#5c5f64}.a{position:absolute;right:48px;bottom:44px;text-align:right}.a u{text-underline-offset:6px;text-decoration-thickness:1px;font-weight:500}</style><div class="r"><div class="n"><b>Lume</b><span>Lampy</span><span>Pracownia</span><span>Koszyk (0)</span></div><svg class="o" viewBox="0 0 260 350"><defs><linearGradient id="mina" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#f1efea"/><stop offset="1" stop-color="#cfccc5"/></linearGradient><radialGradient id="minb"><stop offset="0" stop-color="#0003"/><stop offset="1" stop-color="#0000"/></radialGradient></defs><ellipse cx="136" cy="332" rx="120" ry="14" fill="url(#minb)"/><rect x="124" y="170" width="12" height="150" fill="#c9c6bf"/><path d="M70 320h120v8q0 4-6 4H76q-6 0-6-4z" fill="#d9d6cf"/><path d="M20 180Q20 40 130 40T240 180Z" fill="url(#mina)"/><ellipse cx="130" cy="180" rx="110" ry="17" fill="#ffe9bd"/></svg><div class="c"><h1>Lampa Kopuła</h1><p>Dmuchane szkło, ściemniacz w podstawie, światło 2700 K.</p></div><div class="a"><p>890 zł</p><u>Dodaj do koszyka</u></div></div>
```

**Prompt:** Zrób minimalistyczny pierwszy ekran dla [produkt]. Tło #FAFAFA, tekst #1B1C1E, drugi poziom #5C5F64. Produkt [zdjęcie] na środku, zajmuje 55% wysokości ekranu. Nazwa i jedno zdanie w lewym dolnym rogu, cena i CTA w prawym dolnym. Krój Figtree: nazwa 34 px 500, tekst 17 px. Żadnych kart, ikon, cieni pod blokami ani drugiego przycisku. Odstęp między sekcjami 160 px. Zanim dodasz jakikolwiek element, uzasadnij, po co jest.

**Źródła:** [Google Research, Users love simple and familiar designs](https://research.google/blog/users-love-simple-and-familiar-designs-why-websites-need-to-make-a-great-first-impression/) · [Impeccable, anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Rysunek techniczny (blueprint, technical drawing)

Światłokopia, czyli biały rysunek na niebieskim papierze, przez dziesięciolecia była sposobem powielania dokumentacji. Strona w tym stylu mówi: to zostało policzone. Linie wymiarowe, przekroje i tabliczka rysunkowa zamieniają opis cech w dowód.

**Jak użyć:** Zacznij od jednego prawdziwego obiektu z prawdziwymi wymiarami. Tło niebieskie albo chłodny papier, linie 1 i 2 px, opisy krojem technicznym o wielkości co najmniej 14 px. Kropkowana lub kratkowana siatka co 20 do 24 px. Wymiary muszą się zgadzać, bo to one budują zaufanie.

**Przykłady:** Kierunek „Szyb” korzysta z tego języka: zrzut strony z liniami wymiarowymi i zmierzonym czasem ładowania. Styl pasuje do inżynierii, budownictwa, sprzętu i usług, które mogą pokazać pomiary. Nie pasuje do marek opartych na emocji i smaku.

**Uważaj:** Wymyślone numery rewizji i współrzędne to czysta dekoracja. Kto zna rysunek techniczny, zauważy je od razu.

```demo fonts="Barlow Condensed:wght@500;600|Barlow:wght@400;500"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#164a8a;background-image:linear-gradient(#ffffff17 1px,#0000 1px),linear-gradient(90deg,#ffffff17 1px,#0000 1px);background-size:24px 24px;color:#eef5ff;font:400 16px/1.45 Barlow,sans-serif}.f{position:absolute;inset:20px;border:2px solid #eef5ff}.n{position:absolute;left:44px;right:44px;top:38px;display:flex;gap:30px;font-weight:500}.n b{margin-right:auto;font:600 24px/1 "Barlow Condensed"}h1{position:absolute;left:44px;top:130px;margin:0;width:350px;font:600 64px/.95 "Barlow Condensed"}p{position:absolute;left:44px;top:335px;width:300px;margin:0}.b{position:absolute;left:44px;top:435px;background:#ffd23f;color:#0d2c54;padding:14px 20px;font-weight:500}svg{position:absolute;left:410px;top:100px}text{font:500 17px "Barlow Condensed";fill:#eef5ff}.t{position:absolute;right:20px;bottom:20px;border:2px solid #eef5ff;display:grid;grid-template-columns:150px 110px 90px}.t span{padding:8px 12px;border-left:1px solid #eef5ff}</style><div class="r"><div class="f"></div><div class="n"><b>Mostownia Bielak</b><span>Kładki</span><span>Realizacje</span><span>Kontakt</span></div><h1>Kładka, która waży mniej niż ciężarówka</h1><p>Projektujemy i montujemy kładki piesze o rozpiętości do 40 metrów.</p><span class="b">Wyślij wymiary przeszkody</span><svg width="510" height="380" viewBox="0 0 510 380" fill="none" stroke="#eef5ff" stroke-width="2"><path d="M30 200Q255 90 480 200M30 200H480M30 216H480M30 200v16M480 200v16"/><path stroke-width="1.3" d="M80 178v22M130 163v37M180 153v47M230 147v53M280 147v53M330 153v47M380 163v37M430 178v22M80 178l50 22M130 163l50 37M180 153l50 47M330 153l-50 47M380 163l-50 37M430 178l-50 22"/><path d="M10 216h40v70H10zM460 216h40v70h-40z"/><path stroke-width="1" d="M30 300v36M480 300v36M30 326H480M30 326l12-5v10zM480 326l-12-5v10zM255 146V60M255 60h70"/><text x="218" y="318" stroke="none">24 000 mm</text><text x="262" y="52" stroke="none">strzałka 2 700</text></svg><div class="t"><span style="border:0">Kładka K-24</span><span>Skala 1:100</span><span>Stal S355</span></div></div>
```

**Prompt:** Zaprojektuj pierwszy ekran dla [firma] jako rysunek techniczny. Tło #164A8A z siatką 24 px (linie białe 9% krycia), linie #EEF5FF 1 i 2 px, CTA #FFD23F z tekstem #0D2C54. Nagłówki Barlow Condensed 600, 64 px, tekst Barlow 16 px. Główny obraz: [obiekt] narysowany w SVG liniami, z liniami wymiarowymi. Używaj wyłącznie tych danych: [lista prawdziwych wymiarów]. Ramka arkusza i tabliczka z trzema polami w prawym dolnym rogu. Przy ładowaniu linie wymiarowe rysują się raz w 600 ms.

**Źródła:** [Wikipedia, Blueprint](https://en.wikipedia.org/wiki/Blueprint) (nieotwarte)

### Katalog techniczny (technical catalogue, product index)

Strona udaje kartę katalogową producenta: przedmiot, numer, parametry, cena. Urok bierze się z precyzji i braku reklamowego tonu. Interfejs jest gęsty, ale równy, więc przyjemnie się go przegląda.

**Jak użyć:** Podziel ekran na komórki siatki liniami 1 px. Każda komórka ma zdjęcie, nazwę i dwa lub trzy parametry. Jeden krój w jednej wielkości, najwyżej drugi rozmiar na tytuł. Jeden sygnałowy kolor na stan lub akcję. Liczby z `font-variant-numeric: tabular-nums`.

**Przykłady:** [teenage.engineering](https://teenage.engineering). Styl pasuje do sprzętu, części, narzędzi i sklepów z krótką ofertą. Nie pasuje do usług bez parametrów.

**Uważaj:** Krój monospace jako skrót do „techniczności” jest dziś częstym śladem AI. Tabelaryczny układ działa też ze zwykłym bezszeryfowym krojem.

```demo fonts="Instrument Sans:wght@400;500;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#dfe0dc;color:#161616;font:500 15px/1.35 "Instrument Sans",sans-serif;display:grid;grid-template-columns:1.9fr 1fr 1fr;grid-template-rows:52px 1fr 1fr;gap:1px}.r>*{outline:1px solid #161616;padding:14px 16px;position:relative}.n{grid-column:1/-1;display:flex;gap:28px;align-items:center;background:#ededea}.n b{margin-right:auto}.m{grid-row:span 2;background:#f04e23;overflow:hidden}h1{margin:0;font:500 40px/1 "Instrument Sans";letter-spacing:-.03em}.m svg{position:absolute;left:30px;bottom:74px}.m p{position:absolute;left:16px;right:16px;bottom:14px;margin:0;display:flex;justify-content:space-between;align-items:center}.m p b{background:#161616;color:#fff;padding:11px 16px}.c svg{display:block;margin:12px auto 0}.c{background:#ededea}.c div{position:absolute;left:16px;right:16px;bottom:12px;display:flex;justify-content:space-between}</style><div class="r"><div class="n"><b>Fala, przyrządy dźwiękowe</b><span>Rejestratory</span><span>Części</span><span>Instrukcje</span></div><div class="m"><h1>RP-2<br>rejestrator terenowy</h1><svg width="360" height="270" viewBox="0 0 360 270"><rect x="6" y="6" width="348" height="258" rx="10" fill="#efefec" stroke="#161616" stroke-width="2"/><rect x="26" y="26" width="150" height="86" rx="4" fill="#1d2320"/><path d="M36 70h12l5-20 8 42 8-52 8 44 7-24 6 18 7-8h38" fill="none" stroke="#c8f560" stroke-width="3"/><circle cx="264" cy="86" r="58" fill="#d7d7d2" stroke="#161616" stroke-width="2"/><circle cx="264" cy="86" r="40" fill="#fafaf8" stroke="#161616" stroke-width="2"/><path d="M264 86l24-28" stroke="#f04e23" stroke-width="6"/><g fill="#fff" stroke="#161616" stroke-width="2"><rect x="26" y="134" width="60" height="50" rx="5"/><rect x="98" y="134" width="60" height="50" rx="5"/><rect x="26" y="196" width="60" height="50" rx="5" fill="#f04e23"/><rect x="98" y="196" width="60" height="50" rx="5"/></g><g fill="#161616"><circle cx="210" cy="180" r="4"/><circle cx="230" cy="180" r="4"/><circle cx="250" cy="180" r="4"/><circle cx="270" cy="180" r="4"/><circle cx="290" cy="180" r="4"/><circle cx="310" cy="180" r="4"/><circle cx="210" cy="200" r="4"/><circle cx="230" cy="200" r="4"/><circle cx="250" cy="200" r="4"/><circle cx="270" cy="200" r="4"/><circle cx="290" cy="200" r="4"/><circle cx="310" cy="200" r="4"/><circle cx="210" cy="220" r="4"/><circle cx="230" cy="220" r="4"/><circle cx="250" cy="220" r="4"/><circle cx="270" cy="220" r="4"/><circle cx="290" cy="220" r="4"/><circle cx="310" cy="220" r="4"/></g></svg><p><span>96 kHz, 24 bity, 310 g</span><b>Zamów, 1 290 zł</b></p></div><div class="c">Mikrofon M-1<svg width="90" height="150" viewBox="0 0 90 150"><rect x="28" y="4" width="34" height="60" rx="17" fill="#8b8d88" stroke="#161616" stroke-width="2"/><rect x="33" y="64" width="24" height="82" fill="#161616"/></svg><div><span>45 g</span><span>390 zł</span></div></div><div class="c">Futerał F-2<svg width="150" height="140" viewBox="0 0 150 140"><rect x="8" y="30" width="134" height="96" rx="8" fill="#5a6b4c" stroke="#161616" stroke-width="2"/><path d="M52 30V12h46v18M8 66h134" fill="none" stroke="#161616" stroke-width="3"/></svg><div><span>Płótno</span><span>180 zł</span></div></div><div class="c">Kabel K-3<svg width="150" height="130" viewBox="0 0 150 130"><path d="M20 110Q20 20 75 20T130 70 75 110 45 70 75 46t30 30" fill="none" stroke="#f04e23" stroke-width="7"/><rect x="10" y="100" width="20" height="26" fill="#161616"/></svg><div><span>1,2 m</span><span>60 zł</span></div></div><div class="c">Bateria B-2<svg width="110" height="130" viewBox="0 0 110 130"><rect x="22" y="22" width="66" height="102" rx="5" fill="#fff" stroke="#161616" stroke-width="2"/><rect x="40" y="12" width="30" height="10" fill="#161616"/><path d="M22 70h66v54H22z" fill="#f4c430" stroke="#161616" stroke-width="2"/></svg><div><span>14 h pracy</span><span>120 zł</span></div></div></div>
```

**Prompt:** Zrób stronę sklepu [marka] jak kartę katalogu technicznego. Siatka komórek oddzielonych linią 1 px #161616, tło #EDEDEA, główny produkt na polu #F04E23 zajmuje lewą połowę. Instrument Sans 500, tekst 15 px, tylko tytuł produktu 40 px. W każdej komórce: nazwa, obraz, jeden parametr i cena, liczby tabular-nums. Dane tylko z tej listy: [produkty z parametrami]. Bez cieni, bez zaokrąglonych kart, bez haseł marketingowych, najechanie zmienia wyłącznie tło komórki.

**Źródła:** [teenage engineering](https://teenage.engineering) (nieotwarte) · [Impeccable, anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

## Prasa i książka

Style wzięte z papieru. Sprawdzają się wszędzie tam, gdzie tekst jest produktem albo dowodem kompetencji.

### Editorial magazynowy (editorial design, magazine layout)

Układ z drukowanych magazynów: duże zdjęcie, tytuł, który gra z kadrem, wyraźny lid i kolumny. Czytelnik czuje, że ktoś dobrał materiał i zaplanował kolejność. To dobre lekarstwo na układ „nagłówek, trzy karty, przycisk”.

**Jak użyć:** Kontrastuj duży, charakterny krój tytułowy z cichym tekstem. Daj zdjęciu wejść na krawędź ekranu, a tytułowi na zdjęcie. Rób różne rozkładówki w obrębie jednej strony: pełny kadr, potem dwie nierówne kolumny, potem cytat. Lid ma 20 do 24 px, tekst 17 do 19 px.

**Przykłady:** Analiza stylu WIRED w awesome-design-md opisuje wąski, wysoki szeryf w tytułach i szeryfowy tekst na białym tle, niemal bez reklamowych ozdób. Styl pasuje do mediów, podróży, kuchni, mody i studiów przypadku. Nie pasuje do paneli i narzędzi.

**Uważaj:** Kremowe tło, cienki szeryf z kursywą i terakota to dziś domyślna „gustowna” wersja AI. Wybierz inną parę kroju i koloru.

```demo fonts="Abril Fatface|Karla:wght@400;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;color:#101820;font:400 17px/1.5 Karla,sans-serif}.p{position:absolute;right:0;top:0;width:610px;height:600px}.n{position:absolute;left:44px;top:28px;font:400 30px/1 "Abril Fatface"}.m{position:absolute;right:40px;top:32px;color:#fff;font-weight:600;display:flex;gap:26px}h1{position:absolute;left:40px;top:128px;margin:0;font:400 122px/.88 "Abril Fatface";letter-spacing:-.02em}h1 span{color:#fff}.l{position:absolute;left:44px;bottom:44px;width:270px}.l p{margin:0 0 16px}.l b{border-bottom:3px solid #f2542d;padding-bottom:3px}</style><div class="r"><svg class="p" viewBox="0 0 610 600" preserveAspectRatio="none"><defs><linearGradient id="edia" x2="0" y2="1"><stop offset="0" stop-color="#0b3a5b"/><stop offset=".55" stop-color="#e5774d"/><stop offset=".62" stop-color="#f7b267"/></linearGradient></defs><path fill="url(#edia)" d="M0 0h610v600H0z"/><circle cx="400" cy="300" r="62" fill="#ffe3b0"/><path fill="#6d3b47" d="M0 380l110-90 90 60 130-130 120 120 90-60 70 50v270H0z"/><path fill="#3a2440" d="M0 450l160-70 140 60 150-90 160 80v170H0z"/><path fill="#17121f" d="M0 520q180-60 320-10t290-20v110H0z"/><path fill="#17121f" d="M446 505v-52q0-9 7-9t7 9v20l12 32z"/><circle cx="453" cy="436" r="9" fill="#17121f"/></svg><div class="n">Szlak</div><div class="m"><span>Reportaże</span><span>Trasy</span><span>Prenumerata</span></div><h1>Trzy d<span>ni</span><br>bez za<span>sięgu</span></h1><div class="l"><p>Marta Lis przeszła grań Beskidu Niskiego zimą, z mapą z 1978 roku i jednym termosem.</p><b>Czytaj reportaż, 14 minut</b></div></div>
```

**Prompt:** Zaprojektuj otwarcie artykułu [temat] jak rozkładówkę magazynu. Zdjęcie [plik] zajmuje prawe 63% ekranu do samych krawędzi. Tytuł Abril Fatface 122 px, line-height 0.88, zachodzi na zdjęcie, a jego część na zdjęciu zmienia kolor na biały. Lid Karla 17 px w kolumnie 270 px w lewym dolnym rogu, link z podkreśleniem 3 px #F2542D. Tło #FFFFFF, tekst #101820. Dalej ułóż trzy różne rozkładówki, żadna nie powtarza układu poprzedniej. Na telefonie zdjęcie u góry, tytuł nachodzi na jego dół.

**Źródła:** [awesome-design-md, WIRED](https://github.com/VoltAgent/awesome-design-md) · [Claude Cookbook, frontend aesthetics](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics)

### Gazeta codzienna (newspaper layout, broadsheet)

Gazeta upycha dużo informacji na jednej stronie i nadal pozwala ją przejrzeć w minutę. Robi to przez wielkość tytułów, szerokość kolumn i cienkie linie. W sieci to dobry wzór dla strony głównej z wieloma równorzędnymi treściami.

**Jak użyć:** Winieta na całą szerokość, pod nią linia podwójna i data. Jeden temat dnia na dwie lub trzy kolumny, reszta po jednej. Hierarchię ustawiaj wielkością tytułu, a nie kolorem. Tekst wyrównany do lewej, bo justowanie bez dzielenia słów robi dziury.

**Przykłady:** Pasuje do newsletterów, serwisów lokalnych, blogów firmowych z wieloma wpisami i raportów rocznych. Nie pasuje do strony jednego produktu, bo rozprasza.

**Uważaj:** „Gazetowy” układ z cienkimi liniami i zerowym promieniem jest na liście częstych defaultów AI. Broni się tylko wtedy, gdy masz naprawdę dużo treści.

```demo fonts="UnifrakturCook:wght@700|Libre Franklin:wght@400;600|Playfair Display:wght@700;900"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f3f3ef;color:#111;font:400 15px/1.42 "Libre Franklin",sans-serif;padding:16px 34px;box-sizing:border-box}.w{text-align:center;font:700 66px/1 UnifrakturCook,serif}.d{display:flex;justify-content:space-between;border:solid #111;border-width:1px 0 4px;padding:6px 0;margin:8px 0 14px;font-weight:600}.g{display:grid;grid-template-columns:1fr 2.1fr 1fr;gap:22px}.g>div+div{border-left:1px solid #1118;padding-left:22px}h1{font:900 46px/.98 "Playfair Display";margin:0 0 10px}h2{font:700 23px/1.08 "Playfair Display";margin:0 0 6px}p{margin:0 0 12px}.h{height:178px;display:block;width:100%;margin-bottom:10px;background:#ccc}hr{border:0;border-top:1px solid #1118;margin:0 0 12px}.b{background:#111;color:#fff;padding:12px;text-align:center;font-weight:600}</style><div class="r"><div class="w">Kurier Doliny</div><div class="d"><span>Sobota, wydanie poranne</span><span>Miasto</span><span>Ludzie</span><span>Ogłoszenia</span><span>Cena 0 zł</span></div><div class="g"><div><h2>Basen otwarty do północy</h2><p>Od poniedziałku tory czynne są dłużej. Ratownicy dostali drugą zmianę.</p><hr><h2>Skrzyżowanie bez świateł</h2><p>Rondo przy młynie działa na próbę do marca.</p></div><div><h1>Stary młyn znów miele mąkę</h1><svg class="h" viewBox="0 0 430 178" preserveAspectRatio="xMidYMid slice"><path fill="#d9d9d4" d="M0 0h430v178H0z"/><path fill="#9a9a94" d="M0 120l90-40 80 30 100-50 160 50v68H0z"/><path fill="#2b2b2b" d="M150 70l70-44 70 44v90H150z"/><path fill="#111" d="M140 74l80-52 80 52-8 8-72-46-72 46z"/><g fill="none" stroke="#111" stroke-width="7"><circle cx="318" cy="122" r="40"/><path d="M318 82v80M278 122h80M290 94l56 56M346 94l-56 56"/></g><path fill="#f3f3ef" d="M170 92h20v26h-20zM208 92h20v26h-20zM246 92h20v26h-20z"/><path fill="#666" d="M0 158q110-14 215 0t215 0v20H0z"/></svg><p>Po czterdziestu latach koło ruszyło w piątek o świcie. Pierwszy worek żytniej trafił do piekarni za rogiem.</p></div><div><h2>Kto uczy w wieczorowej</h2><p>Sześć portretów nauczycieli, którzy zaczynają o 17.</p><hr><h2>Jutro w skrzynce</h2><p>Pięć wiadomości z doliny, codziennie o 6:30.</p><div class="b">Zapisz się bezpłatnie</div></div></div></div>
```

**Prompt:** Ułóż stronę główną [serwis] jak pierwszą stronę gazety. Winieta wyśrodkowana, pod nią pasek z datą i działami między linią 1 px i 4 px. Trzy kolumny w proporcji 1 : 2,1 : 1 oddzielone linią 1 px. Temat dnia: tytuł Playfair Display 900 46 px i zdjęcie czarno-białe. Pozostałe tytuły 23 px, tekst Libre Franklin 15 px do lewej, bez justowania. Tło #F3F3EF, tekst #111, żadnego koloru akcentu poza zdjęciami. Treści wyłącznie z listy: [artykuły]. Na telefonie jedna kolumna, kolejność według ważności.

**Źródła:** [Wikipedia, Broadsheet](https://en.wikipedia.org/wiki/Broadsheet) (nieotwarte)

### Książkowa elegancja (bookish, literary typography)

Strona zachowuje się jak dobrze wydany tom: spokojna kolumna tekstu, świadomie dobrany krój, okładka jako główny obraz. Nie ma tu pośpiechu, więc czytelnik zakłada, że treść jest warta czasu.

**Jak użyć:** Kolumna 60 do 70 znaków, tekst 18 do 20 px, interlinia 1,5. Prawdziwe cyfry nautyczne (`font-variant-numeric: oldstyle-nums`), polskie cudzysłowy i pauzy w dialogach. Kolor bierz z okładki, nie z ogólnej palety „papierowej”. Butterick podaje 45 do 90 znaków w wierszu i interlinię 120 do 145%.

**Przykłady:** [press.stripe.com](https://press.stripe.com) pokazuje książki jako obiekty. Styl pasuje do wydawnictw, esejów, kursów i kancelarii. Nie pasuje do ofert, które trzeba porównać w minutę.

**Uważaj:** Kremowe tło nie jest obowiązkowe. Głęboki kolor okładki na całym ekranie wygląda bardziej książkowo i mniej szablonowo.

```demo fonts="Cormorant:wght@500;600|Alegreya:wght@400;500"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#123c36;color:#f0ead8;font:400 19px/1.5 Alegreya,serif}.n{position:absolute;left:56px;right:56px;top:32px;display:flex;gap:30px}.n b{margin-right:auto;font:600 26px/1 Cormorant}.k{position:absolute;left:96px;top:104px;width:300px;height:430px;background:#e2a93b;border-radius:2px 5px 5px 2px;box-shadow:inset 14px 0 18px -10px #0005,26px 30px 50px #0007,7px 5px 0 #efe7d2,9px 7px 0 #cbbf9f}.k svg{position:absolute;left:0;bottom:0}.k div{position:absolute;left:36px;top:32px;color:#123c36;font:600 43px/.92 Cormorant}.k small{position:absolute;left:36px;top:168px;color:#123c36;font:500 18px Alegreya}.t{position:absolute;left:480px;top:134px;width:400px}h1{font:500 52px/1.02 Cormorant;margin:0 0 18px}p{margin:0 0 26px}.b{display:inline-block;background:#e2a93b;color:#123c36;padding:13px 22px;font-weight:500;margin-right:20px}</style><div class="r"><div class="n"><b>Oficyna Brzeg</b><span>Książki</span><span>Autorzy</span><span>Koszyk</span></div><div class="k"><div>Sól<br>i zegary</div><small>Hanna Wierzba</small><svg width="300" height="215" viewBox="0 0 300 215"><path fill="#c8502b" d="M14 95q70-40 145-6t141-10v136H14z"/><path fill="#123c36" d="M14 140q80-30 150 0t136-6v81H14z"/><circle cx="215" cy="42" r="34" fill="#f0ead8"/><path d="M215 20v22l14 10" stroke="#123c36" stroke-width="4" fill="none"/></svg></div><div class="t"><h1>Powieść o mieście, które zgubiło godzinę</h1><p>Latarnik, zegarmistrzyni i sól, która zatrzymuje mechanizmy. Hanna Wierzba wraca po sześciu latach z historią o czasie i długach.</p><span class="b">Zamów, 54 zł</span><span>Przeczytaj rozdział</span></div></div>
```

**Prompt:** Zaprojektuj stronę książki [tytuł] w duchu wydawnictwa literackiego. Całe tło w kolorze z okładki, np. #123C36, tekst #F0EAD8, akcent #E2A93B. Okładka po lewej 300x430 px z grubością grzbietu i miękkim cieniem. Tytuł sekcji Cormorant 500 52 px, tekst Alegreya 19 px, interlinia 1.5, kolumna do 62 znaków, cyfry oldstyle-nums, polskie cudzysłowy. Pod spodem fragment [rozdział] w jednej kolumnie z inicjałem na trzy wiersze. Jedno wypełnione CTA, drugie jako zwykły tekst.

**Źródła:** [Practical Typography, summary of key rules](https://practicaltypography.com/summary-of-key-rules.html) · [Stripe Press](https://press.stripe.com) (nieotwarte)

## Bunt i surowość

Style, które celowo łamią dobre maniery. Dają zapamiętywalność, a zabierają trochę wygody, więc używaj ich świadomie.

### Brutalizm surowy (web brutalism, raw HTML aesthetic)

Nazwa pochodzi od architektury z surowego betonu. W sieci oznacza stronę, która nie ukrywa, że jest dokumentem HTML: domyślne linki, widoczna struktura, brak wygładzania. Efekt to szczerość i szybkość ładowania.

**Jak użyć:** Zostań przy krojach systemowych i dwóch wielkościach tekstu. Linki niebieskie i podkreślone, odwiedzone fioletowe. Tabela albo lista zamiast kart. Charakter budujesz treścią, skalą i jednym zaskakującym gestem.

**Przykłady:** [are.na](https://www.are.na) oraz galeria [brutalweb.xyz](https://brutalweb.xyz). Styl pasuje do artystów, archiwów, klubów i projektów open source. Nie pasuje do banków, lekarzy i sklepów z szeroką grupą klientów.

**Uważaj:** Surowy wygląd nie zwalnia z kontrastu, obsługi klawiatury i układu na telefon. Nieczytelność to nie styl.

```demo
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;color:#000;font:18px/1.3 "Times New Roman",Times,serif;padding:14px;box-sizing:border-box}a{color:#00e;text-decoration:underline}a.v{color:#551a8b}h1{font:400 118px/.82 "Times New Roman",Times,serif;letter-spacing:-.06em;margin:12px 0 14px}table{border-collapse:collapse;width:640px}td,th{border:1px solid #000;padding:6px 8px;text-align:left}.o{position:absolute;right:14px;top:214px;width:270px;height:300px;background:repeating-linear-gradient(0deg,#0000 0 3px,#0005 3px 5px),radial-gradient(circle at 48% 36%,#ddd 0 17%,#0000 18%),radial-gradient(ellipse at 50% 100%,#bbb 0 42%,#0000 43%),#555;filter:contrast(1.7)}.c{position:absolute;right:14px;bottom:36px;width:270px}button{font:18px "Times New Roman",serif;padding:8px 14px}</style><div class="r"><a>program</a> / <a class="v">archiwum</a> / <a>jak dojechać</a> / <a>regulamin.txt</a><h1>Piwnica pod Cegłą</h1><table><tr><th>kiedy</th><th>kto</th><th>ile</th></tr><tr><td>pt 20:00</td><td><a>Żuk + magnetofony</a></td><td>30 zł</td></tr><tr><td>sb 21:00</td><td><a class="v">Trio na dwie wiertarki</a></td><td>30 zł</td></tr><tr><td>nd 17:00</td><td><a>Otwarta próba, przynieś kabel</a></td><td>0 zł</td></tr><tr><td>wt 19:00</td><td><a>Wykład: jak słyszy beton</a></td><td>10 zł</td></tr></table><p>Wejście od podwórka. Nie mamy domofonu, pukaj głośno.</p><button>Kup bilet na piątek</button><div class="o"></div><div class="c">Żuk, zdjęcie z telefonu, listopad</div></div>
```

**Prompt:** Zbuduj stronę [miejsce/projekt] w stylu raw web brutalism. Tylko semantyczny HTML i mniej niż 2 KB CSS. Krój Times New Roman z systemu, tekst 18 px, jeden nagłówek 118 px z letter-spacing -0.06em. Linki #0000EE i #551A8B, podkreślone. Treść w prawdziwej tabeli z ramką 1 px: [dane]. Jedno zdjęcie z mocnym kontrastem bez podpisu reklamowego. Domyślny przycisk przeglądarki jako CTA. Zachowaj widoczny focus, kontrast AA i jedną kolumnę poniżej 600 px.

**Źródła:** [Are.na](https://www.are.na) (nieotwarte) · [brutalweb.xyz](https://brutalweb.xyz) (nieotwarte)

### Neo-brutalizm (neo-brutalism, neubrutalism)

Młodszy, radosny krewny brutalizmu: grube czarne ramki, płaskie mocne kolory i twarde cienie bez rozmycia. Elementy wyglądają jak wycięte z kartonu, więc od razu widać, co można kliknąć. The Plus Addons ocenia, że jako styl całej strony słabnie, a rośnie jako pojedynczy akcent.

**Jak użyć:** Ramka 3 px #000, cień `6px 6px 0 #000`, promień 0 albo jeden stały. Trzy nasycone kolory i jeden jasny grunt. Po kliknięciu przycisk przesuwa się o tyle, ile ma cień, a cień znika w 100 ms.

**Przykłady:** Pasuje do narzędzi dla twórców, edukacji, wydarzeń i produktów dla młodszych. Ten sam opis trendu odradza go kategoriom opartym na zaufaniu. Bezpieczny wariant to użyć go tylko na CTA.

**Uważaj:** Gdy ramkę i cień ma wszystko, nic nie jest ważne. Zostaw je elementom klikalnym.

```demo fonts="Lexend Mega:wght@800|Lexend:wght@400;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#ff90e8;color:#000;font:400 17px/1.45 Lexend,sans-serif}.n{display:flex;align-items:center;background:#fff;border-bottom:3px solid #000;height:64px;padding:0 30px;gap:28px;font-weight:600}.n b{margin-right:auto;font:800 20px "Lexend Mega"}h1{position:absolute;left:40px;top:108px;margin:0;font:800 66px/1.05 "Lexend Mega";letter-spacing:-.09em;width:560px}p{position:absolute;left:42px;top:372px;width:400px;margin:0}.b{position:absolute;left:42px;top:472px;background:#ffc900;border:3px solid #000;box-shadow:6px 6px 0 #000;padding:16px 24px;font-weight:600;font-size:19px}.k{position:absolute;border:3px solid #000;box-shadow:8px 8px 0 #000}.k1{right:70px;top:120px;width:290px;height:330px;background:#fff;transform:rotate(3deg)}.k1 u{display:block;height:210px;background:#23a094;border-bottom:3px solid #000;position:relative;overflow:hidden}.k1 span{display:block;padding:14px 16px;font-weight:600}.k2{right:270px;top:440px;background:#90a8ed;padding:14px 18px;font-weight:600;transform:rotate(-4deg)}</style><div class="r"><div class="n"><b>Szkicownia</b><span>Kursy</span><span>Zadania</span><span>Zaloguj</span></div><h1>Rysuj dłonie bez płaczu</h1><p>Trzydzieści ćwiczeń po dziesięć minut. Dostajesz kartkę, stoper i uwagi do swojego rysunku.</p><span class="b">Zrób pierwsze ćwiczenie</span><div class="k k1"><u><svg width="284" height="210" viewBox="0 0 284 210"><path fill="#ffc900" stroke="#000" stroke-width="4" stroke-linejoin="round" d="M98 210V130L66 96q-10-14 6-20 10-3 20 8l18 18V38q0-14 13-14t13 14v46-58q0-14 13-14t13 14v58-48q0-14 13-14t13 14v54-30q0-13 12-13t12 13v78q0 34-24 52v30z"/></svg></u><span>Dzień 4: dłoń otwarta</span></div><div class="k k2">10 minut</div></div>
```

**Prompt:** Zaprojektuj pierwszy ekran [produkt] w neo-brutalizmie. Tło #FF90E8, białe górne menu, ramki 3 px #000, cienie wyłącznie twarde: 6px 6px 0 #000, promień 0. Kolory pomocnicze #FFC900, #23A094, #90A8ED, każdy ma jedną rolę. Nagłówek Lexend Mega 800 66 px z letter-spacing -0.09em, tekst Lexend 17 px. Cień mają tylko elementy klikalne i jedna karta z [obraz]. Przycisk przy :active robi translate(6px,6px) i traci cień w 100 ms. Żadnych gradientów, blurów i emoji.

**Źródła:** [The Plus Addons, web design trends 2026](https://theplusaddons.com/blog/web-design-trends-2026/)

### Zin i kolaż (zine, cut-and-paste collage)

Zin to samodzielnie wydawana broszura odbijana na ksero, silnie związana z punkiem i sceną niezależną. Wycinki, taśma i krzywe litery mówią, że robił to człowiek w jeden wieczór. Ten styl daje bliskość i energię.

**Jak użyć:** Zbierz prawdziwe skany: papier, taśmę, wycięte zdjęcia. Nakładaj je pod kątem od 2 do 8 stopni i pozwól wychodzić poza ekran. Ogranicz się do czerni, bieli i jednego koloru. Treść użytkową, czyli datę, cenę i przycisk, trzymaj prosto.

**Przykłady:** Pasuje do zespołów, festiwali, skateparków, kolektywów i kampanii. Nie pasuje do stron, na których ktoś ma szybko załatwić sprawę.

**Uważaj:** Bazgroły i karteczki narysowane kodem wyglądają sztucznie. W prawdziwym projekcie zastąp kształty z demo zeskanowanymi materiałami.

```demo fonts="Rubik Mono One|Special Elite|Anton"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#e9e8e4;color:#0b0b0b;font:400 18px/1.35 "Special Elite",monospace}.r:before{content:"";position:absolute;inset:0;background:radial-gradient(#0003 1px,#0000 1.4px) 0 0/7px 7px;opacity:.5}.x{position:absolute}.c{background:#0b0b0b;color:#fff;font:400 92px/1 Anton;padding:6px 16px}.p{left:430px;top:40px;width:440px;height:500px;background:#d8ff2f;transform:rotate(4deg);clip-path:polygon(2% 4%,30% 0,64% 3%,98% 1%,100% 48%,96% 98%,55% 96%,20% 100%,0 95%,3% 50%)}.t{background:#d9cf9fcc;width:120px;height:32px}</style><div class="r"><div class="x p"></div><svg class="x" style="left:480px;top:70px" width="400" height="500" viewBox="0 0 400 500"><path fill="#fff" d="M52 470L70 250 120 200 110 90 190 30 290 70 306 190 350 250 372 480z"/><path fill="#111" d="M80 470q0-190 80-216l12-40q-44-28-38-94 6-70 70-70t72 66q4 66-36 98l8 40q92 26 104 216z"/><path fill="#fff" d="M142 116h118v34H142z"/><path fill="#111" d="M150 122h46v22h-46zM206 122h46v22h-46z"/><path d="M176 186q24 20 50 0" stroke="#fff" stroke-width="7" fill="none"/><path fill="#ff2e63" d="M190 300l110-34 18 60-110 34z"/><g stroke="#fff" stroke-width="3"><path d="M120 330l120 130M150 310l130 140"/></g></svg><div class="x c" style="left:34px;top:92px;transform:rotate(-4deg)">Hałas</div><div class="x c" style="left:210px;top:182px;background:#ff2e63;transform:rotate(3deg)">za darmo</div><div class="x c" style="left:56px;top:290px;background:#fff;color:#0b0b0b;transform:rotate(-2deg)">w garażu</div><div class="x t" style="left:180px;top:76px;transform:rotate(-14deg)"></div><div class="x t" style="left:770px;top:36px;transform:rotate(28deg)"></div><div class="x" style="left:36px;top:30px">zin „Śruba”&nbsp;&nbsp; numery &nbsp; koncerty &nbsp; napisz do nas</div><div class="x" style="left:44px;top:430px;width:350px;background:#fff;padding:12px 14px">12 kapel, dwa wzmacniacze i sąsiad, który się zgodził. Sobota od 16, Garażowa 8.</div><div class="x" style="left:44px;top:526px;background:#0b0b0b;color:#d8ff2f;padding:15px 18px 11px">Wpisz mnie na listę</div></div>
```

**Prompt:** Zrób stronę [wydarzenie] jak stronę zina odbitego na ksero. Grunt #E9E8E4 z ziarnem, czerń #0B0B0B, biel i jeden kolor #D8FF2F, drugi #FF2E63 tylko w jednym miejscu. Tytuł Anton 92 px w trzech osobnych paskach obróconych o -4, 3 i -2 stopnie. Tekst Special Elite 18 px. Użyj moich skanów z folderu [ścieżka] jako wycinków z białą krawędzią i taśmą, nie rysuj bazgrołów w SVG. Data, miejsce i CTA stoją prosto i mają kontrast AA. Na telefonie maksymalnie 3 stopnie obrotu.

**Źródła:** [Wikipedia, Zine](https://en.wikipedia.org/wiki/Zine) (nieotwarte)

### Druk riso (risograph, spot colour print)

Risograf drukuje jednym kolorem naraz, a warstwy nakładają się na siebie i rzadko trafiają idealnie. Stąd ziarno, przesunięcia i trzeci kolor w miejscu nałożenia. Na ekranie efekt jest ciepły i tani w dobrym sensie, jak plakat z małej pracowni.

**Jak użyć:** Wybierz dwie farby i papier. Kształty nakładaj z `mix-blend-mode: multiply`, a jedną warstwę przesuń o 3 do 6 px. Cienie rób rastrem z kropek, nie gradientem. Tekst drukuj tylko ciemniejszą farbą.

**Przykłady:** Pasuje do kawiarni, festiwali, ilustratorów, dzieci i małych marek spożywczych. Nie pasuje do interfejsów z danymi i zdjęć produktów, które muszą mieć wierny kolor.

**Uważaj:** Dwie farby to dwie farby. Dodanie trzeciego i czwartego koloru od razu niszczy złudzenie druku.

```demo fonts="Chango|Outfit:wght@400;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f7f4ec;color:#0f3f9c;font:400 18px/1.45 Outfit,sans-serif}.r svg{position:absolute;inset:0;mix-blend-mode:multiply}.n{position:absolute;left:44px;right:44px;top:30px;display:flex;gap:28px;font-weight:600}.n b{margin-right:auto;font:400 24px/1 Chango}h1{position:absolute;left:42px;top:106px;margin:0;font:400 78px/.95 Chango;width:470px}h1:after{content:"Lody z tego, co urosło";position:absolute;left:4px;top:4px;color:#ff5f57;mix-blend-mode:multiply;z-index:-1}p{position:absolute;left:44px;top:420px;width:330px;margin:0}.b{position:absolute;left:44px;top:514px;background:#0f3f9c;color:#f7f4ec;padding:14px 22px;font-weight:600;border-radius:40px}.z{isolation:isolate}</style><div class="r z"><svg width="960" height="600"><defs><pattern id="risa" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><circle cx="4" cy="4" r="2.6" fill="#0f3f9c"/></pattern></defs><circle cx="720" cy="262" r="186" fill="#ff5f57"/></svg><svg width="960" height="600"><path fill="#0f3f9c" d="M626 345h196l-86 236q-12 24-24 0z"/><path fill="url(#risa)" d="M598 324q-10-150 128-154t134 152z"/><path fill="#ff5f57" d="M640 220q4-104 92-104t94 98q-46 34-92 10t-94-4z"/><path fill="#0f3f9c" d="M592 318h270q14 0 14 18t-14 18H592q-14 0-14-18t14-18z"/><path fill="none" stroke="#f7f4ec" stroke-width="4" d="M660 356l78 170M716 356l44 100M794 356l-78 170M740 356l-46 100"/><path fill="#0f3f9c" d="M736 118q-8-50 34-66-2 42-34 66zM730 118q-36-6-42-44 38 6 42 44z"/></svg><div class="n"><b>Kulka</b><span>Smaki</span><span>Wózek dziś</span><span>Na wesele</span></div><h1>Lody z tego, co urosło</h1><p>Truskawka z Kaszub, koper, miód gryczany. Dziesięć smaków, które zmieniają się z pogodą.</p><span class="b">Zobacz, gdzie stoimy</span></div>
```

**Prompt:** Zaprojektuj stronę [marka] jak dwukolorowy druk risograph. Papier #F7F4EC, farby #0F3F9C i #FF5F57, żadnych innych kolorów. Ilustracja [motyw] z dużych płaskich kształtów w SVG, warstwy z mix-blend-mode: multiply, warstwa czerwona przesunięta o 4 px, cienie jako raster kropek 9 px pod kątem 35 stopni. Nagłówek Chango 78 px, tekst Outfit 18 px, zawsze niebieską farbą. Delikatne ziarno na całości. CTA niebieskie, pełne, z tekstem w kolorze papieru.

**Źródła:** [Wikipedia, Risograph](https://en.wikipedia.org/wiki/Risograph) (nieotwarte)

## Awangarda i dekoracja

Style z pierwszej połowy XX wieku. Mają mocny, rozpoznawalny język form, dlatego najlepiej działają, gdy temat ma z nimi jakiś związek.

### Bauhaus (Bauhaus, geometric modernism)

Niemiecka szkoła Bauhaus działała w latach 1919–1933 i łączyła sztukę z rzemiosłem i przemysłem. Jej skrót wizualny to koło, kwadrat, trójkąt i barwy podstawowe. Na stronie daje porządek połączony z zabawą.

**Jak użyć:** Zbuduj ilustrację z siatki kwadratów, w które wpisujesz ćwiartki koła i trójkąty. Kolory: czerwień, żółć, błękit, czerń i jasny grunt. Krój geometryczny, najlepiej małe litery. Każdy kształt niech coś znaczy, na przykład jeden moduł to jeden kurs.

**Przykłady:** Pasuje do szkół, mebli, zabawek, architektury i warsztatów. Nie pasuje do luksusu ani tematów poważnych, bo barwy podstawowe łatwo robią się dziecięce.

**Uważaj:** Losowo rozrzucone kółka i trójkąty to tapeta. Trzymaj je w siatce i powtarzaj jeden moduł.

```demo fonts="Jost:wght@400;500;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#efe9da;color:#16161a;font:400 18px/1.45 Jost,sans-serif}.g{position:absolute;right:0;top:0}.n{position:absolute;left:48px;top:32px;display:flex;gap:26px;font-weight:500}.n b{font-weight:700;margin-right:20px}h1{position:absolute;left:44px;top:140px;margin:0;font:700 84px/.9 Jost;letter-spacing:-.045em}p{position:absolute;left:48px;top:384px;width:280px;margin:0}.b{position:absolute;left:48px;bottom:44px;background:#d92b20;color:#fff;font-weight:500;padding:14px 24px}</style><div class="r"><svg class="g" width="600" height="600" viewBox="0 0 4 4"><path fill="#efe9da" d="M0 0h4v4H0z"/><path fill="#1f4fa0" d="M1 0h1v1H1z"/><path fill="#f2b81d" d="M2 0h2v2a2 2 0 0 1-2-2z"/><path fill="#d92b20" d="M1 1h1v1a1 1 0 0 1-1-1z"/><path fill="#16161a" d="M2 1l1 1H2z"/><path fill="#16161a" d="M1 2h1v1H1z"/><circle cx="1.5" cy="2.5" r=".34" fill="#f2b81d"/><path fill="#d92b20" d="M2 2h2v2H2z"/><path fill="#efe9da" d="M2 4a2 2 0 0 1 2-2v1a1 1 0 0 0-1 1z"/><path fill="#1f4fa0" d="M0 3l1 1H0zM1 3h1a1 1 0 0 1-1 1z"/><path fill="#f2b81d" d="M1 3l1 1H1z"/></svg><div class="n"><b>forma</b><span>warsztaty</span><span>kadra</span></div><h1>krzesło<br>w sześć<br>sobót</h1><p>Kurs stolarski od rysunku do siedzenia. Drewno i narzędzia są na miejscu.</p><span class="b">zapisz się na marzec</span></div>
```

**Prompt:** Zaprojektuj pierwszy ekran dla [szkoła/warsztat] w duchu Bauhausu. Po prawej kwadratowa kompozycja 4x4 moduły z ćwiartek koła, trójkątów i kwadratów, kolory #D92B20, #F2B81D, #1F4FA0, #16161A na #EFE9DA. Kształty mają układać się w uproszczony [przedmiot]. Krój Jost: nagłówek 700 84 px małymi literami, line-height 0.9, tekst 18 px. Każdy kolejny dział strony dostaje jeden moduł z tej kompozycji jako znak. CTA czerwone, prostokątne. Bez cieni i gradientów.

**Źródła:** [Wikipedia, Bauhaus](https://en.wikipedia.org/wiki/Bauhaus) (nieotwarte)

### Konstruktywizm (constructivism, agitprop poster)

Rosyjska awangarda lat dwudziestych traktowała plakat jak maszynę do wywołania działania. Przekątne, kliny, fotomontaż i ciężkie litery pchają wzrok w jedną stronę. Znasz go już ze swojego satyrycznego pulpitu, więc tu ma też bliski związek z alternatywnym światem politycznym w Twojej grze.

**Jak użyć:** Ustal jeden kąt, na przykład -12 stopni, i prowadź po nim wszystko, co ma energię. Czerwień, czerń i papier, ewentualnie jedna przytłumiona barwa. Nagłówek ma być rozkazem albo faktem. Tekst informacyjny zostaw poziomo.

**Przykłady:** Pasuje do kampanii, wydarzeń, gier, satyry, siłowni i protestów. Nie pasuje do opieki, finansów i spokojnych usług. Pamiętaj też o politycznym ciężarze tej estetyki.

**Uważaj:** Przypadkowe pseudocyrylickie litery w polskim słowie są błędem, a nie klimatem. Użyj zwykłego ciężkiego grotesku.

```demo fonts="Oswald:wght@700|Fira Sans Condensed:wght@400;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#e8dcc2;color:#15110e;font:400 18px/1.4 "Fira Sans Condensed",sans-serif}svg{position:absolute;inset:0}.n{position:absolute;left:40px;right:40px;top:26px;display:flex;gap:28px;font-weight:600}.n b{margin-right:auto;font:700 24px/1 Oswald}h1{position:absolute;left:34px;top:178px;margin:0;font:700 112px/.94 Oswald;transform:rotate(-12deg);transform-origin:0 50%;text-transform:uppercase;letter-spacing:-.02em}h1 span{color:#e8dcc2;background:#15110e;padding:0 14px;display:inline-block;line-height:1.12;margin-top:22px}.l{position:absolute;right:40px;bottom:30px;width:280px;text-align:left}.l p{margin:0 0 14px}.b{display:inline-block;background:#15110e;color:#e8dcc2;padding:14px 20px;font-weight:600}</style><div class="r"><svg width="960" height="600"><path fill="#c9241b" d="M0 470L960 130v196L0 600z"/><path fill="#c9241b" d="M560 0h230L640 260z"/><g transform="translate(-10 62)"><circle cx="800" cy="150" r="92" fill="#15110e"/><circle cx="800" cy="150" r="50" fill="#e8dcc2"/><path fill="#15110e" d="M800 58l12-34h-24zM800 242l12 34h-24zM892 150l34 12v-24zM708 150l-34 12v-24zM865 85l33-16-17-17zM735 215l-33 16 17 17zM865 215l16 33 17-17zM735 85l-16-33-17 17z"/></g><g stroke="#15110e" stroke-width="5"><path d="M0 500L520 327M0 520l440-146"/></g></svg><div class="n"><b>Zakład</b><span>Zajęcia</span><span>Trenerzy</span><span>Cennik</span></div><h1>Wstań i<br><span>dźwigaj</span></h1><div class="l"><p>Siłownia w dawnej tokarni. Sześć stanowisk, zero luster, trener na każdej zmianie.</p><span class="b">Przyjdź na próbę we wtorek</span></div></div>
```

**Prompt:** Zrób pierwszy ekran [temat] jak plakat konstruktywistyczny. Papier #E8DCC2, czerwień #C9241B, czerń #15110E, nic więcej. Jeden kąt kompozycji -12 stopni dla nagłówka, klina i linii. Nagłówek Oswald 700 112 px wersalikami w formie krótkiego rozkazu: [hasło]. Motyw mechaniczny [obiekt] z prostych kształtów albo czarno-białe zdjęcie wycięte po obrysie. Akapit i CTA stoją poziomo w prawym dolnym rogu. Bez pseudocyrylicy i symboli politycznych.

**Źródła:** [Wikipedia, Constructivism (art)](https://en.wikipedia.org/wiki/Constructivism_%28art%29) (nieotwarte)

### Art déco (Art Deco)

Styl lat dwudziestych i trzydziestych: symetria, promienie, schodkowe ramy i metaliczny blask. Mówi o okazji i ceremonii, bo budowano w nim kina, hotele i transatlantyki. Na stronie zamienia zwykłą rezerwację w wydarzenie.

**Jak użyć:** Wyśrodkuj oś i odbij wszystko lustrzanie. Linie prowadź parami: gruba i cienka. Złoto rób płaskim kolorem, nie gradientem. Krój wysoki i geometryczny w tytule, prosty w tekście. Jeden wzór, na przykład wachlarz, powtórz w różnych skalach.

**Przykłady:** Pasuje do hoteli, barów, teatrów, jubilerów i zaproszeń. Nie pasuje do startupów i usług codziennych, bo ustawia wysokie oczekiwania.

**Uważaj:** Czerń ze złotem jest najbardziej zużytą wersją. Szmaragd, bordo albo petrol dają ten sam przepych i mniej banału.

```demo fonts="Limelight|Josefin Sans:wght@400;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#5b1030;color:#f3d9b1;font:400 18px/1.45 "Josefin Sans",sans-serif;text-align:center}svg{position:absolute;inset:0}.n{position:absolute;left:0;right:0;top:44px;display:flex;justify-content:center;gap:54px;font-weight:600}h1{position:absolute;left:0;right:0;top:296px;margin:0;font:400 74px/1 Limelight}p{position:absolute;left:300px;width:360px;top:392px;margin:0}.b{position:absolute;left:350px;width:260px;top:478px;box-sizing:border-box;background:#f3d9b1;color:#5b1030;padding:17px 0 13px;font-weight:600}</style><div class="r"><svg width="960" height="600" fill="none" stroke="#f3d9b1"><path stroke-width="4" d="M60 22H900V60h38V540H900v38H60V540H22V60H60z"/><path stroke-width="1.5" d="M70 32H890V70h38V530H890v38H70V530H32V70H70z"/><g stroke-width="3"><path d="M480 270L300 270M480 270L306 224M480 270L324 180M480 270L353 143M480 270L390 114M480 270L434 96M480 270V90M480 270L526 96M480 270L570 114M480 270L607 143M480 270L636 180M480 270L654 224M480 270H660"/></g><path fill="#5b1030" stroke-width="4" d="M410 270a70 70 0 0 1 140 0z"/><path fill="#f3d9b1" stroke="none" d="M440 270a40 40 0 0 1 80 0z"/><path stroke-width="4" d="M180 270H780"/><path stroke-width="1.5" d="M220 280H740"/><g stroke-width="2"><path d="M60 578v-90l45 45v45M60 508l70 70M900 578v-90l-45 45v45M900 508l-70 70"/></g></svg><div class="n"><span>Repertuar</span><span>Sala</span><span>Bar</span><span>Bilety</span></div><h1>Kino Aurora</h1><p>Jedna sala, 212 foteli i organy, które grają przed każdym seansem.</p><span class="b">Wybierz miejsce na dziś</span></div>
```

**Prompt:** Zaprojektuj stronę [hotel/kino/bar] w stylu Art Deco. Ścisła symetria względem osi. Tło #5B1030, jedyny drugi kolor #F3D9B1, płaski, bez metalicznych gradientów. Rama strony schodkowa w rogach: linia 4 px i równoległa 1,5 px. Nad tytułem motyw promieni w SVG nawiązujący do [nazwa]. Tytuł Limelight 74 px, tekst Josefin Sans 18 px. Ten sam wachlarz wraca jako separator sekcji i ikona listy. CTA pełne, szerokie, z konkretną akcją.

**Źródła:** [Wikipedia, Art Deco](https://en.wikipedia.org/wiki/Art_Deco) (nieotwarte)

### Art nouveau i secesja (Art Nouveau, organic ornament)

Secesja z przełomu XIX i XX wieku czerpała linię z roślin. Zamiast siatki masz falę, zamiast ramki łodygę. Plakaty Alfonsa Muchy pokazują zasadę: postać lub przedmiot w środku, ornament go otula, a napis należy do rysunku.

**Jak użyć:** Zrób jedną porządną ilustrację roślinną i zbuduj z niej ramę. Barwy stonowane, z jednym cieplejszym akcentem. Linia konturu ma zmienną grubość. Krój ozdobny tylko w tytule, tekst w spokojnym szeryfie.

**Przykłady:** Pasuje do herbat, perfum, kwiaciarni, winnic i gier fabularnych. Nie pasuje do aplikacji i gęstych informacji.

**Uważaj:** Ornament sklejony z gotowych zawijasów wygląda jak zaproszenie z szablonu. Lepiej jeden własny motyw niż pięć kupionych.

```demo fonts="Federant|Gilda Display"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#dfe3c3;color:#2d3b2a;font:400 18px/1.5 "Gilda Display",serif}svg{position:absolute;inset:0}.n{position:absolute;left:56px;top:40px;display:flex;gap:30px}h1{position:absolute;left:52px;top:142px;width:430px;margin:0;font:400 76px/.98 Federant}p{position:absolute;left:56px;top:392px;width:350px;margin:0}.b{position:absolute;left:56px;top:488px;background:#a63d2f;color:#fff8e6;padding:14px 26px;border-radius:26px 4px 26px 4px}</style><div class="r"><svg width="960" height="600"><path fill="#7d9b76" d="M540 600V250Q540 40 730 40t190 210v350z"/><path fill="#f0d9a0" d="M562 600V256Q562 62 730 62t168 194v344z"/><circle cx="730" cy="250" r="112" fill="#e79c5a"/><g fill="none" stroke="#2d3b2a" stroke-linecap="round"><path stroke-width="7" d="M730 600C700 500 780 450 736 350"/><path stroke-width="6" d="M734 520C650 520 600 470 596 360c-2-40 20-60 38-44s2 44-18 36"/><path stroke-width="6" d="M746 480c70 0 118-50 122-130 2-42-24-60-40-42s0 44 20 34"/><path stroke-width="5" d="M728 590c-60-6-110-24-140-70M734 580c60-4 110-30 140-76"/></g><g stroke="#2d3b2a" stroke-width="4" stroke-linejoin="round"><path fill="#a63d2f" d="M736 352c-70-10-98-60-90-128 34 10 58 30 70 58-8-44 0-84 24-116 26 32 34 72 26 116 12-28 36-48 70-58 8 68-26 120-100 128z"/><path fill="#cf6a45" d="M736 350c-26-30-24-80 4-124 30 44 30 94-4 124z"/><path fill="#7d9b76" d="M720 470c-50 6-80-14-96-50 44-4 80 10 96 50zM758 440c44 4 74-18 86-56-42 0-74 16-86 56zM712 560c-40 16-76 8-100-22 36-14 74-8 100 22zM752 556c40 14 76 2 98-30-38-10-74-2-98 30z"/></g></svg><div class="n"><span>Herbarium Lea</span><span>Herbaty</span><span>Ogród</span><span>Koszyk</span></div><h1>Napary z ogrodu za murem</h1><p>Mak, nagietek i liść maliny. Zbieramy rano, suszymy na strychu, pakujemy w poniedziałki.</p><span class="b">Skomponuj puszkę</span></div>
```

**Prompt:** Zaprojektuj stronę [marka] w stylu Art Nouveau. Po prawej wysoki łuk z ilustracją rośliny [gatunek] w SVG: kontur #2D3B2A 4 do 7 px, płaskie wypełnienia #A63D2F, #7D9B76, #F0D9A0, łodygi wychodzą poza łuk i oplatają krawędź sekcji. Tło #DFE3C3. Tytuł Federant 76 px, tekst Gilda Display 18 px, po lewej w wąskiej kolumnie. CTA z promieniem 26px 4px 26px 4px. Separatorem sekcji jest ta sama łodyga. Ornament tylko w dwóch miejscach na ekran.

**Źródła:** [Wikipedia, Art Nouveau](https://en.wikipedia.org/wiki/Art_Nouveau) (nieotwarte)

### Modernizm połowy wieku (mid-century modern)

Meble, okładki i czołówki filmowe lat pięćdziesiątych: organiczne kształty, wycięty papier i ciepłe, trochę przygaszone kolory. Styl jest optymistyczny i domowy, a przy tym oszczędny w formie.

**Jak użyć:** Zestaw musztardę, przygaszony turkus, rudy i ciemny brąz na jasnym tle. Kształty mają być lekko krzywe, jakby wycięte nożyczkami. Ilustracje płaskie, z jednym motywem na sekcję. Krój przyjazny, o małym kontraście albo zaokrąglony szeryf.

**Przykłady:** Pasuje do mebli, wnętrz, kawy, muzyki i podcastów. Nie pasuje do produktów, które chcą być odbierane jako najnowsza technologia.

**Uważaj:** Zbyt wiele „atomowych” gwiazdek robi z tego restaurację tematyczną. Jeden cytat z epoki wystarczy.

```demo fonts="Paytone One|Mulish:wght@400;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#2f7f79;color:#fff6e2;font:400 17px/1.5 Mulish,sans-serif}svg{position:absolute;inset:0}.n{position:absolute;left:48px;right:48px;top:30px;display:flex;gap:28px;font-weight:700}.n b{margin-right:auto;font:400 25px/1 "Paytone One"}h1{position:absolute;left:46px;top:112px;margin:0;font:400 60px/1 "Paytone One";width:430px}.c{position:absolute;left:48px;bottom:42px;display:flex;gap:28px;align-items:center;color:#2b1d16}.c p{margin:0;width:205px;font-size:15px;line-height:1.4;font-weight:700}.b{background:#c8452c;color:#fff6e2;padding:15px 24px;font-weight:700}</style><div class="r"><svg width="960" height="600"><path fill="#e6aa35" d="M0 452q250-28 480-10t480-14v172H0z"/><path fill="#f4e6c6" d="M664 96q120-44 206 20t60 180-190 116-150-120 74-196z"/><g><path fill="#c8452c" d="M612 292q-6-46 34-50l26 120q70 22 170 4 34-2 38 26 2 20-26 24-110 14-198-6-28-8-32-36z"/><path fill="#a93522" d="M650 356q90 28 212 8l14 26q-120 26-222-4z"/><path stroke="#2b1d16" stroke-width="9" stroke-linecap="round" d="M676 408l-30 104M846 406l32 104M700 414l14 80M822 412l-10 80"/></g><g stroke="#2b1d16" stroke-width="6"><path d="M540 190v312M506 504h70"/></g><path fill="#e6aa35" d="M486 196l32-84h46l32 84z"/><path fill="#2b1d16" d="M908 120l5 24 24 5-24 5-5 24-5-24-24-5 24-5z"/></svg><div class="n"><b>Dom Orzech</b><span>Fotele</span><span>Lampy</span><span>Renowacja</span></div><h1>Fotel po dziadku wraca do salonu</h1><div class="c"><span class="b">Wyślij zdjęcie mebla</span><p>Wycena w dwa dni robocze, odbiór własnym busem w całym województwie.</p></div></div>
```

**Prompt:** Zaprojektuj stronę [firma] w stylu mid-century modern. Ściana #2F7F79, podłoga #E6AA35, plama #F4E6C6, akcent #C8452C, ciemny #2B1D16. Ilustracja sceny z [przedmiot] z płaskich, lekko nierównych kształtów jak wycinanka, bez cieni i gradientów. Nagłówek Paytone One 60 px, tekst Mulish 17 px. Górna i dolna część ekranu to jeden pokój, a kolejne sekcje to następne pomieszczenia z tym samym poziomem podłogi. Jeden motyw gwiazdy na całą stronę.

**Źródła:** [Wikipedia, Mid-century modern](https://en.wikipedia.org/wiki/Mid-century_modern) (nieotwarte)

## Japonia

Dwa bieguny: cisza i pustka albo mocna plama koloru. Oba biorą siłę z tego, czego nie ma.

### Japoński minimalizm (ma, wabi-sabi)

Ma to znacząca pustka, czyli przerwa, która należy do kompozycji. Wabi-sabi to uroda rzeczy niedoskonałych i nietrwałych. Razem dają stronę spokojną, asymetryczną i materialną, inną niż techniczny minimalizm.

**Jak użyć:** Zostaw co najmniej połowę ekranu pustą i ustaw treść przy krawędzi. Kolory weź z materiału: glina, len, węgiel, mech. Obiekt niech ma fakturę i nierówny brzeg. Tekst może iść pionowo (`writing-mode: vertical-rl`), ale tylko krótki.

**Przykłady:** Pasuje do ceramiki, herbaty, spa, wnętrz i kuchni. Nie pasuje do sklepów z dużą liczbą promocji.

**Uważaj:** Losowe japońskie znaki jako ozdoba są tanim chwytem. Jeśli nie znasz ich sensu, nie używaj ich.

```demo fonts="Zen Old Mincho:wght@400;600|Zen Kaku Gothic New:wght@400;500"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#cfccc4;color:#26231f;font:400 16px/1.8 "Zen Kaku Gothic New",sans-serif}svg{position:absolute;inset:0}.v{position:absolute;right:54px;top:48px;writing-mode:vertical-rl;font:400 34px/1.5 "Zen Old Mincho";margin:0}.n{position:absolute;left:54px;top:46px;line-height:2.1}.n b{font:600 20px "Zen Old Mincho";display:block;margin-bottom:10px}.t{position:absolute;left:54px;bottom:46px;width:250px}.t p{margin:0 0 14px}.t b{font-weight:500;border-bottom:1px solid #26231f;padding-bottom:4px}</style><div class="r"><svg width="960" height="600"><defs><linearGradient id="maja" x1="0" x2="1"><stop offset="0" stop-color="#6d6558"/><stop offset=".4" stop-color="#4a443b"/><stop offset="1" stop-color="#231f1b"/></linearGradient><filter id="majb" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="12"/></filter><filter id="majc"><feTurbulence baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .35 0"/><feComposite in2="SourceGraphic" operator="in"/></filter></defs><path fill="#bdb9af" d="M0 446H960v154H0z"/><ellipse cx="600" cy="480" rx="190" ry="20" fill="#0006" filter="url(#majb)"/><path id="majd" fill="url(#maja)" d="M394 296q4 116 88 172 20 12 70 13t74-12q86-58 86-176-70 16-160 15t-158-12z"/><path filter="url(#majc)" fill="#fff" opacity=".5" d="M394 296q4 116 88 172 20 12 70 13t74-12q86-58 86-176-70 16-160 15t-158-12z"/><path fill="#181512" d="M394 296q20-20 158-21t160 18q-14 16-160 17t-158-14z"/><path d="M640 300q-16 50 6 84t-10 70" fill="none" stroke="#c39a4a" stroke-width="3"/></svg><div class="n"><b>Pracownia Szron</b>Naczynia<br>Wypał<br>Wizyta</div><h1 class="v">Czarka pęknięta w piecu</h1><div class="t"><p>Złoty szew zostaje na widoku. W tym miesiącu wypaliliśmy dziewięć sztuk.</p><b>Zobacz wszystkie dziewięć</b></div></div>
```

**Prompt:** Zaprojektuj stronę [pracownia] w duchu japońskiego minimalizmu, opartą na ma i wabi-sabi. Tło #CFCCC4, tekst #26231F, akcent #C39A4A użyty raz. Co najmniej 55% ekranu puste. Zdjęcie [obiekt] poza środkiem, z widoczną fakturą. Tytuł Zen Old Mincho 34 px pionowo przy prawej krawędzi, tekst Zen Kaku Gothic New 16 px, interlinia 1.8, w lewym dolnym rogu. Link zamiast przycisku. Bez japońskich znaków jako dekoracji. Na telefonie tytuł wraca do poziomu.

**Źródła:** [Wikipedia, Wabi-sabi](https://en.wikipedia.org/wiki/Wabi-sabi) (nieotwarte) · [Wikipedia, Ma](https://en.wikipedia.org/wiki/Ma_%28negative_space%29) (nieotwarte)

### Plakat japoński z paletą Wady (Japanese poster, Sanzo Wada palette)

Sanzo Wada zebrał w latach trzydziestych setki zestawień barw, dziś znanych z książki „A Dictionary of Color Combinations”. W połączeniu z płaską formą japońskiego plakatu dają kompozycję z kilku dużych plam. Demo używa kombinacji 303: Naples Yellow, Peach Red, Deep Slate Olive i Neutral Gray.

**Jak użyć:** Weź jedną kombinację i nie dodawaj koloru. Najjaśniejszy na tło, najciemniejszy na tekst, najmocniejszy na jeden kształt i CTA. Kompozycja z trzech do pięciu plam, z motywem uciętym krawędzią. Tekst ustaw jak pieczęć, w zwartym bloku.

**Przykłady:** Pasuje do restauracji, festiwali, wydawnictw i marek z jednym wyrazistym symbolem. Nie pasuje do paneli z wieloma stanami, bo cztery barwy nie starczą na semantykę.

**Uważaj:** Sprawdź kontrast każdej pary. Peach Red na Naples Yellow nadaje się na kształt, ale nie na mały tekst.

```demo fonts="Dela Gothic One|M PLUS 1:wght@400;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fbe6a0;color:#253122;font:400 17px/1.55 "M PLUS 1",sans-serif}svg{position:absolute;inset:0}.n{position:absolute;left:44px;top:30px;right:44px;display:flex;gap:28px;font-weight:700}.n b{margin-right:auto}h1{position:absolute;left:42px;top:96px;margin:0;font:400 54px/1.08 "Dela Gothic One"}.t{position:absolute;left:44px;top:338px;width:290px;margin:0}.b{position:absolute;left:44px;bottom:44px;background:#253122;color:#fbe6a0;padding:15px 22px;font-weight:700}.w{position:absolute;right:28px;bottom:14px;padding:2px 8px;background:#253122;color:#fbe6a0;font-weight:700;font-size:15px}</style><div class="r"><svg width="960" height="600"><circle cx="640" cy="300" r="232" fill="#f15a30"/><path fill="#253122" d="M380 600q30-120 150-120 60-90 170-60 90-60 260-30v210z"/><g transform="translate(52 40)"><path fill="#b6bfc1" d="M960 118q-150-30-236 66-66 74-150 70-54-2-86-44 6 90 96 112 110 24 196-62 66-66 180-52z"/><path fill="#253122" d="M488 210q-50-30-64-78 10 90 64 78zM488 210q-60 6-94-24 40 66 94 24z"/><circle cx="548" cy="246" r="9" fill="#253122"/><path fill="none" stroke="#253122" stroke-width="5" d="M640 262q14 22 6 46M690 230q18 22 12 48M740 190q20 22 16 50M800 160q16 24 12 50M868 146q14 26 8 54"/></g><g fill="none" stroke="#b6bfc1" stroke-width="6"><path d="M450 566q30-26 60 0t60 0 60 0 60 0"/><path d="M450 530q30-26 60 0t60 0 60 0 60 0 60 0 60 0 60 0 60 0"/></g></svg><div class="n"><b>Bar Karp</b><span>Menu</span><span>Godziny</span><span>Rezerwacja</span></div><h1>Rosół<br>gotowany<br>od wczoraj</h1><p class="t">Makaron robimy o świcie. Gdy garnek się skończy, zamykamy.</p><span class="b">Zajmij stołek przy ladzie</span><span class="w">Kolory: Wada, 303</span></div>
```

**Prompt:** Zaprojektuj pierwszy ekran [marka] jak japoński plakat. Kolory wyłącznie z kombinacji Sanzo Wada 303: #FBE6A0 tło, #253122 tekst i CTA, #F15A30 jeden wielki okrąg, #B6BFC1 motyw. Ilustracja [zwierzę/przedmiot] z 3 do 5 płaskich plam w SVG, ucięta prawą krawędzią. Tytuł Dela Gothic One 62 px w trzech wierszach, tekst M PLUS 1 17 px. Bez gradientów, cieni i piątego koloru. W stopce podpis palety. Policz kontrast wszystkich par z tekstem i podaj wynik.

**Źródła:** [Zbiór danych A Dictionary of Colour Combinations](https://github.com/mattdesl/dictionary-of-colour-combinations) · [Interaktywna wersja, dblodorn/sanzo-wada](https://github.com/dblodorn/sanzo-wada)

## Luksus i rzemiosło

Dwa sposoby na pokazanie wartości: przez dystans albo przez ślad ręki.

### Luksus i moda (luxury, fashion editorial)

Domy mody sprzedają dystans. Ekran wypełnia jedno zdjęcie, nazwa stoi spokojnie, a ceny i przyciski mówią szeptem. Pewność siebie widać w tym, czego strona nie tłumaczy.

**Jak użyć:** Zdjęcie na cały ekran, tekst minimalny, nawigacja przy krawędziach. Krój o dużym kontraście kresek albo bardzo prosty grotesk, używany w dwóch wielkościach. Ruch wolny, 600 do 900 ms, i tylko przy zmianie zdjęcia. Paleta powinna wynikać ze zdjęć sezonu.

**Przykłady:** Pasuje do mody, biżuterii, perfum, hoteli i architektury wnętrz. Nie pasuje, gdy nie masz znakomitych zdjęć albo klient szuka ceny i terminu.

**Uważaj:** Dystans nie może utrudniać zakupu. Przycisk może być cichy, ale musi być czytelny i mieć pole dotyku co najmniej 44 px.

```demo fonts="Bodoni Moda:wght@400;500|Hanken Grotesk:wght@400;500"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#8fa3b5;color:#0e1216;font:400 16px/1.5 "Hanken Grotesk",sans-serif}svg{position:absolute;inset:0}.x{position:absolute}h1{position:absolute;left:0;right:0;top:20px;text-align:center;margin:0;font:400 132px/1 "Bodoni Moda";letter-spacing:-.03em}</style><div class="r"><svg width="960" height="600"><defs><linearGradient id="luxa" x2="0" y2="1"><stop offset="0" stop-color="#b9c7d3"/><stop offset="1" stop-color="#7f95a9"/></linearGradient><linearGradient id="luxb" x1="0" x2="1"><stop offset="0" stop-color="#7c1220"/><stop offset=".45" stop-color="#c3202f"/><stop offset=".7" stop-color="#8f1524"/><stop offset="1" stop-color="#4f0a14"/></linearGradient></defs><path fill="url(#luxa)" d="M0 0h960v600H0z"/></svg><h1>Morelle</h1><svg width="960" height="600"><path fill="#d8a98c" d="M456 204h50v64h-50z"/><path fill="#e2b698" d="M440 132q0-46 42-46t42 46q0 72-42 84-42-12-42-84z"/><path fill="#17110f" d="M430 158q-14-92 52-94t56 90q-8-34-34-46-40 24-66 18-4 14-8 32z"/><path fill="#d8a98c" d="M398 262q40-10 58-24h50q20 16 58 24l-20 60H418z"/><path fill="url(#luxb)" d="M392 270q34 30 90 30t90-30l22 80-40 40q10 60 70 210H336q62-150 72-210l-40-40z"/><path fill="none" stroke="#4f0a14" stroke-width="3" opacity=".6" d="M450 400q-6 100-50 200M482 400v200M516 400q8 110 48 200"/><path fill="#e2b698" d="M392 270l-24 80-26 120 22 6 44-108zM572 270l22 80 58 96-18 14-66-86z"/><path fill="#17110f" d="M632 440l34-14 26 56-40 18z"/></svg><span class="x" style="left:40px;top:180px;line-height:2.3">Kolekcja<br>Atelier<br>Salony</span><span class="x" style="right:40px;top:180px">Torba (1)</span><span class="x" style="left:40px;bottom:36px;width:220px">Suknia z krepy, ręcznie układane zakładki. 3 400 zł</span><span class="x" style="right:40px;bottom:36px;padding:12px 0;border-bottom:1px solid #0e1216;font-weight:500">Umów przymiarkę</span></div>
```

**Prompt:** Zaprojektuj stronę domu mody [marka]. Zdjęcie [plik] na cały ekran, nazwa marki Bodoni Moda 132 px za sylwetką modelki, realizacja przez wyciętą warstwę PNG. Cały pozostały tekst Hanken Grotesk 16 px w czterech rogach: menu, torba, opis z ceną, akcja. Tło i kolory z tej fotografii, bez osobnego akcentu. CTA jako tekst z linią 1 px i polem dotyku 44 px. Zmiana zdjęcia: przenikanie 800 ms ease-out, wyłączone przy prefers-reduced-motion. Bez kart, odznak i haseł promocyjnych.

**Źródła:** [Wikipedia, Didone](https://en.wikipedia.org/wiki/Didone_%28typography%29) (nieotwarte)

### Rustykalne rzemiosło (rustic, craft, heritage)

Drzeworyt, etykieta, stempel i papier pakowy. Styl opowiada, że coś powstało w konkretnym miejscu i konkretnymi rękami. Działa, bo klient szuka dowodu pochodzenia, a nie kolejnej obietnicy jakości.

**Jak użyć:** Zbuduj ekran wokół prawdziwego miejsca: nazwa wsi, zdjęcie pieca, imię piekarza. Grafika jak rycina, jednym kolorem na barwnym tle. Krój z charakterem starej etykiety w tytule, prosty w tekście. Mocne tło, na przykład rdzawe albo zielone, jest ciekawsze niż beż.

**Przykłady:** Pasuje do piekarni, serowarni, browarów, stolarzy i agroturystyki. Nie pasuje do firm, które udają tradycję. Fałszywa data założenia szybko wychodzi na jaw.

**Uważaj:** Tekstura drewna, sznurek i skrzyżowane narzędzia w kółku to zużyty zestaw. Zastąp je rysunkiem tego, co naprawdę robisz.

```demo fonts="Rye|Bitter:wght@400;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#9c3f1e;color:#fbeed3;font:400 18px/1.5 Bitter,serif}svg{position:absolute;inset:0}.n{position:absolute;left:48px;right:48px;top:30px;display:flex;gap:28px;font-weight:600}.n b{margin-right:auto;font:400 25px/1 Rye}h1{position:absolute;left:46px;top:112px;margin:0;font:400 62px/1.05 Rye;width:460px}p{position:absolute;left:48px;top:392px;width:360px;margin:0}.b{position:absolute;left:48px;top:502px;background:#fbeed3;color:#5e2210;padding:14px 22px;font-weight:600}</style><div class="r"><svg width="960" height="600"><g fill="none" stroke="#fbeed3" stroke-width="4" stroke-linecap="round"><path fill="#7e2f14" d="M520 600V300Q520 130 710 130t190 170v300"/><path stroke-width="3" d="M520 340h-22M520 400h-30M520 460h-22M520 520h-30M900 340h22M900 400h30M900 460h22M900 520h30M560 200l-22-18M620 154l-14-26M710 130V98M800 154l14-26M860 200l22-18"/><path fill="#3d1409" d="M580 520V360q0-120 130-120t130 120v160z"/><path fill="#fbeed3" stroke="#3d1409" d="M604 500q-8-96 106-98t108 98q-106 26-214 0z"/><path stroke="#9c3f1e" stroke-width="6" d="M650 428q24 26 14 64M698 414q26 32 16 84M748 418q24 30 18 78"/><path stroke-width="3" d="M600 520h220M610 536h200M630 552h160"/><path stroke="#f0a94a" stroke-width="5" d="M616 380q-10-40 14-66 0 28 18 44M690 350q-14-40 16-76 0 34 22 50M770 380q-6-36 20-60 0 26 16 40"/></g><path fill="#5e2210" d="M500 566h420v34H500z"/></svg><div class="n"><b>Piec Zawoja</b><span>Chleby</span><span>Kiedy pieczemy</span><span>Dojazd</span></div><h1>Chleb wychodzi o szóstej rano</h1><p>Żyto od sąsiada, zakwas z 2011 roku, bukowe drewno. Pieczemy we wtorki, czwartki i soboty.</p><span class="b">Odłóż mi bochenek na sobotę</span></div>
```

**Prompt:** Zaprojektuj stronę [wytwórca] z [miejscowość] w stylu rzemieślniczej etykiety. Tło #9C3F1E, jeden kolor rysunku #FBEED3, ciemny #3D1409, mały akcent ognia #F0A94A. Po prawej ilustracja [piec/warsztat] jak drzeworyt: linie 3 do 5 px, kreskowanie zamiast cieni. Tytuł Rye 62 px z faktem z życia firmy, tekst Bitter 18 px. Używaj tylko prawdziwych informacji: [dni, surowce, daty]. CTA to konkretna rezerwacja. Bez tekstur drewna, sznurków i okrągłych pseudostempli.

**Źródła:** [Wikipedia, Woodcut](https://en.wikipedia.org/wiki/Woodcut) (nieotwarte)

## Filmy i wykłady

- [It's time to talk about these UI trends](https://www.youtube.com/watch?v=TBOmUuG-9BY) | Juxtopposed | przegląd trendów wizualnych w interfejsach
- [Complete Layout Guide](https://www.youtube.com/watch?v=MlsV3hu84as) | Flux Academy | układ i siatka, przydatne do stylu szwajcarskiego i editorialu
- [Achieving balance in (web) design](https://www.youtube.com/watch?v=fclfvv-DhE4) | Flux Academy | równowaga w kompozycji
- [Brutalism Graphic Design: Why It's Ugly, Bold, and Trending in 2025!](https://www.youtube.com/watch?v=0BTp6w5yhhw) | Spoon Graphics | brutalizm w grafice
- [Brutalist Vs Anti-Design](https://www.youtube.com/watch?v=4DrdDq6Y0Ig) | Satori Graphics | różnica między brutalizmem a antydesignem
- [Neo Brutalist Web Design Tutorial in 5 Minutes](https://www.youtube.com/watch?v=QVvyiSkGcFM) | WebCraftingWizards | neo-brutalizm krok po kroku
- [The Easy Way to Fix Boring UIs](https://www.youtube.com/watch?v=wcZ6jSlZqDc) | Sajid | jak dodać charakter nudnemu interfejsowi

## Czytaj dalej

- [Grid Systems in Graphic Design](https://www.untitledui.com/blog/ui-design-books) | Josef Müller-Brockmann | książka o budowaniu układu na siatce, opis na liście Untitled UI
- [The Visual History of Type](https://www.untitledui.com/blog/ui-design-books) | Paul McNeil | historia krojów pisma, pomocna przy doborze fontu do epoki
- [Thinking with Type](https://www.untitledui.com/blog/ui-design-books) | Ellen Lupton | typografia, hierarchia i odstępy
- [Web Design Trends 2026](https://theplusaddons.com/blog/web-design-trends-2026/) | The Plus Addons | gdzie sprawdza się neo-brutalizm, a gdzie nie
- [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | VoltAgent | gotowe opisy stylu znanych marek dla agentów kodujących
