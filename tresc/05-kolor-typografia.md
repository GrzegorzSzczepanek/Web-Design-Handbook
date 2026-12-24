# Kolor, typografia i układ

Kolor, krój i odstępy decydują o tym, czy strona wygląda na przemyślaną, zanim ktokolwiek przeczyta pierwsze zdanie. Ten rozdział daje Ci słowa i liczby, którymi możesz to opisać modelowi. Najważniejsza zasada brzmi: najpierw ustal mały zestaw decyzji (kilka ról koloru, jeden lub dwa kroje, jedna skala odstępów), a potem trzymaj się go wszędzie. Większość wrażenia "to zrobiło AI" bierze się z tego, że każda sekcja wymyśla te wartości od nowa.

## Kolor

Dobra paleta to nie zbiór ładnych próbek, tylko podział pracy między kilka kolorów.

### Role kolorów i tokeny (color roles, design tokens)

Kolor w interfejsie potrzebuje roli, a nie tylko nazwy. Zmienna `--blue-500` nie mówi, gdzie jej użyć, a `--accent` mówi od razu. Role wystarczą, żeby zmienić całą paletę w jednym miejscu, i są najlepszą obroną przed modelem, który dokłada szósty odcień szarości.

**Jak użyć:** Zacznij od dziewięciu ról: tło, powierzchnia, tekst, tekst drugorzędny, obramowanie, akcent, tekst na akcencie, błąd, sukces. Trzymaj dwa poziomy: surowe kolory (np. `--wada-peach`) i role, które się do nich odwołują (`--accent: var(--wada-peach)`). Komponenty używają wyłącznie ról.

**Przykłady:** Format DESIGN.md od Google robi dokładnie to: tokeny w nagłówku pliku i odwołania w stylu `{colors.primary}` w opisach komponentów.

**Uważaj:** Akcent zużyty na ikony, nagłówki i ozdoby przestaje pokazywać, gdzie kliknąć.

```demo fonts="Archivo:wdth,wght@112,500;112,800"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;display:grid;grid-template-columns:340px 1fr;font:500 17px/1.4 Archivo,sans-serif;color:#253122;background:#fbf6e6}.l{background:#253122;color:#fbe6a0;padding:40px 32px}.l b{font:800 34px/1.05 Archivo;font-stretch:112%;display:block;margin-bottom:26px}.k{display:flex;align-items:center;gap:14px;padding:9px 0}.k i{width:38px;height:38px;border-radius:50%;box-shadow:0 0 0 2px #fbe6a055}.m{padding:56px 60px}.m h2{font:800 54px/1 Archivo;margin:0 0 16px}.m p{margin:0 0 26px;color:#5a6350;font-size:19px;max-width:23em}.b{display:inline-block;background:#f15a30;color:#1c0d06;padding:15px 24px;font-weight:800;border-radius:4px}.c{margin-top:44px;background:#fff;border:1px solid #d9d3bd;border-radius:4px;padding:20px 24px;display:flex;justify-content:space-between}.c span{color:#5a6350}</style><div class="r"><div class="l"><b>Sześć ról, jeden akcent</b><div class="k"><i style="background:#fbf6e6"></i>tło strony</div><div class="k"><i style="background:#fff"></i>powierzchnia</div><div class="k"><i style="background:#253122"></i>tekst</div><div class="k"><i style="background:#5a6350"></i>tekst drugorzędny</div><div class="k"><i style="background:#d9d3bd"></i>obramowanie</div><div class="k"><i style="background:#f15a30"></i>akcent, tylko akcje</div></div><div class="m"><h2>Miód prosto z pasieki</h2><p>Zbieramy go od maja do sierpnia i rozlewamy w dniu zamówienia.</p><span class="b">Zamów słoik</span><div class="c"><div>Miód lipowy, 900 g<br><span>zostało 14 słoików</span></div><b>48 zł</b></div></div></div>
```

```css
:root{
  --wada-peach:#f15a30; --wada-olive:#253122;
  --bg:#fbf6e6; --surface:#fff; --text:var(--wada-olive);
  --muted:#5a6350; --border:#d9d3bd;
  --accent:var(--wada-peach); --on-accent:#1c0d06;
}
```

**Prompt:** Zdefiniuj kolory projektu [nazwa] jako tokeny w dwóch warstwach: surowe kolory z palety [lista hex] i role (bg, surface, text, muted, border, accent, on-accent, error, success). Komponenty mogą używać wyłącznie ról. Akcent rezerwuję dla głównej akcji na ekranie. Pokaż tabelę ról z kontrastem tekstu do tła, a jeśli brakuje roli, zapytaj, zamiast dodawać nowy kolor.

