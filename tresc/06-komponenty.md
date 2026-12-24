# Menu, komponenty i ekrany aplikacji

Ten rozdział to katalog części, z których składa się strona i aplikacja: menu, przyciski, pola, tabele i całe ekrany. Przy każdej części masz nazwę do promptu, liczby na start i typowy błąd. Najważniejsza myśl: komponent to nie obrazek, tylko zestaw stanów, więc w prompcie zawsze wymieniaj stany, a nie sam wygląd.

## Menu i nawigacja

Dziesięć sposobów na poruszanie się po stronie, od najbezpieczniejszych po najbardziej charakterne.

### Górny pasek nawigacji (navbar, header)

Poziomy pasek z logo, kilkoma linkami i jedną akcją. Działa, bo ludzie szukają menu dokładnie tam. NN/g zaleca, żeby na dużym ekranie pokazywać linki wprost, zamiast chować je pod ikoną hamburgera.

**Jak użyć:** Logo po lewej, 4–6 linków o konkretnych nazwach, jedno CTA po prawej. Wysokość 64–80 px. Zaznacz bieżącą stronę czymś więcej niż kolorem, na przykład podkreśleniem. Przy długiej stronie przyklej pasek, ale zmniejsz go po przewinięciu.

**Przykłady:** Stripe i Linear trzymają się tego układu, a różnią się krojem, gęstością i kolorem przycisku.

**Uważaj:** Przyklejony pasek potrafi zasłonić element z fokusem klawiatury. Kryterium 2.4.11 z WCAG 2.2 wymaga, żeby choć część tego elementu była widoczna. Pomaga `scroll-padding-top`.

```demo fonts="Familjen Grotesk:wght@500;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#e8462a;color:#fff6e6;font:500 18px "Familjen Grotesk",sans-serif}.n{display:flex;align-items:center;gap:34px;height:80px;padding:0 40px;background:#fff6e6;color:#2a120c}.n b{font-size:28px;letter-spacing:-1px;margin-right:auto}.n span{padding:27px 0 23px;border-bottom:4px solid transparent}.n .a{border-color:#e8462a}.n i{font-style:normal;background:#2a120c;color:#fff6e6;padding:13px 20px;border-radius:4px}h1{font-size:104px;line-height:.9;letter-spacing:-5px;margin:64px 40px 26px}p{margin:0 40px;font-size:22px;width:430px;line-height:1.4}.o{position:absolute;right:-70px;bottom:-130px;width:400px;height:400px;border-radius:50%;background:#ffc53d;box-shadow:inset -38px -26px 0 #f2a516}.o:after{content:"";position:absolute;left:180px;top:-44px;width:120px;height:60px;border-radius:0 100% 0 100%;background:#2f6b3a}</style>
<div class="r"><div class="n"><b>tłocznia</b><span class="a">Soki</span><span>Skrzynki</span><span>Sady</span><span>Dla biur</span><i>Zamów skrzynkę</i></div><h1>Pomarańcza<br>z wczoraj.</h1><p>Tłoczymy w nocy, wieziemy rano. We Wrocławiu przed ósmą.</p><div class="o"></div></div>
```

**Prompt:** Zbuduj header dla [marka]: logo po lewej, linki [lista 4–6 nazw], jedno CTA „[czasownik i efekt]” po prawej. Stany: hover, focus-visible, aria-current z podkreśleniem, wersja po przewinięciu (niższa, z tłem). Poniżej [szerokość] px linki przechodzą do panelu otwieranego przyciskiem z tekstem „Menu”. Ustaw scroll-padding-top równe wysokości paska.

