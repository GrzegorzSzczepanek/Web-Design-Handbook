# Style wizualne: ekran i cyfra

Tutaj są style, które urodziły się na ekranie albo udają ekran: od ciemnych narzędzi dla programistów po okna z lat 90. i strony, w których nagłówek jest ilustracją. Każdy ma żywy przykład, listę cech i prompt z wartościami. Traktuj je jak składniki: jeden styl prowadzi całość, drugi może dać najwyżej jeden detal. Styl wybieraj pod odbiorcę i temat, a nie pod to, co akurat widać w galeriach.

## Narzędzia i produkty

Style, w których najważniejsze jest pokazanie działającego produktu.

### Ciemny interfejs narzędzia (dark product UI, Linear style)

Prawie czarne tło, tekst w odcieniach szarości i jeden przygaszony kolor akcji. Styl wyrósł z edytorów kodu i aplikacji, w których siedzi się cały dzień, a rozpoznawalną formę dał mu Linear. Głębię robią cztery lub pięć bliskich sobie szarości i linie o grubości 1 px, a nie cienie. Obrazem strony jest zrzut samego produktu.

**Jak użyć:** Zbuduj drabinę powierzchni, na przykład #0B0D0C, #121513, #191D1A, i nadaj każdej jedno zadanie: tło, panel, element aktywny. Nagłówek 56 do 80 px, grubość 500 do 600, światło między literami około -0.03em. Akcent zostaw dla głównego przycisku, zaznaczenia i pierścienia focus.

**Przykłady:** Linear. Analiza w repozytorium awesome-design-md podaje dla niego tło #010102, tekst #F7F8F8 i lawendowy akcent #5E6AD2.

**Uważaj:** Czerń, fioletowa poświata i gradient na nagłówku to dziś domyślny wynik z AI. Zmień akcent, usuń świecenie i pokaż prawdziwy ekran z prawdziwymi danymi. Nie wybieraj tego stylu dla gabinetu, kawiarni ani długich tekstów.

```demo fonts="Instrument Sans:wght@400;500;600"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#0b0d0c;color:#eef1ee;font:15px/1.4 "Instrument Sans",sans-serif}.n{display:flex;gap:28px;align-items:center;padding:20px 40px;color:#98a19b}.n b{color:#eef1ee;font-size:18px;margin-right:auto}.b{background:#c6e36b;color:#12160a;padding:9px 16px;border-radius:7px;font-weight:600}h1{font-size:60px;line-height:1.02;letter-spacing:-.035em;font-weight:500;margin:34px 40px 14px;max-width:760px}.s{margin:0 40px;color:#98a19b;font-size:18px;max-width:520px}.w{position:absolute;left:40px;right:-60px;top:318px;height:330px;background:#121513;border:1px solid #272d29;border-radius:12px;display:grid;grid-template-columns:190px 1fr 300px}.w>div{padding:16px;border-right:1px solid #272d29}.m{color:#98a19b;padding:7px 10px;border-radius:6px}.a{background:#1d221e;color:#eef1ee}.t{display:flex;gap:14px;padding:10px 0;border-bottom:1px solid #1d221e}.t i{font-style:normal;color:#8a948d;width:68px;flex:none;white-space:nowrap}.t u{margin-left:auto;text-decoration:none;color:#98a19b}.o{width:14px;height:14px;border:2px solid #6f7972;border-radius:50%;margin-top:4px}.p{border-color:#c6e36b;background:linear-gradient(90deg,#c6e36b 50%,transparent 50%)}</style>
<div class="r"><div class="n"><b>Torowisko</b><span>Produkt</span><span>Zmiany</span><span>Cennik</span><span class="b">Załóż zespół</span></div><h1>Zgłoszenia, które nie giną między sprintami</h1><p class="s">Tablica błędów i zadań sterowana z klawiatury. Dla zespołów do 40 osób.</p><div class="w"><div><div class="m">Skrzynka</div><div class="m a">Bieżący cykl</div><div class="m">Plan na luty</div><div class="m">Archiwum</div></div><div><div class="t"><span class="o p"></span><i>TOR-218</i>Eksport CSV gubi polskie znaki<u>Ola</u></div><div class="t"><span class="o p"></span><i>TOR-221</i>Skrót do zmiany osoby<u>Jan</u></div><div class="t"><span class="o"></span><i>TOR-224</i>Pusty stan archiwum<u>Ida</u></div><div class="t"><span class="o"></span><i>TOR-230</i>Wolne wyszukiwanie<u>Jan</u></div></div><div><b>TOR-218</b><p style="color:#98a19b">Plik z Windows otwiera się z krzaczkami. Dodać BOM i test na „źdźbło”.</p><span class="m a">W toku</span></div></div></div>
```

**Prompt:** Zaprojektuj stronę główną narzędzia [nazwa, co robi] w ciemnym stylu produktowym. Powierzchnie: #0B0D0C tło, #121513 panel, #1D221E element aktywny, linie 1 px #272D29. Tekst #EEF1EE i #98A19B. Jeden akcent [hex] tylko na głównym CTA, focusie i statusie aktywnym. Font Instrument Sans, H1 60 px, grubość 500, tracking -0.035em, wyrównanie do lewej. Pod nagłówkiem duży, ucięty krawędzią ekranu widok aplikacji zbudowany w HTML z realnymi danymi [przykładowe rekordy]. Bez poświat, gradientów i ikon w kółkach.