**Źródła:** [Google Labs, specyfikacja DESIGN.md](https://raw.githubusercontent.com/google-labs-code/design.md/main/docs/spec.md) · [Evil Martians, OKLCH in CSS](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl)

### Proporcje dominacji koloru (color dominance, 60-30-10)

Ta sama paleta wygląda spokojnie albo krzykliwie zależnie od tego, ile miejsca dostaje każdy kolor. Jeden kolor powinien wyraźnie rządzić, drugi go wspierać, a trzeci pojawiać się rzadko. Równe porcje trzech kolorów sprawiają, że oko nie wie, na czym się oprzeć.

**Jak użyć:** Potraktuj 60, 30 i 10 procent jako punkt startowy, a nie prawo. Zdecyduj, czy dominuje neutralne tło, czy prawdziwy kolor: zielona, czerwona albo żółta strona od krawędzi do krawędzi zapada w pamięć mocniej niż biała z kolorowym przyciskiem. Zmruż oczy i sprawdź, czy nadal widzisz jeden kolor główny.

**Przykłady:** Cookbook Claude'a radzi to samo innymi słowami: kolory dominujące z ostrym akcentem działają lepiej niż paleta rozłożona po równo.

**Uważaj:** Zasada bywa krytykowana, bo prowadzi do nudnych, identycznych stron. Świadomie zaplanowana strona w 90 procentach jednego koloru jest w porządku.

```demo fonts="Barlow Condensed:wght@600;800|Barlow:wght@500"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;display:grid;grid-template-columns:1fr 1fr 1fr;font:500 17px/1.4 Barlow,sans-serif}.p{padding:34px 30px;position:relative;overflow:hidden}.p h3{font:800 62px/.88 "Barlow Condensed";margin:0 0 14px;text-transform:none}.p p{margin:0;max-width:14em}.q{position:absolute;left:0;right:0;bottom:0;padding:22px 30px;font:600 24px/1.1 "Barlow Condensed"}.a{background:#0093a5;color:#04222a}.a .q{background:#f9c1ce;height:180px}.a .d{position:absolute;right:26px;bottom:150px;width:62px;height:62px;border-radius:50%;background:#fff200}.b{background:linear-gradient(#0093a5 0 37%,#f9c1ce 37% 68%,#fff200 68%);color:#04222a}.c{background:#f9c1ce;color:#3d0c1c}.c .q{background:#0093a5;color:#fff;height:62px}.c .d{position:absolute;right:26px;bottom:90px;width:90px;height:90px;border-radius:50%;background:#fff200}</style><div class="r"><div class="p a"><h3>Turkus prowadzi</h3><p>Jeden kolor zajmuje większość pola, róż go wspiera.</p><i class="d"></i><div class="q">60 / 30 / 10</div></div><div class="p b"><h3>Nikt nie prowadzi</h3><p>Trzy równe pasy walczą ze sobą i nic nie jest ważne.</p><div class="q">33 / 33 / 33</div></div><div class="p c"><h3>Róż prowadzi</h3><p>Te same barwy, zupełnie inny nastrój strony.</p><i class="d"></i><div class="q">85 / 10 / 5</div></div></div>
```

**Prompt:** Z palety [hex, hex, hex] zrób trzy wersje tego samego hero dla [produkt]: w każdej dominuje inny kolor, zajmując ponad połowę powierzchni aż do krawędzi ekranu, drugi wspiera go w dużych płaskich polach, a trzeci pojawia się tylko na głównym przycisku. Nie dodawaj innych kolorów poza neutralnymi wyprowadzonymi z dominującego.

**Źródła:** [Claude Cookbook, frontend aesthetics](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics)

### Metoda Sanzo Wady w interfejsie (Sanzo Wada color combinations)

Sanzo Wada zebrał 348 zestawień dwóch, trzech i czterech kolorów, ułożonych ze 159 barw. Ich siła leży w tym, że łączą barwy, których sam byś nie zestawił, na przykład pudrowy róż z fioletem i chłodną szarością. Książka powstała dla druku i tkanin, więc nie mówi, który kolor jest tekstem, a który tłem. To musisz dopisać sam.

**Jak użyć:** Ułóż kolory zestawienia od najjaśniejszego do najciemniejszego. Najciemniejszy zrób tekstem, a jeśli za słabo kontrastuje, przyciemnij go z zachowaniem odcienia. Najjaśniejszy rozjaśnij do tła strony. Najbardziej nasycony daj na akcję. Czwarty zostaje na duże pole, obramowania albo ilustracje. Zmieniaj jasność, a odcień zostawiaj w spokoju, bo to on niesie charakter zestawienia.

**Przykłady:** Kombinacja 303 to Naples Yellow `#fbe6a0`, Peach Red `#f15a30`, Deep Slate Olive `#253122` i Neutral Gray `#b6bfc1`. Oliwka jest gotowym kolorem tekstu, czerwień akcentem, żółć polem, a szarość linią.

**Uważaj:** Zestawienia bez ciemnego koloru, na przykład 176, dają piękne tła i nieczytelny tekst. Dołóż wtedy jeden bardzo ciemny ton z odcieniem któregoś z nich.

```demo fonts="Young Serif|Karla:wght@400;700"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fbe6a0;color:#253122;font:400 18px/1.45 Karla,sans-serif}.n{display:flex;justify-content:space-between;padding:24px 44px;font-weight:700}h1{font:400 78px/.96 "Young Serif",serif;margin:26px 0 0 44px;width:560px}.t{margin:22px 0 0 44px;width:390px}.b{position:absolute;left:44px;bottom:44px;background:#f15a30;color:#1f0b04;font-weight:700;padding:16px 26px}.v{position:absolute;right:0;top:0;width:330px;height:600px;background:#253122}.s{position:absolute;right:70px;top:96px;width:250px;height:250px;border-radius:50%;background:#f15a30}.g{position:absolute;right:0;bottom:0;width:470px;height:150px;background:#b6bfc1}.o{position:absolute;right:120px;bottom:96px;width:150px;height:170px;background:#fbe6a0;border-radius:18px 18px 70px 70px}.o:before{content:"";position:absolute;left:-10px;right:-10px;top:-14px;height:26px;background:#253122;outline:3px solid #fbe6a0;border-radius:13px}.x{position:absolute;right:24px;bottom:18px;font-weight:700}</style><div class="r"><div class="v"></div><i class="s"></i><div class="g"></div><i class="o"></i><div class="n"><span>Piec Żółty</span></div><h1>Ceramika na co dzień</h1><p class="t">Kubki, misy i czajniki wypalane w Bolesławcu, po dwadzieścia sztuk w serii.</p><span class="b">Zobacz serię jesienną</span><span class="x">Wada 303</span></div>
```

**Prompt:** Weź kombinację Sanzo Wady nr [numer]: [nazwy i hex]. Przypisz każdej barwie rolę w interfejsie: tło, tekst, akcent, pole lub linia. Odcienie zostaw bez zmian, dostosuj tylko jasność i nasycenie w OKLCH tak, żeby tekst miał co najmniej 4,5:1. Pokaż oryginał obok wersji po dostosowaniu i zbuduj na tym hero dla [produkt], w którym barwy leżą w dużych, płaskich polach.

**Źródła:** [Zbiór danych Sanzo Wady, Matt DesLauriers](https://github.com/mattdesl/dictionary-of-colour-combinations) · [Interaktywna wersja, Dain M. Blodorn Kim](https://github.com/dblodorn/sanzo-wada)

### Skale w OKLCH (OKLCH, perceptual color scale)

OKLCH zapisuje kolor jako jasność, nasycenie i odcień, tak jak widzi je oko. W HSL żółty i niebieski o tej samej jasności wyglądają zupełnie inaczej, a w OKLCH naprawdę są podobnie jasne. Dzięki temu możesz zrobić skalę odcieni jednym wzorem i zamieniać barwy bez psucia kontrastu.

**Jak użyć:** Ustal odcień, a potem schodź jasnością od około 0,97 do 0,20. Nasycenie trzymaj najwyższe w środku skali i zmniejszaj przy końcach. Stany hover licz względem koloru bazowego, na przykład `calc(l - 0.06)`. Jasność w `calc()` zapisuj jako liczbę, nie procent.

**Uważaj:** Część bardzo nasyconych wartości istnieje tylko na ekranach P3 i na zwykłym monitorze zostanie przycięta. Daj wersję sRGB, a mocniejszą w `@media (color-gamut: p3)`. Kontrast i tak trzeba sprawdzić osobno.

```demo fonts="Martian Mono:wght@400;700|Hanken Grotesk:wght@700"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;color:#14110f;font:400 15px/1.3 "Martian Mono",monospace;padding:34px 40px}h2{font:700 40px/1 "Hanken Grotesk";margin:0 0 24px}.w{display:grid;grid-template-columns:110px repeat(8,1fr);height:128px}.w+.w{margin-top:18px}.w b{align-self:center}.w i{display:flex;align-items:end;padding:10px;font-style:normal}.w i:nth-child(n+6){color:#fff}</style><div class="r"><h2>Ta sama jasność, trzy odcienie</h2><div class="w"><b>h 35</b><i style="background:oklch(.96 .02 35)">.96</i><i style="background:oklch(.88 .07 35)">.88</i><i style="background:oklch(.78 .13 35)">.78</i><i style="background:oklch(.68 .19 35)">.68</i><i style="background:oklch(.56 .18 35)">.56</i><i style="background:oklch(.45 .14 35)">.45</i><i style="background:oklch(.34 .10 35)">.34</i><i style="background:oklch(.22 .05 35)">.22</i></div><div class="w"><b>h 150</b><i style="background:oklch(.96 .02 150)">.96</i><i style="background:oklch(.88 .07 150)">.88</i><i style="background:oklch(.78 .13 150)">.78</i><i style="background:oklch(.68 .16 150)">.68</i><i style="background:oklch(.56 .14 150)">.56</i><i style="background:oklch(.45 .11 150)">.45</i><i style="background:oklch(.34 .08 150)">.34</i><i style="background:oklch(.22 .05 150)">.22</i></div><div class="w"><b>h 265</b><i style="background:oklch(.96 .02 265)">.96</i><i style="background:oklch(.88 .06 265)">.88</i><i style="background:oklch(.78 .11 265)">.78</i><i style="background:oklch(.68 .16 265)">.68</i><i style="background:oklch(.56 .20 265)">.56</i><i style="background:oklch(.45 .20 265)">.45</i><i style="background:oklch(.34 .15 265)">.34</i><i style="background:oklch(.22 .08 265)">.22</i></div></div>
```

```css
:root{--accent:oklch(.62 .19 35)}
.btn{background:var(--accent)}
.btn:hover{background:oklch(from var(--accent) calc(l - .06) c h)}
.btn-soft{background:color-mix(in oklab,var(--accent) 14%,var(--bg))}
```

**Prompt:** Zbuduj w OKLCH skalę 9 odcieni dla koloru [hex]. Odcień zostaje stały, jasność schodzi od 0,97 do 0,20, a nasycenie maleje przy obu końcach. Zapisz ją jako zmienne CSS, dodaj hover i pressed przez relative color syntax, a wartości spoza sRGB zastąp najbliższymi dostępnymi. Zaznacz, które pary odcieni mają co najmniej 4,5:1.

**Źródła:** [Evil Martians, OKLCH in CSS](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl) · [web.dev, Color themes with Baseline CSS features](https://web.dev/articles/baseline-in-action-color-theme)

### Kontrast tekstu i elementów (contrast ratio, WCAG AA)

Kontrast mówi, jak bardzo tekst odróżnia się od tła. To jedyna cecha koloru, którą da się sprawdzić liczbą, i jedna z najczęściej psutych, bo jasnoszary tekst na białym wygląda elegancko na monitorze projektanta i znika na telefonie w słońcu.

**Jak użyć:** Przyjmij 4,5:1 dla zwykłego tekstu oraz 3:1 dla dużych nagłówków, ikon i ramek pól. Szary `#767676` na bieli ma 4,54:1 i jest najjaśniejszą bezpieczną szarością, a `#999999` ma tylko 2,85:1. Na pomarańczowym `#f59e0b` biały tekst ma 2,15:1, a prawie czarny ponad 8:1, więc jasny akcent potrzebuje ciemnego napisu.

**Uważaj:** Szary tekst na kolorowym tle wygląda jak brudny. Refactoring UI radzi wziąć zamiast tego odcień z rodziny tła.

```demo fonts="Onest:wght@400;600;800"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;display:grid;grid-template:1fr 1fr/1fr 1fr;font:400 17px/1.45 Onest,sans-serif}.p{padding:38px 42px;position:relative}.p b{font:800 34px/1.1 Onest;display:block;margin-bottom:10px}.p em{position:absolute;right:30px;bottom:26px;font:800 46px/1 Onest;font-style:normal}.u{display:inline-block;margin-top:16px;padding:12px 20px;font-weight:600;border-radius:8px}</style><div class="r"><div class="p" style="background:#fff;color:#999"><b>Warsztat rowerowy</b>Przegląd wiosenny robimy w dwa dni robocze.<em>2,85</em></div><div class="p" style="background:#fff;color:#4a4f55"><b style="color:#14181c">Warsztat rowerowy</b>Przegląd wiosenny robimy w dwa dni robocze.<em style="color:#14181c">8,3</em></div><div class="p" style="background:#f59e0b;color:#fff"><b>Umów przegląd</b>Biały napis na jasnym akcencie.<br><span class="u" style="border:2px solid #fff">Wybierz termin</span><em>2,15</em></div><div class="p" style="background:#f59e0b;color:#1c1a17"><b>Umów przegląd</b>Ciemny napis na tym samym akcencie.<br><span class="u" style="background:#1c1a17;color:#ffc65c">Wybierz termin</span><em>8,08</em></div></div>
```

**Prompt:** Sprawdź kontrast wszystkich par tekst i tło w [plik lub adres], w obu motywach oraz w stanach hover, disabled i placeholder. Wypisz w tabeli te poniżej 4,5:1 dla tekstu i 3:1 dla dużych nagłówków, ikon i ramek pól. Zaproponuj poprawki, które zmieniają tylko jasność, a odcień marki zostawiają.

**Źródła:** [W3C, What's New in WCAG 2.2](https://w3.org/WAI/standards-guidelines/wcag/new-in-22/) · [W3C, Contrast Minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) (nieotwarte) · [Refactoring UI, 7 Practical Tips](https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886)

### Neutralne z odcieniem (tinted neutrals)

Szarości zajmują większość typowego interfejsu, więc to one ustalają temperaturę strony. Neutralny kolor z odrobiną barwy marki wiąże całość, a czysta czerń, biel i szarość wyglądają na niedokończone.

**Jak użyć:** Weź odcień dominującego koloru i ustaw w OKLCH nasycenie około 0,005 do 0,02. Zrób jedną skalę: tło, powierzchnia, linia, tekst drugorzędny, tekst. Nie mieszaj ciepłych szarości z chłodnymi na jednej stronie.

**Przykłady:** W palecie „Szyb” tekst `#1E2A30` jest grafitem z odcieniem stali, a w „Porcelanie” tło `#F6F7F9` jest chłodną bielą.

**Uważaj:** Krem z szeryfem i terakotą stał się drugim najczęstszym podpisem AI po fioletowym gradiencie. Odcień neutralnych bierz z palety projektu, a nie z nawyku.

**Prompt:** Zastąp wszystkie czyste szarości, czerń i biel w [plik] pięciostopniową skalą neutralnych z odcieniem koloru [hex]. Nasycenie w OKLCH trzymaj między 0,005 a 0,02. Pokaż starą i nową wersję obok siebie i podaj kontrast tekstu do tła.

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns) · [Evil Martians, OKLCH in CSS](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl)

### Ciemny motyw (dark mode, surface elevation)

Ciemny motyw to osobna paleta z tymi samymi rolami, a nie odwrócone kolory. Na ciemnym tle cienie prawie nie działają, więc wysokość pokazujesz jaśniejszą powierzchnią: im bliżej użytkownika, tym jaśniej.

**Jak użyć:** Zaplanuj trzy poziomy powierzchni. Akcent rozjaśnij i lekko zgaś, bo mocno nasycone barwy świecą na ciemnym. Tekst ustaw na złamaną biel, cienkie grubości podnieś o stopień. W CSS trzymaj obie wartości w jednej linii przez `light-dark()`.

**Przykłady:** Spotify układa trzy warstwy: `#000000`, `#121212` i `#1F1F1F`. Linear używa prawie czarnego tła i lawendowego akcentu tylko na kilku elementach.

**Uważaj:** Granatowe tło z neonową poświatą jest dziś domyślnym wyglądem AI. Ciemny motyw wybierz wtedy, gdy produktu używa się wieczorem albo przy obrazie i dźwięku.

```demo fonts="Sora:wght@400;600"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#14100f;color:#efe6df;font:400 17px/1.4 Sora,sans-serif;display:grid;grid-template-columns:230px 1fr}.s{padding:32px 26px;color:#b3a59b}.s b{color:#efe6df;font-size:22px;display:block;margin-bottom:26px}.s p{margin:0;padding:11px 14px}.s .o{background:#2b2320;color:#efe6df;border-radius:8px}.m{background:#1f1917;margin:16px 16px 16px 0;border-radius:14px;padding:32px 36px}.h{display:flex;gap:28px;align-items:end;margin-bottom:26px}.c{width:178px;height:178px;border-radius:8px;background:radial-gradient(circle at 68% 30%,#ffb489 0 22%,transparent 22.5%),linear-gradient(#7c3b4a 0 58%,#3a2036 58%)}h2{font:600 46px/1.05 Sora;margin:0 0 8px}.g{color:#b3a59b}.t{display:grid;grid-template-columns:40px 1fr 60px;padding:13px 14px;border-radius:8px}.t.o{background:#2f2623}.t.o span{color:#ffb489}.f{position:absolute;left:300px;right:70px;bottom:40px;background:#3b302c;border-radius:12px;padding:16px 22px;display:flex;align-items:center;gap:20px}.f i{flex:1;height:5px;border-radius:3px;background:linear-gradient(90deg,#ffb489 38%,#5b4d47 38%)}.f u{width:42px;height:42px;border-radius:50%;background:#ffb489;clip-path:none}</style><div class="r"><div class="s"><b>Nocna Fala</b><p class="o">Audycje</p><p>Archiwum</p><p>Zapisane</p><p>Prowadzący</p></div><div class="m"><div class="h"><i class="c"></i><div><h2>Zmierzch nad Odrą</h2><div class="g">Audycja 41, prowadzi Lena Wrońska</div></div></div><div class="t"><span class="g">1</span><span>Pierwszy prom</span><span class="g">4:12</span></div><div class="t o"><span>2</span><span>Mgła na bulwarach</span><span>6:38</span></div><div class="t"><span class="g">3</span><span>Ostatni tramwaj</span><span class="g">5:05</span></div></div><div class="f"><u></u><span>Mgła na bulwarach</span><i></i><span>2:31</span></div></div>
```

```css
:root{color-scheme:light dark;
  --bg:light-dark(#fbf7f3,#14100f);
  --surface:light-dark(#fff,#1f1917);
  --raised:light-dark(#fff,#2b2320);
  --accent:light-dark(#b8431f,#ffb489)}
```

**Prompt:** Zaprojektuj ciemny motyw dla [projekt] z tych samych ról co jasny. Nie odwracaj kolorów. Użyj trzech poziomów powierzchni, w których wyższy element jest jaśniejszy, akcent [hex] rozjaśnij i zmniejsz jego nasycenie, a tekst ustaw na złamaną biel. Bez poświaty i neonów. Zapisz wartości przez light-dark() i podaj kontrast każdej pary.

**Źródła:** [LogRocket, Dark mode UI best practices](https://blog.logrocket.com/ux-design/dark-mode-ui-design-best-practices-and-examples/) · [web.dev, Color themes with Baseline CSS features](https://web.dev/articles/baseline-in-action-color-theme) · [Apple HIG, Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode.md) (nieotwarte)

### Kolory stanów (semantic colors, status colors)

Sukces, ostrzeżenie, błąd i informacja mają zwyczajowe barwy, których użytkownik nie musi się uczyć. Zadaniem projektu jest dopasować je do palety tak, żeby były rozpoznawalne i nie wyglądały na wklejone z innego systemu.

**Jak użyć:** Dla każdego stanu przygotuj trzy odcienie: blade tło, kolor ramki lub ikony i ciemny tekst. Zawsze dodaj ikonę i słowo, bo część osób nie odróżnia czerwieni od zieleni. Przycisk niszczący zrób czerwony dopiero tam, gdzie jest główną akcją, na przykład w oknie usuwania konta.

**Uważaj:** Gdy kolor marki jest czerwony, błąd wygląda jak marka. Przesuń wtedy błąd w stronę karminu i zawsze dawaj ikonę.

**Prompt:** Dodaj do palety [hex marki] cztery stany: sukces, ostrzeżenie, błąd i informacja. Każdy ma mieć tło, ramkę i tekst z kontrastem co najmniej 4,5:1 oraz jasność i nasycenie dopasowane do reszty palety. W komunikatach stan pokazuj też ikoną i słowem. Sprawdź, czy błąd odróżnia się od koloru marki.

**Źródła:** [Refactoring UI, 7 Practical Tips](https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886) · [W3C, Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) (nieotwarte)

### Gradient i tekstura z powodem (purposeful gradients, grain)

Gradient działa, gdy coś przedstawia: niebo o świcie, metal, szkło, światło lampy. Wtedy dodaje głębi. Gradient położony na przycisku albo na słowie w nagłówku nic nie znaczy i od lat jest pierwszym podpisem szablonu.

**Jak użyć:** Łącz barwy sąsiadujące na kole i mieszaj je w `oklab` lub `oklch`, żeby środek nie szarzał. Dodaj drobny szum o sile kilku procent, bo ukrywa paski. Zostaw gradient w jednym miejscu na stronie i nie kładź na nim długiego tekstu.

**Przykłady:** Stripe zbudował rozpoznawalność na siatce gradientowej w górnej części strony, a reszta jego interfejsu jest spokojna.

**Uważaj:** Fiolet do niebieskiego na białym tle, gradientowy tekst i rozmyte plamy w tle to trzy rzeczy, które warto wpisać na listę zakazów.

```demo fonts="Newsreader:opsz,wght@6..72,300;6..72,500|Schibsted Grotesk:wght@500"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:linear-gradient(in oklch,#17324f 0%,#4d6b86 34%,#e59a78 63%,#f8d9a6 78%);color:#fff;font:500 18px/1.45 "Schibsted Grotesk",sans-serif}.g{position:absolute;inset:0;width:100%;height:100%;mix-blend-mode:soft-light;opacity:.5}.h{position:absolute;inset:auto 0 0;height:230px;width:100%}h1{position:absolute;left:52px;top:78px;margin:0;font:300 92px/.95 Newsreader,serif;width:700px}.t{position:absolute;left:56px;top:300px;width:400px;margin:0}.n{position:absolute;left:56px;top:28px;right:52px;display:flex;justify-content:space-between}.b{position:absolute;left:56px;bottom:46px;background:#f8d9a6;color:#122033;padding:15px 24px;border-radius:40px}</style><div class="r"><svg class="g"><filter id="szum5"><feTurbulence baseFrequency=".8" numOctaves="2"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 1.4 0 0 0 -.3"/></filter><rect width="100%" height="100%" filter="url(#szum5)"/></svg><svg class="h" viewBox="0 0 960 230" preserveAspectRatio="none"><path d="M0 120 150 60l120 50L420 20l170 90 130-50 240 80v90H0z" fill="#8c5a5f"/><path d="M0 170l190-60 160 50 180-70 200 80 230-50v110H0z" fill="#3c3148"/><path d="M0 205l260-40 240 35 220-35 240 30v35H0z" fill="#14182b"/></svg><div class="n"><span>Schronisko Pod Granią</span><span>1 214 m n.p.m.</span></div><h1>Świt widać stąd pierwszy</h1><p class="t">Dwanaście pokoi, wspólna kuchnia i szlak zaczynający się za progiem.</p><span class="b">Sprawdź wolne noclegi</span></div>
```

**Prompt:** Zrób tło hero dla [projekt], w którym gradient przedstawia [zjawisko, np. niebo o świcie nad morzem]. Użyj trzech lub czterech sąsiadujących barw mieszanych w oklch i drobnego szumu z feTurbulence o sile około 5%. Gradient ma się pojawić tylko tutaj. Bez gradientowego tekstu, bez fioletu przechodzącego w błękit i bez rozmytych kul. Sprawdź kontrast tekstu w najjaśniejszym miejscu pod nim.

**Źródła:** [Claude Cookbook, frontend aesthetics](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics) · [prg.sh, Why Your AI Keeps Building the Same Purple Gradient Website](https://prg.sh/ramblings/Why-Your-AI-Keeps-Building-the-Same-Purple-Gradient-Website) · [Analiza stylu Stripe, awesome-design-md](https://github.com/VoltAgent/awesome-design-md/blob/main/design-md/stripe/DESIGN.md)

### Skąd brać palety (palette sourcing)

Generator losuje kolory, które do siebie pasują, ale nic nie mówią o Twoim temacie. Paleta wzięta z rzeczy, o której jest strona, od razu ma uzasadnienie i trudniej ją pomylić z cudzą.

**Jak użyć:** Szukaj w tej kolejności: przedmiot i jego materiały (cegła, glazura, etykieta), miejsce, epoka lub ruch w sztuce, wreszcie słownik zestawień taki jak Sanzo Wada. Zrób zdjęcie, pobierz z niego cztery lub pięć barw i przypisz im role. Generator zostaw do poprawiania jasności.

**Przykłady:** Paleta „Porcelana” wziął kobalt z wałbrzyskiej porcelany, a zieleń z okolicznych gór.

**Uważaj:** Prośba "dobierz ładną paletę" kończy się średnią z internetu, czyli indygo. Podaj źródło, a nie przymiotnik.

**Prompt:** Zaproponuj trzy palety dla [projekt], każdą wyprowadzoną z innego konkretnego źródła: materiału związanego z tematem, miejsca [lokalizacja] i wybranej epoki w grafice. Przy każdej napisz, skąd pochodzi każdy kolor, jaką ma rolę i jaki ma kontrast z tłem. Nie proponuj indygo, fioletu z niebieskim ani kremu z terakotą.

**Źródła:** [prg.sh, Why Your AI Keeps Building the Same Purple Gradient Website](https://prg.sh/ramblings/Why-Your-AI-Keeps-Building-the-Same-Purple-Gradient-Website) · [Zbiór danych Sanzo Wady](https://github.com/mattdesl/dictionary-of-colour-combinations)

## Typografia

Krój pisma robi z tym samym układem więcej niż jakikolwiek efekt, a przy polskim tekście trzeba jeszcze sprawdzić znaki.

### Wybór kroju (typeface selection, latin-ext)

Krój ma pasować do tematu i mieć komplet potrzebnych znaków. Najłatwiej zacząć od pytania, jak wyglądają prawdziwe napisy w tym świecie: na tablicy dworcowej, etykiecie słoika, okładce książki. To daje kierunek, którego model sam nie wymyśli.

**Jak użyć:** Weź jeden krój z charakterem do nagłówków i jeden spokojny do czytania, albo jedną rodzinę w skrajnych grubościach. Dwa kroje to dużo. Sprawdź zdanie "Zażółć gęślą jaźń" we wszystkich grubościach, wersalikach i kursywie, a w Google Fonts wybieraj rodziny z zestawem `latin-ext`. Ładuj tylko te grubości, których używasz.

**Uważaj:** Inter, Roboto i Space Grotesk to odruch modelu, a nie wybór. Playfair Display i Instrument Serif stały się odruchem numer dwa.

**Prompt:** Zaproponuj trzy zestawy krojów z Google Fonts dla [projekt], wyprowadzone z napisów, które spotyka się w [świat tematu]. Każdy ma mieć pełny zestaw polskich znaków. Dla każdego pokaż nagłówek 72 px, akapit 18 px, przycisk i liczby w tabeli na prawdziwej treści: [treść]. Nie używaj Inter, Roboto, Space Grotesk, Playfair Display ani Instrument Serif. Zanim zaczniesz kodować, opisz jednym zdaniem powód każdego wyboru.

**Źródła:** [Claude Cookbook, frontend aesthetics](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics) · [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Para techniczna: wąski i zwykły z jednej rodziny (condensed plus regular superfamily)

Wąska odmiana kroju mieści duży nagłówek w małej szerokości i kojarzy się z tablicami, znakami i opisem maszyn. Zwykła odmiana tej samej rodziny ma identyczny szkielet liter, więc para zawsze do siebie pasuje.

**Jak użyć:** Barlow Condensed 600 lub 800 na nagłówki i Barlow 400 na tekst. Alternatywa z tym samym efektem to IBM Plex Sans Condensed z IBM Plex Sans. Nagłówki ustaw na interlinię od 0,9 do 1. Pasuje do usług, sprzętu, sportu, transportu i lokalnych firm.

**Przykłady:** Ta para pasuje do palety „Szyb”.

**Uważaj:** Wąskiego kroju nie używaj w akapitach ani poniżej około 18 px.

```demo fonts="Barlow Condensed:wght@500;700|Barlow:wght@400;600"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f2b705;color:#1e2a30;font:400 18px/1.5 Barlow,sans-serif}.n{display:flex;gap:34px;padding:22px 40px;border-bottom:3px solid #1e2a30;font-weight:600}.n b{margin-right:auto;font:700 30px/1 "Barlow Condensed"}h1{font:700 148px/.84 "Barlow Condensed";margin:34px 40px 0;letter-spacing:-1px}.g{position:absolute;left:40px;right:40px;bottom:34px;display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr;gap:28px;align-items:end}.g p{margin:0}.g div{border-top:3px solid #1e2a30;padding-top:10px}.g strong{font:700 54px/1 "Barlow Condensed";display:block}</style><div class="r"><div class="n"><b>Dźwig Sudety</b><span>Maszyny</span><span>Cennik</span><span>74 555 01 20</span></div><h1>Podnosimy<br>do 90 ton</h1><div class="g"><p>Żurawie z operatorem na terenie Dolnego Śląska. Dojazd wliczony do 40 km.</p><div><strong>90 t</strong>udźwig</div><div><strong>52 m</strong>wysięg</div><div><strong>24 h</strong>rezerwacja</div></div></div>
```

**Prompt:** Ustaw typografię strony [firma] na Barlow Condensed 700 w nagłówkach i Barlow 400 oraz 600 w tekście. Nagłówek hero ma mieć od 96 do 150 px na desktopie i interlinię 0,86. Najważniejsze parametry [lista] pokaż dużymi wąskimi cyframi z opisem pod spodem. Hosting krojów lokalny, z zestawem latin-ext.

**Źródła:** [Barlow w Google Fonts](https://fonts.google.com/specimen/Barlow) (nieotwarte)

### Para wydawnicza: szeryf i czytelny grotesk (editorial serif plus readable sans)

Szeryfowy nagłówek nadaje głos i spokój, a prosty krój bez szeryfów prowadzi przez tekst. Różnica między nimi jest wyraźna, więc hierarchia robi się sama.

**Jak użyć:** Brygada 1918 z Atkinson Hyperlegible Next to para z polskim rodowodem i bardzo czytelnym tekstem. Zamiennie Newsreader z Schibsted Grotesk. Nagłówek ustaw w średniej grubości, bez kursywy. Pasuje do gabinetów, kancelarii, kultury, edukacji i blogów.

**Uważaj:** Ta para łatwo zjeżdża w "gustowny" szablon: krem, szeryf, jedno słowo kursywą. Chroni przed tym mocny kolor tła i prawdziwe zdjęcia.

```demo fonts="Brygada 1918:wght@500;700|Atkinson Hyperlegible Next:wght@400;700"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f6f7f9;color:#1c2430;font:400 18px/1.6 "Atkinson Hyperlegible Next",sans-serif;display:grid;grid-template-columns:410px 1fr}.l{background:#1f4fa3;position:relative;overflow:hidden}.l svg{position:absolute;inset:0;width:100%;height:100%}.m{padding:54px 56px}h1{font:500 62px/1.02 "Brygada 1918",serif;margin:0 0 20px}p{margin:0 0 16px;max-width:27em}.b{display:inline-block;margin-top:12px;background:#1f4fa3;color:#fff;font-weight:700;padding:15px 24px;border-radius:6px}.s{color:#5a6472}</style><div class="r"><div class="l"><svg viewBox="0 0 410 600"><g fill="none" stroke="#f6f7f9" stroke-width="5"><ellipse cx="205" cy="190" rx="66" ry="17"/><path d="M139 190c-6 70-74 100-74 196 0 74 56 122 140 122s140-48 140-122c0-96-68-126-74-196"/><path d="M78 330c80 34 176 34 254 0M70 420c84 36 186 36 270 0"/></g><g fill="#f6f7f9"><path d="M205 352c-14 14-14 36 0 50 14-14 14-36 0-50z"/><path d="M180 377c14 14 36 14 50 0-14-14-36-14-50 0z"/><circle cx="128" cy="374" r="9"/><circle cx="282" cy="374" r="9"/><circle cx="160" cy="392" r="5"/><circle cx="250" cy="392" r="5"/></g></svg></div><div class="m"><h1>Porcelana, której używa się codziennie</h1><p>Od 1921 roku malujemy w Wałbrzychu filiżanki i talerze. Każdy wzór powstaje pod szkliwem, więc nie boi się zmywarki.</p><p class="s">Pracownia jest otwarta od wtorku do soboty.</p><span class="b">Umów wizytę w pracowni</span></div></div>
```

**Prompt:** Użyj Brygady 1918 (500) w nagłówkach i Atkinson Hyperlegible Next (400 i 700) w tekście strony [projekt]. Tekst 18 px, interlinia 1,6, wiersz do 66 znaków. Nagłówki prosto, bez kursywy i bez kolorowania pojedynczych słów. Tło ma być [kolor z palety], a nie kremowe.

**Źródła:** [Brygada 1918 w Google Fonts](https://fonts.google.com/specimen/Brygada+1918) (nieotwarte) · [Atkinson Hyperlegible Next w Google Fonts](https://fonts.google.com/specimen/Atkinson+Hyperlegible+Next) (nieotwarte)

### Para plakatowa: ciężki display i neutralny tekst (heavy display plus neutral text)

Jeden bardzo ciężki albo bardzo szeroki krój może zastąpić zdjęcie i ilustrację. Reszta strony musi być wtedy cicha, bo cała energia siedzi w nagłówku.

**Jak użyć:** Dela Gothic One, Unbounded 800 albo Archivo o szerokości 125 i grubości 900 na dwa do czterech słów. Do tekstu Familjen Grotesk lub Work Sans. Nagłówek niech zajmie całą szerokość ekranu. Pasuje do wydarzeń, jedzenia, muzyki i marek dla młodych.

**Uważaj:** Taki nagłówek wytrzymuje kilka słów. Zdanie na trzy linijki zamienia się w ścianę.

```demo fonts="Dela Gothic One|Familjen Grotesk:wght@400;700"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#e31f26;color:#fff3d6;font:400 18px/1.4 "Familjen Grotesk",sans-serif}h1{font:400 176px/.9 "Dela Gothic One",sans-serif;margin:0;position:absolute;left:34px;top:74px;letter-spacing:-5px}h1 span{display:block;margin-left:150px;color:#fdbf68}.n{position:absolute;left:40px;right:40px;top:24px;display:flex;justify-content:space-between;font-weight:700}.f{position:absolute;left:0;right:0;bottom:0;height:150px;background:#fdbf68;color:#4a0a0c;display:flex;align-items:center;padding:0 40px;gap:40px}.f b{font:400 34px/1.05 "Dela Gothic One"}.f a{margin-left:auto;background:#4a0a0c;color:#fff3d6;padding:17px 26px;font-weight:700}</style><div class="r"><div class="n"><span>Bar mleczny, ale nocą</span><span>Wrocław, Nadodrze</span></div><h1>Żurek<span>po 22</span></h1><div class="f"><b>Pt i sob<br>22:00 do 4:00</b><span>Żurek, pierogi, kompot.<br>Wszystko poniżej 25 zł.</span><a>Zobacz kartę</a></div></div>
```

**Prompt:** Zaprojektuj hero dla [miejsce lub wydarzenie], w którym obrazem jest sam napis "[2 do 4 słów]". Krój Dela Gothic One, wielkość dobrana tak, żeby zajął całą szerokość, interlinia 0,9. Tekst pomocniczy w Familjen Grotesk 18 px. Tło w pełnym kolorze [hex], drugi kolor tylko w pasie z datą i przyciskiem. Bez zdjęć i bez efektów.

**Źródła:** [Dela Gothic One w Google Fonts](https://fonts.google.com/specimen/Dela+Gothic+One) (nieotwarte) · [Claude Cookbook, frontend aesthetics](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics)

### Para z krojem maszynowym: mono w roli danych (monospace for data)

Krój o stałej szerokości przydaje się tam, gdzie treścią są dane: kody, godziny, wymiary, ceny. Kolumny same się wyrównują i strona zaczyna przypominać rozkład jazdy albo kartę magazynową.

**Jak użyć:** Martian Mono lub IBM Plex Mono na liczby, etykiety i tabele, a Hanken Grotesk lub IBM Plex Sans na zdania. Mono ustaw o 1 lub 2 px mniejsze niż tekst, bo optycznie jest większe.

**Uważaj:** Małe wersaliki w mono nad każdym nagłówkiem to zużyty skrót na "technologię". Jeśli na stronie nie ma danych, mono nie ma tam pracy.

```demo fonts="Martian Mono:wdth,wght@87.5,400;87.5,700|Hanken Grotesk:wght@400;700"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#e9eaec;color:#111;font:400 18px/1.4 "Hanken Grotesk",sans-serif;padding:36px 40px}h1{font:700 58px/1 "Hanken Grotesk";margin:0 0 6px;letter-spacing:-1.5px}.p{margin:0 0 26px;color:#4b4e53}.t{font:400 17px/1 "Martian Mono",monospace}.t div{display:grid;grid-template-columns:110px 1fr 90px 130px;padding:17px 0;border-top:1px solid #111;align-items:center}.t b{font-weight:700}.t .o{background:#ff4f00;margin:0 -40px;padding-inline:40px}.u{position:absolute;right:40px;top:44px;font:700 46px/1 "Martian Mono"}</style><div class="r"><span class="u">14:02</span><h1>Jedlina-Zdrój</h1><p class="p">Najbliższe odjazdy ze stacji, peron 1 i 2</p><div class="t"><div class="o"><b>14:07</b><span>Wałbrzych Główny</span><span>tor 1</span><b>za 5 min</b></div><div><b>14:31</b><span>Kłodzko Miasto</span><span>tor 2</span><span>o czasie</span></div><div><b>15:07</b><span>Wrocław Główny</span><span>tor 1</span><span>o czasie</span></div><div><b>15:44</b><span>Świdnica Miasto</span><span>tor 2</span><b>+12 min</b></div><div><b>16:07</b><span>Wałbrzych Główny</span><span>tor 1</span><span>o czasie</span></div></div></div>
```

**Prompt:** W projekcie [nazwa] użyj Martian Mono wyłącznie dla danych: [godziny, kody, ceny, wymiary], a Hanken Grotesk dla nagłówków i zdań. Dane ułóż w tabeli wyrównanej do siatki znaków, z jednym wierszem wyróżnionym kolorem [hex]. Nie używaj mono w etykietach nad nagłówkami.

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Para miękka: zaokrąglony i przyjazny (rounded friendly pairing)

Okrągłe zakończenia i szerokie litery obniżają napięcie. To dobry wybór tam, gdzie użytkownik może się czegoś bać albo szybko zniechęcić, na przykład przy nauce, zdrowiu, finansach domowych i aplikacjach dla dzieci.

**Jak użyć:** Baloo 2 700 lub Fredoka 600 na nagłówki i Nunito Sans 400 na tekst. Dopasuj resztę kształtów: duże promienie, grube ikony, pełne kolory. Nagłówki trzymaj krótkie.

**Uważaj:** Zaokrąglony krój razem z emoji i pastelowymi kartami daje przedszkole. Wystarczy jeden z tych elementów.

```demo fonts="Baloo 2:wght@600;800|Nunito Sans:wght@400;700"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#78cdd0;color:#123a45;font:400 19px/1.45 "Nunito Sans",sans-serif}h1{font:800 88px/.9 "Baloo 2",sans-serif;margin:0;position:absolute;left:48px;top:96px;width:520px}.t{position:absolute;left:50px;top:372px;width:390px;margin:0}.b{position:absolute;left:48px;bottom:44px;background:#123a45;color:#fff;font:600 23px/1 "Baloo 2";padding:20px 30px 16px;border-radius:32px}.n{position:absolute;left:50px;top:28px;font:800 28px/1 "Baloo 2"}.z{position:absolute;right:-30px;bottom:-40px;width:440px}</style><div class="r"><span class="n">Liczmisie</span><h1>Tabliczka mnożenia bez łez</h1><p class="t">Pięć minut dziennie, jedno zadanie naraz i żadnych rankingów.</p><span class="b">Zacznij pierwszą lekcję</span><svg class="z" viewBox="0 0 440 560"><circle cx="112" cy="130" r="58" fill="#a36752"/><circle cx="328" cy="130" r="58" fill="#a36752"/><circle cx="112" cy="130" r="30" fill="#f9c1ce"/><circle cx="328" cy="130" r="30" fill="#f9c1ce"/><path d="M50 560c0-130 60-190 170-190s170 60 170 190z" fill="#8c5542"/><circle cx="220" cy="230" r="156" fill="#a36752"/><ellipse cx="220" cy="284" rx="76" ry="58" fill="#fdd4bd"/><ellipse cx="220" cy="258" rx="24" ry="17" fill="#3a1d18"/><path d="M190 296q30 26 60 0" stroke="#3a1d18" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="156" cy="208" r="13" fill="#3a1d18"/><circle cx="284" cy="208" r="13" fill="#3a1d18"/><rect x="140" y="410" width="160" height="110" rx="22" fill="#fff"/><text x="220" y="483" text-anchor="middle" font-family="Baloo 2" font-weight="800" font-size="56" fill="#123a45">7×8</text></svg></div>
```

**Prompt:** Ustaw typografię aplikacji [nazwa] dla [grupa] na Baloo 2 (800) w nagłówkach i Nunito Sans (400, 700) w tekście. Tekst co najmniej 18 px, promienie od 24 px, tło w jednym pełnym kolorze [hex] zamiast pastelowych kart. Bez emoji. Komunikaty pisz spokojnie i krótko.

**Źródła:** [Baloo 2 w Google Fonts](https://fonts.google.com/specimen/Baloo+2) (nieotwarte)

### Para jednorodna: jedna rodzina zmienna (single variable font family)

Krój zmienny ma w jednym pliku wszystkie grubości, a czasem też szerokości. Dzięki temu jedna rodzina wystarczy na całą stronę: kontrast robi skok wagi i wielkości, a nie drugi krój.

**Jak użyć:** Weź Archivo, Fraunces, Anybody albo Bricolage Grotesque i używaj skrajności. Cookbook Claude'a radzi grubości 100 lub 200 przeciw 800 lub 900 oraz skoki wielkości co najmniej trzykrotne. Różnica między 400 a 600 jest za mała, żeby coś znaczyła.

**Uważaj:** Bardzo cienkie grubości działają od około 40 px w górę. W akapicie znikają.

```demo fonts="Archivo:wdth,wght@62,100;125,900;100,400;100,600"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;color:#0c0c0c;font:400 18px/1.45 Archivo,sans-serif}.a{position:absolute;left:36px;top:30px;font:100 210px/.86 Archivo;font-stretch:62%;letter-spacing:-4px}.b{position:absolute;left:32px;top:214px;font:900 144px/.9 Archivo;font-stretch:125%;letter-spacing:-7px;color:#1d2bd8}.c{position:absolute;left:40px;right:40px;bottom:36px;border-top:8px solid #0c0c0c;padding-top:18px;display:grid;grid-template-columns:2fr 1fr 1fr;gap:30px}.c b{font-weight:600;display:block}</style><div class="r"><div class="a">Cicho, potem</div><div class="b">GŁOŚNO</div><div class="c"><span>Festiwal muzyki współczesnej. Trzy wieczory, od solowej wiolonczeli do orkiestry dętej na placu.</span><span><b>12 do 14 czerwca</b>Łódź, Księży Młyn</span><span><b>Karnet 120 zł</b>jeden wieczór 50 zł</span></div></div>
```

```css
h1{font-family:Archivo,sans-serif;font-variation-settings:normal;
   font-weight:900;font-stretch:125%;letter-spacing:-.04em}
.lead{font-weight:100;font-stretch:62%}
```

**Prompt:** Zbuduj całą typografię [projekt] na jednym zmiennym kroju Archivo. Kontrast ma wynikać z osi: nagłówek 900 i szerokość 125, wprowadzenie 100 i szerokość 62, tekst 400. Skoki wielkości co najmniej trzykrotne. Nie używaj grubości 500 i 600 poza przyciskami. Załaduj jeden plik zmienny z latin-ext.

**Źródła:** [Claude Cookbook, frontend aesthetics](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics)

### Skala modularna (modular type scale)

Skala modularna to zestaw wielkości liter, w którym każda następna jest poprzednią pomnożoną przez stałą. Kilka powtarzalnych rozmiarów wygląda na plan, a dwanaście przypadkowych na pomyłkę.

**Jak użyć:** Zacznij od 17 lub 18 px. Mnożnik 1,2 pasuje do aplikacji i gęstych ekranów, 1,25 do zwykłych stron, 1,333 i więcej do stron z dużą typografią. Pięć lub sześć stopni wystarczy, a hero może wyskoczyć poza skalę. Przy 18 px i 1,25 dostajesz około 18, 22, 28, 35, 44 i 55.

**Uważaj:** Skala nie zastępuje hierarchii. Jeśli tytuł karty i tytuł sekcji różnią się o jeden stopień, dodaj też różnicę grubości albo odstępu.

```demo fonts="Bitter:wght@400;800"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#7d133a;color:#fbe3e8;font-family:Bitter,serif;padding:34px 44px}.w{display:grid;grid-template-columns:90px 1fr;align-items:baseline;border-top:1px solid #b45a78;padding:9px 0 12px}.w span:first-child{font-size:18px;color:#f9c1ce}.w b{font-weight:800;line-height:1.02;white-space:nowrap}h2{font:400 22px/1.3 Bitter;margin:0 0 18px}</style><div class="r"><h2>Podstawa 18 px, mnożnik 1,333</h2><div class="w"><span>101</span><b style="font-size:101px">Winnica Łąka</b></div><div class="w"><span>76</span><b style="font-size:76px">Winobranie 2026</b></div><div class="w"><span>57</span><b style="font-size:57px">Trzy szczepy, jedno wzgórze</b></div><div class="w"><span>43</span><b style="font-size:43px">Degustacja w piwnicy</b></div><div class="w"><span>32</span><b style="font-size:32px">Od piątku do niedzieli, 11:00 do 18:00</b></div><div class="w"><span>18</span><span style="font-size:18px">Wstęp jest bezpłatny, a butelki kupisz na miejscu.</span></div></div>
```

**Prompt:** Ustal skalę typograficzną dla [projekt]: podstawa 18 px, mnożnik [1,2 / 1,25 / 1,333], sześć stopni zapisanych jako zmienne w rem. Do każdego stopnia dopisz interlinię, grubość i zastosowanie. Potem zamień wszystkie wielkości w kodzie na najbliższy stopień i wypisz miejsca, w których trzeba było coś zmienić.

**Źródła:** [Kole Jain, Mathematically Perfect Typography for Web Design](https://www.youtube.com/watch?v=7sUUzOCv47U) (nieotwarte)

### Płynna wielkość liter (fluid typography, clamp)

Płynna typografia pozwala nagłówkowi rosnąć razem z oknem, zamiast przeskakiwać na punktach łamania. Funkcja `clamp()` przyjmuje minimum, wartość zależną od szerokości i maksimum.

**Jak użyć:** Stosuj ją do nagłówków i dużych odstępów, a tekst akapitu trzymaj prawie stały. Środkową wartość buduj z `rem` plus `vw`, nigdy z samego `vw`, bo wtedy tekst nie reaguje na powiększanie. Maksimum nie większe niż 2,5 raza minimum spełnia wymóg powiększenia tekstu z WCAG 1.4.4.

**Uważaj:** Długie polskie słowa, na przykład "przedsiębiorczość", potrafią wyjść poza telefon już przy 48 px. Sprawdź najdłuższe słowo przy szerokości 360 px.

```css
:root{
  --step-0:clamp(1.0625rem,1rem + .25vw,1.1875rem);
  --step-3:clamp(1.75rem,1.4rem + 1.6vw,2.75rem);
  --hero:clamp(2.5rem,1.6rem + 4.4vw,6rem); /* 40 do 96 px */
}
h1{font-size:var(--hero);line-height:1;text-wrap:balance}
```

**Prompt:** Zamień wielkości nagłówków w [plik] na clamp() między szerokością 360 a 1280 px. Środkowa wartość ma łączyć rem i vw, a maksimum nie może przekroczyć 2,5 raza minimum. Tekst akapitu zmieniaj najwyżej o 2 px. Sprawdź najdłuższe słowo "[słowo]" przy 360 px i przy powiększeniu przeglądarki do 200%.

**Źródła:** [Smashing Magazine, Addressing Accessibility Concerns With Using Fluid Type](https://smashingmagazine.com/2023/11/addressing-accessibility-concerns-fluid-type) · [Utopia, clamp](https://utopia.fyi/blog/clamp/) (nieotwarte)

### Długość wiersza i interlinia (line length, line height)

Za długi wiersz sprawia, że oko gubi początek następnego. Za ciasna interlinia zlewa linie, a za luźna rozrywa akapit na paski. Te dwie wartości mają większy wpływ na czytelność niż wybór kroju.

**Jak użyć:** Butterick podaje dla sieci tekst od 15 do 25 px, interlinię od 120 do 145% i wiersz od 45 do 90 znaków. Dobry start to 18 px, 1,5 i `max-width: 65ch`. Im większa litera, tym ciaśniejsza interlinia: nagłówek od 1 do 1,1. Na ciemnym tle dodaj odrobinę więcej.

**Uważaj:** Akapit wyśrodkowany na więcej niż trzy linie czyta się źle, bo każda zaczyna się gdzie indziej.

```demo fonts="Literata:opsz,wght@7..72,400;7..72,700"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#e8efe4;color:#1b2a20;font:400 18px/1.55 Literata,serif}.a{padding:30px 34px;background:#c9d6c4;height:196px;font-size:15px;line-height:1.15}.b{padding:40px 34px 0 250px}h3{font:700 40px/1.08 Literata;margin:0 0 14px}.a h3{font-size:22px;margin-bottom:8px}.b p{margin:0 0 14px;width:33em}.k{position:absolute;left:34px;width:180px;top:240px;font-size:17px;color:#47604f}p{margin:0}</style><div class="r"><div class="a"><h3>Jak przesadzić paproć</h3><p>Paproć przesadzamy wczesną wiosną, zanim wypuści nowe liście. Doniczka powinna być tylko o dwa palce szersza od poprzedniej, bo w zbyt dużej ziemia długo trzyma wodę i korzenie zaczynają gnić. Na dno wsypujemy garść keramzytu, potem warstwę lekkiej ziemi z dodatkiem kory. Roślinę podlewamy dzień wcześniej, żeby bryła korzeniowa wyszła w całości i nie rozsypała się w rękach.</p></div><div class="k">18 px, interlinia 1,55 i około 65 znaków w wierszu</div><div class="b"><h3>Jak przesadzić paproć</h3><p>Paproć przesadzamy wczesną wiosną, zanim wypuści nowe liście. Doniczka powinna być tylko o dwa palce szersza od poprzedniej, bo w zbyt dużej ziemia długo trzyma wodę i korzenie zaczynają gnić.</p><p>Na dno wsypujemy garść keramzytu, potem warstwę lekkiej ziemi z dodatkiem kory.</p></div></div>
```

**Prompt:** Popraw czytelność artykułu w [plik]: tekst 18 px, interlinia 1,55, szerokość kolumny 65ch, odstęp między akapitami równy jednej linii. Nagłówki z interlinią 1,08 i większym odstępem nad niż pod. Akapity dłuższe niż trzy linie wyrównaj do lewej. Układ ma działać bez zmian przy 360 px.

**Źródła:** [Butterick's Practical Typography, Summary of key rules](https://practicaltypography.com/summary-of-key-rules.html)

### Liczby w tabelach i cenach (tabular figures, numeric typography)

W większości krojów cyfry mają różną szerokość, więc jedynka jest wąska, a ósemka szeroka. W zdaniu to pomaga, a w kolumnie kwot psuje wyrównanie i sprawia, że licznik drży przy każdej zmianie.

**Jak użyć:** W tabelach, zegarach i cenach włącz `tabular-nums`. Liczby wyrównuj do prawej, a nagłówek kolumny razem z nimi. Po polsku tysiące oddziela twarda spacja, a ułamki przecinek: `12 480,50 zł`. Formatowanie zostaw `Intl.NumberFormat('pl-PL')`.

**Uważaj:** Wielka liczba z małym podpisem i gradientem to zużyty szablon. Duża liczba ma sens, jeśli jest prawdziwa i coś z niej wynika.

```demo fonts="Rubik:wght@400;600"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;color:#1a1a2e;font:400 20px/1.3 Rubik,sans-serif;display:grid;grid-template-columns:1fr 1fr}.p{padding:44px 42px}.p+.p{background:#1a1a2e;color:#fff}h3{font:600 30px/1.1 Rubik;margin:0 0 26px}.w{display:flex;justify-content:space-between;padding:14px 0;border-bottom:1px solid #8886}.p+.p .w{font-variant-numeric:tabular-nums}.l .w{justify-content:flex-start;gap:18px}.l .w span{width:170px}.s{font-weight:600;font-size:26px;border:0}</style><div class="r"><div class="p l"><h3>Trudno porównać</h3><div class="w"><span>Czynsz</span>2150.00zł</div><div class="w"><span>Prąd</span>318.4 zł</div><div class="w"><span>Internet</span>69zł</div><div class="w"><span>Zakupy</span>1411,17 zł</div><div class="w"><span>Paliwo</span>540 PLN</div><div class="w s"><span>Razem</span>4488.57</div></div><div class="p"><h3>Kolumna się zgadza</h3><div class="w"><span>Czynsz</span>2 150,00 zł</div><div class="w"><span>Prąd</span>318,40 zł</div><div class="w"><span>Internet</span>69,00 zł</div><div class="w"><span>Zakupy</span>1 411,17 zł</div><div class="w"><span>Paliwo</span>540,00 zł</div><div class="w s"><span>Razem</span>4 488,57 zł</div></div></div>
```

```js
const zl = new Intl.NumberFormat('pl-PL',{style:'currency',currency:'PLN'});
zl.format(4488.57)
```

**Prompt:** Uporządkuj wszystkie liczby w [ekran]: włącz tabular-nums, wyrównaj kwoty i ich nagłówki do prawej, formatuj przez Intl.NumberFormat('pl-PL') z tą samą liczbą miejsc po przecinku w kolumnie. Kwoty ujemne oznacz minusem, a nie samym kolorem. Sprawdź układ dla 0 zł i dla 1 234 567,89 zł.

**Źródła:** [MDN, font-variant-numeric](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-numeric) (nieotwarte)

### Polska typografia w sieci (Polish typography, hyphenation, orphans)

Polski tekst ma swoje zasady, których modele uczone głównie na angielskim nie pilnują. Drobiazgi takie jak cudzysłów na dole i brak samotnego "w" na końcu wiersza robią różnicę między tekstem a tłumaczeniem.

**Jak użyć:** Ustaw `lang="pl"`, bo bez tego przeglądarka nie dzieli słów po polsku. Cudzysłowy pisz „tak”, a zagnieżdżone «tak». W przedziałach stosuj półpauzę, na przykład 10–18, a w dopowiedzeniach półpauzę ze spacjami. Jednoliterowe spójniki i przyimki połącz twardą spacją z następnym słowem, tak samo liczbę z jednostką. Nagłówki pisz jak zdania, bez wielkich liter w każdym słowie.

**Uważaj:** Polskie wersaliki mają kreski i ogonki, więc przy interlinii poniżej 1 litery Ś i Ą potrafią na siebie wejść.

```demo fonts="Alegreya:wght@500;800|Alegreya Sans:wght@400;700"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fdbf68;color:#2b1a10;font:500 25px/1.42 Alegreya,serif;display:grid;grid-template-columns:1fr 1fr}.p{padding:40px 40px}.p+.p{background:#793327;color:#ffe9c9}h3{font:800 42px/1.05 Alegreya;margin:0 0 18px}p{margin:0 0 18px;width:350px}.n{font:400 18px/1.4 "Alegreya Sans";position:absolute;bottom:32px;width:380px}u{text-decoration-thickness:3px;text-underline-offset:4px}</style><div class="r"><div class="p"><h3>Godziny Otwarcia Piekarni</h3><p>"Chleb z<br>pieca" wyjmujemy o<br>6 rano. Czynne 6-14 i<br>w soboty.</p><div class="n">Angielskie cudzysłowy, łącznik w przedziale, sieroty na końcu wierszy i wielkie litery w tytule.</div></div><div class="p"><h3>Godziny otwarcia piekarni</h3><p>„Chleb z&nbsp;pieca” wyjmujemy o&nbsp;6&nbsp;rano. Czynne 6–14 i&nbsp;w&nbsp;soboty.</p><div class="n">Polskie cudzysłowy, półpauza, twarde spacje i tytuł zapisany jak zdanie.</div></div></div>
```

```css
html{hyphens:manual}
article p{hyphens:auto;text-wrap:pretty}
h1,h2,h3{text-wrap:balance;hyphens:manual}
```

```js
const sieroty = s => s.replace(/(^|[\s(„])([aiouwzAIOUWZ])\s+/g,'$1$2\u00A0');
```

**Prompt:** Przejrzyj teksty na stronie [projekt] pod kątem polskiej typografii: lang="pl", cudzysłowy „ ”, półpauza w przedziałach i dopowiedzeniach, twarda spacja po jednoliterowych słowach oraz między liczbą i jednostką, tytuły zapisane jak zdania. Dodaj funkcję, która wstawia twarde spacje przy renderowaniu, i test na przykładach. Nie zmieniaj znaczenia tekstów.

**Źródła:** [MDN, hyphens](https://developer.mozilla.org/en-US/docs/Web/CSS/hyphens) (nieotwarte) · [MDN, text-wrap](https://developer.mozilla.org/en-US/docs/Web/CSS/text-wrap) (nieotwarte)

### Hierarchia przez grubość i kolor (type hierarchy through weight and color)

Hierarchia mówi, co przeczytać najpierw. Najprostszy odruch to powiększyć to, co ważne, ale wtedy wszystko rośnie i nic się nie wyróżnia. Częściej wystarczy zmienić grubość albo przygasić to, co mniej ważne.

**Jak użyć:** Refactoring UI radzi dwa lub trzy odcienie tekstu i dwie grubości. Na karcie wybierz jedną informację główną, daj jej grubość i najciemniejszy kolor, a etykiety zmniejsz i rozjaśnij. Usuń etykietę, jeśli wartość broni się sama: "48 zł" nie potrzebuje słowa "Cena".

**Uważaj:** Jeśli trzy elementy obok siebie są pogrubione, żaden nie jest.

**Prompt:** Popraw hierarchię karty [nazwa], nie zmieniając wielkości liter. Najważniejsza jest informacja [co], potem [co], reszta ma być tłem. Użyj najwyżej dwóch grubości i trzech odcieni tekstu z tokenów. Usuń etykiety, które powtarzają to, co widać z wartości. Pokaż wersję przed i po.

**Źródła:** [Refactoring UI, 7 Practical Tips](https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886)

## Układ

Układ decyduje, co z czym się łączy i w jakiej kolejności oko to znajdzie.

### Siatka i kolumny (grid system, columns)

Siatka to niewidoczne linie, do których przyklejasz elementy na wszystkich sekcjach. Nie musi być widać dwunastu kolumn. Wystarczy, że nagłówek, zdjęcie i stopka zaczynają się w tych samych miejscach.

**Jak użyć:** Na desktopie weź 12 kolumn z odstępem 24 px i treścią do około 1200 px, na telefonie 4 kolumny i marginesy 16 lub 20 px. Wybierz dwie lub trzy linie startu i używaj ich przez całą stronę. `subgrid` wyrównuje wnętrza kart, na przykład wszystkie przyciski na jednej wysokości.

**Uważaj:** Trzy identyczne karty w rzędzie to najczęstszy układ z modelu. Ta sama siatka pozwala na podział 7 i 5 albo 3, 6 i 3.

```demo fonts="Work Sans:wght@400;800"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;color:#101010;font:400 17px/1.4 "Work Sans",sans-serif}.g{position:absolute;inset:0 30px;display:grid;grid-template-columns:repeat(12,1fr);gap:16px}.g i{background:#e4002b12}.c{position:absolute;inset:30px;display:grid;grid-template-columns:repeat(12,1fr);grid-template-rows:auto 1fr auto;gap:22px 16px}h1{grid-column:1/9;font:800 84px/.92 "Work Sans";margin:0;letter-spacing:-3px}.a{grid-column:10/13;align-self:end}.b{grid-column:1/8;background:linear-gradient(115deg,#e4002b 0 46%,#101010 46% 64%,#d9d9d9 64%)}.d{grid-column:8/13;background:#101010;color:#fff;padding:26px;display:flex;flex-direction:column;justify-content:space-between}.d b{font-size:34px;line-height:1.05}.e{grid-column:span 3;border-top:3px solid #101010;padding-top:9px}.e:first-of-type{grid-column:1/4}</style><div class="r"><div class="g"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="c"><h1>Muzeum Druku Śląskiego</h1><div class="a">Maszyny, które wciąż pracują. Oprowadzamy codziennie o 12:00.</div><div class="b"></div><div class="d"><b>Wystawa: litery z ołowiu</b><span>do 30 marca, sala 2</span></div><div class="e">Bilety od 14 zł</div><div class="e">Warsztaty dla szkół</div><div class="e">Archiwum plakatów</div><div class="e">Dojazd tramwajem 7</div></div></div>
```

```css
.page{display:grid;gap:24px;
  grid-template-columns:repeat(12,minmax(0,1fr));
  max-width:1200px;margin-inline:auto;padding-inline:20px}
.karta{display:grid;grid-template-rows:subgrid;grid-row:span 3}
```

**Prompt:** Ułóż stronę [nazwa] na siatce 12 kolumn z odstępem 24 px i treścią do 1200 px. Wszystkie sekcje mają zaczynać się na jednej z trzech linii: [np. 1, 5, 8]. Nie używaj trzech równych kart, zamiast nich zastosuj podziały 7 i 5 oraz 3, 6 i 3. Wnętrza kart wyrównaj przez subgrid. Dodaj podgląd siatki włączany klawiszem g.

**Źródła:** [Untitled UI, lista książek o UI, w tym Grid Systems Müllera-Brockmanna](https://www.untitledui.com/blog/ui-design-books) · [MDN, Subgrid](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout/Subgrid) (nieotwarte)

### Rytm odstępów 4 i 8 (spacing scale, 4pt grid)

Skala odstępów to krótka lista dozwolonych wartości. Dzięki niej nie zastanawiasz się, czy dać 18 czy 22 px, a strona zyskuje rytm, którego nie widać, ale który się czuje.

**Jak użyć:** Weź 4, 8, 12, 16, 24, 32, 48, 64 i 96. Wewnątrz elementów używaj małych wartości, między grupami średnich, między sekcjami dużych. Sąsiednie poziomy powinny różnić się wyraźnie, na przykład 8 w środku, 24 między grupami i 96 między sekcjami.

**Uważaj:** Ten sam odstęp wszędzie jest tak samo zły jak przypadkowy. Rytm potrzebuje miejsc ciasnych i luźnych.

**Prompt:** Zamień wszystkie marginesy, paddingi i gap w [katalog] na tokeny ze skali 4, 8, 12, 16, 24, 32, 48, 64, 96. Wartości spoza skali zaokrąglij do najbliższej. Następnie ustaw trzy wyraźne poziomy: wewnątrz elementu, między grupami i między sekcjami. Wypisz miejsca, w których odstępy na wszystkich poziomach były równe.

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns) · [Sajid, The Easy Way to Pick Perfect Spacing](https://www.youtube.com/watch?v=-O1ds-kPUZg) (nieotwarte)

### Bliskość i wspólny obszar (proximity, common region)

Elementy blisko siebie odbieramy jako grupę, a te na wspólnym tle jako jeszcze mocniejszą grupę. To znaczy, że odstęp jest informacją. Najczęstszy błąd to nagłówek zawieszony równo między dwoma akapitami, bo nie wiadomo, do którego należy.

**Jak użyć:** Odstęp wewnątrz grupy powinien być co najmniej dwa razy mniejszy niż między grupami. Najpierw spróbuj samego odstępu, potem wspólnego tła, a ramkę zostaw na koniec. Etykieta pola ma być bliżej swojego pola niż poprzedniego.

**Uważaj:** Karta w karcie w karcie zwykle znaczy, że odstępy nie wykonały swojej pracy.

```demo fonts="Lexend:wght@400;600"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;display:grid;grid-template-columns:1fr 1fr;font:400 17px/1.35 Lexend,sans-serif;color:#22303c}.p{padding:40px 46px;background:#d5dde2}.p+.p{background:#a5c8d1}h3{font:600 27px/1.1 Lexend;margin:0 0 26px}.f{background:#fff;border-radius:8px;height:46px;padding:12px 14px;color:#22303c}.a span,.a .f{display:block;margin-bottom:19px}.b .q{margin-bottom:24px}.b .q span{display:block;margin-bottom:6px;font-weight:600}.d{display:grid;grid-template-columns:1fr 1fr;gap:16px}.v{background:#22303c;color:#fff;border-radius:8px;padding:15px;text-align:center;font-weight:600;margin-top:34px}</style><div class="r"><div class="p a"><h3>Równe odstępy</h3><span>Imię i nazwisko</span><div class="f">Halina Zięba</div><span>Telefon</span><div class="f">600 555 014</div><span>Data wizyty</span><div class="f">14 stycznia</div><span>Godzina</span><div class="f">10:30</div></div><div class="p b"><h3>Odstęp pokazuje grupy</h3><div class="q"><span>Imię i nazwisko</span><div class="f">Halina Zięba</div></div><div class="q"><span>Telefon</span><div class="f">600 555 014</div></div><div class="d"><div class="q"><span>Data wizyty</span><div class="f">14 stycznia</div></div><div class="q"><span>Godzina</span><div class="f">10:30</div></div></div><div class="v">Umów wizytę</div></div></div>
```

**Prompt:** Popraw grupowanie na ekranie [nazwa]. Wypisz logiczne grupy informacji, a potem ustaw odstęp wewnątrz grupy co najmniej dwa razy mniejszy niż między grupami. Usuń ramki i karty wszędzie tam, gdzie sam odstęp wystarczy, i nie zagnieżdżaj kart. Nagłówki mają być bliżej swojej treści niż poprzedniej sekcji.

**Źródła:** [Laws of UX](https://lawsofux.com/index.md) · [Refactoring UI, 7 Practical Tips](https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886)

### Asymetria i równowaga (asymmetric layout, visual balance)

Układ wyśrodkowany jest bezpieczny i statyczny. Asymetria daje kierunek: oko startuje w jednym miejscu i ma dokąd iść. Równowaga nie wymaga równych połówek, bo mały ciemny element potrafi zrównoważyć duże jasne pole.

**Jak użyć:** Zacznij od podziału 7 i 5 albo 2 i 1. Tekst trzymaj przy lewej linii, a obraz wypuść do krawędzi ekranu. Naprzeciw ciężkiego elementu zostaw pustkę lub mały mocny akcent.

**Uważaj:** Na telefonie asymetria znika w jednej kolumnie. Zostaw jej ślad: obraz do jednej krawędzi albo nagłówek szerszy od tekstu.

```demo fonts="Gloock|Mulish:wght@400;700"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#1a7444;color:#fff;font:400 18px/1.5 Mulish,sans-serif}.o{position:absolute;right:-60px;top:-90px;width:600px}h1{position:absolute;left:40px;bottom:112px;margin:0;font:400 106px/.9 Gloock,serif;width:640px}.t{position:absolute;left:44px;top:34px;width:240px;margin:0}.b{position:absolute;left:44px;bottom:38px;font-weight:700;background:#f37f94;color:#2a0a12;padding:14px 24px}.d{position:absolute;right:40px;bottom:38px;text-align:right}</style><div class="r"><svg class="o" viewBox="0 0 620 620"><g fill="#0f5530"><path d="M330 600C290 420 300 250 380 90l14 6C330 250 330 420 352 600z"/></g><g fill="#7fc08a"><path d="M380 100C300 20 190 30 120 110c100 40 200 30 260-10z"/><path d="M362 190C270 130 150 160 90 260c110 20 220-10 272-70z"/><path d="M334 300C250 260 130 300 90 410c110 0 210-40 244-110z"/><path d="M392 96C440 0 550-10 620 50c-60 80-160 100-228 46z"/><path d="M364 210c60-90 180-110 260-50-60 90-170 110-260 50z"/><path d="M340 330c70-80 190-90 270-20-70 80-190 90-270 20z"/><path d="M334 440c60-70 170-80 240-20-60 70-160 80-240 20z"/></g><circle cx="438" cy="168" r="34" fill="#f37f94"/><circle cx="286" cy="236" r="26" fill="#f37f94"/></svg><p class="t">Szkółka roślin cieniolubnych, Lądek-Zdrój</p><h1>Ogród po ciemnej stronie</h1><span class="b">Dobierz rośliny do cienia</span><span class="d">Wysyłka od marca<br>do października</span></div>
```

**Prompt:** Przebuduj wyśrodkowane hero strony [nazwa] na układ asymetryczny: tekst przy lewej linii siatki w dolnej części, obraz [opis] zajmuje około dwóch trzecich i wychodzi poza prawą krawędź. Naprzeciw obrazu zostaw pustkę z jednym małym elementem. Na telefonie obraz ma dotykać prawej krawędzi, a nagłówek być szerszy od akapitu.

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns) · [Flux Academy, Achieving balance in web design](https://www.youtube.com/watch?v=fclfvv-DhE4) (nieotwarte)

### Wzorce skanowania wzrokiem (scanning patterns, F-pattern, layer-cake)

Na stronie najpierw przeskakujemy wzrokiem, a dopiero potem czytamy. Badania eyetrackingowe NN/g opisują między innymi wzór w kształcie litery F, gdy tekst jest jednolitą ścianą, oraz wzór "warstw tortu", gdy oko skacze po nagłówkach. Drugi jest lepszy, bo użytkownik widzi całość.

**Jak użyć:** Pisz nagłówki, które same opowiadają treść. Ważne słowa daj na początek nagłówków i punktów. Przeczytaj stronę, patrząc wyłącznie na nagłówki i przyciski: jeśli nadal wiadomo, o co chodzi, układ działa.

**Uważaj:** Nagłówki typu "Nasze usługi" i "Dlaczego my" zajmują miejsce, w które oko patrzy najchętniej, i nic nie mówią.

**Prompt:** Przeredaguj nagłówki na stronie [adres] tak, żeby czytane same, od góry do dołu, mówiły co oferujemy, komu, z jakim efektem i co zrobić dalej. Najważniejsze słowo ma być wśród dwóch pierwszych. Długie akapity podziel, a w listach zacznij każdy punkt od konkretu. Pokaż na końcu samą listę nagłówków.

**Źródła:** [NN/g, Text Scanning Patterns](https://nngroup.com/articles/text-scanning-patterns-eyetracking/) (nieotwarte) · [NN/g, F-Shaped Pattern](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/) (nieotwarte)

### Biel jako narzędzie (whitespace, negative space)

Pusta przestrzeń mówi, co jest ważne, bo oko idzie do tego, co ma wokół siebie miejsce. Nie musi być biała, może być czerwona albo czarna. Musi być zamierzona.

**Jak użyć:** Zacznij od zbyt dużych odstępów i odejmuj, zamiast dokładać. Jednemu elementowi na ekran daj wyraźnie więcej miejsca niż reszcie. Między sekcjami strony marketingowej 96 do 160 px jest normalne, w aplikacji 24 do 48.

**Uważaj:** Równomierna pustka to nie luksus, tylko brak treści. Jeśli użytkownik przewija dwa ekrany i nic się nie dowiaduje, odstępy są za duże.

```demo fonts="Bodoni Moda:opsz,wght@6..96,400|Figtree:wght@400;600"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f15a30;color:#1f0b04;font:400 17px/1.45 Figtree,sans-serif}.n{position:absolute;left:36px;right:36px;top:28px;display:flex;gap:30px;font-weight:600}.n b{margin-right:auto}svg{position:absolute;left:590px;top:150px;width:190px}h1{position:absolute;left:36px;bottom:32px;font:400 46px/1.02 "Bodoni Moda",serif;margin:0}.p{position:absolute;right:36px;bottom:36px;width:190px}</style><div class="r"><div class="n"><b>Studio Kłos</b><span>Lampy</span><span>Pracownia</span></div><svg viewBox="0 0 190 320"><path d="M95 0v92" stroke="#1f0b04" stroke-width="3"/><path d="M20 212c0-66 34-120 75-120s75 54 75 120z" fill="#fbe6a0"/><path d="M95 92c41 0 75 54 75 120h-46c0-66-10-110-29-120z" fill="#e2c26a"/><ellipse cx="95" cy="212" rx="75" ry="13" fill="#fffbe9"/></svg><h1>Lampa Zorza</h1><span class="p">Szkło dmuchane, 34 cm.<br>1 280 zł, trzy tygodnie</span></div>
```

**Prompt:** Pokaż produkt [nazwa] na jednym ekranie, w którym co najmniej 70% powierzchni to puste pole w kolorze [hex]. Zostaw tylko obraz produktu, nazwę, cenę i jeden link do zamówienia. Produkt ustaw poza środkiem. Nie dodawaj ikon, haseł ani drugiego przycisku. Na telefonie zachowaj te same proporcje pustki.

**Źródła:** [Demand Curve, Above the Fold](https://www.demandcurve.com/playbooks/above-the-fold) · [Flux Academy, Perfect Spacing for Web Designers](https://www.youtube.com/watch?v=_V7HAKjyYrw) (nieotwarte)

### Przełamanie siatki (broken grid, overlap, full-bleed)

Gdy wszystko trzyma się siatki, jeden element, który z niej wychodzi, dostaje całą uwagę. Może nachodzić na sąsiednie pole, wychodzić do krawędzi ekranu albo przecinać granicę dwóch sekcji.

**Jak użyć:** Złam siatkę raz lub dwa razy na stronę i tylko dla rzeczy najważniejszej. Przesunięcie rób zdecydowane: 80 px wygląda jak decyzja, 8 px jak błąd. Nakładanie buduj przez wspólne pola w `grid-area`, a nie ujemne marginesy, bo wtedy układ nie rozpada się na telefonie.

**Uważaj:** Tekst nachodzący na obraz musi mieć kontrast w każdym miejscu, także po zmianie szerokości okna.

```demo fonts="Unbounded:wght@900|Red Hat Text:wght@400;700"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#06303d;color:#d9f0f0;font:400 17px/1.45 "Red Hat Text",sans-serif}.i{position:absolute;left:330px;top:0;width:430px;height:470px;background:linear-gradient(#b9472a 0 48%,#007190 48% 74%,#00526b 74%)}.i:after{content:"";position:absolute;left:150px;top:40px;width:120px;height:120px;border-radius:50%;background:#fdbf68}h1{position:absolute;left:32px;top:190px;margin:0;font:900 128px/1 Unbounded,sans-serif;letter-spacing:-8px;color:#fff}h1 span{display:block;margin-left:120px}.a{position:absolute;left:34px;top:36px;width:270px}.b{position:absolute;right:34px;top:36px;width:130px}.c{position:absolute;left:330px;right:34px;bottom:34px;display:flex;justify-content:space-between;align-items:center}.c b{background:#fdbf68;color:#06303d;padding:15px 22px}</style><div class="r"><div class="i"></div><div class="a"><b>Mors Klub Hel</b><br>Zimne kąpiele z ratownikiem</div><div class="b">Woda dziś<br><b>3,4°C</b></div><h1>Wejdź<span>do wody</span></h1><div class="c"><span>Zbiórka w sobotę o 9:00, plaża od strony zatoki.</span><b>Zapisz się na sobotę</b></div></div>
```

```css
.hero{display:grid;grid-template-columns:repeat(12,1fr)}
.hero img{grid-area:1/5/3/10}
.hero h1{grid-area:2/1/3/9;z-index:1;align-self:end}
```

**Prompt:** W sekcji [nazwa] złam siatkę w jednym miejscu: niech [nagłówek lub zdjęcie] nachodzi na sąsiednie pole o co najmniej 80 px. Reszta elementów trzyma się linii. Zbuduj nakładanie przez grid-area, bez ujemnych marginesów i pozycji absolutnych. Zapewnij kontrast tekstu na obu tłach przy szerokościach 360, 768 i 1280 px.

**Źródła:** [Flux Academy, Complete Layout Guide](https://www.youtube.com/watch?v=MlsV3hu84as) (nieotwarte)

### Gęstość informacji (information density)

Gęstość to ilość treści na ekranie. Strona marketingowa potrzebuje powietrza, a narzędzie używane osiem godzin dziennie potrzebuje, żeby wszystko było widać naraz. Mylenie tych dwóch sytuacji daje panele, w których mieszczą się cztery wiersze danych.

**Jak użyć:** W panelach wiersz tabeli 32 do 40 px i tekst 13 do 14 px są w porządku przy pracy myszą. Na ekranach dotykowych podnieś wiersz do co najmniej 44 px. Gęsty ekran porządkuj wyrównaniem, linią i grubością, a nie kolejnymi kartami. Daj użytkownikowi wybór: wygodnie albo gęsto.

**Uważaj:** Panel z czterema wielkimi liczbami, ozdobnym wykresem i dużymi marginesami dobrze wygląda na zrzucie, a źle w pracy.

```demo fonts="IBM Plex Sans:wght@400;600"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;color:#161616;font:400 15px/1.2 "IBM Plex Sans",sans-serif}.h{display:flex;align-items:center;gap:10px;padding:14px 22px;background:#161616;color:#fff}.h b{font-size:20px;margin-right:auto}.h span{border:1px solid #777;padding:7px 12px}.h .o{background:#fff;color:#161616}.w{display:grid;grid-template-columns:86px 1.5fr 1fr 90px 100px 130px;padding:0 22px;height:37px;align-items:center;border-bottom:1px solid #e0e0e0;font-variant-numeric:tabular-nums}.w :nth-child(n+4){text-align:right}.k{background:#f4f4f4;font-weight:600}.z{background:#fff1d6}.w em{font-style:normal;color:#a2191f;font-weight:600}</style><div class="r"><div class="h"><b>Zlecenia serwisu</b><span class="o">Gęsto</span><span>Wygodnie</span></div><div class="w k"><i style="font-style:normal">Nr</i><span>Klient</span><span>Sprzęt</span><span>Godziny</span><span>Koszt</span><span>Termin</span></div><div class="w"><span>4118</span><span>Piekarnia Złoty Kłos</span><span>Piec P-20</span><span>3,5</span><span>640,00</span><span>dziś</span></div><div class="w z"><span>4117</span><span>Szkoła nr 12 w Świdnicy</span><span>Zmywarka</span><span>1,0</span><span>210,00</span><em>2 dni po</em></div><div class="w"><span>4115</span><span>Hotel Pod Lipą</span><span>Chłodnia</span><span>6,0</span><span>1 480,00</span><span>jutro</span></div><div class="w"><span>4114</span><span>Bar Fala</span><span>Ekspres</span><span>0,5</span><span>120,00</span><span>29 grudnia</span></div><div class="w"><span>4112</span><span>Żłobek Biedronka</span><span>Kuchenka</span><span>2,0</span><span>330,00</span><span>30 grudnia</span></div><div class="w"><span>4111</span><span>Restauracja Młyn</span><span>Okap</span><span>4,5</span><span>905,00</span><span>2 stycznia</span></div><div class="w"><span>4109</span><span>Cukiernia Róża</span><span>Mikser M-10</span><span>1,5</span><span>265,00</span><span>4 stycznia</span></div><div class="w"><span>4108</span><span>Dom Seniora Jesień</span><span>Zmywarka</span><span>2,5</span><span>410,00</span><span>5 stycznia</span></div><div class="w"><span>4106</span><span>Stołówka Politechniki</span><span>Kocioł</span><span>8,0</span><span>2 150,00</span><span>7 stycznia</span></div><div class="w"><span>4104</span><span>Pizzeria Ogień</span><span>Piec P-35</span><span>3,0</span><span>720,00</span><span>8 stycznia</span></div><div class="w"><span>4103</span><span>Kawiarnia Łącznik</span><span>Młynek</span><span>0,5</span><span>95,00</span><span>8 stycznia</span></div><div class="w"><span>4101</span><span>Lodziarnia Mróz</span><span>Witryna</span><span>5,0</span><span>1 120,00</span><span>9 stycznia</span></div><div class="w"><span>4100</span><span>Delikatesy Słoneczne</span><span>Krajalnica</span><span>1,0</span><span>180,00</span><span>9 stycznia</span></div></div>
```

**Prompt:** Zaprojektuj listę [rekordy] dla osoby, która pracuje na niej cały dzień. Na ekranie 1440 x 900 ma się zmieścić co najmniej 20 wierszy bez przewijania, z wierszem 36 px i liczbami wyrównanymi do prawej. Wyróżnij tylko wiersze wymagające działania. Dodaj przełącznik gęstości, który zapamiętuje wybór, a na dotyku podnieś wiersz do 44 px. Bez kafli ze statystykami nad tabelą.

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns) · [Kole Jain, 3 dashboard UI flaws](https://www.youtube.com/watch?v=Ksx9C2-3yMo) (nieotwarte)

### Obrazy i kadrowanie (image cropping, art direction)

Kadr decyduje o emocji zdjęcia bardziej niż jego temat. Ciasny kadr na dłonie przy pracy mówi więcej niż szeroki widok całego zakładu. Na stronie obraz ma jeszcze drugie zadanie: zostawić miejsce na tekst.

**Jak użyć:** Ustal dwie lub trzy proporcje i trzymaj się ich, na przykład 4:5 dla ludzi, 3:2 dla miejsc i 1:1 dla produktów. Pilnuj kadru przez `aspect-ratio`, `object-fit: cover` i `object-position` ustawiony na twarz lub produkt. Na telefon przygotuj osobny kadr przez element `picture`. Zawsze podawaj wymiary, żeby strona nie skakała przy ładowaniu.

**Przykłady:** NN/g radzi pokazywać obrazy, które mówią coś o firmie, zamiast ogólnych zdjęć stockowych.

**Uważaj:** Zdjęcia z różnych źródeł rozjeżdżają się kolorem. Wspólna korekta albo jednolite tło pomoże im wyglądać jak jedna sesja.

```html
<picture>
  <source media="(max-width:640px)" srcset="hero-4x5.webp">
  <img src="hero-16x9.webp" width="1600" height="900"
       alt="Piekarz wyjmuje chleb z pieca" fetchpriority="high">
</picture>
```

**Prompt:** Uporządkuj zdjęcia na stronie [nazwa]: ustaw proporcje 4:5 dla ludzi, 3:2 dla miejsc i 1:1 dla produktów, z object-position na najważniejszym fragmencie. Dla hero przygotuj osobny kadr pionowy na telefon. Dodaj width, height, alt opisujący treść oraz lazy loading wszędzie poza pierwszym ekranem. Wypisz zdjęcia, których brakuje, razem z opisem kadru do zrobienia.

**Źródła:** [NN/g, Homepage Design Principles](https://nngroup.com/articles/homepage-design-principles/) · [MDN, object-position](https://developer.mozilla.org/en-US/docs/Web/CSS/object-position) (nieotwarte)

### Punkty łamania i zapytania o kontener (breakpoints, container queries)

Punkt łamania to szerokość, przy której układ się zmienia. Powinien wynikać z treści, czyli z chwili, gdy wiersz robi się za długi albo karty za ciasne. Zapytania o kontener idą krok dalej: komponent patrzy na miejsce, które dostał, a nie na szerokość okna.

**Jak użyć:** Rozmieszczenie całej strony zmieniaj przez media queries, najlepiej dwa lub trzy razy. Karty, listy i formularze zmieniaj przez `@container`. Wiele układów nie potrzebuje żadnego progu, wystarczy `auto-fit` z `minmax`. Sprawdzaj 360, 768 i 1280 px oraz szerokości pomiędzy.

**Uważaj:** Model często sprawdza tylko desktop i jeden telefon. Najwięcej psuje się między 700 a 1000 px.

```demo fonts="Outfit:wght@400;700"
<style>.r,.r *{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#4f4086;color:#1e0e3f;font:400 17px/1.35 Outfit,sans-serif;display:flex;gap:24px;padding:40px;align-items:flex-start}.x{container-type:inline-size;flex:none}.x>span{color:#e9defa;display:block;margin-bottom:12px;font-size:18px}.k{background:#fff;display:grid;overflow:hidden;border-radius:6px}.k i{background:radial-gradient(circle at 70% 34%,#fdbf68 0 16%,#0000 16.5%),linear-gradient(#c53c69 0 60%,#1e0e3f 60%);height:150px}.k div{padding:18px}.k b{font-size:25px;line-height:1.05;display:block;margin-bottom:8px}.k p{margin:0 0 12px}.k u{display:inline-block;text-decoration:none;background:#c53c69;color:#fff;font-weight:700;padding:11px 16px}@container (min-width:320px){.k{grid-template-columns:150px 1fr}.k i{height:100%}}@container (min-width:520px){.k{grid-template-columns:1fr}.k i{height:230px}.k div{display:grid;grid-template-columns:1fr auto;gap:4px 20px;align-items:center}.k b{font-size:36px;margin:0}.k p{grid-row:2;margin:0}.k u{grid-row:1/3;grid-column:2}}</style><div class="r"><div style="display:grid;gap:24px"><div class="x" style="width:350px"><span>350 px: obok siebie</span><div class="k"><i></i><div><b>Kino letnie</b><p>Piątki, 21:30</p><u>Program</u></div></div></div><div class="x" style="width:210px"><span>210 px: kolumna</span><div class="k"><i style="height:96px"></i><div><b>Kino letnie</b><u>Program</u></div></div></div></div><div class="x" style="width:506px"><div style="width:0"></div><span>506 px: ten sam kod, więcej miejsca</span><div class="k" style="grid-template-columns:1fr"><i style="height:270px"></i><div><b style="font-size:40px">Kino letnie w parku</b><p>Osiem filmów pod gołym niebem, w każdy piątek o 21:30. Koce mamy na miejscu.</p><u>Zobacz program</u></div></div></div></div>
```

```css
.siatka{display:grid;gap:24px;
  grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr))}
.miejsce{container-type:inline-size}
@container (min-width:420px){
  .karta{grid-template-columns:160px 1fr}
}
```

**Prompt:** Zrób komponent [nazwa], który sam dopasowuje się do miejsca przez container queries, a nie do szerokości okna. Zaprojektuj trzy układy: wąski do 280 px, średni od 320 i szeroki od 520 px. Siatkę kart zbuduj przez auto-fit i minmax, bez media queries. Pokaż komponent w trzech szerokościach obok siebie i sprawdź całą stronę przy 360, 820 i 1280 px.

**Źródła:** [Kevin Powell, Smart layout patterns with modern CSS](https://kevinpowell.co/talks/smart-layout-patterns) (nieotwarte) · [MDN, Container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries) (nieotwarte)

## Filmy i wykłady

- [Everything You Must Know To Master Color](https://www.youtube.com/watch?v=TwaWKfEkMRk) | Flux Academy | podstawy koloru w projektowaniu stron
- [The Easy Way to Pick UI Colors](https://www.youtube.com/watch?v=vvPklRN0Tco) | Sajid | dobór kolorów do interfejsu
- [How I make UI color palettes](https://www.youtube.com/watch?v=yYwEnLYT55c) | UX Tools | budowanie palety krok po kroku
- [The 7 Color Mistakes that RUIN your UI Designs](https://www.youtube.com/watch?v=EOcY3hPMQkk) | Kole Jain | typowe błędy w kolorach
- [Why the 60-30-10 Rule is RUINING Your UI Designs](https://www.youtube.com/watch?v=66oOi9OLMCw) | Kole Jain | krytyka popularnej zasady proporcji
- [I made the best way to choose colors for UI design](https://www.youtube.com/watch?v=HAlIWRcldoc) | Juxtopposed | narzędzie Realtime Colors
- [Making Sense of OKLCH() & Modern CSS Colors](https://www.youtube.com/watch?v=1NX2kmvbWFQ) | Academind | OKLCH od podstaw
- [Build smarter color systems with relative colors](https://www.youtube.com/watch?v=vGfTyHPWZLE) | Kevin Powell | wyprowadzanie odcieni w CSS
- [The 80% of UI Design - Typography](https://www.youtube.com/watch?v=9-oefwZ6Z74) | Sajid | typografia w interfejsie
- [Mathematically Perfect Typography for Web Design](https://www.youtube.com/watch?v=7sUUzOCv47U) | Kole Jain | skale wielkości
- [15 rules to adjust typography like a pro](https://www.youtube.com/watch?v=273iUvw2ljw) | BONT | zasady dopracowania tekstu
- [Complete Layout Guide](https://www.youtube.com/watch?v=MlsV3hu84as) | Flux Academy | układ strony
- [The Easy Way to Pick Perfect Spacing](https://www.youtube.com/watch?v=-O1ds-kPUZg) | Sajid | odstępy
- [Breakpoint-Free CSS Grid Layouts](https://www.youtube.com/watch?v=bj0Z_GncIwY) | Kevin Powell | siatki bez punktów łamania

## Czytaj dalej

- [Butterick's Practical Typography](https://practicaltypography.com/) (nieotwarte) | Matthew Butterick | darmowa książka o typografii w sieci
- [Refactoring UI](https://refactoringui.com/) (nieotwarte) | Adam Wathan i Steve Schoger | kolor, hierarchia i odstępy dla programistów
- [Najlepsze książki o UI](https://www.untitledui.com/blog/ui-design-books) | Untitled UI | lista z opisami, w tym Thinking with Type i Grid Systems
- [OKLCH in CSS](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl) | Evil Martians | dlaczego warto odejść od RGB i HSL
- [Exploring the OKLCH ecosystem and its tools](https://evilmartians.com/chronicles/exploring-the-oklch-ecosystem-and-its-tools) (nieotwarte) | Evil Martians | narzędzia do skal i konwersji
- [Dictionary of Colour Combinations](https://github.com/mattdesl/dictionary-of-colour-combinations) | Matt DesLauriers | dane 348 zestawień Sanzo Wady
- [Technical Web Typography](https://smashingmagazine.com/2011/03/technical-web-typography-guidelines-and-techniques) (nieotwarte) | Smashing Magazine | zasady techniczne typografii w sieci