**Źródła:** [NN/g, Menu design](https://www.nngroup.com/articles/menu-design/) · [W3C, What's New in WCAG 2.2](https://w3.org/WAI/standards-guidelines/wcag/new-in-22/)

### Mega menu (mega menu)

Szeroki panel pod linkiem, który pokazuje całą kategorię naraz, w grupach z nagłówkami. Sprawdza się w sklepach i dużych serwisach, bo nie trzeba przechodzić przez kaskadę wysuwanych list. NN/g odradza kaskady głębsze niż dwa poziomy i wskazuje mega menu jako zamiennik.

**Jak użyć:** 3–4 kolumny, w każdej do 7 linków, nagłówek kolumny też jest linkiem. Otwieraj kliknięciem, nie samym najechaniem. Dodaj strzałkę przy pozycji z podmenu. Jedno pole zostaw na polecany produkt lub zdjęcie.

**Uważaj:** Panel na cały ekran odcina kontekst. Zostaw widoczny fragment strony pod spodem i zamykaj klawiszem Esc.

```demo fonts="Marcellus|Figtree:wght@400;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:linear-gradient(160deg,#6d8f7b,#2f4a3f);font:16px Figtree,sans-serif;color:#1e2b25}.n{background:#fff;display:flex;gap:30px;align-items:center;height:76px;padding:0 38px}.n b{font:400 28px Marcellus,serif;margin-right:auto}.n .a{font-weight:600;border-bottom:2px solid}.p{background:#fff;border-top:1px solid #d5ddd8;display:grid;grid-template-columns:1fr 1fr 1fr 250px;gap:30px;padding:32px 38px 36px}h3{font:400 22px Marcellus,serif;margin:0 0 14px}.p div>span{display:block;padding:7px 0}.p u{text-underline-offset:4px}.f{background:#d9b99b;height:290px;position:relative;overflow:hidden}.f:before{content:"";position:absolute;left:75px;top:60px;width:100px;height:150px;border-radius:46px 46px 30px 30px;background:linear-gradient(90deg,#8c4a2f,#b8694a 45%,#733a23)}.f:after{content:"Wazon Glina, 189 zł";position:absolute;left:18px;bottom:16px;font-weight:600}.h{font:400 60px Marcellus,serif;color:#fff;margin:34px 38px}</style>
<div class="r"><div class="n"><b>Izba &amp; Len</b><span class="a">Dom ▴</span><span>Tekstylia ▾</span><span>Ogród ▾</span><span>Koszyk (2)</span></div><div class="p"><div><h3>Kuchnia</h3><span>Talerze i misy</span><span>Kubki</span><span>Deski dębowe</span><span>Szkło</span><span><u>Cała kuchnia</u></span></div><div><h3>Salon</h3><span>Wazony</span><span>Świece</span><span>Kosze z wikliny</span><span>Lampy</span><span><u>Cały salon</u></span></div><div><h3>Według materiału</h3><span>Glina</span><span>Len</span><span>Dąb</span><span>Mosiądz</span></div><div class="f"></div></div><div class="h">Rzeczy na lata</div></div>
```

**Prompt:** Dodaj mega menu dla kategorii [nazwa] z kolumnami [lista grup i linków] oraz jednym kafelkiem promocyjnym [produkt]. Otwieranie kliknięciem i klawiaturą, zamykanie Esc oraz kliknięciem poza panelem, `aria-expanded` na przycisku. Panel na pełną szerokość, ale nie wyższy niż 70% okna. Na telefonie zamień kolumny w akordeon.

**Źródła:** [NN/g, Menu design](https://www.nngroup.com/articles/menu-design/)

### Pełnoekranowe menu typograficzne (fullscreen overlay menu)

Kliknięcie przykrywa cały ekran kilkoma ogromnymi linkami. To moment marki: menu staje się plakatem. Pasuje do studiów, portfolio, restauracji i wydarzeń, gdzie stron jest mało.

**Jak użyć:** 4–6 pozycji w rozmiarze 72–120 px, obok mniejszym krojem kontakt i adres. Najechanie zmienia tło, zdjęcie albo wcięcie pozycji. Wejście 200–300 ms, wyjście krótsze.

**Uważaj:** NN/g odradza zakrywanie całej strony na dużym ekranie i chowanie głównego menu. Używaj, gdy marka jest ważniejsza niż szybkie zadanie, a najważniejszy link zostaw widoczny w pasku. Zablokuj przewijanie tła i trzymaj fokus w środku.

```demo fonts="Anton|Work Sans:wght@500"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#ff9ec7;color:#5a0b1e;font:500 18px "Work Sans",sans-serif;padding:30px 40px;box-sizing:border-box}.t{display:flex;justify-content:space-between}.m{font:400 106px/1.02 Anton,sans-serif;text-transform:uppercase;margin-top:26px}.m div{position:relative;width:max-content}.m .a{color:#ff9ec7;background:#d3122f;margin-left:-40px;padding:0 40px 0 90px}.s{position:absolute;right:40px;bottom:34px;text-align:right;line-height:1.6}.c{position:absolute;right:70px;top:120px;width:190px;height:260px;background:#d3122f;border-radius:0 0 95px 95px;overflow:hidden}.c:before{content:"";position:absolute;inset:70px 0 0;background:#ffd9e8;border-radius:0 0 95px 95px}.c:after{content:"";position:absolute;left:60px;top:44px;width:62px;height:62px;border-radius:50%;background:#ffcf33}</style>
<div class="r"><div class="t"><span>Bar Wiśnia</span><span>Zamknij ✕</span></div><div class="m"><div>Karta</div><div class="a">Koncerty</div><div>Stolik</div><div>Dojazd</div></div><div class="c"></div><div class="s">Rynek 14, Świdnica<br>wt–nd, 17:00–1:00</div></div>
```

**Prompt:** Zrób pełnoekranowe menu dla [marka, klimat]: pozycje [lista] krojem [nazwa] w rozmiarze clamp(48px, 11vw, 120px), aktywna pozycja [zmiana tła, wcięcie]. Użyj elementu dialog, fokus zamknięty w środku, Esc zamyka, tło bez przewijania. Wejście 280 ms ease-out, wyjście 200 ms, a przy prefers-reduced-motion tylko zmiana widoczności.

**Źródła:** [NN/g, Menu design](https://www.nngroup.com/articles/menu-design/) · [NN/g, Animation duration](https://nngroup.com/articles/animation-duration)

### Panel boczny aplikacji (sidebar navigation)

Pionowe menu po lewej, standard w aplikacjach. Mieści więcej pozycji niż pasek górny, łatwo je grupować i skanować od góry do dołu.

**Jak użyć:** Szerokość 220–280 px, wariant zwinięty 56–72 px z podpowiedziami przy ikonach. Grupy po 3–6 pozycji. U góry przełącznik przestrzeni lub konta, na dole ustawienia. Aktywna pozycja ma tło, nie tylko inny kolor tekstu. Etykiety zaczynaj od najważniejszego słowa.

**Uważaj:** Ikona przy każdej pozycji nie pomaga, jeśli ikony są podobne. Tekst jest obowiązkowy. Nie dawaj licznika każdej pozycji, bo wtedy żaden nie znaczy.

```demo fonts="Hanken Grotesk:wght@400;600;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;display:grid;grid-template-columns:262px 1fr;background:#fbfaf7;color:#22301f;font:16px "Hanken Grotesk",sans-serif}.s{background:#2d4a2b;color:#dfe9d3;padding:24px 14px}.s b{display:block;font-size:22px;font-weight:800;padding:0 12px 22px;color:#fff}.s small{display:block;font-size:15px;color:#a9c19a;padding:16px 12px 6px}.s span{display:flex;justify-content:space-between;padding:10px 12px;border-radius:8px}.s .a{background:#d8f06c;color:#22301f;font-weight:600}.m{padding:34px 38px}h2{font-size:36px;font-weight:800;letter-spacing:-1px;margin:0 0 6px}.g{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin-top:26px}.g i{height:92px;border-radius:8px;background:#7ba05b}.g .b{background:#c8d9a8}.g .c{background:#e2a63b}.g .d{background:#ece8dc}p{margin:22px 0 0}</style>
<div class="r"><div class="s"><b>Grządka</b><span class="a">Plan ogrodu</span><span>Dziś do zrobienia <em>4</em></span><span>Kalendarz siewu</span><small>Miejsca</small><span>Działka Podgórze</span><span>Balkon</span><small>Zapasy</small><span>Nasiona</span><span>Narzędzia</span></div><div class="m"><h2>Działka Podgórze</h2>Dwie grządki czekają na podlanie<div class="g"><i></i><i></i><i class="b"></i><i class="b"></i><i class="c"></i><i></i><i class="d"></i><i class="b"></i><i></i><i></i><i class="c"></i><i class="d"></i><i></i><i></i><i class="b"></i><i class="d"></i><i class="d"></i><i></i></div><p>Pomidory, 6 pól. Ostatnie podlewanie wczoraj o 19:10.</p></div></div>
```

**Prompt:** Zbuduj sidebar dla aplikacji [opis]: grupy [grupa: pozycje], przełącznik [konto/przestrzeń] u góry, ustawienia na dole. Szerokość 256 px, zwijanie do 64 px z tooltipami i zapamiętaniem stanu. Aktywna pozycja: tło [token] i aria-current. Na telefonie zamień w wysuwany panel. Liczniki tylko przy [pozycje].

**Źródła:** [NN/g, Menu design](https://www.nngroup.com/articles/menu-design/)

### Dolny pasek mobilny (bottom tab bar)

Od 3 do 5 głównych miejsc aplikacji na dole ekranu, w zasięgu kciuka. Zawsze widoczny, więc użytkownik wie, gdzie jest i co jeszcze istnieje.

**Jak użyć:** Ikona i podpis, nigdy sama ikona. Cel dotyku co najmniej 44 px wysokości, plus `env(safe-area-inset-bottom)`. Aktywna pozycja ma wypełnioną ikonę i mocniejszy podpis. Akcja tworzenia może dostać wyróżnione miejsce w środku.

**Uważaj:** Pasek służy do miejsc, nie do akcji typu „Udostępnij”. Szósta pozycja „Więcej” zwykle znaczy, że struktura jest nieprzemyślana.

```demo fonts="Nunito:wght@600;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#ffd84d;font:600 16px Nunito,sans-serif;color:#1c2552}.h{position:absolute;left:56px;top:190px;font:800 62px/1 Nunito,sans-serif;letter-spacing:-2px}.p{position:absolute;left:500px;top:34px;width:350px;height:620px;background:#fff;border-radius:44px;border:10px solid #1c2552;box-sizing:border-box;padding:30px 22px}.p h3{font:800 28px Nunito,sans-serif;margin:0 0 16px}.c{background:#cfe3ff;border-radius:22px;padding:18px;margin-bottom:12px}.c b{display:block;font-weight:800;font-size:19px}.c.o{background:#ffd9c7}.c i{display:block;height:12px;border-radius:9px;margin-top:12px;background:linear-gradient(90deg,#3566ff 65%,#fff 65%)}.c.o i{background:linear-gradient(90deg,#ff6a32 30%,#fff 30%)}.t{position:absolute;left:0;right:0;bottom:54px;background:#fff;border-top:2px solid #e4e8f5;display:grid;grid-template-columns:repeat(4,1fr);text-align:center;font-size:15px;padding:10px 6px}.t svg{display:block;margin:0 auto 2px;width:28px;height:28px;fill:none;stroke:#1c2552;stroke-width:2.4}.t .a{color:#3566ff;font-weight:800}.t .a svg{fill:#3566ff;stroke:#3566ff}</style>
<div class="r"><div class="h">Wszystko<br>pod kciukiem</div><div class="p"><h3>Cześć, Olu</h3><div class="c"><b>Hiszpański</b>13 z 20 słówek<i></i></div><div class="c o"><b>Włoski</b>6 z 20 słówek<i></i></div><div class="t"><span class="a"><svg viewBox="0 0 24 24"><path d="M3 11 12 4l9 7v9H3z"/></svg>Dziś</span><span><svg viewBox="0 0 24 24"><path d="M5 4h14v16H5zM9 4v16"/></svg>Talie</span><span><svg viewBox="0 0 24 24"><path d="M5 20V10M12 20V4M19 20v-7"/></svg>Postęp</span><span><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c1-9 15-9 16 0"/></svg>Profil</span></div></div></div>
```

**Prompt:** Dodaj dolny pasek z pozycjami [3–5 miejsc] dla widoku mobilnego. Każda ma ikonę z zestawu [nazwa] i podpis, cel dotyku min. 48 px, bezpieczny margines dolny. Stan aktywny: ikona wypełniona i kolor [token]. Ponowne dotknięcie aktywnej pozycji przewija do góry. Od [szerokość] px pasek zmienia się w panel boczny.

**Źródła:** Wiedza ogólna, bez sprawdzonego źródła.

### Pływająca wyspa (floating pill navbar, island nav)

Menu zamknięte w kapsule, która unosi się nad treścią u góry lub na dole ekranu. Zajmuje mało miejsca i pozwala obrazowi dojść do krawędzi. Dobra na stronę produktu lub jednego wydarzenia.

**Jak użyć:** Odstęp 12–24 px od krawędzi, 3–5 pozycji, jedno CTA w środku kapsuły. Tło nieprzezroczyste w co najmniej 80% albo zmieniane zależnie od sekcji. Aktywną sekcję pokaż przesuwającym się tłem.

**Uważaj:** To dziś częsty odruch AI, razem z rozmyciem i cienką jasną ramką. Kapsuła potrzebuje powodu: pełnego zdjęcia, mapy, wideo. Sprawdź kontrast nad najjaśniejszym i najciemniejszym fragmentem strony.

```demo fonts="Syne:wght@600;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:linear-gradient(#f7a072 0,#f6c28b 38%,#f9dcb0 56%);font:600 17px Syne,sans-serif;color:#16324f}.s{position:absolute;left:600px;top:110px;width:150px;height:150px;border-radius:50%;background:#fff3d6}svg{position:absolute;inset:0}.n{position:absolute;left:50%;top:24px;transform:translateX(-50%);display:flex;gap:4px;align-items:center;background:#16324f;color:#fff;border-radius:40px;padding:7px;white-space:nowrap}.n span{padding:13px 20px;border-radius:30px}.n .a{background:#2f5d86}.n i{font-style:normal;background:#ffd166;color:#16324f;padding:13px 22px;border-radius:30px}h1{position:absolute;left:48px;top:120px;margin:0;font:800 92px/.92 Syne,sans-serif;letter-spacing:-4px}p{position:absolute;left:52px;bottom:26px;color:#fff;margin:0;font-size:20px}</style>
<div class="r"><div class="s"></div><svg viewBox="0 0 960 600"><path d="M0 400 180 300 320 370 520 240 700 350 820 290 960 380V600H0z" fill="#c97b63"/><path d="M0 470 220 380 420 450 640 350 960 460V600H0z" fill="#7c5574"/><path d="M0 530 260 460 560 520 800 450 960 510V600H0z" fill="#16324f"/></svg><h1>Trzy dni<br>w Sowich</h1><p>12–14 czerwca, 64 km, dwa noclegi w schroniskach</p><div class="n"><span>Trasa</span><span class="a">Noclegi</span><span>Sprzęt</span><i>Dołącz do wyprawy</i></div></div>
```

**Prompt:** Zrób pływającą nawigację w kapsule dla [strona], pozycje [lista], CTA „[tekst]”. Pozycja [góra/dół], 20 px od krawędzi, tło [kolor] o kryciu min. 90%, bez glassmorphismu. Aktywna sekcja śledzona IntersectionObserverem, tło aktywnej pozycji przesuwa się transformem w 200 ms. Na telefonie przenieś ją na dół.

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Paleta poleceń (command palette, Cmd+K)

Pole wyszukiwania otwierane skrótem, które łączy nawigację, akcje i wyniki. Osoba, która używa aplikacji codziennie, robi w niej wszystko bez myszy.

**Jak użyć:** Skrót Cmd/Ctrl+K oraz widoczny przycisk z tym skrótem. Pokaż od razu ostatnie i proponowane pozycje, zanim ktoś coś wpisze. Wyniki grupuj: strony, akcje, rekordy. Przy akcjach dopisz ich własne skróty, bo tak ludzie się ich uczą.

**Przykłady:** Raycast zbudował wokół tego wzorca cały produkt, Linear używa go do prawie wszystkich akcji.

**Uważaj:** Paleta jest dodatkiem, nie zamiennikiem menu. Emil Kowalski radzi nie animować akcji z klawiatury, które powtarza się wiele razy dziennie.

```demo fonts="Commit Mono|Instrument Sans:wght@400;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#3b1d5e;font:17px "Instrument Sans",sans-serif;color:#2a1744}.k{position:absolute;inset:0;opacity:.35;background:repeating-linear-gradient(0deg,#5a3488 0 1px,transparent 1px 60px),linear-gradient(90deg,#4a2873 220px,transparent 220px)}.p{position:absolute;left:150px;top:62px;width:660px;background:#fffaf0;border-radius:14px;overflow:hidden;box-shadow:0 34px 70px #16052c99}.q{font-size:26px;padding:22px 26px;border-bottom:2px solid #eadfc9}.q i{display:inline-block;width:3px;height:27px;background:#ff5c39;vertical-align:-5px}small{display:block;font-size:15px;color:#76618c;padding:16px 26px 6px}.p div>span{display:flex;justify-content:space-between;padding:12px 26px}.p .a{background:#ff5c39;color:#2a0a02;font-weight:600}kbd{font:15px "Commit Mono",monospace}.f{display:flex;gap:24px;padding:13px 26px;background:#f4e9d3;margin-top:12px;font:15px "Commit Mono",monospace}</style>
<div class="r"><div class="k"></div><div class="p"><div class="q">faktura<i></i></div><div><small>Akcje</small><span class="a">Wystaw nową fakturę<kbd>N F</kbd></span><span>Wyślij przypomnienie o fakturze<kbd>P</kbd></span><small>Dokumenty</small><span>Faktura 12/2026, Piekarnia Zakwas<kbd>opłacona</kbd></span><span>Faktura 11/2026, Studio Młyn<kbd>3 dni po terminie</kbd></span><small>Ustawienia</small><span>Szablon faktury<kbd></kbd></span></div><div class="f"><span>↑↓ wybierz</span><span>Enter otwórz</span><span>Esc zamknij</span></div></div></div>
```

**Prompt:** Dodaj command palette (Cmd/Ctrl+K) w [stack], najlepiej na bibliotece cmdk lub jej odpowiedniku. Grupy: Akcje [lista], Strony [lista], Rekordy z wyszukiwarki [źródło]. Dopasowanie rozmyte z obsługą polskich znaków wpisanych bez ogonków. Puste pole pokazuje 5 ostatnich pozycji. Brak wyników proponuje [akcja]. Otwieranie bez animacji.

**Źródła:** [Emil Kowalski, Great animations](https://emilkowal.ski/ui/great-animations)

### Menu kontekstowe (dropdown menu, context menu)

Krótka lista akcji dla jednego obiektu, otwierana przyciskiem z trzema kropkami albo prawym kliknięciem. Zdejmuje z ekranu dziesiątki rzadko używanych przycisków.

**Jak użyć:** Do 7–8 pozycji, w grupach rozdzielonych linią. Najczęstsza akcja na górze, niszcząca na dole, w kolorze błędu. Menu ma wyrastać z miejsca kliknięcia, więc ustaw `transform-origin` przy przycisku, a skalę zaczynaj od 0.95, nie od zera.

**Uważaj:** Prawe kliknięcie to skrót, a nie jedyna droga. Ta sama lista musi być pod widocznym przyciskiem. Najważniejszą akcję wyjmij z menu na wierzch.

```demo fonts="Chivo:wght@400;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#d7dadd;font:17px Chivo,sans-serif;color:#15181c}.g{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:26px}.g i{height:262px;display:block;position:relative;background:linear-gradient(#8fb7d6 55%,#3f5f49 55%)}.g i:nth-child(2){background:radial-gradient(circle at 60% 40%,#ffe2a8 0 60px,transparent 61px),linear-gradient(#e2775b,#79305a)}.g i:nth-child(3){background:linear-gradient(115deg,#1f2a3a 45%,#c7cfd6 45% 58%,#40566e 58%)}.g i:nth-child(4){background:repeating-linear-gradient(90deg,#b98d5c 0 26px,#a77b4c 26px 30px)}.g i:nth-child(5){background:radial-gradient(circle at 50% 100%,#f3f0e8 0 150px,#506b73 151px);outline:5px solid #0a66ff}.g i:nth-child(6){background:linear-gradient(#33513f,#9fbf77)}.m{position:absolute;left:520px;top:196px;width:300px;background:#fff;border-radius:6px;padding:7px;box-shadow:0 18px 44px #0006}.m span{display:flex;justify-content:space-between;padding:11px 13px;border-radius:4px}.m .a{background:#0a66ff;color:#fff}.m hr{border:0;border-top:1px solid #dcdfe2;margin:6px 0}.m .d{color:#b3201a;font-weight:700}</style>
<div class="r"><div class="g"><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="m"><span>Otwórz<b>Enter</b></span><span class="a">Dodaj do albumu<b>›</b></span><span>Zmień nazwę<b>F2</b></span><span>Pobierz oryginał</span><hr><span>Kopiuj link</span><span>Ukryj w galerii</span><hr><span class="d">Usuń zdjęcie<b>Del</b></span></div></div>
```

**Prompt:** Zrób menu akcji dla [obiekt] z pozycjami [lista], w grupach [podział], akcja niszcząca na końcu. Otwieranie przyciskiem „Więcej akcji”, prawym kliknięciem i klawiszem menu. Nawigacja strzałkami, Esc zamyka i oddaje fokus przyciskowi. Użyj Popover API lub [biblioteka], skala od 0.95 z transform-origin przy przycisku, 150 ms.

**Źródła:** [Emil Kowalski, 7 practical animation tips](https://emilkowal.ski/ui/7-practical-animation-tips) · [NN/g, Menu design](https://www.nngroup.com/articles/menu-design/)

### Zakładki (tabs)

Kilka widoków tego samego tematu w jednym miejscu. Działają, gdy użytkownik potrzebuje naraz tylko jednego i nie musi porównywać ich ze sobą.

**Jak użyć:** 2–6 zakładek o krótkich nazwach, jedna linia. Aktywna wyraźnie połączona z treścią pod spodem. Zapisuj wybór w adresie, żeby dało się wysłać link. Na telefonie pozwól przewijać poziomo i pokaż uciętą kolejną zakładkę.

**Uważaj:** Nie chowaj w zakładkach treści, którą wszyscy muszą przeczytać. Jeśli ludzie skaczą między dwiema, połącz je. Zakładki to nie filtry i nie nawigacja po stronach.

```demo fonts="Zilla Slab:wght@500;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#5b6f4e;font:500 19px "Zilla Slab",serif;color:#2d2618;padding:44px 50px;box-sizing:border-box}.t{display:flex;gap:6px;align-items:flex-end}.t span{padding:13px 26px;border-radius:12px 12px 0 0;background:#c9b88f}.t .b{background:#b9a06c}.t .a{background:#f7edd3;font-weight:700;padding:18px 28px}.c{background:#f7edd3;height:470px;padding:34px 40px;box-sizing:border-box;border-radius:0 12px 0 0;background-image:repeating-linear-gradient(transparent 0 37px,#dccba0 37px 38px);line-height:38px}h2{font-size:42px;margin:0;line-height:76px}.c div{display:grid;grid-template-columns:110px 1fr}b{font-weight:700}</style>
<div class="r"><div class="t"><span class="a">Składniki</span><span>Wykonanie</span><span class="b">Uwagi babci</span><span>Zdjęcia (4)</span></div><div class="c"><h2>Chleb na zakwasie</h2><div><b>500 g</b><span>mąki pszennej typ 750</span><b>350 g</b><span>wody, letniej</span><b>100 g</b><span>zakwasu, dokarmionego rano</span><b>10 g</b><span>soli kamiennej</span></div><p style="margin:38px 0 0">Wystarcza na dwa bochenki po około 450 g.</p></div></div>
```

**Prompt:** Zamień [treść] na zakładki [lista]. Role tablist, tab i tabpanel, strzałki zmieniają zakładkę, wybór w parametrze URL. Styl aktywnej: [opis], połączona z panelem. Wysokość panelu nie skacze przy zmianie. Na telefonie przewijanie poziome z zatrzaskiem.

**Źródła:** Wiedza ogólna, bez sprawdzonego źródła.

### Okruszki i spis treści ze śledzeniem (breadcrumbs, table of contents, scrollspy)

Okruszki mówią, gdzie strona leży w strukturze. Spis treści mówi, gdzie jesteś w długim tekście, bo podświetla bieżącą sekcję. Razem odpowiadają na pytanie „gdzie ja jestem”, które NN/g wymienia jako jedno z zadań nawigacji.

**Jak użyć:** Okruszki nad tytułem, bieżąca strona bez linku. Spis w bocznej kolumnie, `position: sticky`, najwyżej dwa poziomy. Aktywna pozycja zmienia grubość i ma znacznik przy krawędzi. Na telefonie zwiń spis do elementu details.

**Uważaj:** Okruszki nie mają sensu na stronie z jednym poziomem. Podświetlanie w Chrome można oddać przeglądarce przez `scroll-target-group`, ale to nowość i potrzebuje zapasowego rozwiązania.

```demo fonts="Literata:opsz,wght@7..72,400;7..72,600|Karla:wght@400;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#eef3f4;color:#12343b;font:16px Karla,sans-serif;display:grid;grid-template-columns:250px 1fr;gap:46px;padding:34px 46px;box-sizing:border-box}.b{grid-column:1/-1;height:20px;color:#4b6a70}.b u{text-underline-offset:3px}.s span{display:block;padding:9px 0 9px 18px;border-left:3px solid #c3d3d6}.s .a{border-color:#c2410c;font-weight:700;color:#9a3208}.s .i{padding-left:36px}h1{font:600 50px/1.05 Literata,serif;letter-spacing:-1px;margin:0 0 20px}p{font:400 20px/1.6 Literata,serif;margin:0 0 16px;max-width:570px}h2{font:600 28px Literata,serif;margin:22px 0 10px}svg{display:block;margin:4px 0}</style>
<div class="r"><div class="b"><u>Atlas</u> / <u>Morze</u> / <u>Bałtyk</u> / Prądy</div><div class="s"><span>Skąd się biorą</span><span class="a">Wlewy z Morza Północnego</span><span class="i">Rok bez wlewu</span><span class="i">Zasolenie</span><span>Wiatr i cofka</span><span>Jak mierzymy</span></div><div><h1>Prądy Bałtyku</h1><p>Bałtyk jest prawie zamknięty. Słona woda wpada przez wąskie cieśniny i opada na dno, bo jest cięższa.</p><svg width="570" height="150" viewBox="0 0 570 150"><rect width="570" height="150" fill="#9cc7cf"/><path d="M0 60 80 95 130 70 230 120 330 100 440 135 570 110V150H0z" fill="#7a6a55"/><path d="M0 45C60 60 80 88 130 63 180 90 210 112 330 92 400 110 420 125 440 127" stroke="#c2410c" stroke-width="7" fill="none"/></svg><h2>Rok bez wlewu</h2><p>Gdy wiatr nie sprzyja, przy dnie kończy się tlen.</p></div></div>
```

**Prompt:** Dodaj do szablonu artykułu okruszki (nav z aria-label i dane strukturalne BreadcrumbList) oraz spis treści generowany z nagłówków h2 i h3. Spis sticky od [szerokość] px, bieżąca sekcja przez IntersectionObserver z aria-current. Nagłówki mają stałe id i scroll-margin-top. Na telefonie spis w details na górze.

**Źródła:** [NN/g, Menu design](https://www.nngroup.com/articles/menu-design/) · [Chrome for Developers, What's new in web UI](https://developer.chrome.com/blog/new-in-web-ui-io26)

## Komponenty

Klocki, które powtarzają się na każdym ekranie, więc każda decyzja mnoży się przez dziesiątki użyć.

### Przyciski i ich stany (buttons, button states)

Przycisk ma pokazać ważność i odpowiedzieć na dotyk. Refactoring UI proponuje stopniowanie: akcja główna to pełne wypełnienie, druga to obrys lub lżejsze tło, trzecia wygląda jak link.

**Jak użyć:** Jedna akcja główna na widok. Wysokość 44–52 px, tekst to czasownik i skutek. Zdefiniuj siedem stanów: domyślny, hover, focus, wciśnięty, ładowanie, sukces, nieaktywny. Przy wciśnięciu skala 0.97. Podczas ładowania nie zmieniaj szerokości.

**Uważaj:** Dwa równorzędne przyciski obok siebie to klasyczny ślad szablonu. Nieaktywny przycisk bez wyjaśnienia frustruje, więc lepiej pozwól kliknąć i pokaż, czego brakuje.

```demo fonts="Rubik:wght@500;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#c9f2e4;font:500 18px Rubik,sans-serif;color:#0c2b45;padding:42px 50px;box-sizing:border-box}h2{font-size:50px;letter-spacing:-2px;margin:0 0 26px}.g{display:grid;grid-template-columns:repeat(4,1fr);gap:26px 20px}.g small{display:block;font-size:15px;margin-top:10px}.b{height:58px;border-radius:14px;background:#ff5470;color:#2b0009;display:flex;align-items:center;justify-content:center;gap:10px;font-weight:700;box-shadow:0 6px 0 #b82440;box-sizing:border-box}.h{background:#ff6f87}.f{outline:4px solid #0c2b45;outline-offset:4px}.p{transform:translateY(6px);box-shadow:none}.d{background:#b9d8cf;box-shadow:none;color:#48666a}.s{background:#0c2b45;color:#fff;box-shadow:0 6px 0 #03101c}.o{background:none;box-shadow:inset 0 0 0 3px #0c2b45;color:#0c2b45}.t{background:none;box-shadow:none;text-decoration:underline;text-underline-offset:5px;color:#0c2b45}.l:before{content:"";width:20px;height:20px;border-radius:50%;border:4px solid #2b0009;border-right-color:transparent;box-sizing:border-box}</style>
<div class="r"><h2>Jeden bilet, wszystkie stany</h2><div class="g"><div><div class="b">Kup bilet</div><small>Domyślny</small></div><div><div class="b h">Kup bilet</div><small>Hover</small></div><div><div class="b f">Kup bilet</div><small>Focus</small></div><div><div class="b p">Kup bilet</div><small>Wciśnięty</small></div><div><div class="b l">Kupuję</div><small>Ładowanie</small></div><div><div class="b s">✓ Masz bilet</div><small>Sukces</small></div><div><div class="b d">Wyprzedane</div><small>Nieaktywny z powodem</small></div><div><div class="b h">Spróbuj ponownie</div><small>Po błędzie</small></div><div><div class="b">Kup bilet</div><small>Główny</small></div><div><div class="b o">Zobacz program</div><small>Drugi</small></div><div><div class="b t">Regulamin</div><small>Trzeci</small></div></div></div>
```

**Prompt:** Zbuduj komponent Button w [stack] z wariantami primary, secondary, ghost, danger i rozmiarami 36, 44, 52 px. Stany: hover, focus-visible (obrys 3 px), active (scale 0.97, 100 ms), loading (spinner, ta sama szerokość, blokada drugiego kliknięcia), success, disabled. Kolory wyłącznie z tokenów. Pokaż stronę ze wszystkimi kombinacjami.

**Źródła:** [Refactoring UI, 7 Practical Tips](https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886) · [Emil Kowalski, 7 practical animation tips](https://emilkowal.ski/ui/7-practical-animation-tips)

### Pole i układ formularza (text field, form layout)

Pole składa się z etykiety, podpowiedzi, wartości i komunikatu. Baymard zaleca etykietę nad polem i jedną kolumnę, bo formularze wielokolumnowe ludzie czytają w złej kolejności.

**Jak użyć:** Wysokość 44–52 px, tekst min. 16 px, żeby iPhone nie powiększał strony. Szerokość pola podpowiada długość odpowiedzi: kod pocztowy jest krótki. Pytaj tylko o to, co potrzebne teraz. Błąd pod polem, po opuszczeniu pola, a po poprawie znika od razu.

**Uważaj:** Placeholder zamiast etykiety znika w chwili pisania. Sprawdzanie przy pierwszym znaku krzyczy na kogoś, kto jeszcze nie skończył.

```demo fonts="Gabarito:wght@500;700|Outfit:wght@400;500"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;font:17px Outfit,sans-serif;color:#0f2a5f;display:grid;grid-template-columns:370px 1fr}.l{background:#2456e6;color:#fff;padding:44px 40px;position:relative}.l h2{font:700 52px/.98 Gabarito,sans-serif;margin:0;letter-spacing:-1.5px}.l svg{position:absolute;left:0;bottom:0}.f{padding:36px 54px}label{display:block;font-weight:500;margin:0 0 6px}.f small{display:block;font-size:15px;color:#51648c;margin:-3px 0 7px}.i{height:50px;border:2px solid #8fa2cc;border-radius:10px;display:flex;align-items:center;padding:0 15px;margin-bottom:18px;box-sizing:border-box;font-size:18px}.i.ok{border-color:#15803d}.i.ok:after{content:"✓";margin-left:auto;color:#15803d;font-weight:700}.i.e{border-color:#b91c1c;margin-bottom:6px}.er{color:#b91c1c;margin-bottom:16px;font-weight:500}.w{display:flex;gap:16px}.b{background:#ffcb2e;border-radius:10px;height:54px;display:grid;place-items:center;font:700 20px Gabarito,sans-serif}</style>
<div class="r"><div class="l"><h2>Zapisz psa na pierwszą wizytę</h2><svg width="370" height="270" viewBox="0 0 370 270"><path d="M70 270V170q0-70 80-70h40q90 0 90 90v80z" fill="#ffcb2e"/><circle cx="185" cy="95" r="66" fill="#ffcb2e"/><path d="M125 60q-50 0-46 84 40 6 56-54zM245 60q50 0 46 84-40 6-56-54z" fill="#0f2a5f"/><circle cx="162" cy="90" r="8" fill="#0f2a5f"/><circle cx="208" cy="90" r="8" fill="#0f2a5f"/><ellipse cx="185" cy="116" rx="15" ry="10" fill="#0f2a5f"/></svg></div><div class="f"><label>Imię psa</label><div class="i ok">Borys</div><label>Telefon</label><small>Zadzwonimy tylko, gdy zmieni się termin</small><div class="i e">601 22</div><div class="er">Brakuje cyfr. Numer ma ich 9.</div><div class="w"><div style="flex:1"><label>Miejscowość</label><div class="i ok">Świebodzice</div></div><div style="width:130px"><label>Kod</label><div class="i">58-160</div></div></div><label>Co się dzieje? (opcjonalnie)</label><div class="i"></div><div class="b">Wybierz termin</div></div></div>
```

**Prompt:** Zrób formularz [cel] z polami [lista]. Jedna kolumna, etykiety nad polami, wskazówka pod etykietą tam, gdzie format nie jest oczywisty. Właściwe type, inputmode i autocomplete. Walidacja po opuszczeniu pola i przy wysyłaniu, błąd znika podczas poprawiania, fokus idzie do pierwszego błędu. Przycisk „[czasownik i skutek]”.

**Źródła:** [Baymard, Form Design](https://baymard.com/learn/form-design) · [Baymard, Inline form validation](https://baymard.com/blog/inline-form-validation)

### Kontrolki wyboru (segmented control, toggle, checkbox, radio, select)

Typ kontrolki mówi, ile można wybrać i kiedy to zadziała. Przełącznik działa od razu, checkbox czeka na zapis. Radio to jedno z kilku, checkbox to dowolnie wiele.

**Jak użyć:** 2–4 krótkie opcje: segment. 2–6 dłuższych: radio lub karty wyboru. Powyżej 7: select, a powyżej 15 select z wyszukiwaniem. Rozmiary produktu pokaż jako przyciski, bo Baymard zauważył, że ludzie przeoczają listy rozwijane z rozmiarami. Klikalna jest też etykieta.

**Uważaj:** Przełącznik obok przycisku „Zapisz” wprowadza w błąd. Opcje niedostępne pokaż i opisz, zamiast usuwać.

```demo fonts="Bowlby One|DM Sans:wght@500;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f3e9dc;font:500 18px "DM Sans",sans-serif;color:#3b1a10;display:grid;grid-template-columns:400px 1fr}.l{background:#7b2d14;position:relative}.cup{position:absolute;left:95px;top:150px;width:210px;height:270px;background:linear-gradient(90deg,#fff 0,#f7e4cd 60%,#dcbf9f);clip-path:polygon(0 0,100% 0,84% 100%,16% 100%)}.cup:after{content:"";position:absolute;left:0;right:0;top:80px;height:96px;background:#ff8a3c}.lid{position:absolute;left:82px;top:122px;width:236px;height:32px;border-radius:10px 10px 0 0;background:#3b1a10}.f{padding:36px 46px}h2{font:400 42px/1 "Bowlby One",sans-serif;margin:0 0 22px}h4{margin:0 0 10px;font-size:18px}.s{display:grid;grid-template-columns:repeat(3,1fr);border-radius:12px;background:#dfcdb7;padding:5px;margin-bottom:22px;text-align:center}.s span{padding:12px}.s .a{background:#fff;border-radius:9px;font-weight:700}.q{display:flex;gap:10px;margin-bottom:22px}.q span{border:2px solid #a5806a;border-radius:12px;padding:13px 17px}.q .a{border-color:#7b2d14;background:#7b2d14;color:#fff}.q .x{border-style:dashed;color:#80604e}.c{display:flex;align-items:center;gap:13px;margin-bottom:13px}.c i{width:27px;height:27px;border:2px solid #7b2d14;border-radius:7px;box-sizing:border-box;display:grid;place-items:center;font-style:normal;color:#fff}.c .a{background:#7b2d14}.t{display:flex;justify-content:space-between;border-top:2px solid #dfcdb7;padding-top:18px;margin-top:20px}.t i{width:58px;height:32px;border-radius:20px;background:#ff8a3c;position:relative}.t i:after{content:"";position:absolute;right:4px;top:4px;width:24px;height:24px;border-radius:50%;background:#fff}</style>
<div class="r"><div class="l"><div class="lid"></div><div class="cup"></div></div><div class="f"><h2>Latte owsiane</h2><h4>Temperatura</h4><div class="s"><span class="a">Gorące</span><span>Letnie</span><span>Z lodem</span></div><h4>Rozmiar</h4><div class="q"><span>250 ml</span><span class="a">350 ml</span><span class="x">450 ml, brak kubków</span></div><h4>Dodatki</h4><div class="c"><i class="a">✓</i>Dodatkowe espresso, 4 zł</div><div class="c"><i></i>Syrop z palonego cukru, 3 zł</div><div class="t">Mój kubek, 2 zł taniej<i></i></div></div></div>
```

**Prompt:** Dobierz kontrolki dla opcji [lista opcji z liczbą wariantów i tym, czy zmiana działa od razu]. Uzasadnij każdą jednym zdaniem, potem zbuduj je na natywnych inputach ze stylem [opis]. Cała etykieta klikalna, cel min. 44 px, widoczny focus, stan zaznaczony czytelny także bez koloru, opcja niedostępna z powodem.

**Źródła:** [Baymard, Form Design](https://baymard.com/learn/form-design)

### Karty (cards)

Karta zamyka jedną rzecz, którą można otworzyć, porównać albo przenieść. Ramka ma sens, gdy elementy są niezależne i mieszane: zdjęcie, tytuł, cena, akcja.

**Jak użyć:** Jedna główna treść i jedna akcja na kartę. Klikalna jest cała karta, ale link siedzi w tytule. Stała kolejność pól i stałe proporcje zdjęć. Zróżnicuj rozmiary, jeśli elementy mają różną wagę.

**Uważaj:** Trzy jednakowe karty z ikoną w kółku to najłatwiejszy do rozpoznania ślad AI. Nie wkładaj karty w kartę. Często wystarczy odstęp i linia.

```demo fonts="Yeseva One|Mulish:wght@500;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f7c5cc;font:500 17px Mulish,sans-serif;color:#33202a;display:grid;grid-template-columns:1.35fr 1fr;grid-template-rows:1fr 1fr;gap:20px;padding:30px;box-sizing:border-box}.c{background:#fffdf9;display:flex;overflow:hidden}.c.b{grid-row:1/3;flex-direction:column}.i{flex:1;position:relative;overflow:hidden}.t{padding:20px 22px}h3{font:400 25px/1.1 "Yeseva One",serif;margin:0 0 7px}.b h3{font-size:42px}.t b{display:block;margin-top:12px}.i svg{position:absolute;inset:0;width:100%;height:100%}.s .i{flex:0 0 150px}</style>
<div class="r"><div class="c b"><div class="i"><svg viewBox="0 0 500 340" preserveAspectRatio="xMidYMid slice"><rect width="500" height="340" fill="#8a1c3b"/><g fill="#ffb1bd"><circle cx="180" cy="130" r="62"/><circle cx="260" cy="105" r="66"/><circle cx="330" cy="150" r="60"/><circle cx="240" cy="180" r="70"/></g><g fill="#fff0ea"><circle cx="180" cy="130" r="26"/><circle cx="262" cy="104" r="28"/><circle cx="332" cy="150" r="24"/></g><path d="M240 220 225 340M262 215 285 340M200 210 180 340" stroke="#4f8a5b" stroke-width="10"/><path d="M130 220q60-30 90 50-70 20-90-50zM370 220q-70-20-90 50 70 20 90-50z" fill="#4f8a5b"/></svg></div><div class="t"><h3>Bukiet Matyldy</h3>Piwonie, eukaliptus i to, co rano było na giełdzie.<b>od 140 zł, odbiór dziś do 18:00</b></div></div><div class="c s"><div class="i" style="background:#e8a33d"><svg viewBox="0 0 150 260"><path d="M75 130V260" stroke="#355e3b" stroke-width="8"/><circle cx="75" cy="105" r="48" fill="#fff6dc"/><circle cx="75" cy="105" r="19" fill="#7a3e10"/></svg></div><div class="t"><h3>Pojedyncza łodyga</h3>Jedna, ale wybrana przez Ciebie.<b>12 zł</b></div></div><div class="c s"><div class="i" style="background:#355e3b"><svg viewBox="0 0 150 260"><path d="M45 170h60l-9 60H54z" fill="#d9734e"/><path d="M75 170V60M75 120q-45-5-50-50 45 5 50 50zM75 100q45-5 50-50-45 5-50 50z" stroke="#b9dc9c" stroke-width="4" fill="#8fc27a"/></svg></div><div class="t"><h3>Rośliny do cienia</h3>Przeżyją korytarz i Twój urlop.<b>od 45 zł</b></div></div></div>
```

**Prompt:** Zaprojektuj siatkę kart dla [obiekt] z polami [lista]. Najpierw oceń, czy karta jest potrzebna, czy wystarczy lista. Jedna karta większa dla [wyróżniony element], reszta mniejsza. Cała karta klikalna przez link w tytule, zdjęcia w stałych proporcjach, układ przez container queries. Bez ikon w kółkach i bez trzech identycznych kart.

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Listy i tabele danych (lists, data table)

Tabela jest najlepsza, gdy porównuje się wartości w kolumnach. Lista jest lepsza, gdy szuka się jednej rzeczy i ją otwiera.

**Jak użyć:** Liczby do prawej z `font-variant-numeric: tabular-nums`, tekst do lewej, nagłówek wyrównany tak jak kolumna. Wiersz 44–56 px, z wariantem gęstym 36 px. Przyklejony nagłówek. Linie poziome wystarczą, pionowe usuń. Akcje dla wielu wierszy pokaż dopiero po zaznaczeniu.

**Uważaj:** Na telefonie nie ściskaj ośmiu kolumn. Zostaw dwie lub trzy najważniejsze, a resztę przenieś do szczegółów. Zaprojektuj też 0, 1 i 10 000 wierszy oraz nazwę na 60 znaków.

```demo fonts="Sometype Mono:wght@400;600|Big Shoulders Display:wght@800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#13231c;color:#ffe9a8;font:17px "Sometype Mono",monospace;padding:30px 40px;box-sizing:border-box}h2{font:800 72px/.9 "Big Shoulders Display",sans-serif;margin:0 0 16px;text-transform:uppercase;display:flex;justify-content:space-between}table{width:100%;border-collapse:collapse;color:inherit;font:inherit}th{text-align:left;font-weight:400;color:#93b3a2;padding:9px 0;border-bottom:3px solid #ffe9a8}td{padding:14px 0;border-bottom:1px solid #33503f}.n{text-align:right}td:nth-child(2){font-weight:600;font-size:20px}.l td{color:#13231c;background:#ffb52e}.l td:first-child{box-shadow:-40px 0 #ffb52e}.l td:last-child{box-shadow:40px 0 #ffb52e}.x td{color:#93b3a2}</style>
<div class="r"><h2><span>Odjazdy</span><span>17:42</span></h2><table><tr><th>Godz.</th><th>Dokąd</th><th>Przewoźnik</th><th class="n">Peron</th><th class="n">Opóźn.</th></tr><tr class="l"><td>17:46</td><td>Wrocław Główny</td><td>Linia Sowia</td><td class="n">2</td><td class="n">0 min</td></tr><tr><td>17:58</td><td>Jelenia Góra</td><td>Linia Sowia</td><td class="n">1</td><td class="n">12 min</td></tr><tr><td>18:05</td><td>Kłodzko Miasto</td><td>Kolej Dolna</td><td class="n">3</td><td class="n">0 min</td></tr><tr><td>18:20</td><td>Legnica</td><td>Kolej Dolna</td><td class="n">1</td><td class="n">4 min</td></tr><tr class="x"><td>18:31</td><td>Świdnica Miasto</td><td>odwołany, bus sprzed dworca</td><td class="n">–</td><td class="n">–</td></tr><tr><td>18:47</td><td>Szklarska Poręba</td><td>Linia Sowia</td><td class="n">2</td><td class="n">105 min</td></tr></table></div>
```

**Prompt:** Zbuduj tabelę [dane] z kolumnami [nazwa: typ]. Liczby do prawej, tabular-nums, sortowanie z aria-sort, przyklejony nagłówek, zaznaczanie wierszy z paskiem akcji [lista]. Stany: ładowanie (szkielet w kształcie wierszy), pusto, brak wyników filtra, błąd. Poniżej [szerokość] px pokaż listę z polami [2–3 najważniejsze]. Przetestuj na 0, 1 i 10 000 rekordów.

**Źródła:** Wiedza ogólna, bez sprawdzonego źródła.

### Okno modalne, panel i popover (modal, drawer, popover)

Trzy sposoby na treść nad treścią. Modal zatrzymuje wszystko i wymaga decyzji. Panel wysuwa się z boku i zostawia kontekst. Popover to mały dodatek przy konkretnym elemencie.

**Jak użyć:** Modal tylko na krótką, ważną decyzję, szerokość 400–560 px. Panel 400–520 px na podgląd lub edycję rekordu z listy. Popover na kilka opcji. Wejście 200–300 ms, wyjście 200–250 ms. Zamyka Esc, przycisk i kliknięcie obok, chyba że przepadłyby wpisane dane.

**Uważaj:** Modal po trzech sekundach na stronie to przeszkoda, nie zachęta. Modal w modalu znaczy, że potrzebny jest osobny ekran. Tytuł ma nazywać decyzję, a przyciski jej skutki, nie „Tak” i „Nie”.

```demo fonts="Darker Grotesque:wght@600;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#e9e2f7;font:600 21px/1.25 "Darker Grotesque",sans-serif;color:#22143f}.b{padding:30px 40px;width:470px}.b h2{font-size:54px;font-weight:800;line-height:.9;margin:0 0 24px}.b span{display:flex;justify-content:space-between;padding:15px 12px;border-top:2px solid #c6b8e4}.b .a{background:#fff}.v{position:absolute;inset:0;background:#22143f66}.d{position:absolute;right:0;top:0;bottom:0;width:470px;background:#fff;padding:32px 36px;box-sizing:border-box}.d h3{font-size:44px;font-weight:800;line-height:.95;margin:0 0 14px}.i{height:180px;background:#ffd23f;position:relative;overflow:hidden;margin-bottom:18px}.i:before{content:"";position:absolute;left:90px;top:40px;width:220px;height:120px;border-radius:110px 110px 14px 14px;background:#6b3fd4}.i:after{content:"";position:absolute;left:150px;top:78px;width:100px;height:82px;border-radius:50px 50px 0 0;background:#22143f}.g{display:grid;grid-template-columns:120px 1fr;gap:7px;margin-bottom:22px}.k{display:flex;gap:12px}.k b{background:#6b3fd4;color:#fff;padding:13px 24px;font-weight:800}.k u{padding:13px 8px;text-underline-offset:5px}.x{position:absolute;right:26px;top:22px;font-size:28px}</style>
<div class="r"><div class="b"><h2>Warsztaty w lutym</h2><span>3.02 Linoryt<em>4 miejsca</em></span><span class="a">10.02 Budowa namiotu<em>2 miejsca</em></span><span>17.02 Szycie plecaka<em>komplet</em></span><span>24.02 Naprawa kurtki<em>9 miejsc</em></span></div><div class="v"></div><div class="d"><div class="x">✕</div><h3>Budowa namiotu<br>z odzysku</h3><div class="i"></div><div class="g"><span>Kiedy</span><span>wtorek, 10 lutego, 17:30</span><span>Gdzie</span><span>Hala B, wejście od torów</span><span>Zabierz</span><span>nożyczki i starą plandekę</span></div><div class="k"><b>Zajmij miejsce</b><u>Dodaj do kalendarza</u></div></div></div>
```

**Prompt:** Dla akcji [opis] wybierz modal, drawer albo popover i uzasadnij. Zbuduj na elemencie dialog lub Popover API. Fokus wchodzi do środka i wraca do przycisku, Esc zamyka, tło się nie przewija, a niezapisane zmiany wywołują pytanie. Tytuł „[decyzja]”, przyciski „[skutek A]” i „[skutek B]”. Na telefonie arkusz od dołu.

**Źródła:** [NN/g, Animation duration](https://nngroup.com/articles/animation-duration) · [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Toast i komunikat w miejscu (toast, inline message, undo)

Komunikat mówi, co się stało. Najlepiej pojawia się tam, gdzie użytkownik patrzy, czyli przy klikniętym elemencie. Toast w rogu zostaje dla zdarzeń w tle i dla cofania.

**Jak użyć:** Sukces: krótka zmiana na samym przycisku. Usunięcie: element znika, a pasek z „Cofnij” zostaje co najmniej 5 sekund i nie znika pod kursorem. Błąd: zostaje, dopóki ktoś go nie naprawi, z przyciskiem ponowienia. Naraz najwyżej jeden toast.

**Uważaj:** Znikający błąd to ukryty błąd. „Coś poszło nie tak” nie pomaga: napisz, co się nie udało i co zrobić. Dodaj `role="status"`, żeby czytnik ekranu przeczytał komunikat.

```demo fonts="Bitter:wght@500;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fdf3d7;font:500 19px Bitter,serif;color:#1d3a34;padding:36px 48px;box-sizing:border-box}h2{font-size:46px;font-weight:800;letter-spacing:-1.5px;margin:0 0 18px}.w{display:flex;justify-content:space-between;padding:20px 0;border-top:2px solid #1d3a34}.g{border:2px dashed #b09a5e;border-width:2px 0;color:#75683f}.e{background:#d63c2a;color:#fff;padding:18px 22px;display:flex;justify-content:space-between;margin-bottom:20px;font-weight:800;align-items:center}.e small{display:block;font-size:17px;font-weight:500}.e u,.t u{text-underline-offset:5px;font-weight:800}.t{position:absolute;left:48px;bottom:36px;background:#1d3a34;color:#fdf3d7;padding:20px 26px;display:flex;gap:46px;overflow:hidden}.t:after{content:"";position:absolute;left:0;bottom:0;height:6px;width:62%;background:#ffb703}</style>
<div class="r"><h2>Lista na sobotni targ</h2><div class="e"><div>Nie zapisaliśmy ceny jajek<small>Brak internetu. Wpis czeka w telefonie i wyśle się sam.</small></div><u>Spróbuj teraz</u></div><div class="w"><span>Ziemniaki Irga, 5 kg</span><b>14 zł</b></div><div class="w g"><span>Kapusta kiszona, usunięto</span><span></span></div><div class="w"><span>Jajka, 30 sztuk</span><b>39 zł</b></div><div class="w"><span>Twaróg wędzony</span><b>18 zł</b></div><div class="t"><span>Usunięto kapustę kiszoną</span><u>Cofnij</u></div></div>
```

**Prompt:** Zaprojektuj komunikaty dla akcji [lista]. Dla każdej podaj miejsce (przycisk, wiersz, pasek na górze, toast), treść po polsku, czas i sposób zamknięcia. Usuwanie działa od razu z „Cofnij” przez [5–10] s, bez okna potwierdzenia. Błędy zostają na ekranie i mówią, co zrobić. Dodaj role status lub alert.

**Źródła:** Wiedza ogólna, bez sprawdzonego źródła.

### Podpowiedź po najechaniu (tooltip)

Mała etykieta przy elemencie, zwykle przy ikonie. Ma nazwać lub doprecyzować, nigdy nie niesie informacji koniecznej.

**Jak użyć:** 1–6 słów, opóźnienie około 300–500 ms przy pierwszym, a sąsiednie otwieraj już bez opóźnienia, jak radzi Emil Kowalski. Pokazuj też przy fokusie klawiatury. Dłuższe wyjaśnienie daj w popoverze po kliknięciu.

**Uważaj:** Na ekranie dotykowym nie ma najechania. Smashing odradza podpowiedzi dostępne tylko tak przy cennikach, bo zasłaniają treść i bywają niedostępne z klawiatury. Jeśli bez tooltipa nie wiadomo, co robi ikona, dopisz etykietę.

**Prompt:** Dodaj tooltipy do przycisków ikonowych [lista z nazwami i skrótami]. Pierwszy po 400 ms, kolejne natychmiast, zamknięcie Esc, widoczne także przy fokusie. Pozycjonowanie przez CSS anchor positioning z zapasowym [biblioteka]. Każdy przycisk ma aria-label, więc działa też bez podpowiedzi.

**Źródła:** [Emil Kowalski, 7 practical animation tips](https://emilkowal.ski/ui/7-practical-animation-tips) · [Smashing Magazine, Designing Effective Pricing Plans UX](https://smashingmagazine.com/2022/07/designing-better-pricing-page)

### Wyszukiwanie i filtry (search, faceted filters)

Wyszukiwanie jest dla osoby, która zna nazwę. Filtry są dla osoby, która zna cechy. Dobra lista ma jedno i drugie, a wybrane warunki widać nad wynikami.

**Jak użyć:** Pokaż 3–5 najważniejszych filtrów, resztę pod „Więcej”. Przy opcjach podaj liczbę wyników. Aktywne filtry jako plakietki z krzyżykiem i jednym „Wyczyść”. Stan trzymaj w adresie strony. Podpowiedzi podczas pisania: krótka lista, bez paska przewijania, z podświetloną pozycją.

**Uważaj:** Zero wyników to nie koniec ekranu. Zaproponuj zdjęcie konkretnego filtra. Wyszukiwarka musi znaleźć „łódź” po wpisaniu „lodz”.

```demo fonts="Unbounded:wght@500;700|Onest:wght@400;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#0d5c75;font:17px Onest,sans-serif;color:#fff;padding:32px 40px;box-sizing:border-box}.q{background:#fff;color:#08303d;height:66px;border-radius:33px;display:flex;align-items:center;padding:0 10px 0 28px;font-size:21px}.q b{margin-left:auto;background:#ffe14d;border-radius:24px;padding:12px 24px;font-size:17px}.c{display:flex;gap:10px;margin:18px 0 26px;align-items:center}.c span{border:2px solid #8fd0df;border-radius:22px;padding:8px 16px}.c .a{background:#8fd0df;color:#08303d;font-weight:600}h2{font:700 30px Unbounded,sans-serif;margin:0 0 18px;letter-spacing:-1px}.g{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.g div{background:#fff;color:#08303d;border-radius:18px;overflow:hidden}.g i{display:block;height:170px}.g p{margin:14px 18px 18px;line-height:1.4}.g b{font:500 18px Unbounded,sans-serif;display:block}</style>
<div class="r"><div class="q">kajak dwuosobowy<b>Szukaj</b></div><div class="c"><span class="a">Bóbr ✕</span><span class="a">do 90 zł ✕</span><span>Z transportem (4)</span><span>Dla dzieci (7)</span><span>Więcej filtrów</span><u style="margin-left:auto">Wyczyść</u></div><h2>11 kajaków na sobotę</h2><div class="g"><div><i style="background:radial-gradient(ellipse 120px 24px at 50% 62%,#f2542d 98%,transparent),linear-gradient(#bde6ee 45%,#2b93ab 45%)"></i><p><b>Perkoz 2</b>Lwówek, 80 zł za dzień</p></div><div><i style="background:radial-gradient(ellipse 110px 28px at 50% 66%,#ffe14d 98%,transparent),linear-gradient(#f9d6b0 45%,#3a7d6b 45%)"></i><p><b>Czapla</b>Bolesławiec, 75 zł za dzień</p></div><div><i style="background:radial-gradient(ellipse 124px 22px at 50% 64%,#7a2e8e 98%,transparent),linear-gradient(#e8f3d2 45%,#4f9bb8 45%)"></i><p><b>Wydra XL</b>Wleń, 90 zł za dzień</p></div></div></div>
```

**Prompt:** Dodaj wyszukiwanie i filtry do listy [rekordy] z cechami [lista]. Filtry z licznikami, aktywne jako plakietki z usuwaniem, wszystko w parametrach URL. Wyszukiwanie z opóźnieniem 200 ms, bez rozróżniania polskich znaków. Zero wyników: wskaż filtr, którego zdjęcie da najwięcej rekordów. Na telefonie filtry w arkuszu z przyciskiem „Pokaż [n] wyników”.

**Źródła:** [Baymard, Form Design](https://baymard.com/learn/form-design)

### Plakietki i statusy (badges, tags, status pills)

Mały znak stanu: opłacone, w drodze, nowe. Pozwala przejrzeć listę bez czytania każdego wiersza.

**Jak użyć:** 3–5 stanów, każdy z własnym słowem, kolorem i kształtem lub ikoną. Stan normalny pokaż spokojnie, bez tła, a kolor zostaw dla tego, co wymaga działania. Tekst ciemniejszym odcieniem tła, nie szary na kolorze.

**Uważaj:** Tęcza pastelowych pigułek przy każdym wierszu niczego nie wyróżnia. Sam kolor nie wystarcza osobie z daltonizmem. Pigułka nad nagłówkiem strony („Nowość ✨”) to odruch szablonu.

**Prompt:** Zdefiniuj statusy dla [obiekt]: [lista stanów]. Dla każdego etykieta, ikona, kolor tekstu i tła o kontraście min. 4.5:1 w jasnym i ciemnym motywie oraz odpowiedź, czy wymaga działania. Stany bez działania pokaż samym tekstem. Zrób z tego jeden komponent Status, bez dodatkowych wariantów.

**Źródła:** [Refactoring UI, 7 Practical Tips](https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886)

### Wgrywanie plików (file upload, dropzone)

Pole, które przyjmuje pliki przez przeciągnięcie, wybór albo wklejenie. Ważniejsze od samej ramki jest to, co dzieje się później: postęp, błąd i możliwość usunięcia.

**Jak użyć:** Podaj formaty i limit przed wyborem. Każdy plik ma własny wiersz: miniatura, nazwa, rozmiar, postęp w procentach, anulowanie. Błąd jednego pliku nie zatrzymuje reszty. Podświetl pole, gdy plik jest nad nim.

**Uważaj:** Przeciąganie musi mieć zwykły przycisk jako drugą drogę. Wymaga tego kryterium 2.5.7 z WCAG 2.2, a na telefonie i tak nikt nie przeciąga.

```demo fonts="Space Mono:wght@400;700|Climate Crisis"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#ff5a1f;font:16px "Space Mono",monospace;color:#200a00;padding:32px 40px;box-sizing:border-box}h2{font:400 50px/.95 "Climate Crisis",sans-serif;margin:0 0 22px}.d{border:4px dashed #200a00;height:158px;display:flex;align-items:center;justify-content:space-between;padding:0 32px;font-size:18px;line-height:1.5}.d b{background:#200a00;color:#ffd6c4;padding:16px 22px}.f{display:grid;grid-template-columns:60px 1fr auto;gap:18px;align-items:center;background:#ffe3d6;padding:12px 18px;margin-top:12px}.f i{height:46px;background:repeating-linear-gradient(45deg,#200a00 0 6px,#ff5a1f 6px 12px)}.f em{display:block;font-style:normal;height:9px;background:#d9a894;margin-top:8px}.f em:before{content:"";display:block;height:9px;width:64%;background:#200a00}.e{background:#200a00;color:#ffe3d6}</style>
<div class="r"><h2>Wyślij demo</h2><div class="d"><span>Upuść nagrania tutaj<br>WAV lub FLAC, do 200 MB każde</span><b>Wybierz pliki</b></div><div class="f"><i></i><div><b>piwnica_take3.wav</b>, 84 MB<em></em></div><span>64%, anuluj</span></div><div class="f"><i style="background:radial-gradient(circle,#ff5a1f 7px,#200a00 8px)"></i><div><b>werbel-mix.flac</b>, 31 MB</div><span>✓ wysłany, usuń</span></div><div class="f e"><i></i><div><b>okladka.psd</b><br>To nie jest nagranie. Okładkę dodasz w następnym kroku.</div><span>usuń</span></div></div>
```

**Prompt:** Zrób upload dla [typ plików, limit]. Przeciąganie, przycisk i wklejanie ze schowka. Lista plików z miniaturą, postępem w procentach, anulowaniem i ponowieniem. Sprawdzaj typ i rozmiar przed wysłaniem, a także na serwerze. Komunikaty po polsku mówią, co zrobić. Na telefonie pokaż też „Zrób zdjęcie”.

**Źródła:** [W3C, What's New in WCAG 2.2](https://w3.org/WAI/standards-guidelines/wcag/new-in-22/) · [AWS Builder Center, Loading feedback](https://builder.aws.com/content/3M2CqltW6KlyigfOOolCKaohj0D/stop-treating-a-spinner-as-a-default-design-loading-feedback-by-how-long-the-wait-is)

### Wybór daty i terminu (date picker, booking calendar)

Kalendarz ma sens, gdy liczy się dzień tygodnia lub wolne terminy. Datę urodzenia szybciej wpisać z klawiatury.

**Jak użyć:** Tydzień zaczyna się w poniedziałek. Dni bez terminów wyszarz, wolne pokaż mocniej, a po wyborze dnia od razu daj godziny obok. Dodaj skróty „dziś” i „najbliższy wolny”. Pole pozwala też wpisać datę ręcznie.

**Uważaj:** Kalendarz do daty urodzenia każe klikać przez kilkadziesiąt lat. Komórki poniżej 44 px są za małe na kciuk. Zawsze napisz wybrany termin słowami, razem z dniem tygodnia.

```demo fonts="Bagel Fat One|Quicksand:wght@600;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#bfe3ff;font:600 18px Quicksand,sans-serif;color:#23306b;display:grid;grid-template-columns:1fr 310px;gap:36px;padding:34px 42px;box-sizing:border-box}h2{font:400 46px Bagel Fat One,sans-serif;margin:0 0 14px}.g{display:grid;grid-template-columns:repeat(7,1fr);gap:7px;text-align:center}.g span{height:61px;border-radius:50%;display:grid;place-items:center}.g .h{height:28px;font-size:15px}.g .w{background:#fff;font-weight:700}.g .a{background:#ff4f79;color:#2b0010;font-weight:700}.g .n{color:#5a78a6}.t{background:#fff;border-radius:34px;padding:28px}.t h3{font:400 27px/1.1 Bagel Fat One,sans-serif;margin:0 0 16px}.t span{display:block;border:2px solid #9ab0e6;border-radius:20px;padding:12px 18px;margin-bottom:10px}.t .a{background:#23306b;color:#fff;border-color:#23306b}.t b{display:block;background:#ff4f79;color:#2b0010;border-radius:26px;padding:16px;text-align:center;margin-top:22px}</style>
<div class="r"><div><h2>Marzec</h2><div class="g"><span class="h">pn</span><span class="h">wt</span><span class="h">śr</span><span class="h">cz</span><span class="h">pt</span><span class="h">sb</span><span class="h">nd</span><span class="n">1</span><span class="n">2</span><span class="w">3</span><span class="w">4</span><span class="n">5</span><span class="w">6</span><span class="n">7</span><span class="w">8</span><span class="n">9</span><span class="w">10</span><span class="a">11</span><span class="w">12</span><span class="w">13</span><span class="n">14</span><span class="n">15</span><span class="w">16</span><span class="n">17</span><span class="w">18</span><span class="n">19</span><span class="w">20</span><span class="n">21</span><span class="w">22</span><span class="w">23</span><span class="w">24</span><span class="n">25</span><span class="w">26</span><span class="n">27</span><span class="n">28</span><span class="w">29</span><span class="n">30</span><span class="w">31</span></div></div><div class="t"><h3>Czwartek,<br>11 marca</h3><span>9:00</span><span class="a">11:30, basen mały</span><span>14:00</span><span>16:30</span><b>Zapisz malucha</b><p style="margin:14px 0 0">30 minut, 60 zł</p></div></div>
```

**Prompt:** Zbuduj wybór terminu dla [usługa] z danymi [źródło wolnych godzin]. Tydzień od poniedziałku, polskie nazwy, wolne dni wyróżnione, zajęte nieaktywne. Po wyborze dnia godziny obok, a na telefonie pod spodem. Obsługa strzałkami, ręczne wpisanie daty, skrót „najbliższy wolny”. Podsumowanie słowami: „[dzień tygodnia, data, godzina]”.

**Źródła:** Wiedza ogólna, bez sprawdzonego źródła.

### Kreator krok po kroku (wizard, stepper)

Długie zadanie podzielone na krótkie ekrany. Pomaga, bo zasłania złożoność i pokazuje, że koniec jest blisko. Laws of UX nazywa to efektem gradientu celu: bliżej celu ludzie pracują chętniej.

**Jak użyć:** 3–5 kroków z nazwami, nie samymi numerami. Jeden temat na krok. „Wstecz” nigdy nie kasuje danych, a wersja robocza zapisuje się sama. Na końcu podsumowanie z możliwością edycji. Nie pytaj drugi raz o to samo.

**Uważaj:** Jeśli kroki można zrobić w dowolnej kolejności, zrób listę zadań zamiast kreatora. Cztery pola nie potrzebują czterech ekranów.

```demo fonts="Gloock|Albert Sans:wght@400;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#e4ddd3;font:17px "Albert Sans",sans-serif;color:#2b2320;display:grid;grid-template-columns:300px 1fr}.s{padding:44px 34px;background:#a63d2f;color:#fff}.s div{padding:0 0 34px 34px;border-left:2px solid #e0a297;position:relative;margin-left:10px}.s div:last-child{border-color:transparent}.s div:before{content:"";position:absolute;left:-12px;top:0;width:22px;height:22px;border-radius:50%;background:#a63d2f;border:2px solid #fff;box-sizing:border-box}.s .d:before{background:#fff}.s .a:before{box-shadow:0 0 0 6px #ffffff55;background:#fff}.s .a{font-weight:600;font-size:20px}.f{padding:42px 50px}h2{font:400 46px/1.02 Gloock,serif;margin:0 0 26px}.o{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.o div{border:2px solid #b9aa9b;padding:12px;background:#f7f3ed}.o .a{border-color:#a63d2f;outline:2px solid #a63d2f}.o svg{display:block;width:100%;height:150px;margin-bottom:12px}.k{display:flex;justify-content:space-between;align-items:center;margin-top:44px}.k b{background:#2b2320;color:#fff;padding:17px 28px}</style>
<div class="r"><div class="s"><div class="d">Wymiary<br>184 × 92 cm</div><div class="a">Kształt nóg</div><div>Drewno i olej</div><div>Dostawa</div><div>Podsumowanie</div></div><div class="f"><h2>Na czym ma stać Twój stół?</h2><div class="o"><div><svg viewBox="0 0 160 120"><path d="M8 26h144v10H8zM22 36h10v74H22zM128 36h10v74h-10z" fill="#8d6748"/></svg>Proste</div><div class="a"><svg viewBox="0 0 160 120"><path d="M8 26h144v10H8zM40 36h10L30 110H20zM110 36h10l20 74h-10z" fill="#8d6748"/></svg><b>Skośne</b></div><div><svg viewBox="0 0 160 120"><path d="M8 26h144v10H8zM74 36h12v60H74zM44 96h72v12H44z" fill="#8d6748"/></svg>Jedna noga, 340 zł drożej</div></div><div class="k"><u>Wróć do wymiarów</u><b>Dalej: drewno i olej</b></div><p style="margin:30px 0 0">Zapisane 14:32. Możesz dokończyć jutro.</p></div></div>
```

**Prompt:** Podziel proces [nazwa, wszystkie pola] na 3–5 kroków i uzasadnij podział. Pasek kroków z nazwami, powrót do ukończonych, autozapis roboczy, przycisk mówi, co jest dalej („Dalej: [krok]”). Walidacja na końcu kroku. Ostatni ekran to podsumowanie z edycją każdej części. Na telefonie „Krok 2 z 5: [nazwa]”.

**Źródła:** [Laws of UX](https://lawsofux.com/index.md) · [Baymard, Form Design](https://baymard.com/learn/form-design)

### Zestaw ikon (icon set, icon system)

Ikona przyspiesza rozpoznanie czegoś, co ktoś już zna. Samodzielnie działa tylko kilka: lupa, krzyżyk, kosz, plus.

**Jak użyć:** Jeden zestaw, jedna grubość linii, 2–3 rozmiary: 16, 20 i 24 px. Kolor dziedziczony przez `currentColor`. Wyrównaj optycznie do tekstu. Ikony rysowane na 16–24 px nie rosną dobrze, więc duże miejsce wypełnij ilustracją albo zdjęciem.

**Przykłady:** Lucide, Phosphor i Tabler to popularne otwarte zestawy.

**Uważaj:** Emoji jako ikony wyglądają inaczej na każdym systemie. Ikona nad każdym nagłówkiem w kolorowym kółku to ślad AI. Iskierki przy funkcjach AI nic już nie mówią.

**Prompt:** Użyj wyłącznie zestawu [Lucide/Phosphor/inny], grubość [1.5/2] px, rozmiary 16, 20, 24. Usuń ikony, które powtarzają tekst obok, i wypisz mi, które zostały i dlaczego. Ikony dekoracyjne z aria-hidden, przyciski ikonowe z aria-label. Bez emoji i bez ikon w kółkach.

**Źródła:** [Refactoring UI, 7 Practical Tips](https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886) · [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

## Ekrany aplikacji

Gotowe układy całych widoków. Zaczynaj od pytania, po co ktoś tu wszedł, a dopiero potem od układu.

### Ekran główny aplikacji (dashboard)

Dashboard odpowiada na jedno pytanie: czy wszystko jest w porządku i czym mam się zająć. Reszta to raport i należy do osobnego widoku.

**Jak użyć:** Na górze to, co wymaga działania. Potem jeden główny wykres z wnioskiem w tytule. Potem 2–4 liczby ze zmianą i punktem odniesienia. Każdy element prowadzi do szczegółów. Zaprojektuj też pierwszy dzień, gdy danych jeszcze nie ma.

**Uważaj:** Rząd czterech kart „duża liczba, mały podpis, zielona strzałka” to najczęstszy szablon AI. Ozdobne wykresiki bez skali nic nie mówią.

```demo fonts="Schibsted Grotesk:wght@400;600;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff1c9;font:17px "Schibsted Grotesk",sans-serif;color:#3a2208;display:grid;grid-template-columns:1fr 292px}.m{padding:30px 34px}h2{font-size:41px;font-weight:800;line-height:1.02;letter-spacing:-1.5px;margin:0 0 20px}svg{display:block;width:100%}.k{display:grid;grid-template-columns:1fr 1fr 1.2fr;margin-top:18px;border-top:3px solid #3a2208}.k div{padding:14px 0 0}.k b{display:block;font-size:38px;font-weight:800;letter-spacing:-1px}.s{background:#f5a300;padding:32px 24px}.s h3{font-size:25px;font-weight:800;margin:0 0 14px}.s div{border-top:2px solid #3a2208;padding:15px 0;line-height:1.35}.s b{display:block;font-weight:800;font-size:19px}.s u{text-underline-offset:4px;font-weight:600}</style>
<div class="r"><div class="m"><h2>Ul 7 przybiera najszybciej, 2,1 kg dziennie</h2><svg viewBox="0 0 600 300" font-family="Schibsted Grotesk" font-size="16" fill="#3a2208"><g stroke="#dcc48b"><path d="M0 250h600M0 170h600M0 90h600"/></g><text x="0" y="245">20 kg</text><text x="0" y="165">30 kg</text><text x="0" y="85">40 kg</text><g fill="none" stroke-width="3" stroke="#b9994f"><path d="M60 238 170 226 280 214 390 204 500 196"/><path d="M60 246 170 240 280 222 390 214 500 176"/></g><path d="M60 230 170 210 280 170 390 116 500 58" fill="none" stroke="#c2410c" stroke-width="7"/><circle cx="500" cy="58" r="10" fill="#c2410c"/><text x="516" y="64" font-weight="800">Ul 7</text><text x="512" y="182">Ul 3</text><text x="512" y="204">Ul 1</text><text x="60" y="285">2.05</text><text x="270" y="285">14.05</text><text x="475" y="285">26.05</text></svg><div class="k"><div><b>146 kg</b>w pięciu ulach</div><div><b>34,8°C</b>średnio w gnieździe</div><div><b>9 czerwca</b>prognoza miodobrania</div></div></div><div class="s"><h3>Dziś do zrobienia</h3><div><b>Dołóż nadstawkę, ul 7</b>Miejsca zostało na 2 dni.<br><u>Oznacz jako zrobione</u></div><div><b>Sprawdź matkę, ul 4</b>Waga stoi od tygodnia.<br><u>Otwórz historię</u></div><div><b>Bateria czujnika, ul 2</b>Zostało 11%.</div></div></div>
```

**Prompt:** Zaprojektuj dashboard dla [rola], która otwiera go [kiedy] i chce wiedzieć [pytanie]. Kolejność: rzeczy do zrobienia, jeden główny wykres z wnioskiem w tytule, najwyżej 3 liczby z punktem odniesienia. Bez rzędu identycznych kart KPI i bez ozdobnych wykresów. Dodaj stany: pierwszy dzień bez danych, ładowanie, dane sprzed [czas].

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Ustawienia (settings)

Miejsce odwiedzane rzadko i z konkretnym celem, więc liczy się znajdowanie. Każda opcja mówi, co się zmieni.

**Jak użyć:** Grupuj według celu użytkownika, nie według budowy systemu. Po lewej sekcje, po prawej wiersze: nazwa, opis, kontrolka. Powyżej 20 opcji dodaj wyszukiwanie. Przełączniki zapisują od razu i mówią „Zapisano”. Usunięcie konta na końcu, oddzielone.

**Uważaj:** Ustawienie często zastępuje decyzję, której nikt nie podjął. Najpierw dobierz dobrą wartość domyślną. Nie mieszaj zapisu automatycznego z przyciskiem „Zapisz” na jednym ekranie.

**Prompt:** Ułóż ekran ustawień dla opcji [lista]. Pogrupuj według celu użytkownika, zaproponuj wartości domyślne i wskaż opcje, które można usunąć. Wiersz: nazwa, jedno zdanie o skutku, kontrolka. Zmiany zapisują się od razu z potwierdzeniem w miejscu i cofnięciem. Akcje nieodwracalne w osobnej sekcji na dole.

**Źródła:** Wiedza ogólna, bez sprawdzonego źródła.

### Pierwsze uruchomienie (onboarding, first-run experience)

Droga od rejestracji do pierwszej korzyści. Laws of UX przypomina o paradoksie aktywnego użytkownika: ludzie nie czytają instrukcji, tylko od razu klikają. Dlatego lepiej poprowadzić przez prawdziwe zadanie niż pokazać slajdy.

**Jak użyć:** Ustal jedną pierwszą korzyść i usuń wszystko, co stoi przed nią. Pytaj o najwyżej 2–3 rzeczy i od razu ich użyj. Dodaj przykładowe dane oraz widoczne „Pomiń”. Uprawnienia, np. powiadomienia, dopiero gdy są potrzebne.

**Uważaj:** Karuzela trzech ekranów z ilustracją to najczęściej pomijana część aplikacji, więc nie chowaj tam nic ważnego. Dymki z instrukcją na siedmiu elementach naraz nie uczą żadnego.

```demo fonts="Baloo 2:wght@800|Nunito Sans:wght@600;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#6b2fb3;font:600 19px "Nunito Sans",sans-serif;color:#fff}.p{display:flex;gap:8px;padding:26px 40px;align-items:center}.p i{height:12px;flex:1;border-radius:9px;background:#9465cf}.p .a{background:#b8f34b}.p u{margin-left:16px}h2{font:800 58px/1 "Baloo 2",sans-serif;margin:14px 40px 30px;max-width:700px}.g{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;padding:0 40px}.g div{background:#fff;color:#321060;border-radius:26px;height:236px;padding:20px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:flex-end;font-weight:800;font-size:21px;line-height:1.15}.g svg{height:118px;margin-bottom:auto}.g .a{background:#b8f34b;box-shadow:0 0 0 6px #fff}.b{position:absolute;right:40px;bottom:36px;background:#b8f34b;color:#321060;border-radius:22px;padding:18px 32px;font:800 24px "Baloo 2",sans-serif}.c{position:absolute;left:40px;bottom:54px}</style>
<div class="r"><div class="p"><i class="a"></i><i class="a"></i><i></i><u>Pomiń</u></div><h2>Co chcesz zagrać w tym tygodniu?</h2><div class="g"><div class="a"><svg viewBox="0 0 120 110"><circle cx="50" cy="76" r="30" fill="#6b2fb3"/><circle cx="50" cy="76" r="10" fill="#b8f34b"/><path d="M66 54 104 10" stroke="#321060" stroke-width="11"/></svg>Piosenkę przy ognisku</div><div><svg viewBox="0 0 120 110"><path d="M20 30h80v60H20z" fill="#ff7a59"/><path d="M36 30v36M52 30v36M68 30v36M84 30v36" stroke="#321060" stroke-width="8"/></svg>Coś na pianinie</div><div><svg viewBox="0 0 120 110"><ellipse cx="60" cy="40" rx="44" ry="17" fill="#ffc93c"/><path d="M16 40v38q44 30 88 0V40q-44 34-88 0z" fill="#e0592a"/></svg>Rytm na bębnie</div><div><svg viewBox="0 0 120 110"><path d="M20 60q20-50 40 0t40 0" stroke="#17a398" stroke-width="12" fill="none"/></svg>Jeszcze nie wiem</div></div><div class="c">Pierwszy akord zagrasz za około 3 minuty</div><div class="b">Dalej</div></div>
```

**Prompt:** Zaprojektuj onboarding dla [aplikacja], której pierwsza korzyść to [efekt]. Policz kroki między rejestracją a tym efektem i usuń zbędne. Zostaw najwyżej 3 pytania i pokaż, gdzie użyjesz każdej odpowiedzi. Dodaj „Pomiń”, przykładowe dane i listę 3–4 zadań na później. Bez karuzeli ze slajdami.

**Źródła:** [Laws of UX](https://lawsofux.com/index.md)

### Ekran logowania (login, sign-in)

Najczęściej oglądany ekran bez wartości własnej, więc ma być szybki i przewidywalny. Zostaje jednak miejsce na jeden mocny obraz marki.

**Jak użyć:** E-mail i hasło z poprawnym `autocomplete`, możliwość wklejenia i pokazania hasła, klucz dostępu (passkey) lub link na e-mail. Zapamiętaj ostatnio użytą metodę. Link do odzyskania hasła przy polu hasła. Po zalogowaniu wróć tam, gdzie ktoś był.

**Uważaj:** WCAG 2.2 nie pozwala, by logowanie opierało się tylko na pamięci lub przepisywaniu, więc nie blokuj menedżera haseł. Komunikat błędu nie zdradza, czy konto istnieje.

```demo fonts="Cormorant Garamond:ital,wght@0,500;1,500|Jost:wght@400;500"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#0e2a47;font:17px Jost,sans-serif;color:#0e2a47}svg{position:absolute;inset:0}.f{position:absolute;right:56px;top:46px;width:368px;height:508px;background:#f8fafb;padding:38px 36px;box-sizing:border-box}h2{font:500 44px/1 "Cormorant Garamond",serif;margin:0 0 26px}label{display:flex;justify-content:space-between;margin-bottom:5px;font-weight:500}label u{font-weight:400;text-underline-offset:3px}.i{border-bottom:2px solid #0e2a47;height:42px;display:flex;align-items:center;justify-content:space-between;font-size:18px;margin-bottom:22px}.b{background:#0e2a47;color:#fff;text-align:center;padding:15px;font-weight:500;margin-top:6px}.o{border:2px solid #0e2a47;text-align:center;padding:13px;margin-top:12px;font-weight:500}h1{position:absolute;left:48px;top:40px;margin:0;color:#fdf6dd;font:italic 500 66px/.95 "Cormorant Garamond",serif}</style>
<div class="r"><svg viewBox="0 0 960 600"><circle cx="300" cy="250" r="62" fill="#fdf6dd"/><g fill="#fdf6dd"><circle cx="90" cy="230" r="2.5"/><circle cx="430" cy="70" r="3"/><circle cx="170" cy="310" r="2"/><circle cx="470" cy="230" r="2.5"/></g><path d="M0 420q240-50 480 0t480 0V600H0z" fill="#17456b"/><path d="M0 480q240-50 480 0t480 0V600H0z" fill="#1f5f86"/><path d="M200 470h180l-34 48H234z" fill="#c9472f"/><path d="M286 464V340l82 110z" fill="#fdf6dd"/><path d="M0 540q240-40 480 0t480 0V600H0z" fill="#2f7fa3"/></svg><h1>Dziennik<br>pokładowy</h1><div class="f"><h2>Witaj z powrotem</h2><label>E-mail</label><div class="i">ewa@przyklad.pl</div><label>Hasło<u>Nie pamiętam</u></label><div class="i">••••••••••<span>Pokaż</span></div><div class="b">Zaloguj się</div><div class="o">Użyj klucza dostępu</div><p style="margin:24px 0 0">Pierwszy rejs? <u>Załóż dziennik</u></p></div></div>
```

**Prompt:** Zbuduj logowanie z metodami [e-mail i hasło, passkey, Google] dla [marka]. Poprawne autocomplete, wklejanie dozwolone, pokazywanie hasła, komunikat błędu bez zdradzania istnienia konta, powrót na poprzednią stronę. Limit prób po stronie serwera. Obok formularza jeden obraz marki: [opis]. Na telefonie formularz pierwszy.

**Źródła:** [W3C, What's New in WCAG 2.2](https://w3.org/WAI/standards-guidelines/wcag/new-in-22/)

### Widok bez danych (empty state)

Ekran, na którym jeszcze nic nie ma. To często pierwsza rzecz, jaką widzi nowy użytkownik, więc powinna powiedzieć, co się tu pojawi i jak zacząć.

**Jak użyć:** Jedno zdanie o tym, co tu będzie, jeden przycisk, ewentualnie podgląd z przykładowymi danymi. Rozróżnij cztery przypadki: jeszcze nic nie dodano, filtr nic nie znalazł, wszystko zrobione, nie udało się wczytać. Każdy ma inny tekst i inną akcję.

**Uważaj:** Szara ikona pudełka i „Brak danych” to zmarnowany ekran. Żart nie może zastąpić informacji, co zrobić.

```demo fonts="Caprasimo|Figtree:wght@500;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f4efe6;font:500 19px Figtree,sans-serif;color:#40210f}.k{position:absolute;left:0;right:0;bottom:0;height:300px;background:#b5651d}.k:before{content:"";position:absolute;left:0;right:0;top:0;height:22px;background:#8a4710}.g{position:absolute;left:46px;right:46px;bottom:300px;display:flex;gap:22px;align-items:flex-end}.g i{flex:1;border:3px dashed #c0a184;border-bottom:0;height:150px;border-radius:12px 12px 0 0}.g i:nth-child(2){height:210px}.g i:nth-child(4){height:190px}.g .j{border:0;height:178px;background:linear-gradient(#e5d3b8 0 26px,#c3203f 26px);border-radius:16px 16px 6px 6px;display:grid;place-items:center;font:700 17px Figtree;color:#40210f}.j b{background:#fffaf0;padding:10px 9px;text-align:center}.t{position:absolute;left:46px;bottom:44px;color:#fff;width:560px}h2{font:400 48px/1 Caprasimo,serif;margin:0 0 12px}.b{position:absolute;right:46px;bottom:56px;background:#fffaf0;color:#40210f;font-weight:700;padding:20px 28px;border-radius:12px}</style>
<div class="r"><div class="g"><i></i><i></i><i class="j"><b>Przykład:<br>wiśnie 2026</b></i><i></i><i></i></div><div class="k"></div><div class="t"><h2>Spiżarnia czeka na pierwszy słoik</h2>Zapisz, co jest w środku i kiedy powstało. Przypomnimy, zanim minie termin.</div><div class="b">Dodaj słoik</div></div>
```

**Prompt:** Zaprojektuj puste stany dla widoku [nazwa] w czterech wersjach: pierwszy raz, filtr bez wyników, wszystko zrobione, błąd wczytania. Każda ma nagłówek z konkretem, jedno zdanie, jedną akcję i obraz związany z [temat aplikacji]. Bez szarej ikony pudełka i bez „Brak danych”.

**Źródła:** [NN/g, Empty state interface design](https://nngroup.com/articles/empty-state-interface-design) (nieotwarte)

### Szczegóły rekordu (detail page, record view)

Strona jednej rzeczy: zamówienia, klienta, produktu. Najpierw odpowiada, co to jest i w jakim jest stanie, potem pokazuje, co można z tym zrobić.

**Jak użyć:** Nagłówek: nazwa, status, jedna główna akcja. Poniżej dwie kolumny: szersza z treścią i historią, węższa z danymi do szybkiego odczytu. Zmiany wpisuj na osi czasu z osobą i godziną. Edycja w miejscu przy pojedynczych polach. Powrót do listy zachowuje filtry i pozycję przewinięcia.

**Uważaj:** Surowa lista wszystkich pól z bazy to nie projekt. Pola puste ukryj, a daty pisz po ludzku.

```demo fonts="Oranienbaum|IBM Plex Sans:wght@400;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#dfe7d6;font:17px "IBM Plex Sans",sans-serif;color:#1c2a22;display:grid;grid-template-columns:380px 1fr}.i{background:#7f1d2d;position:relative;overflow:hidden}.c{padding:36px 42px}h2{font:400 54px/.98 Oranienbaum,serif;margin:0 0 10px}.s{display:flex;justify-content:space-between;align-items:center;margin-bottom:22px}.s b{background:#1c2a22;color:#fff;padding:14px 22px;font-weight:600}dl{display:grid;grid-template-columns:120px 1fr;margin:0;border-top:2px solid #1c2a22}dt,dd{margin:0;padding:10px 0;border-bottom:1px solid #a9b89f}dd{font-weight:600}h3{font:400 26px Oranienbaum,serif;margin:24px 0 8px}.h{display:grid;grid-template-columns:120px 1fr;row-gap:9px}.h span:nth-child(odd){color:#4b6153}</style>
<div class="r"><div class="i"><svg viewBox="0 0 380 600"><path d="M150 90h80v90l30 30q70 60 70 160 0 150-140 150T50 370q0-100 70-160l30-30z" fill="#c9862b"/><path d="M150 90q-90-20-60 60 10 40 50 70M230 90q90-20 60 60-10 40-50 70" stroke="#1c2a22" stroke-width="13" fill="none"/><path d="M58 330h264v24H58zM66 420h248v14H66z" fill="#1c2a22"/><path d="M80 390l24-26 24 26 24-26 24 26 24-26 24 26 24-26 24 26 24-26" stroke="#7f1d2d" stroke-width="7" fill="none"/></svg></div><div class="c"><h2>Dzban z dwoma uchami</h2><div class="s"><span>W konserwacji do 14 maja</span><b>Wypożycz</b></div><dl><dt>Numer</dt><dd>MZ/114/2</dd><dt>Materiał</dt><dd>glina, szkliwo ołowiowe</dd><dt>Wysokość</dt><dd>41,5 cm</dd><dt>Miejsce</dt><dd>Pracownia, regał 3</dd></dl><h3>Historia</h3><div class="h"><span>dziś, 9:12</span><span>Marta oczyściła lewe ucho</span><span>2 maja</span><span>Przyjęty do konserwacji, pęknięcie 4 cm</span><span>17 marca</span><span>Wrócił z wystawy w Kłodzku</span></div></div></div>
```

**Prompt:** Zaprojektuj stronę szczegółów dla [obiekt] z polami [lista]. Wskaż 5 najważniejszych pól i ukryj resztę pod „Wszystkie dane”. Nagłówek ze statusem i jedną akcją, obok panel danych, pod spodem oś zmian z osobą i czasem względnym. Edycja pojedynczych pól w miejscu z cofnięciem. Powrót do listy zachowuje filtry i przewinięcie.

**Źródła:** Wiedza ogólna, bez sprawdzonego źródła.

### Ekran cennika i koszyka (plan picker, cart, checkout)

Miejsce, w którym ktoś płaci, więc każda niejasność kosztuje. Smashing radzi pokazać, jak liczona jest cena, co obejmuje i czy są ukryte koszty.

**Jak użyć:** Najpierw kluczowe różnice między planami, pełna lista na życzenie. W koszyku suma z dostawą widoczna przed ostatnim krokiem, edycja ilości w miejscu, zakup bez konta. Przycisk mówi kwotę: „Zapłać 129 zł”. Na telefonie plany jako zakładki lub karty jedna pod drugą, bez przewijania na boki.

**Uważaj:** Plakietka „Najpopularniejszy” musi być prawdą. Zmyślony licznik czasu i dostawa doliczana na końcu to zwodnicze wzorce.

```demo fonts="Rozha One|Hind:wght@400;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f6b73c;font:18px Hind,sans-serif;color:#3b0d2c;display:grid;grid-template-columns:1fr 340px}.l{padding:36px 40px}h2{font:400 56px/.95 "Rozha One",serif;margin:0 0 22px}.w{display:grid;grid-template-columns:86px 1fr auto auto;gap:20px;align-items:center;border-top:2px solid #3b0d2c;padding:14px 0}.w i{height:86px;position:relative;background:#3b0d2c}.w i:after{content:"";position:absolute;left:23px;top:16px;width:40px;height:58px;border-radius:5px;background:var(--c)}.w b{font-size:21px;display:block}.q{border:2px solid;border-radius:30px;padding:5px 14px;font-weight:600;white-space:nowrap}.s{background:#3b0d2c;color:#ffe7bd;padding:44px 32px}.s div{display:flex;justify-content:space-between;padding:9px 0}.s .t{border-top:2px solid #ffe7bd;font-weight:600;font-size:27px;margin-top:12px;padding-top:18px}.b{background:#f6b73c;color:#3b0d2c;text-align:center;padding:19px;font-weight:600;font-size:22px;margin:22px 0}</style>
<div class="r"><div class="l"><h2>Twój koszyk pachnie kardamonem</h2><div class="w" style="--c:#e4572e"><i></i><div><b>Kurkuma mielona</b>słoik 80 g</div><span class="q">− 2 +</span><b>36 zł</b></div><div class="w" style="--c:#7a9e3b"><i></i><div><b>Kardamon zielony</b>słoik 50 g</div><span class="q">− 1 +</span><b>42 zł</b></div><div class="w" style="--c:#fff1d6"><i></i><div><b>Czarnuszka</b>torebka 100 g</div><span class="q">− 1 +</span><b>15 zł</b></div></div><div class="s"><div><span>Przyprawy</span><span>93 zł</span></div><div><span>Paczkomat</span><span>14 zł</span></div><div style="display:block">Dostawa za darmo od 120 zł, brakuje 27 zł.</div><div class="t"><span>Razem</span><span>107 zł</span></div><div class="b" style="display:block">Zapłać 107 zł</div>Bez zakładania konta. Zwrot do 14 dni.</div></div>
```

**Prompt:** Zaprojektuj [cennik/koszyk] dla [oferta z cenami brutto]. Pokaż pełny koszt z dostawą i podatkiem przed ostatnim krokiem. Cennik: 3–5 różnic w skrócie, pełne porównanie rozwijane, dla kogo jest każdy plan. Koszyk: zmiana ilości w miejscu, usuwanie z cofnięciem, zakup bez konta, przycisk z kwotą. Bez fałszywych liczników i plakietek.

**Źródła:** [Smashing Magazine, Designing Effective Pricing Plans UX](https://smashingmagazine.com/2022/07/designing-better-pricing-page) · [Baymard, Form Design](https://baymard.com/learn/form-design)

### Czat z AI (AI chat, assistant UI)

Rozmowa, w której odpowiedź powstaje na oczach użytkownika. Interfejs musi pokazać, co system robi, skąd to wie i jak go zatrzymać lub poprawić.

**Jak użyć:** Na start 3–4 konkretne przykłady poleceń. Tekst pojawia się strumieniem, a obok jest „Zatrzymaj”. Źródła przy zdaniach. Wynik nadający się do użycia, np. plan lub kod, pokaż jako osobny obiekt do edycji i skopiowania. Przy zadaniu ponad 10 sekund podaj, jaki krok trwa.

**Uważaj:** Czat bywa wolniejszy niż zwykły przycisk, więc zostaw obok ręczną drogę. Fioletowa poświata i iskierki to najbardziej zużyty wygląd w tej kategorii. Akcje poza rozmową wymagają potwierdzenia.

```demo fonts="Reddit Sans:wght@400;600|Reddit Mono"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#eef0ea;font:17px/1.45 "Reddit Sans",sans-serif;color:#17211b;display:grid;grid-template-columns:1fr 390px}.c{padding:30px 36px;position:relative}.u{background:#17211b;color:#fff;border-radius:18px 18px 4px 18px;padding:14px 18px;margin:0 0 20px 90px}.s{font:15px "Reddit Mono",monospace;color:#4b5a50;margin:0 0 12px}.s b{color:#0b6b3a}.c sup{background:#ffd9a0;border-radius:4px;padding:1px 6px;font-size:15px;vertical-align:2px}.i{position:absolute;left:36px;right:36px;bottom:28px;border:2px solid #17211b;border-radius:14px;padding:17px 18px;background:#fff;display:flex;justify-content:space-between}.i b{background:#e0412f;color:#fff;border-radius:8px;padding:6px 14px;margin:-6px -6px}.p{background:#0b6b3a;color:#f0ffe9;padding:30px}.p h3{font-size:31px;line-height:1.05;margin:0 0 18px;letter-spacing:-.5px}.p div{border-top:1px solid #6fae89;padding:13px 0;display:grid;grid-template-columns:66px 1fr}.p .n{opacity:.7}.p span{display:inline-block;background:#f0ffe9;color:#0b3a21;font-weight:600;border-radius:8px;padding:11px 16px;margin:14px 8px 0 0}</style>
<div class="r"><div class="c"><div class="u">Zaplanuj sobotę w Kłodzku z psem, bez samochodu, do 150 zł.</div><p class="s"><b>✓</b> rozkład pociągów na 14 lutego<br><b>✓</b> miejsca przyjazne psom<br>… sprawdzam godziny twierdzy</p><p style="margin:0">Najwygodniej wyjechać o 8:12, bo późniejszy pociąg ma przesiadkę.<sup>1</sup> Do podziemi twierdzy pies nie wejdzie, więc proponuję spacer po koronie murów.<sup>2</sup></p><p>Zostaje jedno pytanie: czy pies jest</p><div class="i"><span>Dopisz coś w trakcie…</span><b>Zatrzymaj</b></div></div><div class="p"><h3>Sobota w Kłodzku</h3><div><b>8:12</b>Pociąg, 27 zł i 7 zł za psa</div><div><b>10:00</b>Mury twierdzy, 24 zł</div><div><b>12:30</b>Obiad na rynku, ogródek, ok. 45 zł</div><div class="n"><b>14:00</b>układam dalej</div><span>Edytuj plan</span><span>Kopiuj</span></div></div>
```

**Prompt:** Zaprojektuj czat dla asystenta [zadanie]. Pusty ekran z 4 przykładami z życia [grupa]. Odpowiedź strumieniowa, przycisk „Zatrzymaj”, lista kroków przy dłuższej pracy, źródła przy zdaniach. Gotowy wynik jako osobny panel z edycją. Stany: błąd, brak odpowiedzi, przerwane. Akcje [lista] wymagają potwierdzenia. Bez fioletu, poświaty i iskierek.

**Źródła:** [AWS Builder Center, Loading feedback](https://builder.aws.com/content/3M2CqltW6KlyigfOOolCKaohj0D/stop-treating-a-spinner-as-a-default-design-loading-feedback-by-how-long-the-wait-is) · [NN/g, Response time limits](https://www.nngroup.com/articles/website-response-times/)

### Strona 404 i ekran błędu (404 page, error page)

Ktoś trafił w ślepą uliczkę. Ekran ma powiedzieć to wprost i dać wyjście, a przy okazji może pokazać charakter marki.

**Jak użyć:** Zwykłe zdanie zamiast samego kodu, wyszukiwarka lub 3 najpopularniejsze miejsca, zachowana nawigacja strony. Przy awarii serwera napisz, że to nie wina użytkownika, i daj ponowienie. Serwer ma zwracać prawdziwy kod 404.

**Uważaj:** Przekierowanie każdego błędnego adresu na stronę główną dezorientuje. Żart nie pasuje, gdy ktoś właśnie płacił.

```demo fonts="Rubik Mono One|Rubik:wght@500"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#00a6a6;font:500 20px Rubik,sans-serif;color:#052b2b}h1{font:400 92px/.95 "Rubik Mono One",sans-serif;margin:44px 46px 20px;letter-spacing:-5px}p{margin:0 46px;width:440px;line-height:1.45}.l{margin:26px 46px;display:flex;gap:12px}.l span{background:#052b2b;color:#fff;padding:15px 20px}svg{position:absolute;right:0;bottom:0}</style>
<div class="r"><svg width="960" height="600" viewBox="0 0 960 600"><path d="M0 520H960V600H0z" fill="#f4d58d"/><path d="M560 520V300h330v220z" fill="#ff6b35"/><path d="M530 300 725 190 920 300z" fill="#052b2b"/><path d="M620 520V390h90v130z" fill="#052b2b"/><rect x="760" y="360" width="80" height="70" fill="#f4d58d"/><path d="M640 370h50" stroke="#f4d58d" stroke-width="4"/><path d="M400 520V440M470 520V420" stroke="#052b2b" stroke-width="12"/><path d="M350 400h150l24 20-24 20H350z" fill="#fff"/><circle cx="700" cy="456" r="6" fill="#f4d58d"/></svg><h1>Tu nie ma<br>domku</h1><p>Adres jest stary albo ktoś zgubił literę. Rezerwacje są bezpieczne.</p><div class="l"><span>Wolne domki</span><span>Moja rezerwacja</span></div></div>
```

**Prompt:** Zrób strony 404 i 500 dla [marka, ton]. 404: zdanie po ludzku, wyszukiwarka, linki [3 miejsca], pełna nawigacja, ilustracja nawiązująca do [temat]. 500: informacja, że problem jest po naszej stronie, ponowienie i kontakt. Poprawne kody HTTP, noindex, działanie bez JavaScriptu.

**Źródła:** Wiedza ogólna, bez sprawdzonego źródła.

### Profil i portfolio (profile, portfolio page)

Strona osoby odpowiada na trzy pytania: co robisz, czy robisz to dobrze i jak się odezwać. Dowody działają mocniej niż lista umiejętności.

**Jak użyć:** Jedno zdanie o tym, komu pomagasz. Potem 3–5 projektów, każdy z prawdziwym zrzutem, Twoją rolą i skutkiem. Kontakt widoczny bez przewijania i na końcu. Zdjęcie prawdziwe. Krótkie opisy decyzji są ciekawsze niż paski „CSS 90%”.

**Przykłady:** rauno.me stawia na minimalizm i eksperymenty z interakcją, paco.me na prawie sam tekst, a joshwcomeau.com na zabawne animacje.

**Uważaj:** Układ brittanychiang.com jest tak często kopiowany, że nie wyróżnia. „Pasjonat tworzenia nowoczesnych rozwiązań” nic nie mówi.

```demo fonts="Bodoni Moda:ital,opsz,wght@0,6..96,500;1,6..96,500|Manrope:wght@500;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;font:500 17px Manrope,sans-serif;color:#111}.a{position:absolute;left:40px;top:34px;width:560px}h1{font:500 78px/.9 "Bodoni Moda",serif;letter-spacing:-3px;margin:0 0 18px}.p{position:absolute;right:0;top:0;width:330px;height:336px;background:#3d5afe}.w{position:absolute;left:40px;right:0;bottom:0;display:grid;grid-template-columns:1.5fr 1fr 1fr;gap:16px}.w i{display:block;height:180px}.w div{padding-bottom:22px}.w b{display:block;margin-top:12px}.c{display:inline-block;margin-top:18px;border-bottom:3px solid #3d5afe;font-weight:700}</style>
<div class="r"><div class="a"><h1>Nina Dorosz<br><em>robi szyldy</em></h1>Projektuję i maluję litery na witrynach.<br>Dolny Śląsk, najbliższy termin: maj.<br><span class="c">nina@przyklad.pl</span></div><svg class="p" viewBox="0 0 330 336"><rect width="330" height="336" fill="#3d5afe"/><path d="M60 336q0-110 110-110t110 110z" fill="#ffde59"/><rect x="140" y="180" width="56" height="70" fill="#e9b08d"/><ellipse cx="168" cy="140" rx="56" ry="66" fill="#f2c1a0"/><path d="M106 150q-14-100 66-96t58 100q-24-50-70-50-40 0-54 46z" fill="#111"/><path d="M235 300 300 190" stroke="#111" stroke-width="9"/><path d="m292 204 8-46 20 22z" fill="#ff5c8a"/></svg><div class="w"><div><i style="background:#c8102e;color:#fff1d6;font:italic 500 76px/180px 'Bodoni Moda',serif;text-align:center">Pierogarnia</i><b>Pierogarnia Halinka</b>Emalia na szkle, 2 dni pracy</div><div><i style="background:#0f3d2e;color:#ffde59;font:500 118px/170px 'Bodoni Moda',serif;text-align:center">&amp;</i><b>Zegarmistrz</b>Złocenie, 6 m</div><div><i style="background:#ffde59;font:500 58px/180px 'Bodoni Moda',serif;text-align:center">Lody</i><b>Lodziarnia na rogu</b>Mural, 14 m²</div></div></div>
```

**Prompt:** Zaprojektuj portfolio dla [osoba, zawód, odbiorca]. Nagłówek: komu pomagam i w czym, bez pustych przymiotników. Projekty [lista] z prawdziwym zrzutem, rolą i skutkiem, w różnych rozmiarach. Kontakt na górze i na dole. Podpis wizualny wynikający z [rzemiosło lub miejsce]. Bez pasków umiejętności, bez osi czasu od podstawówki i bez układu z przyklejoną lewą kolumną.

**Źródła:** Wiedza ogólna, bez sprawdzonego źródła.

## Filmy i wykłady

- [6 Tips for Better Tabs](https://www.youtube.com/watch?v=hPxrudx1iXg) | NNgroup | wskazówki do zakładek
- [Tabs: Humble, Yet Powerful](https://www.youtube.com/watch?v=7ntSojFW5Jg) | NNgroup | kiedy zakładki mają sens
- [Placeholders in Form Fields are Harmful](https://www.youtube.com/watch?v=jrigp2L-P-0) | NNgroup | dlaczego placeholder nie zastąpi etykiety
- [Better Forms Through Visual Organization](https://www.youtube.com/watch?v=nA7ildepUJU) | NNgroup | porządek w formularzu
- [The UI Screens You Forgot to Design](https://www.youtube.com/watch?v=3OxMNHG4usM) | Sajid | zapomniane ekrany i stany
- [The 3 dashboard UI flaws that give away you've NEVER built one](https://www.youtube.com/watch?v=Ksx9C2-3yMo) | Kole Jain | błędy w dashboardach
- [5 SaaS UI/UX mistakes that SCREAM you Vibe Code](https://www.youtube.com/watch?v=PDcQJOPby1k) | Kole Jain | ślady vibe codingu w SaaS
- [Everything you need to know about Mobile App UI's in 8 minutes](https://www.youtube.com/watch?v=Gfsd8NNuD9g) | Kole Jain | podstawy ekranów mobilnych
- [Refactoring UI: WP Pusher Checkout Page](https://www.youtube.com/watch?v=5gdYHlYAKDY) | Steve Schoger | poprawianie strony płatności
- [Flexbox design patterns you can use in your projects](https://www.youtube.com/watch?v=vQAvjof1oe4) | Kevin Powell | układy komponentów we flexboksie

## Czytaj dalej

- [Menu design](https://www.nngroup.com/articles/menu-design/) | NN/g | 17 zasad projektowania menu
- [Form Design: 6 Best Practices](https://baymard.com/learn/form-design) | Baymard Institute | formularze na podstawie testów sklepów
- [Inline form validation](https://baymard.com/blog/inline-form-validation) | Baymard Institute | kiedy pokazywać błędy
- [Designing Effective Pricing Plans UX](https://smashingmagazine.com/2022/07/designing-better-pricing-page) | Smashing Magazine | porównania planów
- [Empty state interface design](https://nngroup.com/articles/empty-state-interface-design) (nieotwarte) | NN/g | puste stany w złożonych aplikacjach
- [How to Design Better UI Components, Form Design Patterns, Inclusive Components](https://www.untitledui.com/blog/ui-design-books) | przegląd książek Untitled UI | trzy tytuły o komponentach i formularzach