**Źródła:** [awesome-design-md, analiza Linear](https://github.com/VoltAgent/awesome-design-md) · [Linear](https://linear.app) (nieotwarte)

### Jasny SaaS z gradientem (mesh gradient, Stripe style)

Biała, bardzo uporządkowana strona, na której jedna duża, płynna plama koloru robi całą atmosferę. Gradient typu mesh miesza kilka barw w różnych punktach, więc wygląda jak światło, a nie jak pasek od lewej do prawej. Działa, bo reszta jest spokojna: cienki nagłówek, granatowy tekst, małe przyciski.

**Jak użyć:** Umieść gradient tylko w górnej jednej trzeciej strony i zetnij go pod kątem. Weź trzy lub cztery sąsiadujące barwy i jedną kontrastową. Nagłówek 48 do 56 px w lekkiej grubości 300 do 400. Kwoty i liczby ustaw z `font-variant-numeric: tabular-nums`.

**Przykłady:** Stripe. Analiza w awesome-design-md opisuje gradient w górnej części stron marketingowych, nagłówki w grubości 300 i granatowy tekst #0D253D.

**Uważaj:** Gradient od fioletu do niebieskiego na białym tle to najbardziej zużyty wzór z AI. Wyprowadź kolory z tematu, na przykład z owoców, metalu albo pory dnia. Nie kładź długiego tekstu na przejściu barw, bo kontrast zmienia się w połowie zdania.

```demo fonts="Figtree:wght@300;400;600"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;color:#3a1420;font:16px/1.5 Figtree,sans-serif}.g{position:absolute;inset:-60px -40px auto;height:400px;transform:skewY(-7deg);background:radial-gradient(40% 80% at 85% 20%,#ffd15c,transparent),radial-gradient(45% 90% at 60% 90%,#ff5a6e,transparent),radial-gradient(40% 70% at 25% 20%,#ffb8a0,transparent),radial-gradient(40% 90% at 100% 90%,#19b5a5,transparent),#ffe7d6}.n{position:relative;display:flex;gap:26px;padding:22px 48px;align-items:center}.n b{font-size:21px;margin-right:auto}.k{background:#3a1420;color:#fff;border-radius:99px;padding:9px 18px;font-weight:600}h1{position:relative;font-weight:300;font-size:56px;line-height:1.05;letter-spacing:-.03em;width:480px;margin:46px 0 0 48px}.l{position:absolute;left:48px;top:404px;width:400px;font-size:18px}.c{position:absolute;left:48px;top:510px}.f{position:absolute;right:56px;top:128px;width:350px;background:#fff;border-radius:14px;padding:26px;box-shadow:0 30px 60px -20px #3a142055,0 10px 20px -10px #3a142030}.f p{display:flex;justify-content:space-between;margin:0;padding:11px 0;border-bottom:1px solid #f1e4e2;font-variant-numeric:tabular-nums}.f h2{font-size:40px;font-weight:400;margin:0 0 10px;font-variant-numeric:tabular-nums}.f .k{display:block;text-align:center;margin-top:20px;border-radius:8px}</style>
<div class="r"><div class="g"></div><div class="n"><b>rozlicz</b><span>Faktury</span><span>Subskrypcje</span><span>Dokumentacja</span><span class="k">Otwórz konto</span></div><h1>Opłaty cykliczne bez pilnowania terminów</h1><p class="l">Karnet, abonament, czynsz. Pobieramy, ponawiamy i wystawiamy fakturę za Ciebie.</p><span class="k c">Uruchom pierwszą płatność</span><div class="f"><span>Karnet miesięczny</span><h2>149,00 zł</h2><p><span>Netto</span><span>121,14 zł</span></p><p><span>VAT 23%</span><span>27,86 zł</span></p><p><span>Następna płatność</span><span>23 stycznia</span></p><span class="k">Zapłać BLIK-iem</span></div></div>
```

**Prompt:** Zrób hero dla [produkt finansowy lub SaaS] na białym tle. Górne 60% ekranu zajmuje gradient mesh z czterech radial-gradient w barwach [cztery hexy wzięte z tematu], ścięty transform: skewY(-7deg). Nagłówek Figtree 300, 56 px, tracking -0.03em, po lewej. Po prawej działający element produktu [formularz płatności, faktura] na białej karcie z miękkim, przesuniętym w dół cieniem w kolorze tekstu. Jeden ciemny przycisk w kształcie pigułki. Bez fioletu i bez gradientu na tekście.

**Źródła:** [awesome-design-md, analiza Stripe](https://github.com/VoltAgent/awesome-design-md) · [Stripe](https://stripe.com) (nieotwarte)

### Bento (bento grid)

Siatka kafli o różnych rozmiarach, ułożonych jak przegródki w japońskim pudełku na lunch. Rozmiar mówi o ważności, więc oko najpierw trafia na największy kafel. Styl spopularyzowały slajdy i strony produktowe Apple, a dziś to częsty sposób na pokazanie funkcji.

**Jak użyć:** Ułóż od sześciu do dziewięciu kafli przez `grid-template-areas`. Jeden kafel ma zajmować co najmniej dwa razy większe pole niż reszta. W każdym umieść jedną myśl i jeden prawdziwy fragment produktu. Odstęp 12 do 16 px, jeden promień dla wszystkich.

**Przykłady:** Apple stosuje takie podsumowania funkcji na stronach produktów.

**Uważaj:** Opisany w źródle próg to mniej więcej 12 kafli, powyżej układ się rozpada. Kafle jednakowej wielkości z ikoną i dwoma zdaniami to nie bento, tylko zwykła siatka kart. Na telefonie ułóż je w kolejności ważności.

```demo fonts="Onest:wght@400;500;700"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#dfe3dc;color:#17211b;font:16px/1.35 Onest,sans-serif;padding:16px;display:grid;gap:12px;grid-template-columns:repeat(4,1fr);grid-template-rows:56px repeat(3,1fr);grid-template-areas:"n n n n""a a b c""a a d d""e f d d"}.r>div{border-radius:22px;padding:20px;position:relative;overflow:hidden}.n{grid-area:n;display:flex;gap:24px;align-items:center;padding:0 8px!important}.n b{font-size:20px;margin-right:auto}.k{background:#17211b;color:#fff;padding:10px 18px;border-radius:12px;font-weight:500}.a{grid-area:a;background:#ff6a3d;color:#2a0d03}.a h1{font-size:46px;line-height:1;letter-spacing:-.04em;margin:0;font-weight:700}.b{grid-area:b;background:#fff}.c{grid-area:c;background:#17211b;color:#fff}.d{grid-area:d;background:#b9d4f5}.e{grid-area:e;background:#f6d860}.f{grid-area:f;background:#fff}.x{font-size:50px;font-weight:700;letter-spacing:-.05em;line-height:1}svg{position:absolute}</style>
<div class="r"><div class="n"><b>Pedał</b><span>Rowery</span><span>Serwis</span><span>Zasięg</span><span class="k">Umów jazdę próbną</span></div><div class="a"><h1>Elektryk, który wnosisz na trzecie piętro</h1><svg style="left:26px;bottom:14px" width="400" height="180" viewBox="0 0 400 180" fill="none" stroke="#2a0d03" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><circle cx="85" cy="112" r="58"/><circle cx="315" cy="112" r="58"/><path d="M85 112 145 42h125l-78 70H85m60-70 47 70m78-70 45 70M262 18l8 24M250 16h34M128 28h36l-10 0 -9 14"/><path stroke="#fff" d="M168 76l38-24"/></svg></div><div class="b"><div class="x">14,8</div>kilograma z baterią</div><div class="c"><div class="x">70 km</div>w trybie eko, po mieście</div><div class="d"><b style="font-size:24px">Dziś do pracy: 6,2 km</b><svg style="left:0;bottom:0" width="460" height="250" viewBox="0 0 460 250" fill="none"><path d="M0 190C80 120 120 220 200 150S330 60 460 90V250H0Z" fill="#8db7ea"/><path d="M30 200C100 130 130 215 210 145S330 70 420 84" stroke="#17211b" stroke-width="6" stroke-dasharray="1 13" stroke-linecap="round"/><circle cx="30" cy="200" r="11" fill="#17211b"/><circle cx="420" cy="84" r="14" fill="#ff6a3d" stroke="#17211b" stroke-width="5"/></svg></div><div class="e"><b>Bateria</b><div class="x" style="margin-top:22px">82%</div></div><div class="f"><b>Serwis u Ciebie</b><br>w ciągu 3 dni roboczych, z dojazdem w cenie</div></div>
```

**Prompt:** Zaprojektuj sekcję funkcji dla [produkt] jako bento z 7 kafli w CSS Grid z grid-template-areas, 4 kolumny, odstęp 12 px, promień 22 px. Największy kafel zajmuje 2x2 i pokazuje [najważniejszy efekt dla klienta]. Pozostałe: dwie duże liczby [realne wartości], mapa lub wykres z prawdziwych danych, jeden kafel ze zdjęciem. Każdy kafel ma pełny kolor z palety [5 hexów], bez obramowań i bez ikon. Podaj kolejność kafli na telefonie.

**Źródła:** [The Plus Addons, Web design trends 2026](https://theplusaddons.com/blog/web-design-trends-2026/) · [Evil Martians, 100 devtool landing pages](https://evilmartians.com/chronicles/we-studied-100-devtool-landing-pages-here-is-what-actually-works-in-2025)

### Gęsty panel danych (data-dense UI, Bloomberg terminal style)

Ekran dla kogoś, kto patrzy na niego osiem godzin i chce widzieć wszystko naraz. Wzorem są terminale giełdowe: czarne tło, bursztynowe i cyjanowe cyfry, zero ozdób. Gęstość nie jest tu wadą, bo ekspert płaci czasem za każde kliknięcie i przewinięcie.

**Jak użyć:** Wiersz 24 do 28 px, tekst 13 do 14 px, cyfry w foncie o stałej szerokości, liczby wyrównane do prawej. Kolor niesie znaczenie: jeden dla wzrostu, jeden dla spadku, jeden dla zaznaczenia. Dodaj skróty klawiszowe i możliwość zmiany gęstości.

**Przykłady:** Bloomberg Terminal, platformy tradingowe, panele monitoringu w stylu Grafany.

**Uważaj:** Dla osoby, która wchodzi raz w miesiącu, to ściana cyfr. Nie koduj znaczenia samą parą czerwony i zielony, dodaj znak plus, minus albo strzałkę. AI lubi wstawiać ozdobne wykresy bez danych: usuń każdy, na który nikt nie spojrzy.

```demo fonts="IBM Plex Mono:wght@400;600"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#000;color:#ffb000;font:15px/25px "IBM Plex Mono",monospace;display:grid;grid-template-columns:400px 1fr;grid-template-rows:34px 1fr 1fr 30px;gap:2px}.r>div{background:#0c0c0a;padding:6px 12px;overflow:hidden}.h{grid-column:1/-1;background:#ffb000!important;color:#000;display:flex;gap:26px;font-weight:600;padding:4px 12px!important}.h i{margin-left:auto;font-style:normal}table{width:100%;border-collapse:collapse;color:#e8e2d0}td{padding:0;text-align:right}td:first-child{text-align:left;color:#ffb000}th{font-weight:400;text-align:right;color:#8f8a78}th:first-child{text-align:left}.u{color:#4fd1ff}.d{color:#ff6b57}.s td{background:#3a2a00}.t{grid-row:2/4}b{color:#fff}.f{grid-column:1/-1;color:#8f8a78;padding:3px 12px!important}.f b{color:#000;background:#8f8a78;padding:0 6px}</style>
<div class="r"><div class="h"><span>ZBOŻE</span><span>NOTOWANIA</span><span>POGODA</span><span>MAGAZYNY</span><span>ALERTY 3</span><i>23.12 14:06:31</i></div><div class="t"><table><tr><th>Skup</th><th>zł/t</th><th>dzień</th><th>t</th></tr><tr><td>PSZ Opole</td><td>842</td><td class="u">+1,2</td><td>310</td></tr><tr class="s"><td>PSZ Świdnica</td><td>851</td><td class="u">+2,4</td><td>128</td></tr><tr><td>PSZ Brzeg</td><td>838</td><td class="d">-0,6</td><td>540</td></tr><tr><td>ŻYT Kępno</td><td>655</td><td class="d">-1,1</td><td>72</td></tr><tr><td>ŻYT Oława</td><td>661</td><td class="u">+0,3</td><td>95</td></tr><tr><td>KUK Nysa</td><td>718</td><td class="u">+0,8</td><td>420</td></tr><tr><td>KUK Strzelin</td><td>722</td><td>0,0</td><td>260</td></tr><tr><td>RZE Prudnik</td><td>2 104</td><td class="u">+3,1</td><td>88</td></tr><tr><td>RZE Namysłów</td><td>2 090</td><td class="d">-0,4</td><td>140</td></tr><tr><td>JĘC Głogów</td><td>701</td><td class="u">+0,5</td><td>205</td></tr></table><br><b>Zapytaj o partię: ENTER</b><br>Dostawa: 2 dni, Świdnica<br>Wilgotność: 13,8%<br>Białko: 12,6%</div><div><b>PSZ ŚWIDNICA, 30 dni</b><svg width="520" height="205" viewBox="0 0 520 205" fill="none"><path d="M0 40H520M0 90H520M0 140H520M0 190H520" stroke="#2b2719"/><path d="M0 170 30 160 60 165 90 140 120 150 150 122 180 130 210 135 240 104 270 112 300 90 330 98 360 72 390 84 420 60 450 66 480 38 515 30" stroke="#ffb000" stroke-width="2.5"/><path d="M0 178 90 158 180 138 270 118 360 92 450 70 515 48" stroke="#4fd1ff" stroke-dasharray="4 5"/><text x="455" y="24" fill="#fff" font-size="16">851</text></svg></div><div><b>ALERTY</b><br><span class="u">14:02</span> Świdnica powyżej 850 zł/t<br><span class="d">13:47</span> Brzeg: kolejka 11 aut<br><span class="u">12:30</span> Namysłów wznawia skup rzepaku<br><br><b>MAGAZYN 2</b> ███████████████░░░░░ 74%<br><b>MAGAZYN 3</b> ██████░░░░░░░░░░░░░░ 31%</div><div class="f"><b>F1</b> pomoc <b>F2</b> szukaj <b>F5</b> odśwież <b>F8</b> nowa oferta <b>/</b> polecenie</div></div>
```

**Prompt:** Zbuduj panel dla eksperta [rola], który widzi naraz [lista danych]. Układ stałych paneli CSS Grid na pełny ekran, bez przewijania strony, tło #000, panele #0C0C0A z przerwą 2 px. IBM Plex Mono 14 px, wiersz 25 px, liczby wyrównane do prawej z tabular-nums. Kolory znaczą: #FFB000 etykieta, #4FD1FF wzrost ze znakiem plus, #FF6B57 spadek ze znakiem minus. Zaznaczenie wiersza strzałkami, pasek skrótów na dole. Dodaj przełącznik gęstości i test na 500 wierszach.

**Źródła:** [Kole Jain, 3 dashboard UI flaws](https://www.youtube.com/watch?v=Ksx9C2-3yMo) (nieotwarte)

### Spokojna aplikacja (calm app UI, Things style)

Aplikacja, która wygląda jak dobrze posprzątane biurko. Prawie całość to tekst na jasnym tle, a kolor pojawia się tylko tam, gdzie coś trzeba zauważyć. Ten nurt kojarzy się z niezależnymi aplikacjami na Maca i telefon, w których ważniejsze od liczby funkcji jest to, jak zachowuje się każda z nich.

**Jak użyć:** Zostaw jeden panel boczny i jedną kolumnę treści o szerokości do 640 px. Pokazuj szczegóły dopiero po wybraniu elementu. Używaj dwóch rozmiarów tekstu i dużych odstępów. Dopracuj ruch: odhaczenie zadania 100 do 200 ms, rozwinięcie 200 do 300 ms.

**Przykłady:** Things 3 od Cultured Code.

**Uważaj:** Spokój nie oznacza jasnoszarego tekstu na białym. Kontrast nadal ma wynosić co najmniej 4.5:1. Nie ukrywaj podstawowych akcji tylko pod najechaniem, bo na telefonie ich nie będzie.

```demo fonts="Nunito Sans:wght@400;600;800"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;color:#2b3036;font:17px/1.45 "Nunito Sans",sans-serif;display:grid;grid-template-columns:250px 1fr}.s{background:#f4f5f4;padding:52px 18px}.s p{margin:0;padding:8px 12px;border-radius:8px;display:flex;gap:11px;align-items:center}.s p u{margin-left:auto;text-decoration:none;color:#656c73}.s .a{background:#e3e6e4;font-weight:600}.s i{width:14px;height:14px;border-radius:5px}.m{padding:58px 90px 0}h1{font-size:33px;margin:0 0 4px;font-weight:800}.q{color:#656c73;margin:0 0 26px}.t{display:flex;gap:14px;padding:10px 0;align-items:flex-start}.t i{flex:none;width:21px;height:21px;border:2px solid #a9b0b6;border-radius:6px;margin-top:2px}.v{color:#656c73}.v i{background:#2f8f6b;border-color:#2f8f6b;color:#fff;font:800 14px/17px "Nunito Sans";text-align:center}.o{box-shadow:0 8px 30px #2b303622,0 0 0 1px #2b303612;border-radius:12px;padding:18px 20px;margin:8px -20px}.o small{font-size:15px;color:#59616a;display:block;margin:3px 0 12px}.o small~span{background:#fff0d2;color:#6d4300;border-radius:6px;padding:3px 9px;font-size:15px;margin-right:6px}.k{position:absolute;right:34px;bottom:30px;background:#2f6fde;color:#fff;border-radius:14px;padding:13px 20px;font-weight:600;box-shadow:0 8px 18px #2f6fde55}</style>
<div class="r"><div class="s"><p class="a"><i style="background:#f2b63c"></i>Dzisiaj<u>4</u></p><p><i style="background:#df5b57"></i>Zaplanowane</p><p><i style="background:#3f9d8f"></i>Kiedyś</p><br><p><i style="background:#7e8a94;border-radius:50%"></i>Remont łazienki<u>9</u></p><p><i style="background:#7e8a94;border-radius:50%"></i>Klasa 3b<u>2</u></p><p><i style="background:#7e8a94;border-radius:50%"></i>Ogród</p></div><div class="m"><h1>Dzisiaj</h1><p class="q">Środa, 23 grudnia</p><div class="t v"><i>✓</i><span>Odebrać paczkę z punktu na Długiej</span></div><div class="t"><i></i><span>Zadzwonić do hydraulika o zawór</span></div><div class="o"><div class="t" style="padding:0"><i></i><span><b>Wybrać fugę do płytek</b><small>Próbki leżą w korytarzu. Marta woli cieplejszą szarość.</small><span>Remont łazienki</span><span>do piątku</span></span></div></div><div class="t"><i></i><span>Sprawdzić dyktanda</span></div><div class="t"><i></i><span>Podlać oliwkę</span></div></div><span class="k">Nowe zadanie</span></div>
```

**Prompt:** Zaprojektuj spokojną aplikację do [zadanie]. Białe tło, boczny panel #F4F5F4 szerokości 250 px, treść w jednej kolumnie do 640 px. Font Nunito Sans, tylko 33 px tytuł i 17 px tekst. Kolor wyłącznie na ikonach list, terminach i przycisku dodawania. Wybrany element rozwija się w miejscu w kartę z cieniem i szczegółami, animacja 220 ms ease-out. Usuwanie z możliwością cofnięcia. Zaprojektuj też stan pusty, długie nazwy i obsługę z klawiatury.

**Źródła:** [Things](https://culturedcode.com/things/) (nieotwarte) · [NN/g, Animation duration](https://nngroup.com/articles/animation-duration)

## Materiał i głębia

Style, w których interfejs udaje szkło, plastik, glinę albo prawdziwy przedmiot.

### Szkło (glassmorphism, Liquid Glass)

Półprzezroczyste panele, które rozmywają to, co jest pod nimi. Efekt mówi: ta warstwa leży wyżej, ale nie straciłeś miejsca, w którym byłeś. Szkło w interfejsach znamy z Windows Vista i iOS 7, a nową falę dał Liquid Glass od Apple.

**Jak użyć:** `backdrop-filter: blur(20px) saturate(160%)`, wypełnienie białe 15 do 30%, jaśniejsza krawędź u góry i delikatny cień. Szkło potrzebuje bogatego tła, najlepiej zdjęcia. Używaj go na paskach nawigacji, odtwarzaczach i krótkich etykietach.

**Przykłady:** Systemy Apple z Liquid Glass.

**Uważaj:** Tekst na szkle ma zmienny kontrast, bo zmienia się tło, więc pod dłuższy tekst daj prawie pełny kolor. Szklane karty na fioletowym gradiencie to jeden z najbardziej czytelnych śladów AI. Dodaj wariant bez przezroczystości dla `prefers-reduced-transparency`.

```demo fonts="Hanken Grotesk:wght@400;500;700"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;color:#fff;font:16px/1.4 "Hanken Grotesk",sans-serif;background:#0d4a5c}.bg{position:absolute;inset:0}.g{position:absolute;background:linear-gradient(135deg,#ffffff4d,#ffffff1f);backdrop-filter:blur(18px) saturate(160%);border:1px solid #ffffff66;border-right-color:#ffffff26;border-bottom-color:#ffffff26;box-shadow:0 18px 40px #03202b55,inset 0 1px 0 #ffffff80;border-radius:28px}.n{left:32px;right:32px;top:24px;height:58px;display:flex;gap:28px;align-items:center;padding:0 10px 0 24px;border-radius:99px;color:#062f3c;font-weight:500}.n b{font-size:20px;margin-right:auto}.k{background:#fff;color:#093745;border-radius:99px;padding:10px 20px;font-weight:700}h1{position:absolute;left:56px;top:130px;font-size:66px;line-height:.98;letter-spacing:-.035em;margin:0;width:560px;font-weight:700;text-shadow:0 2px 24px #06364666}.p{left:56px;bottom:40px;width:470px;padding:22px 26px;display:flex;gap:30px;align-items:center;background:linear-gradient(135deg,#0a4152b8,#0a4152a0)}.p span{display:block}.p b{font-size:26px;display:block}.w{right:48px;bottom:40px;width:270px;height:320px;padding:24px}.w b{font-size:64px;font-weight:500;line-height:1;display:block;margin:6px 0 4px}</style>
<div class="r"><svg class="bg" viewBox="0 0 960 600" preserveAspectRatio="none"><defs><linearGradient id="gl1" x2="0" y2="1"><stop stop-color="#f7b58a"/><stop offset=".45" stop-color="#ef8f86"/><stop offset="1" stop-color="#2c8a99"/></linearGradient><linearGradient id="gl2" x2="0" y2="1"><stop stop-color="#1d8191"/><stop offset="1" stop-color="#07313f"/></linearGradient></defs><path fill="url(#gl1)" d="M0 0H960V600H0z"/><circle cx="700" cy="215" r="74" fill="#fff0c9"/><path fill="#a55e74" d="M0 300 150 190 280 280 420 170 600 300 760 210 960 310V420H0z"/><path fill="#5f4565" d="M0 340 190 260 360 340 560 262 720 345 960 270V440H0z"/><path fill="url(#gl2)" d="M0 365H960V600H0z"/><path fill="#ffe2b8" opacity=".75" d="M640 372h120l-12 9H660zM610 392h176l-20 9H640zM650 415h110l-10 10h-88zM600 445h200l-26 11H640zM630 482h140l-10 12H650zM590 525h210l-20 14H620z"/><path fill="#052833" d="M0 480C90 450 160 520 260 510S420 560 520 600H0z"/></svg><div class="g n"><b>Zatoka</b><span>Rejsy</span><span>Porty</span><span>Czarter</span><span class="k">Sprawdź terminy</span></div><h1>Trzy dni pod żaglem, bez patentu</h1><div class="g p"><span>Wypływamy<b>12 czerwca</b></span><span>Port<b>Puck</b></span><span>Wolne koje<b>4</b></span></div><div class="g w">Wiatr teraz<b>14 kn</b>północny zachód<svg width="220" height="130" viewBox="0 0 220 130" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"><path d="M4 95C40 95 45 50 80 55S125 90 150 60 190 20 214 28"/><circle cx="80" cy="55" r="7" fill="#fff"/></svg></div></div>
```

**Prompt:** Zaprojektuj hero dla [marka związana z miejscem lub obrazem] z pełnoekranowym zdjęciem [opis]. Na nim trzy szklane elementy: pasek nawigacji, pasek z faktami i widżet z danymi na żywo. Szkło: backdrop-filter blur(18px) saturate(160%), gradient bieli 30% do 12%, górna krawędź jaśniejsza, promień 28 px. Tekst dłuższy niż jedna linia kładź na ciemniejszym szkle, tak by kontrast wynosił co najmniej 4.5:1 w najjaśniejszym miejscu zdjęcia. Dodaj wersję bez rozmycia dla prefers-reduced-transparency.

**Źródła:** [The Plus Addons, Web design trends 2026](https://theplusaddons.com/blog/web-design-trends-2026/) · [MDN, backdrop-filter](https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter) (nieotwarte)

### Neumorfizm (neumorphism, soft UI)

Elementy wyglądają, jakby były wytłoczone z tego samego kawałka plastiku co tło. Robią to dwa cienie: jasny z lewej u góry i ciemny z prawej na dole. Styl wybuchł na Dribbble na przełomie 2019 i 2020 roku i szybko zebrał krytykę za słabą czytelność.

**Jak użyć:** Tło i element mają identyczny kolor o średniej jasności, na przykład #DDE1E7. Wypukły stan to `8px 8px 18px` ciemniejszego i `-8px -8px 18px` jaśniejszego odcienia. Wciśnięty stan to te same cienie z `inset`. Najlepiej działa na pokrętłach, przełącznikach i odtwarzaczach.

**Przykłady:** Głównie projekty koncepcyjne. W dojrzałych produktach zwykle zostaje z niego pojedyncze pokrętło lub przełącznik.

**Uważaj:** Krawędź przycisku ma prawie zerowy kontrast, więc użytkownik może nie zauważyć, że da się go kliknąć. Główne CTA zrób pełnym kolorem, a stan włączony pokaż też kolorem i tekstem. Nie używaj w formularzach i serwisach publicznych.

```demo fonts="Outfit:wght@300;500;600"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#dfe0e6;color:#33364a;font:17px/1.4 Outfit,sans-serif;--u:10px 10px 22px #b9bac4,-10px -10px 22px #fff;--i:inset 7px 7px 14px #b9bac4,inset -7px -7px 14px #fff}.n{position:absolute;left:44px;right:44px;top:30px;display:flex;gap:16px;align-items:center}.n b{font-size:22px;font-weight:600;margin-right:auto}.n span{padding:10px 20px;border-radius:99px}.n .a{box-shadow:var(--i)}h1{position:absolute;left:44px;top:140px;width:390px;font-size:52px;line-height:1.04;font-weight:300;letter-spacing:-.02em;margin:0}.l{position:absolute;left:44px;top:378px;width:340px;margin:0;color:#50546a}.k{position:absolute;left:44px;top:472px;background:#c43d22;color:#fff;border-radius:18px;padding:17px 28px;font-weight:600;box-shadow:8px 8px 18px #b0a4a8,-8px -8px 18px #fff}.d{position:absolute;right:210px;top:128px;width:300px;height:300px;border-radius:50%;box-shadow:var(--u)}.d:before{content:"";position:absolute;inset:26px;border-radius:50%;background:conic-gradient(from 225deg,#c43d22 0 170deg,#c9cad3 170deg 270deg,transparent 270deg);-webkit-mask:radial-gradient(circle,transparent 104px,#000 105px);mask:radial-gradient(circle,transparent 104px,#000 105px)}.d div{position:absolute;inset:56px;border-radius:50%;box-shadow:var(--u);text-align:center;padding-top:44px}.d b{font-size:58px;font-weight:300;line-height:1.1;display:block}.t{position:absolute;right:44px;width:130px;height:130px;border-radius:28px;box-shadow:var(--u);padding:20px}.t.on{box-shadow:var(--i);color:#a8321a;font-weight:600}.t svg{display:block;margin-bottom:14px}.z{position:absolute;right:210px;top:474px;width:300px;height:64px;border-radius:32px;box-shadow:var(--i);padding:20px 24px;display:flex;justify-content:space-between}</style>
<div class="r"><div class="n"><b>Ciepło</b><span class="a">Dom</span><span>Piece</span><span>Montaż</span><span>Pomoc</span></div><h1>Termostat z jednym pokrętłem</h1><p class="l">Przekręć i zapomnij. Reszty domu nauczy się w dwa tygodnie.</p><span class="k">Zamów z montażem</span><div class="d"><div>Salon<b>21,5°</b>cel 22°</div></div><div class="t on" style="top:128px"><svg width="34" height="34" viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><circle cx="17" cy="17" r="7"/><path d="M17 2v3M17 29v3M2 17h3M29 17h3M6 6l2 2M26 26l2 2M6 28l2-2M26 8l2-2"/></svg>Dzień włączony</div><div class="t" style="top:298px"><svg width="34" height="34" viewBox="0 0 34 34" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"><path d="M27 21A12 12 0 0 1 13 6a12 12 0 1 0 14 15z"/></svg>Noc<br>od 22:30</div><div class="z"><span>Zużycie dziś</span><b>6,4 kWh</b></div></div>
```

**Prompt:** Zaprojektuj ekran sterowania [urządzenie] w stylu soft UI. Jedno tło #DFE0E6 dla strony i elementów. Wypukłość: box-shadow 10px 10px 22px #B9BAC4, -10px -10px 22px #FFF, wciśnięcie: te same wartości z inset. Centrum to pokrętło 300 px z łukiem w kolorze [akcent]. Główny przycisk ma pełny kolor i kontrast tekstu co najmniej 4.5:1. Stan włączony pokaż wciśnięciem, kolorem i napisem jednocześnie. Dodaj wyraźny pierścień focus 3 px.

**Źródła:** [The Plus Addons, Web design trends 2026](https://theplusaddons.com/blog/web-design-trends-2026/)

### Glina (claymorphism)

Pulchne, matowe kształty jak z plasteliny. Od neumorfizmu różni się tym, że element ma własny, wesoły kolor i wyraźnie odstaje od tła, więc jest czytelniejszy. Nazwa przyjęła się około 2021 roku, razem z modą na miękkie postacie 3D.

**Jak użyć:** Promień 28 do 50 px, dwa cienie wewnętrzne i jeden zewnętrzny: jasny od góry, ciemniejszy w odcieniu elementu od dołu. Kolory pastelowe, ale nasycone. Font zaokrąglony i gruby. Przyciski po kliknięciu powinny się ugiąć do `scale(.97)`.

**Przykłady:** Aplikacje dla dzieci, nauka języków, pierwsze kroki w aplikacjach finansowych.

**Uważaj:** Źródło wprost odradza ten styl przy gęstych formularzach i tabelach. Gotowe pastelowe ludziki 3D wyglądają jak stock, więc wymyśl jedną własną postać i trzymaj się jej.

```demo fonts="Baloo 2:wght@500;700;800"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#ffd9c7;color:#4a1f3d;font:500 19px/1.35 "Baloo 2",sans-serif}.c{box-shadow:0 22px 34px #c2705a55,inset 0 -12px 18px #0000001f,inset 0 10px 16px #ffffff8c}.n{position:absolute;left:32px;right:32px;top:24px;height:66px;border-radius:33px;background:#fff6ee;display:flex;gap:28px;align-items:center;padding:0 10px 0 28px}.n b{font-size:26px;font-weight:800;margin-right:auto}.k{background:#d6336c;color:#fff;border-radius:30px;padding:11px 24px;font-weight:700}h1{position:absolute;left:56px;top:136px;width:480px;font-size:56px;line-height:.98;font-weight:800;margin:0}.l{position:absolute;left:56px;top:376px;width:380px;margin:0}.k2{position:absolute;left:56px;top:456px;font-size:22px;padding:17px 34px;border-radius:36px}.a{position:absolute}.q{border-radius:34px;width:128px;height:118px;display:grid;place-items:center;font-size:48px;font-weight:800}</style>
<div class="r"><div class="n c"><b>Ósemka</b><span>Gry</span><span>Dla szkoły</span><span>Rodzice</span><span class="k c">Zagraj za darmo</span></div><h1>Tabliczka mnożenia, która daje się lubić</h1><p class="l">Dziesięć minut dziennie z ośmiorniczką Olą. Dla dzieci od 7 lat.</p><span class="k k2 c">Zacznij od dwójek</span><div class="a c" style="right:120px;top:140px;width:270px;height:250px;border-radius:135px 135px 90px 90px;background:#8f7bea"></div><div class="a c" style="right:92px;top:340px;width:70px;height:150px;border-radius:35px;background:#8f7bea;transform:rotate(-18deg)"></div><div class="a c" style="right:175px;top:355px;width:66px;height:160px;border-radius:33px;background:#8f7bea"></div><div class="a c" style="right:262px;top:355px;width:66px;height:160px;border-radius:33px;background:#8f7bea"></div><div class="a c" style="right:345px;top:340px;width:70px;height:150px;border-radius:35px;background:#8f7bea;transform:rotate(18deg)"></div><svg class="a" style="right:155px;top:215px" width="200" height="120" viewBox="0 0 200 120"><circle cx="50" cy="40" r="25" fill="#fff"/><circle cx="150" cy="40" r="25" fill="#fff"/><circle cx="56" cy="43" r="12" fill="#2c1840"/><circle cx="144" cy="43" r="12" fill="#2c1840"/><circle cx="60" cy="38" r="4" fill="#fff"/><circle cx="148" cy="38" r="4" fill="#fff"/><path d="M76 74q24 34 48 0z" fill="#4a1f3d"/><circle cx="20" cy="78" r="13" fill="#f59ac0"/><circle cx="180" cy="78" r="13" fill="#f59ac0"/></svg><div class="a q c" style="right:392px;top:470px;background:#ffc93c">6</div><div class="a q c" style="right:236px;top:490px;background:#5cc9a7">× 4</div><div class="a q c" style="right:80px;top:470px;background:#ff8a5c">24</div></div>
```

**Prompt:** Zaprojektuj ekran startowy aplikacji dla [dzieci, początkujący w temacie] w stylu clay. Tło [pastel], elementy w 4 nasyconych pastelach. Każdy element: border-radius co najmniej 30 px i box-shadow: 0 22px 34px w odcieniu tła, inset 0 -12px 18px rgba(0,0,0,.12), inset 0 10px 16px rgba(255,255,255,.55). Font Baloo 2 800. Własna postać [opis] zbudowana z prostych brył w tym samym materiale. Kliknięcie ugina przycisk do scale(.97) w 100 ms.

**Źródła:** [The Plus Addons, Web design trends 2026](https://theplusaddons.com/blog/web-design-trends-2026/) · [Emil Kowalski, 7 practical animation tips](https://emilkowal.ski/ui/7-practical-animation-tips)

### Skeuomorfizm (skeuomorphism)

Interfejs naśladuje prawdziwy przedmiot: drewno, metal, papier, pokrętła. Kojarzy się z iOS sprzed 2013 roku, gdy notatnik miał żółty papier, a półka na książki słoje. Pomaga, gdy użytkownik zna przedmiot, a nie zna aplikacji, na przykład przy instrumentach i sprzęcie audio.

**Jak użyć:** Ustal jedno źródło światła, najlepiej z góry, i trzymaj je we wszystkich elementach. Materiał buduj z gradientu, cienkiej jasnej krawędzi i cienia kontaktowego. Naśladuj działanie, a nie tylko wygląd: pokrętło ma się obracać, a wskaźnik wychylać.

**Przykłady:** Wtyczki audio i wirtualne syntezatory, w których panel odwzorowuje sprzęt.

**Uważaj:** Realistyczna tekstura przy każdym elemencie męczy i dużo waży. Wybierz jeden bohaterski przedmiot, a nawigację i tekst zostaw płaskie. Pokrętła muszą dać się obsłużyć klawiaturą i polem liczbowym.

```demo fonts="Oswald:wght@400;600|Barlow:wght@400;600"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#2c1a10 repeating-linear-gradient(91deg,#0000 0 9px,#00000026 10px 12px,#0000 13px 31px,#ffffff08 32px 34px);color:#f5e6cd;font:16px/1.45 Barlow,sans-serif}.n{display:flex;gap:28px;padding:22px 44px;align-items:center}.n b{font:600 24px Oswald;margin-right:auto}h1{font:600 48px/1.05 Oswald;margin:8px 44px 6px}.l{margin:0 44px;font-size:18px;color:#e3cda9}.p{position:absolute;left:44px;right:44px;top:228px;height:330px;border-radius:16px;background:linear-gradient(#f2f0ea,#bdb9af 6%,#d8d4ca 50%,#aaa69b);box-shadow:0 30px 50px #000a,inset 0 2px 1px #fff,inset 0 -3px 4px #0006;color:#29241d}.v{position:absolute;left:34px;top:34px;width:330px;height:180px;border-radius:10px;background:radial-gradient(90% 120% at 50% 110%,#ffe9a8,#eaa83c);border:8px solid #23201b;box-shadow:inset 0 10px 20px #0008,0 2px 1px #fff}.k{position:absolute;width:104px;height:104px;border-radius:50%;background:conic-gradient(#eee,#8b8780,#f8f8f6,#7d7972,#eee,#8b8780,#f5f5f3,#7d7972,#eee);box-shadow:0 14px 18px #0008,0 0 0 9px #23201b,inset 0 1px 2px #fff}.k:after{content:"";position:absolute;left:49px;top:7px;width:6px;height:32px;border-radius:3px;background:#b3261e}.k span{position:absolute;top:126px;left:-20px;width:144px;text-align:center;font-weight:600}.s{position:absolute;left:34px;bottom:30px;display:flex;gap:12px}.s i{font-style:normal;font-weight:600;padding:14px 20px;border-radius:7px;background:linear-gradient(#4b463d,#1f1c17);color:#f5e6cd;box-shadow:0 5px 0 #0c0a08,0 9px 10px #0007,inset 0 1px 0 #ffffff55}.s .a{background:linear-gradient(#7d1712,#b3261e);transform:translateY(4px);box-shadow:0 1px 0 #0c0a08,0 0 16px #ff533d88,inset 0 3px 6px #0006;color:#fff}.o{position:absolute;right:34px;bottom:30px;background:linear-gradient(#f4b942,#c17d12);padding:16px 26px;border-radius:7px;font-weight:600;font-size:18px;box-shadow:0 5px 0 #6b4103,0 10px 12px #0006,inset 0 1px 0 #fff9}</style>
<div class="r"><div class="n"><b>Studio Lampa</b><span>Wzmacniacze</span><span>Naprawy</span><span>Posłuchaj</span></div><h1>Lampowy przester bez noszenia 30 kg</h1><p class="l">Wtyczka do Twojego programu nagraniowego. Pokręć i posłuchaj, zanim kupisz.</p><div class="p"><div class="v"><svg width="314" height="164" viewBox="0 0 314 164" fill="none" stroke="#2b1c08" stroke-width="3"><path d="M34 100Q157 10 280 100"/><path d="M34 100l-8-13M75 74l-6-14M116 59l-3-15M157 55V39M198 59l3-15" /><path d="M239 74l6-14M280 100l8-13" stroke="#a51d14"/><path d="M157 172 214 50" stroke-width="4"/><text x="28" y="130" fill="#2b1c08" stroke="none" font-size="17">-20</text><text x="262" y="130" fill="#a51d14" stroke="none" font-size="17">+3</text><text x="106" y="112" fill="#2b1c08" stroke="none" font-size="17">dB</text></svg></div><div class="k" style="left:424px;top:48px;transform:none"><span>Gain 6,5</span></div><div class="k" style="left:580px;top:48px;rotate:-70deg"></div><div class="k" style="left:736px;top:48px;rotate:48deg"></div><b style="position:absolute;left:604px;top:174px;font-weight:600">Bas 3</b><b style="position:absolute;left:750px;top:174px;font-weight:600">Pogłos 7</b><div class="s"><i class="a">Nagrywaj</i><i>Czysty</i><i>Przester</i></div><span class="o">Kup licencję, 219 zł</span></div></div>
```

**Prompt:** Zaprojektuj stronę [instrument, urządzenie, wtyczka], której obrazem jest realistyczny panel sprzętu zbudowany w CSS i SVG. Światło pada z góry, pod kątem 90 stopni, dla wszystkich elementów. Materiały: szczotkowane aluminium (conic-gradient), czarna obudowa, bursztynowe podświetlenie wskaźnika. Tylko panel jest realistyczny, nawigacja i tekst są płaskie. Pokrętła działają przeciąganiem, strzałkami i polem liczbowym. Przyciski mają stan wciśnięty przesunięty o 4 px.

**Źródła:** Wiedza ogólna, bez sprawdzonego źródła.

## Retro i komputer

Style, które cytują stare maszyny, systemy i wyobrażenia o przyszłości.

### Terminal i ASCII (terminal UI, ASCII art)

Strona wygląda jak okno wiersza poleceń, a obrazki powstają ze znaków. Styl mówi: to narzędzie dla ludzi, którzy piszą kod, i nie potrzebuje opakowania. Przegląd trendów Webflow wymienia Pencil.dev jako przykład łączenia ASCII z nowoczesnym interfejsem.

**Jak użyć:** Jeden font o stałej szerokości, jeden rozmiar, hierarchia przez jasność i puste linie. Układ opieraj na siatce znaków, czyli jednostkach `ch` i `lh`. CTA może być poleceniem do skopiowania, na przykład instalacją.

**Przykłady:** Pencil.dev oraz OpenCode, narzędzie AI działające w terminalu.

**Uważaj:** Zielony tekst na czarnym to kostium z filmu o hakerach. Weź inny kolor fosforu albo jasny motyw. Rysunki ASCII ukryj przed czytnikiem przez `aria-hidden` i dodaj opis. Nie używaj fontu mono jako skrótu od „techniczne”, jeśli produkt nie ma nic wspólnego z kodem.

```demo fonts="JetBrains Mono:wght@400;700"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f3efe4;color:#1b1a17;font:16px/24px "JetBrains Mono",monospace;padding:24px 40px}.n{display:flex;gap:3ch;border-bottom:1px dashed #1b1a17;padding-bottom:14px}.n b{margin-right:auto}h1{font-size:16px;line-height:24px;margin:26px 0 0;width:46ch}h1 b{background:#1b1a17;color:#f3efe4;padding:0 1ch}pre{margin:0;font:inherit}.m{color:#6a6558}.a{position:absolute;right:40px;top:92px;font-size:15px;line-height:17px;color:#c2410c}.t{margin-top:24px}.k{display:inline-block;margin-top:24px;border:1px solid #1b1a17;padding:11px 2ch;background:#fffdf6;box-shadow:inset 0 -4px 0 #c2410c}.k i{font-style:normal;color:#c2410c;margin-left:3ch}.c{display:inline-block;width:1ch;height:20px;background:#c2410c;vertical-align:-4px}.f{position:absolute;left:40px;right:40px;bottom:20px;display:flex;gap:3ch}</style>
<div class="r"><div class="n"><b>latarnik(1)</b><span>[d]okumentacja</span><span>[z]miany</span><span>[k]od źródłowy</span></div><h1><b>LATARNIK</b><br><br>Pilnuje kopii zapasowych i budzi Cię tylko wtedy, gdy naprawdę coś zgasło.</h1><span class="k">$ brew install latarnik<i>[kopiuj]</i></span><pre class="t">$ latarnik status
<span class="m">baza-klienci</span>    ok      kopia 02:14   3,1 GB
<span class="m">zdjecia</span>         ok      kopia 02:31  48,7 GB
<span class="m">poczta</span>          <b style="color:#c2410c">BRAK</b>    ostatnia 3 dni temu

$ latarnik napraw poczta
wznawiam od pliku 8 412 z 9 030
[##################......]  74%
$ <span class="c"></span></pre><pre class="a" aria-hidden="true">              .
       \      |      /
         \  __|__  /
   - - -   /_____\   - - -
           | (*) |
           |_____|
          /=======\
           |     |
           |#####|
           |     |
           |#####|
           |     |
           |  _  |
          /| | | |\
   ~~~~~~/_|_|_|_|_\~~~~~~
  ~~   ~~~~   ~~~   ~~~  ~~
     ~~~    ~~~~  ~~~   ~~</pre><div class="f"><span>q wyjście</span><span>? pomoc</span><span class="m">wersja 2.3, licencja MIT</span></div></div>
```

**Prompt:** Zaprojektuj stronę narzędzia CLI [nazwa, co robi] w stylu terminala z jasnym motywem. Tło #F3EFE4, tekst #1B1A17, jeden kolor [akcent]. JetBrains Mono, jeden rozmiar 16 px i wiersz 24 px, wszystkie odstępy w ch i lh. Układ: strona podręcznika man, polecenie instalacji z przyciskiem kopiowania jako CTA, prawdziwy zapis sesji, rysunek ASCII [obiekt] z aria-hidden i opisem. Skróty literowe w nawigacji działają z klawiatury. Bez zielonego na czarnym i bez efektu kineskopu.

**Źródła:** [Webflow, Web design trends 2026](https://webflow.com/blog/web-design-trends-2026) · [Pencil.dev](https://www.pencil.dev/) (nieotwarte)

### Pixel art i 8 bitów (pixel art web, 8-bit)

Obraz z widocznych kwadratów i mała, zamknięta paleta, jak na dawnych konsolach. Ograniczenie robi tu styl: skoro masz mało pikseli i kolorów, każdy musi być decyzją. Budzi ciepłe skojarzenia z grami, więc dobrze otwiera strony gier, wydarzeń i projektów po godzinach.

**Jak użyć:** Ustal wielkość piksela, na przykład 4 px, i trzymaj się jej w ramkach, ikonach i odstępach. Font pikselowy tylko na nagłówki i liczby, w wielokrotnościach jego natywnego rozmiaru. Skalowane obrazki dostają `image-rendering: pixelated`. Animuj skokowo przez `steps()`.

**Przykłady:** Strony gier niezależnych. W awesome-design-md jest też analiza strony Nintendo z 2001 roku.

**Uważaj:** Mieszanie różnych wielkości pikseli od razu psuje efekt. Grafika generowana przez AI często tylko udaje piksele, więc sprawdź ją na siatce. Długi tekst ustaw zwykłym fontem i upewnij się, że krój pikselowy ma polskie znaki.

```demo fonts="Pixelify Sans:wght@400;700|Tiny5"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#4aa5c4;color:#1d2440;font:20px/1.3 "Pixelify Sans",monospace}.n{position:absolute;left:32px;right:32px;top:24px;display:flex;gap:30px;align-items:center;z-index:2}.n b{font-size:28px;margin-right:auto}.x{background:#fff4d6;box-shadow:0 -4px 0 #1d2440,0 4px 0 #1d2440,-4px 0 0 #1d2440,4px 0 0 #1d2440;padding:10px 18px}h1{position:absolute;left:0;right:0;top:112px;text-align:center;font-size:84px;line-height:.9;margin:0;color:#fff4d6;text-shadow:4px 4px 0 #1d2440,4px 8px 0 #1d2440;z-index:2}.l{position:absolute;left:0;right:0;top:286px;text-align:center;margin:0;font-size:22px;z-index:2}.k{position:absolute;left:374px;top:342px;background:#e8433f;color:#fff;font-size:26px;padding:14px 24px;box-shadow:inset 0 -8px 0 #a62436,0 -4px 0 #1d2440,0 4px 0 #1d2440,-4px 0 0 #1d2440,4px 0 0 #1d2440;z-index:2}svg{position:absolute;inset:0}.d{position:absolute;left:32px;right:32px;bottom:26px;z-index:2;display:flex;justify-content:space-between}</style>
<div class="r"><svg width="960" height="600" shape-rendering="crispEdges"><path fill="#7cc7d8" d="M0 240H960V600H0z"/><path fill="#fff4d6" d="M80 160h96v16h32v16H56v-16h24zM744 120h80v16h40v16H712v-16h32z"/><path fill="#3f8f7f" d="M0 400h80v-32h64v-32h80v32h64v40h96v-24h80v-40h48v-32h96v32h56v40h88v-24h64v-32h72v40h72v400H0z"/><path fill="#2e6b52" d="M0 456H960V600H0z"/><path fill="#6fbf4b" d="M0 456H960v12H0z"/><path fill="#8a5a3c" d="M0 500H960V600H0z"/><path fill="#6b3f35" d="M40 520h32v16H40zM200 552h48v16h-48zM420 520h24v16h-24zM610 560h48v16h-48zM820 524h32v16h-32z"/><path fill="#1d2440" d="M130 376h64v8h8v40h16v24h-8v52h-24v-24h-40v24h-24v-52h-8v-24h8v-40h8z"/><path fill="#ffb35c" d="M138 384h48v40h-48z"/><path fill="#e8433f" d="M126 424h72v28h-72z"/><path fill="#1d2440" d="M148 396h8v12h-8zM172 396h8v12h-8z"/><path fill="#fff4d6" d="M130 364h64v16h-64z"/><path fill="#1d2440" d="M742 396h112v64H742z"/><path fill="#ffd24a" d="M750 404h96v48h-96z"/><path fill="#c98a1f" d="M750 436h96v16h-96z"/><path fill="#fff4d6" d="M766 380h16v16h-16zM798 372h16v24h-16zM822 384h12v12h-12z"/><path fill="#e8433f" d="M766 412h12v12h-12zM798 416h12v12h-12zM822 410h12v12h-12z"/></svg><div class="n"><b>PIEROGOWO</b><span>Gra</span><span>Mapa</span><span>Dziennik zmian</span><span class="x">Lista życzeń</span></div><h1>Ulep królestwo<br>z mąki</h1><p class="l">Spokojna gra o prowadzeniu pierogarni na końcu świata.</p><span class="k">Zagraj w demo</span><div class="d"><span class="x">Dzień 12</span><span class="x">Mąka 48 kg</span><span class="x">Goście 31</span><span class="x">Humor babci: dobry</span></div></div>
```

**Prompt:** Zaprojektuj stronę gry [tytuł, opis] w stylu pixel art. Jeden piksel to 4 px ekranu i dotyczy to ramek, ikon i ilustracji. Paleta zamknięta do 12 kolorów: [hexy]. Nagłówek Pixelify Sans 84 px z twardym cieniem przesuniętym o 4 i 8 px, dłuższy tekst zwykłym fontem 18 px. Ramki zbuduj z czterech cieni box-shadow bez rozmycia. Scena w tle ma trzy warstwy i bohatera. Animacje tylko steps(4). Obrazy z image-rendering: pixelated.

**Źródła:** [web.dev, Baseline maj 2026, image-rendering](https://web.dev/blog/baseline-digest-may-2026) · [awesome-design-md, Nintendo 2001](https://github.com/VoltAgent/awesome-design-md)

### Stary system operacyjny (Windows 95 UI, retro desktop)

Strona jest pulpitem: szare okna z paskiem tytułu, wypukłe przyciski, ikony i pasek zadań. Styl cytuje Windows 95 i klasyczne Maki, więc odbiorca od razu wie, jak się tym posługiwać. Daje też dużo humoru, bo każda sekcja może być osobnym programem.

**Jak użyć:** Wypukłość to dwie jasne krawędzie u góry i z lewej oraz dwie ciemne u dołu i z prawej, zawsze po 2 px i bez zaokrągleń. Szary #C0C0C0, granatowy pasek aktywnego okna, jednolite tło pulpitu. Okna powinny dać się przesuwać, zamykać i zmieniać kolejność.

**Przykłady:** Biblioteki 98.css i XP.css odtwarzają wygląd starych okien. PostHog jest znany z żartobliwej strony w tym duchu.

**Uważaj:** Pomysł jest drogi w wersji na telefon. Zaplanuj tam zwykłą listę otwieranych na pełny ekran okien. Przeciąganie musi mieć zamiennik kliknięciem, bo wymaga tego WCAG 2.2. Nie używaj oryginalnych ikon i logo.

```demo fonts="Arimo:wght@400;700"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#5b4a8a;color:#000;font:16px/1.3 Arimo,Arial,sans-serif}.w,.b{background:#c0c0c0;border:2px solid;border-color:#fff #404040 #404040 #fff;box-shadow:inset -2px -2px 0 #808080}.w{position:absolute;padding:4px}.t{background:#000080;color:#fff;font-weight:700;padding:4px 6px;display:flex;justify-content:space-between;align-items:center}.t.o{background:#808080}.t i{font:700 15px/16px Arimo;color:#000;width:22px;height:20px;text-align:center}.i{background:#fff;border:2px solid;border-color:#808080 #fff #fff #808080}.b{display:inline-block;padding:8px 18px}.b.f{outline:2px solid #000;font-weight:700}h1{font-size:44px;line-height:1.02;margin:0 0 12px;letter-spacing:-.02em}.m{padding:6px 8px;display:flex;gap:18px}.q{position:absolute;left:22px;width:92px;color:#fff;text-align:center}.q svg{display:block;margin:0 auto 5px}.k{position:absolute;left:0;right:0;bottom:0;height:42px;display:flex;gap:6px;padding:4px;align-items:center}.k .b{padding:5px 12px}.k .c{margin-left:auto}</style>
<div class="r"><div class="q" style="top:24px"><svg width="44" height="40"><path d="M2 8h16l4 5h20v25H2z" fill="#f7d34b" stroke="#000" stroke-width="2"/></svg>Koncerty</div><div class="q" style="top:122px"><svg width="44" height="40"><path d="M4 4h36v32H4z" fill="#333" stroke="#000" stroke-width="2"/><circle cx="22" cy="18" r="11" fill="#e95f9b"/><circle cx="22" cy="18" r="3" fill="#fff"/><path d="M12 31h20v5H12z" fill="#ccc"/></svg>Kasety</div><div class="q" style="top:220px"><svg width="44" height="40"><path d="M9 10h26l-4 28H13z" fill="#dfe6ea" stroke="#000" stroke-width="2"/><path d="M6 6h32v5H6z" fill="#9fb0b8" stroke="#000" stroke-width="2"/></svg>Kosz (pełny)</div><div class="w" style="left:560px;top:36px;width:360px;height:300px"><div class="t o"><span>okladka.bmp</span><i class="b" style="padding:0">×</i></div><svg width="348" height="262" viewBox="0 0 348 262" style="display:block;margin-top:4px" shape-rendering="crispEdges"><path fill="#ff7a59" d="M0 0h348v262H0z"/><path fill="#ffd166" d="M174 40l90 90-90 90-90-90z"/><path fill="#1b998b" d="M174 76l54 54-54 54-54-54z"/><path fill="#2d3047" d="M0 200h348v62H0z"/><path fill="#fff" d="M20 218h200v10H20zM20 238h130v8H20z"/><path fill="#2d3047" d="M160 116h28v28h-28z"/></svg></div><div class="w" style="left:140px;top:104px;width:520px"><div class="t"><span>Kasetownia, wersja 4.0</span><span><i class="b" style="padding:0">_</i><i class="b" style="padding:0">×</i></span></div><div class="m"><span><u>P</u>lik</span><span><u>N</u>owości</span><span><u>W</u>ysyłka</span><span>Pomo<u>c</u></span></div><div class="i" style="padding:24px"><h1>Nagrywamy Twój zespół na kasetę</h1><p style="margin:0 0 20px;font-size:18px">Od 50 sztuk, z drukiem okładki. Pierwszy egzemplarz do odsłuchu wysyłamy w tydzień.</p><span class="b f">Wyceń nakład</span> <span class="b">Posłuchaj próbek</span></div><div style="display:flex;gap:4px;margin-top:4px"><div class="i" style="background:none;padding:4px 8px;flex:1">Gotowe</div><div class="i" style="background:none;padding:4px 8px">Strona A: 23 min</div></div></div><div class="w" style="left:500px;top:404px;width:330px"><div class="t o"><span>Uwaga</span><i class="b" style="padding:0">×</i></div><div style="padding:16px;display:flex;gap:14px"><b style="font-size:34px;line-height:1">!</b><span>Taśma chromowa kończy się w magazynie. Zostało 120 sztuk.</span></div></div><div class="w k"><span class="b f" style="outline:0">Start</span><span class="b">Kasetownia</span><span class="b">okladka.bmp</span><span class="i c" style="background:none;padding:5px 12px">14:06</span></div></div>
```

**Prompt:** Zrób stronę [marka z poczuciem humoru] jako pulpit w stylu systemów z 1995 roku. Szary #C0C0C0, krawędzie 2 px: #FFF u góry i z lewej, #404040 u dołu i z prawej, zero zaokrągleń. Główne okno mieści nagłówek, ofertę i CTA z grubą obwódką domyślnego przycisku. Drugie okno pokazuje [obraz], trzecie to komunikat z realną informacją. Okna można przesuwać myszą, a także przełączać z paska zadań i klawiaturą. Na telefonie okna otwierają się na pełny ekran. Ikony narysuj własne.

**Źródła:** [WCAG 2.2, Dragging Movements](https://w3.org/WAI/standards-guidelines/wcag/new-in-22/) · [98.css](https://jdan.github.io/98.css/) (nieotwarte)

### Y2K i chrom (Y2K aesthetic, chrome type)

Optymizm z przełomu tysiącleci: płynny metal, bąble, gwiazdki, lodowe błękity i półprzezroczysty plastik. Wrócił z modą na lata 2000 i mówi do ludzi, którzy często znają je tylko z obrazków. Pasuje do mody, muzyki, kosmetyków i krótkich kampanii.

**Jak użyć:** Chrom to gradient z ostrą, ciemną linią horyzontu w połowie wysokości liter: jasno, średnio, ciemno, nagle jasno. Dodaj cienki obrys i jeden błysk. Tło niech będzie prawie jednolite, żeby metal miał się od czego odbić.

**Przykłady:** Kampanie muzyczne i odzieżowe. Przegląd trendów The Plus Addons nazywa to stabilną niszą, bez wskazania konkretnej strony.

**Uważaj:** Metaliczne litery w tekście ciągłym są nieczytelne, więc zostaw je dla jednego słowa. Pod tekstem z `background-clip: text` ustaw zwykły kolor jako zabezpieczenie. Ten sam przegląd ostrzega, że styl podważa zaufanie, dlatego nie bierz go dla finansów i zdrowia.

```demo fonts="Michroma|Syne:wght@500;800"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:radial-gradient(70% 60% at 50% 45%,#f4fbff,#a9d3ee 60%,#6fa5d6);color:#0d2350;font:500 17px/1.4 Syne,sans-serif}.n{position:absolute;left:36px;right:36px;top:26px;display:flex;justify-content:space-between;align-items:center;font:15px Michroma}.g{border-radius:99px;padding:13px 24px;background:linear-gradient(#fff,#cfe6f7 48%,#8fbfe4 52%,#d9f0ff);border:1px solid #fff;box-shadow:0 6px 14px #2b5f9a55,inset 0 0 0 1px #6d9fc9}h1{position:absolute;left:0;right:0;top:118px;margin:0;text-align:center;font:800 206px/1 Syne;letter-spacing:-.07em;color:#6b7c95;background:linear-gradient(#fff 14%,#c4d3e6 32%,#5d6f8d 50%,#1c2946 53%,#e9f3ff 57%,#9fb3cf 72%,#fff 88%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;filter:drop-shadow(0 2px 0 #fff) drop-shadow(0 14px 14px #24498566)}svg{position:absolute}.l{position:absolute;left:60px;bottom:52px;width:310px;margin:0;font-size:19px}.k{position:absolute;right:56px;bottom:52px;font:16px Michroma;padding:20px 32px;background:linear-gradient(#ff9ed2,#ff5fae 48%,#e02c88 52%,#ff8cc8);color:#3d0322;box-shadow:0 10px 20px #a11c6055,inset 0 0 0 1px #ffd3ea}.p{position:absolute;left:380px;top:320px;width:200px;height:230px}</style>
<div class="r"><div class="n"><b>rosa*lab</b><span class="g">Sklep</span><span>Składniki</span><span>Klub</span><span class="g">Koszyk 2</span></div><svg style="left:70px;top:110px" width="90" height="90" viewBox="0 0 90 90"><path d="M45 0C48 32 58 42 90 45 58 48 48 58 45 90 42 58 32 48 0 45 32 42 42 32 45 0z" fill="#fff"/></svg><svg style="right:80px;top:330px" width="54" height="54" viewBox="0 0 90 90"><path d="M45 0C48 32 58 42 90 45 58 48 48 58 45 90 42 58 32 48 0 45 32 42 42 32 45 0z" fill="#fff"/></svg><h1>błysk</h1><svg class="p" viewBox="0 0 200 230"><defs><linearGradient id="y2a"><stop stop-color="#7389ab"/><stop offset=".2" stop-color="#fff"/><stop offset=".45" stop-color="#a9bdd8"/><stop offset=".6" stop-color="#33456b"/><stop offset=".75" stop-color="#e8f2ff"/><stop offset="1" stop-color="#6b80a4"/></linearGradient><linearGradient id="y2b"><stop stop-color="#e4378f"/><stop offset=".3" stop-color="#ffc3e2"/><stop offset=".6" stop-color="#ff5fae"/><stop offset="1" stop-color="#b81868"/></linearGradient></defs><rect x="62" y="110" width="76" height="116" rx="16" fill="url(#y2a)"/><path d="M72 112V60c0-20 40-40 56-46v98z" fill="url(#y2b)"/><rect x="58" y="100" width="84" height="22" rx="8" fill="url(#y2a)"/><ellipse cx="86" cy="60" rx="5" ry="22" fill="#fff" opacity=".8"/></svg><p class="l">Pomadka o lustrzanym wykończeniu. Trzyma się przez koncert, schodzi olejkiem.</p><span class="g k">Wybierz odcień</span></div>
```

**Prompt:** Zaprojektuj hero kampanii [produkt mody, muzyki, urody] w estetyce Y2K. Jedno słowo [słowo] ma 206 px i chromowe wypełnienie: linear-gradient z ostrym przejściem #1C2946 na #E9F3FF przy 53 do 57% wysokości, przez background-clip: text, z kolorem zastępczym #6B7C95. Tło lodowy błękit radialnie. Przyciski jak żelowe kapsułki z linią połysku w połowie. Jeden kontrastowy róż na produkcie i CTA. Dwa błyski, nie więcej. Tekst ciągły zwykły, granatowy.

**Źródła:** [The Plus Addons, Web design trends 2026](https://theplusaddons.com/blog/web-design-trends-2026/)

### Vaporwave i synthwave (vaporwave, synthwave, outrun)

Zmierzch, który nigdy się nie wydarzył: pasiaste słońce, neonowa siatka uciekająca do horyzontu, palmy i róż przechodzący w granat. Synthwave patrzy na lata 80. z podziwem, a vaporwave z ironią, dorzucając antyczne rzeźby i stare komputery. Oba zaczęły się od muzyki.

**Jak użyć:** Zbuduj trzy poziomy: niebo, horyzont, podłoga. Siatkę podłogi zrób z dwóch powtarzanych gradientów i `perspective` z `rotateX`. Trzymaj wszystkie barwy między różem a granatem i dodaj jeden ciepły kolor słońca. Nagłówek pisankowy albo szeroki, geometryczny.

**Przykłady:** Okładki muzyki synthwave, gry wyścigowe retro.

**Uważaj:** To gotowa klisza, więc jeden element musi być Twój: inne słońce, lokalny krajobraz, nietypowa sylwetka. Świecący tekst ma słaby kontrast, dlatego poświatę dodawaj pod pełnym, jasnym kolorem. Nie animuj całej siatki bez `prefers-reduced-motion`.

```demo fonts="Monoton|Rajdhani:wght@500;700"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:linear-gradient(#190b3d,#5a1a78 30%,#e0457f 56%,#ff9a62 64%);color:#ffeef6;font:500 20px/1.35 Rajdhani,sans-serif}.s{position:absolute;left:330px;top:122px;width:300px;height:300px;border-radius:50%;background:linear-gradient(#ffe36e,#ff7a59 60%,#ff3d86);-webkit-mask:linear-gradient(#000 48%,#0000 48% 50%,#000 50% 58%,#0000 58% 61%,#000 61% 69%,#0000 69% 73%,#000 73% 80%,#0000 80% 85%,#000 85%);mask:linear-gradient(#000 48%,#0000 48% 50%,#000 50% 58%,#0000 58% 61%,#000 61% 69%,#0000 69% 73%,#000 73% 80%,#0000 80% 85%,#000 85%)}svg{position:absolute;left:0;top:250px}.f{position:absolute;left:0;right:0;top:390px;bottom:0;background:#14082f;perspective:220px;overflow:hidden;border-top:3px solid #ffb3da}.f:before{content:"";position:absolute;left:-60%;right:-60%;top:0;height:500px;transform-origin:50% 0;transform:rotateX(62deg);background:repeating-linear-gradient(90deg,#ff4fa8 0 2px,#0000 2px 56px),repeating-linear-gradient(#ff4fa8 0 2px,#0000 2px 46px)}.n{position:absolute;left:44px;right:44px;top:24px;display:flex;gap:30px;font-weight:700}.n b{margin-right:auto;font-size:24px}h1{position:absolute;left:0;right:0;top:176px;text-align:center;margin:0;font:400 92px/1.05 Monoton;color:#fff;text-shadow:0 0 18px #ff2f92,0 4px 0 #7a1160}.c{position:absolute;left:50%;transform:translateX(-50%);bottom:40px;width:640px;display:flex;align-items:center;gap:28px;background:#14082ff2;border:2px solid #ffb3da;padding:16px 16px 16px 26px}.k{flex:none;background:#ffe36e;color:#2b0c45;font-weight:700;padding:14px 24px}</style>
<div class="r"><div class="s"></div><svg width="960" height="142" viewBox="0 0 960 142"><path fill="#3a1263" d="M0 142V96l70-34 50 28 80-60 74 62 56-20 60 70zM960 142V80l-60-40-70 48-54-38-90 60-46-16-60 48z"/><g fill="#14082f"><path d="M126 142l8-104 8 104z"/><path d="M134 44C110 20 84 22 70 40c24-8 42-4 64 4zM134 44c24-26 52-22 64-2-22-10-42-6-64 2zM134 44C128 14 108 6 92 8c20 6 30 18 42 36zM134 44c8-28 28-36 44-32-20 4-32 16-44 32zM134 44c-22 2-36 16-38 34 12-18 22-28 38-34zM134 44c22 2 36 16 38 34-12-18-22-28-38-34z"/><path d="M826 142l7-80 7 80z"/><path d="M833 66c-22-22-46-20-58-4 22-6 38-2 58 4zM833 66c22-22 46-20 58-4-22-6-38-2-58 4zM833 66c-6-26-24-32-38-30 18 6 26 14 38 30zM833 66c6-26 24-32 38-30-18 6-26 14-38 30z"/></g></svg><div class="f"></div><div class="n"><b>Radio Bałtyk 88</b><span>Ramówka</span><span>Archiwum</span><span>Kontakt</span></div><h1>Nocna fala</h1><div class="c"><span>Syntezatory i rozmowy o latach, których nie pamiętasz. Codziennie od 22:00 do 2:00.</span><span class="k">Słuchaj na żywo</span></div></div>
```

**Prompt:** Zaprojektuj hero dla [radio, wydarzenie, gra] w estetyce synthwave. Niebo: gradient #190B3D, #5A1A78, #E0457F, #FF9A62. Pasiaste słońce zrób przez mask z linear-gradient. Podłoga to siatka z repeating-linear-gradient obrócona rotateX(62deg) przy perspective 220 px. Na horyzoncie sylwetka [lokalny motyw] zamiast domyślnych gór. Nagłówek Monoton 92 px, biały, poświata tylko pod spodem. CTA w kolorze #FFE36E na ciemnym panelu. Ruch siatki wyłącz przy prefers-reduced-motion.

**Źródła:** Wiedza ogólna, bez sprawdzonego źródła.

### Cyberpunk i HUD (HUD UI, sci-fi interface)

Interfejs jak wizjer albo kokpit: ścięte rogi, celowniki, podziałki, numery seryjne i informacje przypięte do obiektu. Pochodzi z gier i filmów, w których ekran musi wyglądać na zaawansowany. Na stronie działa, gdy produkt naprawdę ma parametry do pokazania.

**Jak użyć:** Wytnij rogi przez `clip-path: polygon()`. W środku postaw obiekt, a dane przypnij do niego liniami. Wybierz jeden krzyczący kolor i jeden pomocniczy na bardzo ciemnym tle, które ma odcień, a nie jest czystą czernią.

**Przykłady:** Interfejsy gier takich jak Cyberpunk 2077.

**Uważaj:** Puste cyfry i wykresy bez znaczenia od razu widać. Każda etykieta ma opisywać prawdziwą cechę produktu. Szum, zakłócenia i migotanie męczą, a szybkie błyski mogą być niebezpieczne, więc ogranicz je do jednego krótkiego momentu.

```demo fonts="Chakra Petch:wght@400;600;700"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#1a0f12;color:#ffe9e0;font:16px/1.35 "Chakra Petch",sans-serif}.r:before{content:"";position:absolute;inset:0;background:linear-gradient(#ff4b2b0f 1px,#0000 1px) 0 0/100% 40px,linear-gradient(90deg,#ff4b2b0f 1px,#0000 1px) 0 0/40px 100%}.n{position:absolute;left:0;right:0;top:0;height:60px;display:flex;gap:30px;align-items:center;padding:0 40px;background:#ff4b2b;color:#1a0f12;font-weight:600;clip-path:polygon(0 0,100% 0,100% 60%,97% 100%,42% 100%,39% 78%,0 78%)}.n b{font-size:22px;margin-right:auto;margin-top:-10px}h1{position:absolute;left:40px;top:92px;width:400px;font-size:56px;line-height:.95;font-weight:700;margin:0}.l{position:absolute;left:40px;top:322px;width:310px;margin:0;font-size:18px}.k{position:absolute;left:40px;top:432px;background:#ff4b2b;color:#1a0f12;font-weight:700;font-size:19px;padding:18px 44px 18px 26px;clip-path:polygon(0 0,100% 0,100% 55%,88% 100%,0 100%)}svg{position:absolute;right:0;top:70px}.d{position:absolute;border-left:3px solid #7fe0d4;padding-left:12px;width:190px}.d b{display:block;font-size:28px;line-height:1.1;color:#7fe0d4}.b{position:absolute;left:40px;right:40px;bottom:22px;display:flex;justify-content:space-between;border-top:1px solid #ff4b2b88;padding-top:12px}</style>
<div class="r"><div class="n"><b>ŻAR-7</b><span>Latarki</span><span>Akumulatory</span><span>Serwis</span></div><h1>Czołówka, która widzi zakręt przed Tobą</h1><p class="l">Czujnik ruchu głowy przesuwa wiązkę tam, gdzie za chwilę spojrzysz.</p><span class="k">Zamów do testu</span><svg width="560" height="460" viewBox="0 0 560 460" fill="none"><defs><radialGradient id="hu1"><stop stop-color="#fff"/><stop offset=".35" stop-color="#ffd9a0"/><stop offset="1" stop-color="#ff4b2b"/></radialGradient></defs><circle cx="270" cy="215" r="178" stroke="#ff4b2b" stroke-width="2" stroke-dasharray="2 12"/><circle cx="270" cy="215" r="150" stroke="#ff4b2b" stroke-dasharray="180 56"/><path d="M270 20v40M270 370v40M75 215h40M425 215h40" stroke="#ff4b2b" stroke-width="3"/><path d="M160 150h176l44 40v60l-44 40H160l-26-28V178z" fill="#3a2025" stroke="#ffe9e0" stroke-width="3"/><path d="M160 150h176l44 40H134v-12z" fill="#55303a"/><path d="M190 130h110l12 20H178z" fill="#2a161a" stroke="#ffe9e0" stroke-width="2"/><circle cx="222" cy="222" r="50" fill="#1a0f12" stroke="#ffe9e0" stroke-width="3"/><circle cx="222" cy="222" r="34" fill="url(#hu1)"/><circle cx="320" cy="222" r="26" fill="#1a0f12" stroke="#ffe9e0" stroke-width="3"/><circle cx="320" cy="222" r="13" fill="#7fe0d4"/><path d="M222 172V66h170M346 222h96M240 290v86h140" stroke="#7fe0d4" stroke-width="2"/></svg><div class="d" style="left:794px;top:118px;width:150px"><b>1200 lm</b>wiązka główna</div><div class="d" style="left:844px;top:270px;width:110px"><b>9 ms</b>reakcja</div><div class="d" style="left:782px;top:426px;width:160px"><b>86 g</b>z akumulatorem</div><div class="b"><span>IP68, 2 m przez 30 min</span><span>Ładowanie USB-C 50 min</span><span>Montaż: Bielsko-Biała</span></div></div>
```

**Prompt:** Zaprojektuj stronę [sprzęt, gra] w stylu HUD. Tło #1A0F12 z ledwo widoczną siatką 40 px, kolor główny [hex], pomocniczy [hex] tylko dla danych. Font Chakra Petch. Ścięte rogi przez clip-path: polygon na nawigacji i CTA. W centrum duży produkt w SVG lub zdjęcie bez tła, do którego liniami przypięte są trzy prawdziwe parametry [parametr i wartość]. Bez losowych cyfr, bez migotania i bez neonowego różu z błękitem.

**Źródła:** Wiedza ogólna, bez sprawdzonego źródła.

## Ekspresja

Style głośne albo malarskie, w których obraz i litery niosą całą osobowość marki.

### Memphis (Memphis design)

Kształty wycięte z kolorowego laminatu: zygzaki, łuki, kropki i czarne makaronowe kreski na płaskich barwach. Nazwa pochodzi od grupy Memphis, założonej w Mediolanie na początku lat 80. przez Ettore Sottsassa jako bunt przeciw dobremu gustowi. W sieci daje energię i poczucie zabawy.

**Jak użyć:** Weź cztery lub pięć kolorów o podobnej sile oraz czerń na wzory. Połącz trzy skale: jeden ogromny kształt, kilka średnich, dużo drobnych kresek. Kształty mają wychodzić za krawędź i wchodzić pod tekst, ale tekst leży zawsze na jednolitym polu.

**Przykłady:** Meble grupy Memphis, czołówki programów telewizyjnych z przełomu lat 80. i 90.

**Uważaj:** Losowe kółka rozsypane po rogach to dekoracja ze stocka. Ułóż z kształtów coś, co znaczy: instrument, jedzenie, narzędzie. Nie stosuj w miejscach, gdzie klient przychodzi z kłopotem.

```demo fonts="Rubik:wght@400;700;900"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f9c9d4;color:#111;font:18px/1.4 Rubik,sans-serif}svg{position:absolute;inset:0}.n{position:absolute;left:0;right:0;top:0;height:64px;background:#fff;border-bottom:4px solid #111;display:flex;align-items:center;gap:28px;padding-left:36px}.n b{font-weight:900;font-size:24px;margin-right:auto}.n .k{height:60px;padding:0 28px;display:grid;place-items:center;background:#ffd400;border-left:4px solid #111;font-weight:700}.t{position:absolute;left:36px;top:112px;width:486px;background:#fff;border:4px solid #111;padding:30px 32px 34px}h1{margin:0 0 14px;font-weight:900;font-size:60px;line-height:.96;letter-spacing:-.03em}.t p{margin:0 0 24px}.c{display:inline-block;background:#1a56db;color:#fff;font-weight:700;font-size:20px;padding:17px 28px;border-radius:0 28px 28px 0}</style>
<div class="r"><svg width="960" height="600"><defs><pattern id="me1" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="6" cy="6" r="4" fill="#111"/><circle cx="17" cy="17" r="4" fill="#111"/></pattern><pattern id="me2" width="44" height="34" patternUnits="userSpaceOnUse"><path d="M4 12q7-12 13 0t13 0M20 28q5-9 10 0" stroke="#111" stroke-width="4" fill="none" stroke-linecap="round"/></pattern></defs><path fill="#00a88f" d="M0 420h380v180H0z"/><path fill="url(#me2)" d="M0 420h380v180H0z"/><path fill="#1a56db" d="M960 64v230a230 230 0 0 1-230-230z"/><g stroke="#111" stroke-width="4"><path fill="#ffd400" d="M560 500h330v44H560z"/><path fill="#ff5a36" d="M590 544h34l-14 60h-34zM826 544h34l14 60h-34z"/><path fill="#fff" d="M640 250h170v250H640z"/><path fill="url(#me1)" d="M640 250h170v84H640z"/><circle cx="725" cy="415" r="60" fill="#ff5a36"/><circle cx="725" cy="415" r="24" fill="#ffd400"/><path fill="#1a56db" d="M690 250v-50h70v50z"/><path fill="#ffd400" d="M660 200q65-90 130 0z"/><path fill="none" stroke-width="12" stroke-linecap="round" d="M810 300h36q26 0 26 32v56q0 32-26 32h-36"/></g><path d="M560 200l28-34 28 34 28-34" transform="translate(-40 -40)" fill="none" stroke="#111" stroke-width="10"/><path d="M860 400l20 26 20-26 20 26 20-26" fill="none" stroke="#fff" stroke-width="10"/></svg><div class="n"><b>Kafetka</b><span>Ekspresy</span><span>Ziarna</span><span>Kursy</span><span class="k">Koszyk</span></div><div class="t"><h1>Ekspres, który nie pasuje do szarej kuchni</h1><p>Pięć kolorów, jeden kubek w 40 sekund i części dostępne przez dziesięć lat.</p><span class="c">Złóż swój kolor</span></div></div>
```

**Prompt:** Zaprojektuj hero [produkt] w stylu Memphis. Płaskie barwy: [4 do 5 nasyconych hexów] plus czerń na wzorach i obrysie 4 px. Produkt narysuj z prostych brył: prostokąt, koło, łuk, zygzak, a jedną bryłę wypełnij wzorem kropek lub makaronu z SVG pattern. Tekst leży na białym polu z obrysem. Rubik 900, 60 px. Jeden ogromny kształt ucięty krawędzią ekranu. Zero cieni, gradientów i kształtów bez funkcji.

**Źródła:** Wiedza ogólna, bez sprawdzonego źródła.

### Maksymalizm i dopaminowe kolory (maximalism, dopamine design)

Więcej wszystkiego: kolory, których podobno się nie łączy, wielkie litery, naklejki i zagęszczony układ. To reakcja na lata białych, jednakowych stron. Webflow opisuje w trendach 2026 podobny zwrot do pełnego systemu kolorów zamiast jednego akcentu.

**Jak użyć:** Chaos ma mieć regułę. Podziel ekran na duże jednolite pola, a w każdym użyj najwyżej dwóch barw. Zderzaj ciepłą z zimną o podobnym nasyceniu. Zostaw jeden font i jedną grubość, żeby coś trzymało całość.

**Przykłady:** Tesoro oraz Hurry Up and Have Fun, wskazane przez Webflow.

**Uważaj:** Pary takie jak czerwony tekst na zielonym drgają w oczach. Sprawdź kontrast każdej pary. Jeśli krzyczy wszystko, nic nie sprzedaje, więc CTA daj w jedynym spokojnym miejscu ekranu.

```demo fonts="Dela Gothic One|DM Sans:wght@500;700"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;font:500 18px/1.35 "DM Sans",sans-serif;color:#3b0a2a;display:grid;grid-template-columns:300px 1fr 230px;grid-template-rows:62px 1fr 168px;background:#ff4f9a}.n{grid-column:1/-1;background:#d8f23a;display:flex;align-items:center;gap:30px;padding:0 30px}.n b,h1,.z{font-family:"Dela Gothic One",sans-serif;font-weight:400}.n b{font-size:24px;margin-right:auto}.a{background:#ff7a1a;position:relative}.m{position:relative;background:#ff4f9a}h1{position:absolute;left:-210px;top:24px;width:640px;margin:0;font-size:84px;line-height:1.02;letter-spacing:-.03em;color:#fff7e0;z-index:2;text-shadow:0 6px 0 #3b0a2a}.b{background:#7a3cff;color:#fff;padding:24px;font-size:19px}.b .z{font-size:36px;line-height:1;color:#d8f23a;display:block;margin-bottom:10px}.c{background:#00b3a4;padding:24px 28px;grid-column:1;color:#03231f}.d{background:#fff7e0;grid-column:2/4;display:flex;align-items:center;justify-content:space-between;padding:0 34px;gap:26px}.k{flex:none;background:#3b0a2a;color:#fff7e0;font:400 21px "Dela Gothic One";padding:22px 28px;border-radius:99px}svg{position:absolute}</style>
<div class="r"><div class="n"><b>MLASK!</b><span>Smaki</span><span>Gdzie kupić</span><span>Praca</span></div><div class="a"><svg style="left:0;bottom:0" width="300" height="180" viewBox="0 0 300 180"><path d="M0 180V90q38-40 75 0t75 0 75 0 75 0v90z" fill="#ffd21f"/><path d="M0 180v-40q38-40 75 0t75 0 75 0 75 0v40z" fill="#e0245e"/></svg></div><div class="m"><h1>Lody o smaku ogórków</h1><svg style="right:20px;bottom:-30px;z-index:3" width="190" height="250" viewBox="0 0 190 250"><path d="M80 170h30v80H80z" fill="#f2cf94"/><rect x="30" y="8" width="130" height="180" rx="65" fill="#3fae49"/><path d="M30 110V73a65 65 0 0 1 130 0v26c-16 24-30-8-46 10s-26 26-42 6-28 8-42-5z" fill="#d8f23a"/><path d="M62 44l18 10M112 38l-14 14M72 84l20-4M118 78l14 12" stroke="#3b0a2a" stroke-width="6" stroke-linecap="round"/><path d="M58 130v30M94 140v28M130 128v34" stroke="#2a7d36" stroke-width="8" stroke-linecap="round"/></svg></div><div class="b"><span class="z">8 na 10</span>osób na naszej degustacji skrzywiło się i poprosiło o drugą porcję.</div><div class="c"><b>Skład</b><br>Ogórki z Kalisza, śmietanka, miód, sól i odwaga.</div><div class="d"><span style="font-size:21px;max-width:300px">Partia letnia: 3000 sztuk, potem wracamy do truskawek.</span><span class="k">Zamów karton</span></div></div>
```

**Prompt:** Zaprojektuj stronę [odważna marka spożywcza, odzieżowa] w stylu maksymalistycznym. Ekran dzieli się na 6 jednolitych pól CSS Grid bez odstępów, kolory: [6 hexów o wysokim nasyceniu]. Nagłówek Dela Gothic One 84 px wychodzi z jednego pola na drugie. Produkt narysowany płasko przecina krawędź pól. W każdym polu najwyżej dwie barwy i kontrast tekstu co najmniej 4.5:1. CTA stoi na jedynym jasnym, spokojnym polu. Jeden font nagłówkowy, jeden tekstowy.

**Źródła:** [Webflow, Web design trends 2026](https://webflow.com/blog/web-design-trends-2026)

### Kinetyczna typografia (kinetic typography)

Litery są obrazem i to one się ruszają: rozciągają się, falują, zapętlają. Styl przyszedł z animowanych czołówek i plakatów, a w przeglądarce ułatwiły go fonty zmienne. Pasuje do studiów, festiwali i premier, czyli tam, gdzie jedno zdanie wystarcza za ofertę.

**Jak użyć:** Animuj jedną cechę, na przykład szerokość litery przez `font-variation-settings`, i przesuwaj ją w czasie dla kolejnych wierszy. Pętla 4 do 8 sekund, łagodny easing. Nagłówek w HTML ma pozostać zwykłym, całym zdaniem.

**Przykłady:** Habito Studio i Purpose Talent, wymienione przez Webflow przy dynamicznym tekście.

**Uważaj:** NN/g radzi nie animować głównego nagłówka strony firmowej, bo treść ma być widoczna od razu. Zostaw więc ruch na marki kreatywne i pokaż pełny tekst w pierwszej klatce. Przy `prefers-reduced-motion` zatrzymaj wszystko w ładnej pozycji. Animacja osi fontu obciąża procesor bardziej niż `transform`.

```demo fonts="Anybody:wdth,wght@50..150,900|Archivo:wght@500;700"
<style>*{box-sizing:border-box}@keyframes sz{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.55)}}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#e63312;color:#fbe7dc;font:500 17px/1.35 Archivo,sans-serif}.n{position:absolute;left:28px;right:28px;top:20px;display:flex;justify-content:space-between;font-weight:700;z-index:2}h1{position:absolute;left:26px;right:0;top:56px;margin:0;font-family:Anybody,sans-serif;font-weight:900;text-transform:uppercase}h1 span{display:block;transform-origin:0 50%;white-space:nowrap;line-height:.8;height:104px;font-size:128px}h1 .a{font-stretch:150%;animation:sz 6s ease-in-out infinite}h1 .b{font-stretch:120%;animation:sz 6s -1s ease-in-out infinite;color:#25060a}h1 .c{font-stretch:90%;animation:sz 6s -2s ease-in-out infinite}h1 .d{font-stretch:65%;animation:sz 6s -3s ease-in-out infinite;color:#25060a}.f{position:absolute;left:0;right:0;bottom:0;height:112px;background:#25060a;display:flex;align-items:center;gap:40px;padding:0 28px}.f b{display:block;font-size:22px}.k{margin-left:auto;background:#fbe7dc;color:#25060a;font-weight:700;font-size:20px;padding:20px 30px}@media(prefers-reduced-motion:reduce){h1 span{animation:none!important}}</style>
<div class="r"><div class="n"><span>Festiwal Ruchu</span><span>Program</span><span>Artyści</span><span>Dojazd</span><span>PL / EN</span></div><h1><span class="a">Miasto</span><span class="b">Tańczy</span><span class="c">Całą</span><span class="d">Noc do rana</span></h1><div class="f"><span><b>19 do 21 czerwca</b>Łódź, dawna przędzalnia</span><span><b>34 spektakle</b>na czterech scenach</span><span class="k">Kup karnet, 180 zł</span></div></div>
```

**Prompt:** Zaprojektuj hero wydarzenia [nazwa, data, miejsce], w którym nagłówek wypełnia 70% ekranu. Cztery wiersze fontu zmiennego Anybody 900, każdy o innej szerokości (oś wdth 150, 120, 90, 65). Wiersze ściskają się i rozciągają w pętli 6 s, z przesunięciem o 1 s każdy, tylko przez transform: scaleX. Dwa kolory tekstu na tle [hex]. Pierwsza klatka jest w pełni czytelna. Pod spodem ciemny pas z datą, miejscem i jednym CTA. prefers-reduced-motion zatrzymuje ruch.

**Źródła:** [Webflow, Web design trends 2026](https://webflow.com/blog/web-design-trends-2026) · [NN/g, Homepage design principles](https://nngroup.com/articles/homepage-design-principles/)

### Organiczny i naturalny (organic design, blob shapes)

Miękkie, nieregularne kształty, barwy ziemi i roślin, układ, który faluje zamiast stać w kratkę. Działa, bo krzywizny kojarzą się z ciałem, wodą i liściem, a więc z czymś bezpiecznym. Pasuje do jedzenia, ogrodów, kosmetyków i odpoczynku.

**Jak użyć:** Kształt wycinaj przez `border-radius` z ośmioma wartościami albo ścieżkę SVG. Niech obejmuje zdjęcie, a nie wisi obok jako ozdoba. Przejścia między sekcjami rób jedną dużą falą. Kolory pobierz ze zdjęcia produktu.

**Przykłady:** Marki kosmetyków naturalnych, palarnie, gospodarstwa, gabinety masażu.

**Uważaj:** Beż, szałwia i cienki szeryf to nowy szablon „naturalności”. Weź żywszy kolor z prawdziwego składnika. Plamy w tle bez treści to znak generatora, podobnie jak ta sama fala między wszystkimi sekcjami.

```demo fonts="Gabarito:wght@400;600;800"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f7b32b;color:#33200a;font:18px/1.45 Gabarito,sans-serif}svg{position:absolute;inset:0}.n{position:absolute;left:44px;right:44px;top:26px;display:flex;gap:28px;align-items:center}.n b{font-size:26px;font-weight:800;margin-right:auto}h1{position:absolute;left:44px;top:120px;width:470px;margin:0;font-size:68px;line-height:.95;letter-spacing:-.025em;font-weight:800}.l{position:absolute;left:44px;top:336px;width:350px;margin:0;font-size:19px}.k{position:absolute;left:44px;top:446px;background:#8c1c3a;color:#fff;font-weight:600;font-size:20px;padding:18px 30px;border-radius:40px 34px 42px 30px/34px 42px 30px 40px}.z{position:absolute;right:52px;bottom:38px;color:#fdf3dc;width:230px;text-align:right}</style>
<div class="r"><svg width="960" height="600" viewBox="0 0 960 600"><path fill="#2f5d3a" d="M960 0H700C560 40 610 150 540 230S430 380 520 470 470 580 430 600H960z"/><path fill="#417a48" d="M960 90C840 70 800 170 720 210S610 340 680 430 640 560 610 600H960z"/><g transform="translate(700 270)"><path d="M-130 20C-150-90-50-160 50-140S190-20 150 80 20 190-60 150-122 90-130 20z" fill="#fdf3dc"/><path d="M-96 18C-112-66-36-118 38-104S146-14 116 60 14 146-46 116-90 72-96 18z" fill="#b3224b"/><g fill="#7d1233"><path d="M-6-70c14 0 22 20 16 38-4 10-24 10-30 0-6-18 0-38 14-38zM62-40c12 8 8 30-6 40-10 6-26-6-24-18 4-18 18-30 30-22zM74 34c2 14-18 26-36 22-10-4-12-24-2-30 18-8 36-6 38 8zM10 84c-12 8-32-2-38-20-2-12 14-24 24-18 16 10 26 30 14 38zM-58 40c-14-2-20-24-12-40 6-10 26-6 28 6 4 18-2 36-16 34z"/></g><circle r="20" fill="#f7b32b"/><g fill="#fdf3dc"><circle cx="-8" cy="-40" r="4"/><circle cx="44" cy="-12" r="4"/><circle cx="40" cy="42" r="4"/><circle cx="-14" cy="56" r="4"/><circle cx="-54" cy="14" r="4"/></g></g><g fill="#6fae4e" stroke="#2f5d3a" stroke-width="4"><path d="M560 150c50-60 120-50 140-30-20 50-90 70-140 30z"/><path d="M850 420c60-20 100 20 100 60-50 10-100-10-100-60z"/></g><path d="M560 150q70-20 140-30M850 420q40 40 100 60" stroke="#2f5d3a" stroke-width="4" fill="none"/></svg><div class="n" style="color:#fff"><b style="color:#33200a">Kiszonka</b><span>Słoiki</span><span>Warsztaty</span><span>Dostawa</span></div><h1>Buraki kiszą się same. My tylko pilnujemy.</h1><p class="l">Żywe kiszonki z gospodarstwa pod Lublinem. Rozwozimy w chłodzie w każdy czwartek.</p><span class="k">Złóż paczkę na czwartek</span><div class="z">W tym tygodniu: burak, rzodkiew, cytryna</div></div>
```

**Prompt:** Zaprojektuj hero [produkt naturalny] z organicznymi kształtami. Kolory pobierz z produktu: [3 do 4 hexy, żywe, nie beżowe]. Ekran dzieli jedna duża, nieregularna fala w SVG, za nią druga o ton jaśniejsza. Zdjęcie lub ilustracja produktu wypełnia nieregularny kształt, z jasną obwódką 30 px. Gabarito 800, 68 px, po lewej. Przycisk z lekko nierównym border-radius. Tylko jedna fala na całej stronie, bez pustych plam w tle.

**Źródła:** Wiedza ogólna, bez sprawdzonego źródła.

### Ilustrowana scena (illustrated hero scene)

Pierwszy ekran jest obrazem miejsca: ulicą, wnętrzem, krajobrazem z postaciami i światłem. Tekst wchodzi w scenę, na przykład w niebo. Styl tworzy świat marki i zostaje w pamięci, bo nikt inny nie ma tej samej ilustracji.

**Jak użyć:** Zaplanuj w kompozycji puste miejsce na nagłówek. Zbuduj trzy do pięciu warstw głębi, dalsze jaśniejsze i bliższe barwie nieba. Ustal jedno światło i jedną porę dnia. Najdrobniejszy detal daj tam, gdzie jest produkt. Warstwy mogą się lekko rozsuwać przy przewijaniu.

**Przykłady:** Rootly umieszcza interfejs produktu na tle impresjonistycznego krajobrazu, co opisuje Webflow.

**Uważaj:** Zestaw płaskich ludzików z długimi rękami jest wszędzie. Zlec ilustrację albo prowadź generator jednym, stałym opisem stylu. Sprawdź, co zostaje z obrazu na telefonie w pionie, i przygotuj osobny kadr.

```demo fonts="Young Serif|Karla:wght@400;700"
<style>*{box-sizing:border-box}.r{width:960px;height:600px;overflow:hidden;position:relative;background:#20305c;color:#fdf0d5;font:18px/1.45 Karla,sans-serif}svg{position:absolute;inset:0}.n{position:absolute;left:44px;right:44px;top:24px;display:flex;gap:28px;align-items:center}.n b{font:400 25px "Young Serif";margin-right:auto}h1{position:absolute;left:0;right:0;top:92px;text-align:center;margin:0;font:400 58px/1.05 "Young Serif"}.l{position:absolute;left:0;right:0;top:226px;text-align:center;margin:0;font-size:19px}.k{position:absolute;left:386px;top:282px;background:#ffcf6b;color:#20305c;font-weight:700;padding:15px 26px;border-radius:6px}</style>
<div class="r"><svg width="960" height="600" viewBox="0 0 960 600"><defs><linearGradient id="il1" x2="0" y2="1"><stop stop-color="#1c2a55"/><stop offset=".55" stop-color="#4d5a94"/><stop offset=".8" stop-color="#d98a8a"/></linearGradient><linearGradient id="il2" x2="0" y2="1"><stop stop-color="#ffdf9a"/><stop offset="1" stop-color="#ffab4c"/></linearGradient></defs><path fill="url(#il1)" d="M0 0h960v600H0z"/><g fill="#fff"><circle cx="120" cy="120" r="2"/><circle cx="220" cy="210" r="2"/><circle cx="760" cy="90" r="2"/><circle cx="860" cy="190" r="3"/><circle cx="60" cy="260" r="2"/><circle cx="700" cy="240" r="2"/></g><circle cx="836" cy="128" r="30" fill="#fdf0d5"/><path fill="#8a7aa8" d="M0 400l120-90 90 60 120-80 130 90 120-70 140 90 110-60 130 70v200H0z"/><path fill="#fff" opacity=".7" d="M120 310l-34 26 30-4 14 12 18-14zM330 290l-32 22 28 0 12 10 22-10zM580 310l-26 16 26 0 20 8z"/><path fill="#554b80" d="M0 450l160-60 200 50 220-60 200 60 180-50v220H0z"/><path fill="#e9ecf7" d="M0 500q240-50 480-10t480-20v130H0z"/><path fill="#c9d0ea" d="M0 550q300-40 520 0t440-20v70H0z"/><path fill="#6b3b35" d="M560 380h230v130H560z"/><path fill="#542c2c" d="M700 380h90v130h-90z"/><path fill="#e9ecf7" d="M530 386l110-86h110l70 86-20 8-60-70H650l-104 74z"/><path fill="#8a4c40" d="M560 386l90-68h50v68z"/><path fill="url(#il2)" d="M584 408h44v44h-44zM722 408h44v44h-44zM654 416h36v94h-36z"/><path d="M606 408v44M584 430h44M744 408v44M722 430h44" stroke="#542c2c" stroke-width="4"/><path fill="#ffcf6b" opacity=".45" d="M654 510h36l46 70H610z"/><path fill="#542c2c" d="M746 300h22v44h-22z"/><path d="M757 292q-16-20 4-36t0-40" stroke="#c9d0ea" stroke-width="9" fill="none" stroke-linecap="round" opacity=".7"/><g fill="#26365f"><path d="M110 540l50-190 50 190zM40 560l38-140 38 140zM230 530l30-110 30 110zM850 540l44-170 44 170z"/></g><g fill="#e9ecf7"><path d="M160 350l-14 54 14-8 14 8zM78 420l-10 38 10-6 10 6zM260 420l-9 32 9-5 9 5zM894 370l-12 48 12-7 12 7z"/></g><g><path fill="#b3372f" d="M418 474q18-14 34 0l8 54h-50z"/><circle cx="435" cy="456" r="14" fill="#f0c3a0"/><path fill="#ffcf6b" d="M420 452q15-24 30 0z"/><path d="M452 484l34 22M396 540l96 0" stroke="#26365f" stroke-width="6" stroke-linecap="round"/><path d="M486 506v34" stroke="#26365f" stroke-width="3"/><circle cx="488" cy="500" r="8" fill="#ffdf9a"/></g></svg><div class="n"><b>Schronisko Pod Granią</b><span>Pokoje</span><span>Kuchnia</span><span>Szlaki</span></div><h1>Światło pali się,<br>dopóki ktoś idzie</h1><p class="l">32 miejsca, zupa do 22:00 i suszarnia, która działa.</p><span class="k">Zarezerwuj łóżko</span></div>
```

**Prompt:** Zaprojektuj hero [miejsce, marka], w którym cały ekran jest ilustracją: [opis sceny, pora dnia]. Zostaw spokojne niebo w górnych 45% na nagłówek i CTA. Pięć warstw głębi, dalsze jaśniejsze i cieplejsze. Jedno źródło światła: [okna, latarnia], jego kolor powtarza się tylko w CTA. Jedna mała postać, która mówi, o czym jest historia. Warstwy jako osobne SVG lub WebP. Przygotuj osobny kadr pionowy 390x844.

**Źródła:** [Webflow, Web design trends 2026](https://webflow.com/blog/web-design-trends-2026) · [Rootly](https://rootly.com/) (nieotwarte)

## Filmy i wykłady

- [It's time to talk about these UI trends](https://www.youtube.com/watch?v=TBOmUuG-9BY) | Juxtopposed | przegląd modnych stylów interfejsu
- [I Made YouTube Look Retro](https://www.youtube.com/watch?v=Qr6TY9g4nbo) | Hyperplexed | przebranie znanej strony w styl retro
- [I Made Reddit Look Retro](https://www.youtube.com/watch?v=mMEgcEqc46g) | Hyperplexed | drugi przykład tej samej zabawy
- [4 UI Design Hacks to KILL boring designs](https://www.youtube.com/watch?v=SfX43uIubj4) | Kole Jain | sposoby na mniej nudny interfejs
- [The Easy Way to Fix Boring UIs](https://www.youtube.com/watch?v=wcZ6jSlZqDc) | Sajid | poprawianie płaskich projektów
- [The 3 dashboard UI flaws that give away you've NEVER built one](https://www.youtube.com/watch?v=Ksx9C2-3yMo) | Kole Jain | błędy w panelach danych
- [Recreating GTA6's awesome scroll effect](https://www.youtube.com/watch?v=Fi1MvM7whzg) | Kevin Powell | efekt przewijania dla głośnych stron
- [5 Design Principles in Context: Stripe](https://www.youtube.com/watch?v=qooOXNmdCH4) | NNgroup | zasady projektowe na przykładzie Stripe

## Czytaj dalej

- [Web design trends 2026](https://webflow.com/blog/web-design-trends-2026) | Webflow | osiem trendów z adresami stron
- [Web design trends 2026](https://theplusaddons.com/blog/web-design-trends-2026/) | The Plus Addons | kiedy szkło, bento, glina i Y2K działają, a kiedy nie
- [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | VoltAgent | opisy wyglądu znanych marek gotowe do podania AI
