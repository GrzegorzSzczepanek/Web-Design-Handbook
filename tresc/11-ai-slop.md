# AI slop: jak go rozpoznać i naprawić

Tak wyglądają strony po jednym prompcie w stylu „zrób mi nowoczesną stronę”. Wszystkie przykłady oznaczone jako slop zrobiliśmy celowo źle, a firmy są wymyślone. Numery pokazują miejsca, po których to widać. Przełącz na „Po poprawce”, a zobaczysz tę samą treść zaprojektowaną od nowa. Przy większości objawów są też prawdziwe, publiczne szablony stron, na których widać tę samą cechę. Pokazujemy cechę, a nie oceniamy całego szablonu, i nie twierdzimy, że zrobiło go AI. Jeden taki ślad jeszcze nic nie znaczy, ale pięć naraz mówi każdemu, że nikt tu nie podjął decyzji.

To się da policzyć: w [badaniu 1590 stron z działu Show HN](https://www.adriankrebs.ch/blog/design-slop/) 22% miało cztery lub więcej takich cech, 32% dwie lub trzy, a 46% najwyżej jedną. Autor zastrzega, że 5 do 10% trafień może być błędnych.

## Cała strona po jednym prompcie
Przewiń obie wersje w ramce. Firma i oferta są te same.

### Strona z promptu „zrób mi nowoczesną stronę” (one-prompt landing page)

Klasyczny wynik: gradient, plakietka z iskierką, trzy karty, wielkie liczby, opinie znikąd i cennik z wyróżnioną środkową kolumną. Każdy element osobno jest poprawny. Razem mogłyby należeć do dowolnej firmy na świecie, a z tej strony nie dowiesz się nawet, na jakiej rzece jest spływ.

```slop fonts="Inter:wght@400;500;600;700;800"
<style>.r{width:960px;height:600px;overflow-y:auto;position:relative;background:#fff;font:16px/1.55 Inter,sans-serif;color:#1e1b4b;text-align:center}.n{display:flex;justify-content:space-between;align-items:center;padding:18px 44px;text-align:left}.n b{font-size:21px;background:linear-gradient(90deg,#7c3aed,#3b82f6);-webkit-background-clip:text;color:transparent}.n span{margin-left:24px;color:#6b7280;font-size:15px}.b{display:inline-block;background:linear-gradient(90deg,#7c3aed,#3b82f6);color:#fff;border-radius:14px;padding:13px 26px;font-weight:600;box-shadow:0 12px 30px #7c3aed55}.b.w{background:#fff;color:#7c3aed;box-shadow:0 4px 18px #0001}.h{position:relative;padding:44px 90px 60px;background:radial-gradient(circle at 15% 20%,#c4b5fd88,transparent 40%),radial-gradient(circle at 85% 60%,#93c5fd99,transparent 42%),#faf5ff}.p{display:inline-block;border:1px solid #ddd6fe;background:#fff;color:#7c3aed;border-radius:99px;padding:6px 16px;font-size:14px;font-weight:600}h1{font-size:54px;line-height:1.1;letter-spacing:-.03em;margin:20px 0 16px;font-weight:800}h1 i{font-style:normal;background:linear-gradient(90deg,#7c3aed,#ec4899,#3b82f6);-webkit-background-clip:text;color:transparent}.h p{color:#6b7280;font-size:18px;margin:0 auto 26px;max-width:600px}.s{position:relative;padding:64px 44px}.e{color:#7c3aed;font-weight:700;letter-spacing:.14em;font-size:13px}h2{font-size:36px;letter-spacing:-.02em;margin:8px 0 8px;font-weight:800}.s>p{color:#6b7280;margin:0 0 32px}.g{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}.k{position:relative;background:#fff;border-radius:22px;padding:28px 24px;box-shadow:0 14px 40px #7c3aed1f}.k u{display:grid;place-items:center;text-decoration:none;width:56px;height:56px;border-radius:16px;background:linear-gradient(135deg,#ede9fe,#dbeafe);font-size:26px;margin:0 auto 14px}.k b{display:block;font-size:19px;margin-bottom:6px}.k p{color:#6b7280;margin:0;font-size:15px}.l{position:relative;display:grid;grid-template-columns:repeat(4,1fr);padding:44px;background:linear-gradient(90deg,#7c3aed,#3b82f6);color:#fff}.l b{display:block;font-size:44px;font-weight:800}.c .k:nth-child(2){transform:scale(1.05);outline:3px solid #7c3aed}.f{background:#0f0a2a;color:#a5a1c9;padding:30px;font-size:14px}</style>
<div class="r"><div class="n"><b>KajakPro</b><div><span>Oferta</span><span>O nas</span><span>Cennik</span><span>Kontakt</span></div></div>
<div class="h"><i class="z" style="left:30px;top:16px">1</i><span class="p">✨ Nowy wymiar przygody</span><i class="z" style="left:590px;top:44px">2</i><h1>Odkryj <i>niezapomniane</i><br>chwile na wodzie</h1><p>Kompleksowa organizacja spływów dopasowanych do Twoich potrzeb. Postaw na jakość i poczuj różnicę.</p><i class="z" style="left:795px;top:120px">3</i><span class="b">Rozpocznij teraz</span> &nbsp; <span class="b w">Dowiedz się więcej</span><i class="z" style="left:225px;top:352px">4</i></div>
<div class="s"><span class="e">DLACZEGO MY</span><h2>Wszystko, czego potrzebujesz</h2><p>Poznaj zalety, które nas wyróżniają</p><i class="z" style="left:16px;top:200px">5</i><div class="g"><div class="k"><u>🚀</u><b>Szybko i wygodnie</b><p>Rezerwacja w kilka sekund, bez zbędnych formalności.</p></div><div class="k"><u>🛡️</u><b>Pełne bezpieczeństwo</b><p>Twoje bezpieczeństwo jest dla nas priorytetem.</p></div><div class="k"><u>💎</u><b>Najwyższa jakość</b><p>Sprzęt klasy premium dla wymagających.</p></div></div></div>
<div class="l"><i class="z" style="left:16px;top:12px">6</i><div><b>10k+</b>zadowolonych klientów</div><div><b>99%</b>poleceń</div><div><b>24/7</b>wsparcie</div><div><b>4.9★</b>średnia ocen</div></div>
<div class="s"><span class="e">OPINIE</span><h2>Zaufali nam</h2><p>Zobacz, co mówią nasi klienci</p><i class="z" style="left:16px;top:200px">7</i><div class="g"><div class="k"><b>★★★★★</b><p>„Niesamowite doświadczenie! Polecam każdemu.”<br><br>Anna K.</p></div><div class="k"><b>★★★★★</b><p>„Profesjonalizm na najwyższym poziomie.”<br><br>Marek W.</p></div><div class="k"><b>★★★★★</b><p>„Na pewno wrócimy. Coś wspaniałego!”<br><br>Kasia i Tomek</p></div></div></div>
<div class="s c" style="background:#faf5ff"><span class="e">CENNIK</span><h2>Wybierz plan dla siebie</h2><p>Elastyczne pakiety na każdą kieszeń</p><i class="z" style="left:16px;top:200px">8</i><div class="g"><div class="k"><b>Basic</b><p>✓ Kajak<br>✓ Wiosło<br>✓ Kamizelka</p></div><div class="k"><b>Pro · Najpopularniejszy</b><p>✓ Wszystko z Basic<br>✓ Transport<br>✓ Wsparcie premium</p></div><div class="k"><b>Premium</b><p>✓ Wszystko z Pro<br>✓ Opiekun<br>✓ Niespodzianka</p></div></div></div>
<div class="l" style="display:block"><h2>Gotowy na przygodę?</h2><p style="margin:0 0 20px">Dołącz do tysięcy zadowolonych klientów już dziś.</p><span class="b w">Zacznij już teraz</span></div><div class="f">© 2026 KajakPro. Wszelkie prawa zastrzeżone.</div></div>
```

```demo fonts="Familjen Grotesk:wght@400;500;700|Young Serif"
<style>.r{width:960px;height:600px;overflow-y:auto;position:relative;background:#dfe9e2;font:17px/1.5 "Familjen Grotesk",sans-serif;color:#12302b}.t{display:flex;justify-content:space-between;align-items:baseline;padding:20px 44px}.t b{font:22px "Young Serif"}.t a{color:inherit;font-weight:700}.h{position:relative;height:528px;overflow:hidden}.h svg{position:absolute;inset:0}h1{position:absolute;left:44px;top:26px;margin:0;font:400 60px/1 "Young Serif";width:560px;letter-spacing:-.01em}.h p{position:absolute;left:44px;top:284px;width:440px;margin:0;font-size:19px}.b{display:inline-block;background:#e2452d;color:#fff;padding:14px 22px;font-weight:700;font-size:18px}.h .b{position:absolute;left:44px;top:400px}.h small{position:absolute;left:44px;top:468px;font-size:16px}.m{position:absolute;font-size:16px;line-height:1.25}.m b{display:block;font-size:19px}.d{background:#12302b;color:#dfe9e2;padding:56px 44px;display:grid;grid-template-columns:300px 1fr;gap:44px}h2{font:400 38px/1.1 "Young Serif";margin:0}table{border-collapse:collapse;width:100%;font-size:18px}td{padding:15px 0;border-bottom:1px solid #3c5c55}td:last-child{text-align:right;font-weight:700;font-variant-numeric:tabular-nums}.j{padding:60px 44px;display:grid;grid-template-columns:1fr 1fr;gap:50px;background:#f3f0e4}.j ul{margin:0;padding:0;list-style:none}.j li{padding:9px 0;border-bottom:1px solid #c9c6b4}.o{background:#e2452d;color:#fff;padding:50px 44px;display:flex;justify-content:space-between;align-items:center}.o b{font:400 40px/1.05 "Young Serif"}.o span{font-size:26px;font-weight:700}</style>
<div class="r"><div class="t"><b>Kajaki Borsk</b><span>Trasy &nbsp; Dojazd &nbsp; <a>600 000 120</a></span></div>
<div class="h"><svg viewBox="0 0 960 528" fill="none"><path d="M690-20C640 60 880 90 800 170S560 220 640 310s230 40 210 130-20 80-10 160" stroke="#7fb3c4" stroke-width="54" stroke-linecap="round"/><path d="M690-20C640 60 880 90 800 170S560 220 640 310s230 40 210 130-20 80-10 160" stroke="#fff" stroke-width="2.5" stroke-dasharray="2 12" stroke-linecap="round"/><circle cx="722" cy="48" r="10" fill="#12302b"/><circle cx="628" cy="252" r="10" fill="#e2452d"/><circle cx="842" cy="404" r="10" fill="#12302b"/></svg><h1>Osiemnaście kilometrów Wdą, bez przenosek</h1><p>Zawozimy Cię do Borska, a kajak odbieramy pod samochodem. Płyniesz od czterech do sześciu godzin.</p><span class="b">Sprawdź wolne kajaki</span><small>Dwójka 90 zł za dzień, z transportem</small><div class="m" style="left:756px;top:18px"><b>Start, 9:30</b>Borsk, pomost</div><div class="m" style="left:726px;top:256px"><b>Km 9, obiad</b>polana z wiatą</div><div class="m" style="left:640px;top:420px"><b>Meta, do 17:00</b>parking przy moście</div></div>
<div class="d"><h2>Trzy trasy, jeden cennik</h2><table><tr><td>Borsk do Czarnej Wody</td><td>18 km</td><td>90 zł</td></tr><tr><td>Czarna Woda do Zimnych Zdrojów, z dziećmi</td><td>7 km</td><td>60 zł</td></tr><tr><td>Dwa dni z noclegiem na polu</td><td>34 km</td><td>170 zł</td></tr></table></div>
<div class="j"><div><h2>Co zabrać</h2><p>Kamizelki, wiosła i worek na telefon dostajesz od nas. Reszta zmieści się w plecaku.</p></div><ul><li>Buty, które mogą zmoknąć</li><li>Bluza na wiatr i ubranie na zmianę</li><li>Dwa litry wody na osobę</li><li>Gotówka: na trasie nie ma zasięgu</li></ul></div>
<div class="o"><b>W lipcu soboty<br>kończą się w maju</b><span>600 000 120</span></div></div>
```

**Po czym poznać:**

1. Fioletowo-niebieska mgła w tle. Nie ma nic wspólnego z rzeką.
2. Plakietka z iskierką nad nagłówkiem. Niczego nie mówi.
3. Najważniejsze słowo w gradiencie i zdanie bez faktów.
4. Dwa przyciski o tej samej wadze i nic o tym, co się po nich stanie.
5. Trzy karty z emoji. Podmień logo na bank i dalej pasują.
6. Cztery wielkie liczby bez źródła.
7. Opinie bez nazwiska, daty i szczegółu.
8. Trzy plany, choć wypożyczalnia kajaków nie ma planów. Ceny też nie ma.

**Jak naprawić:** Zacznij od faktów, które zna tylko ta firma: rzeka, kilometry, godziny, cena, co się dzieje z samochodem. Potem weź układ z tematu. Tu trasa jest kształtem całego pierwszego ekranu, a cennik zwykłą tabelą.

**Sprawdź:** Czy po zamianie logo ta strona pasowałaby do zupełnie innej firmy?

**Uważaj:** Samo „zrób to mniej generycznie” daje następny szablon, zwykle kremowe tło z szeryfem. Podaj fakty i zakazy razem z zamiennikami.

**Prompt:** Ta strona wygląda jak szablon z AI: [wklej zrzut]. Najpierw wypisz elementy, które pasowałyby do dowolnej firmy. Potem zadaj mi do ośmiu pytań o fakty, które zna tylko moja firma: miejsce, liczby, ceny, godziny, przebieg usługi. Na podstawie odpowiedzi zaproponuj układ, który wynika z tematu, i dopiero wtedy przebuduj stronę. Bez gradientów, plakietek nad nagłówkiem, trzech kart z ikonami, zmyślonych liczb i opinii. Brakujące dane oznacz [UZUPEŁNIJ].

**Źródła:** [Prompting for frontend aesthetics](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics) · [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

## Objawy na stronie
Każdy objaw osobno, żeby łatwo było znaleźć go u siebie.

### Fioletowy gradient w hero (purple gradient hero)

Najbardziej znany ślad. Modele widziały tysiące stron z takim gradientem, więc wybierają go, gdy nie podasz koloru. Wyśrodkowany tekst i rozmyte plamy zwykle przychodzą razem z nim.

```slop fonts="Inter:wght@400;500;600;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;font:17px/1.5 Inter,sans-serif;color:#fff;text-align:center;background:linear-gradient(135deg,#667eea,#764ba2 55%,#a855f7)}.o{position:absolute;border-radius:50%;filter:blur(50px)}.n{position:relative;display:flex;justify-content:space-between;padding:22px 44px;font-weight:600;font-size:16px}.p{position:relative;display:inline-block;margin-top:44px;border:1px solid #ffffff55;background:#ffffff22;border-radius:99px;padding:7px 18px;font-size:15px}h1{position:relative;font-size:58px;line-height:1.08;font-weight:800;letter-spacing:-.03em;margin:20px 60px 16px}h1 i{font-style:normal;background:linear-gradient(90deg,#fde68a,#f9a8d4,#a5f3fc);-webkit-background-clip:text;color:transparent}p{position:relative;font-size:19px;color:#ffffffc9;max-width:620px;margin:0 auto 30px}.b{position:relative;display:inline-block;border-radius:14px;padding:15px 28px;font-weight:600;background:#fff;color:#6d28d9;margin:0 7px;box-shadow:0 16px 40px #0003}.b.q{background:#ffffff22;color:#fff;border:1px solid #ffffff66}</style>
<div class="r"><div class="o" style="width:360px;height:360px;background:#f472b6aa;left:-90px;top:290px"></div><div class="o" style="width:380px;height:380px;background:#38bdf8aa;right:-110px;top:-60px"></div><div class="n"><span>◆ BikeFlow</span><span>Funkcje &nbsp;&nbsp; Cennik &nbsp;&nbsp; Kontakt</span></div><span class="p">✨ Wspierane przez AI</span><h1>Zrewolucjonizuj swój biznes dzięki <i>inteligentnym rozwiązaniom</i></h1><p>Nowoczesna platforma, która usprawnia procesy i pozwala skupić się na tym, co najważniejsze.</p><span class="b">Zacznij za darmo</span><span class="b q">Zobacz demo</span><i class="z" style="left:36px;top:330px">1</i><i class="z" style="left:338px;top:122px">2</i><i class="z" style="left:842px;top:262px">3</i><i class="z" style="left:712px;top:466px">4</i></div>
```

```demo fonts="Barlow Semi Condensed:wght@500;600;700|Barlow:wght@400;500;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f4f5f1;font:17px/1.45 Barlow,sans-serif;color:#17202a}.n{display:flex;justify-content:space-between;padding:20px 40px;font-weight:600}.n b{font:700 24px "Barlow Semi Condensed"}h1{font:700 64px/.98 "Barlow Semi Condensed";letter-spacing:-.01em;margin:44px 0 20px 40px;width:410px}.r>p{margin:0 0 26px 40px;width:370px;font-size:19px}.b{margin-left:40px;display:inline-block;background:#17202a;color:#fff;font-weight:600;padding:14px 22px;font-size:18px}.a{position:absolute;left:500px;right:0;top:78px;bottom:0;background:#ffcf33;padding:28px 0 0 30px}.w{background:#fff;height:100%;padding:22px 26px}.w h3{font:600 24px "Barlow Semi Condensed";margin:0 0 10px;display:flex;justify-content:space-between}.k{display:grid;grid-template-columns:62px 1fr auto;gap:12px;padding:13px 0;border-top:1px solid #d5d8d0;align-items:center}.k small{display:block;color:#59636b;font-size:15px}.s{font-weight:600;font-size:15px;padding:4px 10px;background:#e8ebe4}.s.g{background:#1c7c4a;color:#fff}.s.c{background:#17202a;color:#fff}</style>
<div class="r"><div class="n"><b>Szprycha</b></div><h1>Klient sam widzi, że rower jest gotowy</h1><p>Zmieniasz stan naprawy w warsztacie, a właściciel roweru dostaje SMS. Telefon przestaje dzwonić.</p><span class="b">Wypróbuj na 5 rowerach</span><div class="a"><div class="w"><h3>Dzisiaj w warsztacie <span>6 rowerów</span></h3><div class="k"><b>8:10</b><div>Trek, wymiana kasety<small>pan Olek, SMS o 11:42</small></div><span class="s g">Do odbioru</span></div><div class="k"><b>8:45</b><div>Kross dziecięcy, hamulec<small>pani Ewa, SMS o 12:05</small></div><span class="s g">Do odbioru</span></div><div class="k"><b>9:20</b><div>Gazelle, centrowanie koła<small>na stojaku nr 2</small></div><span class="s c">W naprawie</span></div><div class="k"><b>10:00</b><div>Romet, pełny przegląd<small>czeka na łańcuch, jutro</small></div><span class="s">Czeka</span></div><div class="k"><b>11:15</b><div>Cube, regulacja przerzutek<small>przyjęty przez Kubę</small></div><span class="s">Czeka</span></div></div></div></div>
```

**Po czym poznać:**

1. Gradient od niebieskiego do fioletu i rozmyte plamy w rogach.
2. Plakietka „wspierane przez AI”, która nie mówi, co AI tu robi.
3. Drugi gradient, tym razem w tekście.
4. Dwa przyciski, z których żaden nie jest ważniejszy.

**Jak naprawić:** Jeden pełny kolor wzięty z tematu, tu żółty jak kreda i taśma w warsztacie. Zamiast ozdoby pokaż ekran produktu z prawdziwymi danymi. Tekst do lewej, jeden przycisk.

**Sprawdź:** Czy w tle jest gradient, którego nie umiesz uzasadnić?

**Uważaj:** Zamiana fioletu na turkus nic nie daje. Problemem jest gradient zamiast treści, a nie odcień.

**Prompt:** Usuń z hero gradient, rozmyte plamy, plakietkę i gradientowy tekst. Tło w jednym pełnym kolorze [kolor i skąd się wziął]. Tekst do lewej, nagłówek mówi, co się zmieni u klienta. Po prawej pokaż [ekran produktu, zdjęcie lub tabelę] z wiarygodnymi danymi. Zostaw jeden przycisk z nazwą konkretnego kroku.

**Źródła:** [Why Your AI Keeps Building the Same Purple Gradient Website](https://prg.sh/ramblings/Why-Your-AI-Keeps-Building-the-Same-Purple-Gradient-Website) · [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Trzy karty z emoji (three feature cards)

Sekcja „Dlaczego my” z trzema równymi kartami. Pojawia się, bo trzy kolumny zawsze się zgadzają, nawet gdy nie ma nic do powiedzenia.

```slop fonts="Poppins:wght@400;500;600;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f8fafc;font:16px/1.6 Poppins,sans-serif;color:#0f172a;text-align:center;padding:52px 44px}.e{color:#6366f1;font-weight:600;letter-spacing:.14em;font-size:14px}h2{font-size:40px;font-weight:700;margin:6px 0;letter-spacing:-.02em}.r>p{color:#64748b;margin:0 0 40px}.g{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}.k{background:#fff;border-radius:24px;padding:34px 26px;box-shadow:0 16px 44px #6366f11f}.k u{text-decoration:none;display:grid;place-items:center;width:68px;height:68px;border-radius:50%;margin:0 auto 18px;font-size:30px;background:linear-gradient(135deg,#e0e7ff,#fae8ff)}.k b{display:block;font-size:20px;font-weight:600;margin-bottom:8px}.k p{margin:0;color:#64748b}.k a{display:block;color:#6366f1;font-weight:500;margin-top:14px}</style>
<div class="r"><span class="e">DLACZEGO MY</span><h2>Poznaj nasze zalety</h2><p>Oferujemy kompleksowe usługi na najwyższym poziomie</p><div class="g"><div class="k"><u>🎨</u><b>Kreatywność</b><p>Tworzymy unikalne rozwiązania dopasowane do Ciebie.</p><a>Dowiedz się więcej →</a></div><div class="k"><u>⚡</u><b>Szybkość</b><p>Realizujemy zlecenia sprawnie i terminowo.</p><a>Dowiedz się więcej →</a></div><div class="k"><u>💎</u><b>Jakość</b><p>Stawiamy na materiały najwyższej klasy.</p><a>Dowiedz się więcej →</a></div></div><i class="z" style="left:376px;top:44px">1</i><i class="z" style="left:96px;top:236px">2</i><i class="z" style="left:330px;top:390px">3</i><i class="z" style="left:620px;top:474px">4</i></div>
```

```demo fonts="Bitter:wght@500;700|Work Sans:wght@400;500;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#22392f;color:#f3eddc;font:18px/1.45 "Work Sans",sans-serif;padding:30px 48px}h2{font:700 44px/1.05 Bitter,serif;margin:0 0 8px;width:560px}.r>p{margin:0 0 18px;color:#c9d2bf;width:500px}.w{display:grid;grid-template-columns:96px 1fr 150px 130px;gap:22px;align-items:center;border-top:1px solid #54695c;padding:15px 0}.w b{font:700 22px Bitter,serif;display:block}.w small{font-size:16px;color:#c9d2bf}.w span:last-child{text-align:right;font-weight:600;font-size:20px}.w i{display:block;box-sizing:border-box;width:92px;height:74px}</style>
<div class="r"><h2>Oprawiamy to, co przyniesiesz</h2><p>Cena za format 30 na 40 cm, ze szkłem i zawieszką.</p><div class="w"><i style="border:9px solid #d8a24a;background:#8fb0a0"></i><div><b>Dyplom albo plakat</b><small>rama 2 cm, zwykłe szkło</small></div><span>2 dni</span><span>85 zł</span></div><div class="w"><i style="border:13px solid #6b2f22;outline:0;background:#f3eddc;box-shadow:inset 0 0 0 9px #fff,inset 0 0 0 40px #b9805e"></i><div><b>Zdjęcie rodzinne</b><small>passe-partout, szkło bez odblasków</small></div><span>4 dni</span><span>140 zł</span></div><div class="w"><i style="border:6px solid #111;background:#c74f36"></i><div><b>Haft lub koszulka</b><small>głęboka rama, naciągamy ręcznie</small></div><span>tydzień</span><span>210 zł</span></div><div class="w"><i style="border:16px double #d8a24a;background:#3d5a80"></i><div><b>Stary obraz</b><small>oglądamy go razem i dopiero wyceniamy</small></div><span>po oględzinach</span><span>od 300 zł</span></div></div>
```

**Po czym poznać:**

1. Napis wersalikami i nagłówek mówią to samo i nic więcej.
2. Emoji w kółku zamiast obrazu tego, co firma robi.
3. Jednowyrazowe zalety, których nikt by nie zaprzeczył.
4. Trzy razy „Dowiedz się więcej”, choć nie ma czego.

**Jak naprawić:** Napisz listę tego, co klient naprawdę kupuje, z czasem i ceną. Jeśli usług jest cztery, zrób cztery wiersze, a nie trzy karty. Obrazek ma pokazywać różnicę między pozycjami, tu grubość ramy.

**Sprawdź:** Czy masz sekcję z trzema kartami, w których jest ikona, jedno słowo i zdanie?

**Uważaj:** Karty mają sens, gdy ktoś porównuje podobne rzeczy ze zdjęciem i ceną.

**Prompt:** Zamień sekcję z trzema kartami na listę usług: nazwa, co wchodzi w skład, czas i cena. Dane: [wklej]. Każdy wiersz ma mały obraz, który pokazuje różnicę między pozycjami. Usuń emoji, ikony w kółkach, napis nad nagłówkiem i linki „Dowiedz się więcej”.

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Krem, szeryf i terakota (beige editorial default)

Nowsza odmiana slopu. Gdy zabronisz fioletu, model często ucieka w kremowe tło, elegancki szeryf z kursywą i przycisk w kolorze cegły. Wygląda drożej, ale jest tak samo przypadkowa.

```slop fonts="Playfair Display:ital,wght@0,400;0,500;1,400|Inter:wght@400;500"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f5efe4;color:#2b2420;font:17px/1.6 Inter,sans-serif}.n{display:flex;justify-content:space-between;padding:24px 52px;border-bottom:1px solid #ddd2c0;font-size:15px}.n b{font:500 23px "Playfair Display"}.e{letter-spacing:.2em;font-size:13px;color:#b5573a;margin:62px 0 0 52px}h1{font:400 68px/1.05 "Playfair Display";letter-spacing:-.02em;margin:16px 0 20px 52px;width:660px}h1 i{color:#b5573a}.r>p{margin:0 0 28px 52px;width:480px;color:#6d6156}.b{margin-left:52px;display:inline-block;background:#b5573a;color:#fff;border-radius:99px;padding:13px 28px}.l{margin-left:22px;border-bottom:1px solid}.o{position:absolute;right:52px;top:170px;width:200px;height:270px;border-radius:100px 100px 0 0;background:linear-gradient(#e4c9b0,#c98f6f)}.q{position:absolute;left:52px;right:52px;bottom:0;border-top:1px solid #ddd2c0;display:grid;grid-template-columns:repeat(3,1fr);padding:18px 0 22px;font-size:15px;color:#6d6156}</style>
<div class="r"><div class="n"><b>Saldo &amp; Wspólnicy</b><span>Filozofia &nbsp;&nbsp;&nbsp; Usługi &nbsp;&nbsp;&nbsp; Kontakt</span></div><div class="e">BIURO RACHUNKOWE · OD 2009</div><h1>Spokój w <i>liczbach</i>, harmonia w biznesie.</h1><p>Wierzymy, że księgowość to coś więcej niż cyfry. To relacja oparta na zaufaniu i uważności.</p><span class="b">Umów rozmowę</span><span class="l">Nasza filozofia →</span><div class="o"></div><div class="q"><span>01 &nbsp; Uważność</span><span>02 &nbsp; Precyzja</span><span>03 &nbsp; Partnerstwo</span></div><i class="z" style="left:14px;top:80px">1</i><i class="z" style="left:620px;top:196px">2</i><i class="z" style="left:845px;top:186px">3</i><i class="z" style="left:14px;top:536px">4</i></div>
```

```demo fonts="IBM Plex Sans:wght@400;500;600;700|IBM Plex Sans Condensed:wght@600;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#cfe3d6;color:#10261c;font:17px/1.4 "IBM Plex Sans",sans-serif;padding:22px 40px}.n{display:flex;justify-content:space-between;font-weight:600}.n b{font:700 23px "IBM Plex Sans Condensed"}h1{font:700 52px/1.02 "IBM Plex Sans Condensed";margin:34px 0 12px;width:600px;letter-spacing:-.01em}.r>p{margin:0 0 20px;width:520px;font-size:18px}.f{position:absolute;left:40px;right:40px;bottom:0;background:#fff;border:2px solid #10261c;border-bottom:0;display:grid;grid-template-columns:120px 1fr 240px 130px}.f>*{padding:12px 14px;border-bottom:1px solid #7fa38f;border-right:1px solid #7fa38f}.f>:nth-child(4n){border-right:0}.f .g{background:#e6f1ea;font-size:15px;font-weight:600;padding:7px 14px}.f b{font:700 26px "IBM Plex Sans Condensed"}.c{background:#c22f2f;color:#fff}.b{position:absolute;right:40px;top:190px;background:#10261c;color:#fff;padding:14px 20px;font-weight:600;font-size:18px}</style>
<div class="r"><div class="n"><b>Biuro rachunkowe Saldo</b><span>Lublin, ul. Lipowa 8 &nbsp; 600 000 310</span></div><h1>Do 20. dnia miesiąca masz to z głowy</h1><p>Przysyłasz faktury zdjęciem z telefonu. My liczymy, wysyłamy deklaracje i piszemy, ile przelać.</p><span class="b">Policz, ile zapłacisz</span><div class="f"><span class="g">Termin</span><span class="g">Co robimy</span><span class="g">Czego potrzebujemy</span><span class="g">Kto pilnuje</span><b>do 5.</b><span>Przypominamy o brakujących fakturach</span><span>zdjęć lub plików PDF</span><span>Marta</span><b>do 15.</b><span>Liczymy podatek i składki</span><span>nic</span><span>Marta</span><b class="c">20.</b><span>Składki i zaliczka na podatek dochodowy</span><span>Twojego przelewu</span><span>Ty, dostajesz SMS</span><b>25.</b><span>Wysyłamy plik JPK z rozliczeniem VAT</span><span>nic</span><span>Paweł</span></div></div>
```

**Po czym poznać:**

1. Kremowe tło, cienkie linie i mały rozstrzelony napis.
2. Jedno słowo kursywą w kolorze cegły.
3. Łuk z gradientem, który nic nie przedstawia.
4. Numery 01, 02, 03 przy rzeczach, które nie mają kolejności.

**Jak naprawić:** Zapytaj, jak wygląda świat tej firmy. Księgowość to formularze, terminy i tabele, więc strona może być zieloną drukowaną rubryką. Nastrój bierze się z tematu, a nie z mody na spokój.

**Sprawdź:** Czy tło jest kremowe, a nagłówek ma jedno słowo kursywą?

**Uważaj:** Szeryf i ciepłe tło same nie są błędem. Pasują do wydawnictwa, piekarni albo hotelu, jeśli ktoś je wybrał z powodem.

**Prompt:** Ta strona ma domyślny styl „krem, szeryf i terakota”. Odrzuć go. Wypisz dziesięć przedmiotów, dokumentów i kolorów z codziennej pracy [branża], wybierz dwa i zbuduj z nich kierunek: paleta, krój i jeden powtarzalny element układu. Zamień zdania o filozofii na to, co firma robi i do kiedy.

**Źródła:** [Prompting for frontend aesthetics](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics) · [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Czerń z neonem i poświatą (dark neon glow)

Prawie czarne tło, siatka w tle, turkus z fioletem i świecące ramki. Model wybiera to przy słowach „nowoczesne”, „technologiczne” i „premium”.

```slop fonts="Space Grotesk:wght@400;500;700|Space Mono:wght@400"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#07070d;color:#fff;font:17px/1.5 "Space Grotesk",sans-serif;text-align:center}.g{position:absolute;inset:0;background:linear-gradient(#ffffff0d 1px,transparent 1px) 0 0/40px 40px,linear-gradient(90deg,#ffffff0d 1px,transparent 1px) 0 0/40px 40px;mask:radial-gradient(circle at 50% 35%,#000,transparent 70%)}.o{position:absolute;left:250px;top:-160px;width:460px;height:420px;background:radial-gradient(#22d3ee88,#a855f766 45%,transparent 70%);filter:blur(30px)}.t{position:relative;font:15px "Space Mono";color:#22d3ee;padding-top:70px}h1{position:relative;font-size:62px;line-height:1.04;font-weight:700;letter-spacing:-.03em;margin:14px 90px;text-shadow:0 0 44px #22d3ee99}p{position:relative;color:#8b8ba3;margin:0 auto 26px;width:560px}.b{position:relative;display:inline-block;border-radius:10px;padding:14px 28px;font-weight:700;color:#07070d;background:#22d3ee;box-shadow:0 0 36px #22d3eeaa}.k{position:absolute;left:52px;right:52px;bottom:34px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px;text-align:left}.k div{border:1px solid #a855f766;border-radius:14px;padding:16px 18px;background:#ffffff08;box-shadow:0 0 26px #a855f733;color:#8b8ba3;font-size:15px}.k b{display:block;color:#fff;font-size:18px}</style>
<div class="r"><div class="g"></div><div class="o"></div><div class="t">// next_level_diving</div><h1>Przyszłość nurkowania zaczyna się tutaj</h1><p>Wejdź na wyższy poziom dzięki innowacyjnemu podejściu do szkolenia.</p><span class="b">Dołącz teraz</span><div class="k"><div><b>Nowoczesny program</b>Zaprojektowany z myślą o przyszłości</div><div><b>Eksperci</b>Najlepsi w swojej dziedzinie</div><div><b>Społeczność</b>Dołącz do grona pasjonatów</div></div><i class="z" style="left:640px;top:24px">1</i><i class="z" style="left:326px;top:62px">2</i><i class="z" style="left:820px;top:130px">3</i><i class="z" style="left:30px;top:458px">4</i></div>
```

```demo fonts="Archivo:wdth,wght@75,600;75,800;100,400;100,600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:linear-gradient(#bfe3e0 0 118px,#4fa3a8 118px 258px,#1f6f7c 258px 408px,#0c3f4e 408px);font:17px/1.4 Archivo,sans-serif;color:#fff}.n{position:absolute;left:40px;right:40px;top:20px;display:flex;justify-content:space-between;color:#0c3f4e;font-weight:600}.n b{font-size:22px;font-stretch:75%;font-weight:800}h1{position:absolute;left:40px;top:132px;margin:0;width:400px;font-weight:800;font-stretch:75%;font-size:66px;line-height:.95}.i{position:absolute;left:40px;top:430px;width:360px;margin:0;font-size:18px}.b{position:absolute;left:40px;top:520px;background:#ffd23f;color:#0c3f4e;font-weight:600;padding:12px 20px;font-size:18px}.l{position:absolute;left:530px;top:0;bottom:0;border-left:3px solid #fff}.m{position:absolute;left:530px;width:400px;display:grid;grid-template-columns:92px 1fr;gap:10px;align-items:start}.m:before{content:"";position:absolute;left:-8px;top:12px;width:13px;height:13px;background:#ffd23f}.m b{font-size:38px;line-height:1;font-weight:800;font-stretch:75%;padding-left:20px}.m strong{display:block;font-size:20px}.m span{font-size:16px}</style>
<div class="r"><div class="n"><b>Szkoła nurkowania Toń</b><span>600 000 455</span></div><h1>W cztery weekendy zejdziesz na 18 metrów</h1><p class="i">Najpierw basen, potem jezioro. Płacisz za weekend, więc możesz przerwać w dowolnej chwili.</p><span class="b">Zapisz się na basen, 190 zł</span><div class="l"></div><div class="m" style="top:66px;color:#0c3f4e"><b>0 m</b><div><strong>Sala, piątek</strong><span>Znaki, sprzęt, badanie lekarskie</span></div></div><div class="m" style="top:162px"><b>3 m</b><div><strong>Basen, weekend 1 i 2</strong><span>Oddychanie, zalana maska, pływalność</span></div></div><div class="m" style="top:302px"><b>10 m</b><div><strong>Jezioro, weekend 3</strong><span>Dwóch kursantów na instruktora</span></div></div><div class="m" style="top:462px"><b>18 m</b><div><strong>Jezioro, weekend 4</strong><span>Dwa zejścia i egzamin, certyfikat tego samego dnia</span></div></div></div>
```

**Po czym poznać:**

1. Świecąca plama i siatka, które udają technologię.
2. Napis jak z terminala, choć to szkoła nurkowania.
3. Poświata pod tekstem i przyciskiem.
4. Szklane karty ze świecącą ramką, a w środku ogólniki.

**Jak naprawić:** Weź kolor i układ z tematu. Tu tło ciemnieje z głębokością, a program kursu jest skalą głębokościomierza. Ciemne tło ma więc powód.

**Sprawdź:** Czy coś na stronie świeci, choć nie jest lampą ani ekranem?

**Uważaj:** Ciemny motyw jest w porządku w narzędziach, grach i filmie. Problemem jest poświata zamiast hierarchii.

**Prompt:** Usuń poświaty, siatkę w tle, świecące ramki i napisy udające terminal. Znajdź w temacie [temat] coś, co ma naturalną skalę, kolejność albo kierunek, i zrób z tego układ strony. Zaproponuj trzy pomysły w jednym zdaniu każdy, a po moim wyborze zbuduj jeden.

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Szklane karty na plamach koloru (glassmorphism slop)

Półprzezroczyste karty na kolorowej mgle. Ładnie wyglądają na zrzucie, ale tekst ma słaby kontrast, a po usunięciu tła nic nie zostaje.

```slop fonts="Outfit:wght@300;400;500;600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#c7d2fe;font:300 17px/1.5 Outfit,sans-serif;color:#fff}.o{position:absolute;border-radius:50%;filter:blur(40px)}.k{box-sizing:border-box;position:absolute;background:#ffffff38;border:1px solid #ffffff88;border-radius:30px;backdrop-filter:blur(18px);box-shadow:0 20px 50px #0002;padding:26px}h1{font-weight:600;font-size:46px;line-height:1.1;margin:0 0 10px}.b{display:inline-block;margin-top:16px;background:#ffffff55;border:1px solid #fff;border-radius:99px;padding:12px 26px;font-weight:500}.k b{font-weight:500;font-size:34px;display:block}</style>
<div class="r"><div class="o" style="width:420px;height:420px;background:#f0abfc;left:-60px;top:-80px"></div><div class="o" style="width:460px;height:460px;background:#67e8f9;right:-80px;top:120px"></div><div class="o" style="width:360px;height:360px;background:#fda4af;left:260px;bottom:-140px"></div><div class="k" style="left:60px;top:70px;width:470px;height:310px;padding:40px"><h1>Parkowanie na nowym poziomie</h1>Komfortowe rozwiązanie dla każdego podróżnego, dostępne o każdej porze.<br><span class="b">Sprawdź dostępność</span></div><div class="k" style="left:570px;top:70px;width:330px;height:145px"><b>Wygoda</b>Parkuj bez stresu</div><div class="k" style="left:570px;top:235px;width:330px;height:145px"><b>Bezpieczeństwo</b>Monitoring całodobowy</div><div class="k" style="left:60px;top:410px;width:840px;height:120px"><b>Elastyczne pakiety</b>Dopasowane do Twoich potrzeb</div><i class="z" style="left:20px;top:20px">1</i><i class="z" style="left:470px;top:262px">2</i><i class="z" style="left:862px;top:52px">3</i><i class="z" style="left:862px;top:392px">4</i></div>
```

```demo fonts="Overpass:wght@600;700;900"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#ffc917;font:600 19px/1.35 Overpass,sans-serif;color:#141414}.p{position:absolute;left:40px;top:36px;width:112px;height:112px;background:#1257a6;color:#fff;display:grid;place-items:center;font-weight:900;font-size:86px;line-height:1;padding-top:12px;border-radius:12px}h1{position:absolute;left:176px;top:40px;margin:0;font-weight:900;font-size:52px;line-height:1;width:460px}.s{position:absolute;left:176px;top:166px;margin:0;width:420px}.w{box-sizing:border-box;position:absolute;right:0;top:0;width:300px;height:262px;background:#141414;color:#ffc917;padding:34px 30px}.w b{font-weight:900;font-size:108px;line-height:1;display:block}.t{box-sizing:border-box;position:absolute;left:0;right:0;top:262px;bottom:0;background:#fff;padding:26px 40px;display:grid;grid-template-columns:1fr 1fr 1fr 220px;gap:0 26px}.t>div{border-top:6px solid #141414;padding-top:14px}.t b{font-weight:900;font-size:46px;display:block;line-height:1.1}.t .b{border:0;background:#141414;color:#fff;align-self:start;padding:20px;font-size:21px}.x{grid-column:1/5;border-top:2px solid #141414!important;display:flex;justify-content:space-between;align-self:end;padding-top:16px!important}</style>
<div class="r"><div class="p">P</div><h1>Parking 4 minuty od odlotów</h1><p class="s">Bus jeździ, kiedy lądujesz. Dzwonisz z hali bagażu, a kierowca czeka przy wyjściu B.</p><div class="w"><b>142</b>wolne miejsca dzisiaj, z 380</div><div class="t"><div><b>45 zł</b>jedna doba</div><div><b>120 zł</b>tydzień</div><div><b>+30 zł</b>miejsce pod dachem</div><div class="b">Zajmij miejsce<br>Płacisz przy wyjeździe</div><div class="x"><span>Kluczyki zostają u Ciebie</span><span>Plac z kamerami i stróżem</span><span>Odwołasz do godziny przed</span></div></div></div>
```

**Po czym poznać:**

1. Rozmyte plamy, które istnieją tylko po to, żeby szkło miało co przepuszczać.
2. Biały tekst na jasnym tle. W słońcu na telefonie zniknie.
3. Wszystko jest kartą, więc nic nie jest ważne.
4. Duży promień i miękki cień w każdym miejscu.

**Jak naprawić:** Pełne tła i mocny kontrast. Parking ma swój język: znak, żółty, czerń i wielkie cyfry. Najważniejsza liczba, czyli wolne miejsca, jest największa.

**Sprawdź:** Czy tekst leży na półprzezroczystej karcie albo na rozmytym tle?

**Uważaj:** Szkło ma sens dla małego paska, który pływa nad treścią. Dłuższego tekstu na nim nie kładź.

**Prompt:** Usuń półprzezroczyste karty, rozmycie i plamy koloru. Każdy tekst na pełnym tle, z kontrastem co najmniej 4,5:1. Zamiast kart użyj podziału na pola i linii. Wskaż jedną informację, po którą człowiek tu przyszedł, i pokaż ją największą.

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Zmyślone liczby i opinie (fake stats and testimonials)

Model wie, że strona „powinna” mieć dowody, więc je wymyśla. To już nie jest sprawa gustu, bo wprowadza ludzi w błąd i może złamać prawo o nieuczciwych praktykach.

```slop fonts="Inter:wght@400;500;600;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;font:16px/1.55 Inter,sans-serif;color:#111827;text-align:center;padding:40px 44px}h2{font-size:38px;font-weight:800;letter-spacing:-.02em;margin:0 0 26px}.l{display:grid;grid-template-columns:repeat(4,1fr);margin-bottom:34px}.l b{display:block;font-size:52px;font-weight:800;line-height:1.1;background:linear-gradient(90deg,#4f46e5,#ec4899);-webkit-background-clip:text;color:transparent}.l span{color:#6b7280}.g{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;text-align:left}.k{border:1px solid #e5e7eb;border-radius:20px;padding:24px;box-shadow:0 10px 30px #0000000d}.k u{text-decoration:none;color:#f59e0b;letter-spacing:3px}.k p{margin:10px 0 20px}.a{display:flex;gap:12px;align-items:center;font-size:15px;color:#6b7280}.a i{width:44px;height:44px;border-radius:50%;background:linear-gradient(135deg,#a5b4fc,#f9a8d4);display:grid;place-items:center;font-style:normal;font-weight:600;color:#fff}.a b{display:block;color:#111827}</style>
<div class="r"><h2>Zaufały nam tysiące klientów</h2><div class="l"><div><b>10 000+</b><span>przeprowadzek</span></div><div><b>99,9%</b><span>zadowolonych</span></div><div><b>24/7</b><span>wsparcie</span></div><div><b>15+</b><span>lat doświadczenia</span></div></div><div class="g"><div class="k"><u>★★★★★</u><p>„Absolutnie najlepsza firma! Profesjonalizm w każdym calu. Gorąco polecam!”</p><div class="a"><i>AK</i><div><b>Anna Kowalska</b>CEO, TechCorp</div></div></div><div class="k"><u>★★★★★</u><p>„Przekroczyli moje oczekiwania. Wszystko przebiegło sprawnie i bezproblemowo.”</p><div class="a"><i>JN</i><div><b>Jan Nowak</b>Przedsiębiorca</div></div></div><div class="k"><u>★★★★★</u><p>„Niesamowity zespół, świetny kontakt. Na pewno skorzystam ponownie!”</p><div class="a"><i>MW</i><div><b>Maria Wiśniewska</b>Marketing Manager</div></div></div></div><i class="z" style="left:16px;top:120px">1</i><i class="z" style="left:478px;top:106px">2</i><i class="z" style="left:316px;top:300px">3</i><i class="z" style="left:16px;top:446px">4</i></div>
```

```demo fonts="Chivo:wght@400;700;900|Chivo Mono:wght@400;500"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#e9e4da;font:18px/1.45 Chivo,sans-serif;color:#23180f}h2{position:absolute;left:44px;top:38px;margin:0;font-weight:900;font-size:50px;line-height:1.02;width:420px;letter-spacing:-.02em}.i{position:absolute;left:44px;top:262px;width:370px;margin:0}.k{position:absolute;left:44px;bottom:44px;width:380px;border-left:0;font-size:16px;color:#5c4a3a}.p{box-sizing:border-box;position:absolute;right:52px;top:34px;width:430px;height:532px;background:#fffdf7;padding:28px 30px;font:16px/1.4 "Chivo Mono",monospace;box-shadow:12px 12px 0 #c98b3b}.p h3{font:900 26px Chivo;margin:0 0 4px}.w{display:flex;justify-content:space-between;border-bottom:1px dashed #a99a86;padding:10px 0}.s{display:flex;justify-content:space-between;font:900 32px Chivo;padding-top:16px}.o{margin:16px 0 0;font:17px/1.4 Chivo}</style>
<div class="r"><h2>Tak wyglądała ostatnia sobota</h2><p class="i">Pokazujemy jedno zlecenie co do złotówki. Zdzwonimy się i w dziesięć minut policzymy Twoje tak samo.</p><p class="k">Karta zlecenia opublikowana za zgodą klientki. Pełną opinię znajdziesz w naszej wizytówce na mapach.</p><div class="p"><h3>Zlecenie z 14 listopada</h3>Gdynia Redłowo, 3 pokoje<div class="w" style="margin-top:10px"><span>Trzecie piętro, bez windy</span><span>3 osoby</span></div><div class="w"><span>Kartony i folia</span><span>46 szt.</span></div><div class="w"><span>Pianino</span><span>+200 zł</span></div><div class="w"><span>Czas razem z dojazdem</span><span>5 h 20 min</span></div><div class="w"><span>Uszkodzenia</span><span>1 lampa</span></div><div class="s"><span>Razem</span><span>1680 zł</span></div><p class="o">„Zbili lampę, ale sami o tym powiedzieli i odjęli 80 złotych.” Pani Teresa</p></div></div>
```

**Po czym poznać:**

1. Okrągłe liczby z plusem i procent, którego nikt nie zmierzył.
2. „24/7”, choć pod telefonem jest jedna osoba.
3. Same piątki i pochwały bez jednego szczegółu.
4. Inicjały w gradientowym kółku, nazwisko jak z formularza i „TechCorp”.

**Jak naprawić:** Zastąp ilość jednym prawdziwym szczegółem: zlecenie, rachunek, zdjęcie przed i po, wypowiedź z drobną wpadką. Nie masz jeszcze opinii? Usuń sekcję i pokaż, jak pracujesz.

**Sprawdź:** Czy jest tu liczba albo opinia, której źródła nie umiesz pokazać?

**Uważaj:** Nasz przykład po poprawce też jest wymyślony, bo firma nie istnieje. U siebie wpisz wyłącznie prawdziwe dane.

**Prompt:** Usuń ze strony wszystkie liczby, opinie, logotypy i nagrody, których nie podałem. Wypisz je w tabeli z pytaniem, czym mogę je potwierdzić. W miejsce sekcji opinii zaprojektuj jedną kartę prawdziwego zlecenia: zakres, czas, cena i jedno zdanie klienta. Brakujące pola oznacz [UZUPEŁNIJ].

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Puste hasła (empty marketing copy)

Slop najczęściej zdradza tekst, a nie kolor. Tu układ po lewej i prawej stronie przełącznika jest prawie ten sam. Zmieniły się słowa, a cała strona wygląda na inną firmę.

```slop fonts="Manrope:wght@400;600;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#eef2f5;font:18px/1.5 Manrope,sans-serif;color:#17222b;padding:26px 48px}.n{display:flex;justify-content:space-between;font-weight:600}h1{font-weight:800;font-size:56px;line-height:1.08;letter-spacing:-.03em;margin:56px 0 18px;width:800px}.r>p{width:600px;margin:0 0 26px;font-size:20px;color:#4b5b67}.b{display:inline-block;background:#0b6e6e;color:#fff;font-weight:600;padding:15px 24px}.g{position:absolute;left:48px;right:48px;bottom:40px;display:grid;grid-template-columns:repeat(3,1fr);gap:28px;border-top:2px solid #17222b;padding-top:18px}.g b{display:block;font-size:20px}.g span{color:#4b5b67;font-size:17px}</style>
<div class="r"><div class="n"><b>Espresso Serwis</b><span>Kontakt</span></div><h1>Kompleksowe rozwiązania szyte na miarę Twoich potrzeb</h1><p>Stawiamy na jakość, profesjonalizm i indywidualne podejście. Zaufaj ekspertom i ciesz się spokojem.</p><span class="b">Dowiedz się więcej</span><div class="g"><div><b>Doświadczenie</b><span>Wieloletnia praktyka w branży</span></div><div><b>Pasja</b><span>Kochamy to, co robimy</span></div><div><b>Zaufanie</b><span>Budujemy trwałe relacje</span></div></div><i class="z" style="left:12px;top:126px">1</i><i class="z" style="left:12px;top:278px">2</i><i class="z" style="left:262px;top:356px">3</i><i class="z" style="left:12px;top:466px">4</i></div>
```

```demo fonts="Manrope:wght@400;600;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#eef2f5;font:18px/1.5 Manrope,sans-serif;color:#17222b;padding:26px 48px}.n{display:flex;justify-content:space-between;font-weight:600}h1{font-weight:800;font-size:56px;line-height:1.08;letter-spacing:-.03em;margin:56px 0 18px;width:800px}.r>p{width:600px;margin:0 0 26px;font-size:20px;color:#4b5b67}.b{display:inline-block;background:#0b6e6e;color:#fff;font-weight:600;padding:15px 24px}.g{position:absolute;left:48px;right:48px;bottom:40px;display:grid;grid-template-columns:repeat(3,1fr);gap:28px;border-top:2px solid #17222b;padding-top:18px}.g b{display:block;font-size:20px}.g span{color:#4b5b67;font-size:17px}</style>
<div class="r"><div class="n"><b>Espresso Serwis, Łódź</b><span>600 000 770, od 8 do 17</span></div><h1>Ekspres przecieka? Jutro go odbierzemy</h1><p>Naprawiamy DeLonghi, Siemensa i Saeco. Najpierw dzwonimy z ceną, a dopiero potem rozkręcamy.</p><span class="b">Zamów kuriera po ekspres</span><div class="g"><div><b>Diagnoza 60 zł</b><span>odliczamy ją od naprawy</span></div><div><b>Zwykle 4 dni</b><span>części do tych marek mamy na półce</span></div><div><b>Rok gwarancji</b><span>na wymienioną część i robociznę</span></div></div></div>
```

**Po czym poznać:**

1. Nagłówek bez rzeczownika, który mówi, co firma robi.
2. Jakość, profesjonalizm, indywidualne podejście. Nikt nie obiecuje odwrotności.
3. Przycisk bez informacji, co będzie dalej.
4. Wartości zamiast warunków.

**Jak naprawić:** Zrób test odwrotności. Jeśli przeciwne zdanie brzmi głupio („stawiamy na bylejakość”), skreśl je. W to miejsce wpisz cenę, czas, zakres, miejsce albo ryzyko, które bierzesz na siebie.

**Sprawdź:** Czy konkurent mógłby wkleić Twój nagłówek do siebie bez żadnej zmiany?

**Uważaj:** Krótko nie znaczy konkretnie. „Kawa. Znowu.” też jest pustym hasłem.

**Prompt:** Oto tekst strony: [wklej]. Zaznacz każde zdanie, które konkurent mógłby skopiować bez zmian. Dla każdego zadaj mi jedno pytanie o fakt, który je zastąpi. Po odpowiedziach przepisz tekst prostym językiem, bez przymiotników oceniających. Nagłówek ma nazwać problem klienta i pierwszy krok, przycisk konkretną czynność.

**Źródła:** wiedza ogólna.

### Karta w karcie, wszystko okrągłe (nested rounded cards)

Każdy element dostaje własne pudełko, promień 24 px i cień. Oko nie wie, gdzie jest granica grupy, bo granic jest dziesięć.

```slop fonts="Nunito:wght@400;600;700;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#eef2ff;font:16px/1.5 Nunito,sans-serif;color:#1e293b;padding:34px}.k{background:#fff;border-radius:28px;box-shadow:0 12px 34px #6366f12b;padding:22px}.q{background:#f5f7ff;border-radius:20px;padding:16px;box-shadow:0 4px 14px #6366f11f}.a{display:grid;grid-template-columns:340px 1fr;gap:22px;height:532px}.im{height:180px;border-radius:20px;background:linear-gradient(135deg,#c7d2fe,#fbcfe8);display:grid;place-items:center;font-size:52px}h2{margin:16px 0 4px;font-size:27px;font-weight:800}.b{display:block;text-align:center;border-radius:99px;background:linear-gradient(90deg,#6366f1,#a855f7);color:#fff;font-weight:700;padding:13px;margin-top:14px;box-shadow:0 10px 24px #6366f166}.g{display:grid;grid-template-columns:1fr 1fr;gap:16px}.i{display:inline-grid;place-items:center;width:42px;height:42px;border-radius:14px;background:#e0e7ff;font-size:20px}.t{display:inline-block;border-radius:99px;background:#dcfce7;color:#15803d;padding:3px 12px;font-weight:700;font-size:14px}.q b{display:block;font-size:18px;margin-top:6px}</style>
<div class="r"><div class="a"><div class="k"><div class="im">🏕️</div><h2>Domek nad jeziorem</h2><span class="t">Dostępny</span><div class="q" style="margin-top:14px">⭐ 4.9 · 128 opinii</div><span class="b">Zarezerwuj teraz</span></div><div class="k"><div class="q" style="margin-bottom:16px"><b style="margin:0">Szczegóły pobytu</b>Wszystko, co musisz wiedzieć</div><div class="g"><div class="q"><span class="i">📅</span><b>Termin</b><div class="k" style="padding:10px 14px;border-radius:14px">12 do 15 lipca</div></div><div class="q"><span class="i">👥</span><b>Goście</b><div class="k" style="padding:10px 14px;border-radius:14px">4 osoby</div></div><div class="q"><span class="i">🛏️</span><b>Sypialnie</b><div class="k" style="padding:10px 14px;border-radius:14px">2 pokoje</div></div><div class="q"><span class="i">💰</span><b>Cena</b><div class="k" style="padding:10px 14px;border-radius:14px">1260 zł</div></div></div></div></div><i class="z" style="left:372px;top:20px">1</i><i class="z" style="left:620px;top:226px">2</i><i class="z" style="left:400px;top:334px">3</i><i class="z" style="left:16px;top:470px">4</i></div>
```

```demo fonts="Rethink Sans:wght@400;500;600;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;font:18px/1.45 "Rethink Sans",sans-serif;color:#1d2b24}.im{position:absolute;left:0;top:0;bottom:0;width:440px}.c{position:absolute;left:484px;right:44px;top:40px}h2{margin:0;font-weight:800;font-size:44px;line-height:1.02;letter-spacing:-.02em}.c>p{margin:12px 0 22px;color:#4c5d53}.w{display:flex;justify-content:space-between;padding:13px 0;border-top:1px solid #cdd6cf}.w b{font-weight:600}.s{display:flex;justify-content:space-between;align-items:baseline;border-top:3px solid #1d2b24;padding:14px 0 18px}.s b{font-weight:800;font-size:38px}.b{display:block;background:#1f5d43;color:#fff;font-weight:600;font-size:20px;text-align:center;padding:15px;border-radius:6px}.z2{font-size:16px;color:#4c5d53;margin:12px 0 0}</style>
<div class="r"><svg class="im" viewBox="0 0 440 600" preserveAspectRatio="xMidYMid slice"><path fill="#f2c88f" d="M0 0h440v600H0z"/><circle cx="318" cy="190" r="52" fill="#fff3d6"/><path fill="#7d9c86" d="M0 270l70-60 60 40 90-80 80 70 70-40 70 60v80H0z"/><path fill="#1f5d43" d="M0 330h440v50H0z"/><path fill="#e8b478" d="M0 372h440v228H0z"/><path fill="#fff3d6" opacity=".7" d="M282 384h74v8h-74zM296 410h50v7h-50zM274 440h84v8h-84z"/><path fill="#3a2a20" d="M60 300l80-62 80 62v96H60z"/><path fill="#b5432c" d="M44 306l96-78 96 78-10 12-86-70-86 70z"/><path fill="#ffd98a" d="M92 324h34v34H92zM150 324h30v72h-30z"/><path stroke="#3a2a20" stroke-width="8" d="M66 396v36M110 396v36M170 396v36M214 396v36M214 402h120"/></svg><div class="c"><h2>Domek na palach, Jezioro Długie</h2><p>Własny pomost, najbliższy sąsiad 200 metrów dalej.</p><div class="w"><span>Od 12 lipca, 15:00</span><b>do 15 lipca, 11:00</b></div><div class="w"><span>4 osoby</span><b>2 sypialnie, bez dostawek</b></div><div class="w"><span>3 noce po 390 zł</span><b>1170 zł</b></div><div class="w"><span>Sprzątanie</span><b>90 zł</b></div><div class="s"><span>Razem, bez dopłat na miejscu</span><b>1260 zł</b></div><span class="b">Zarezerwuj na 12 lipca</span><p class="z2">Zwracamy całość, jeśli odwołasz do 5 lipca.</p></div></div>
```

**Po czym poznać:**

1. Karta w karcie w karcie. Trzy tła i trzy cienie wokół jednej daty.
2. Ten sam duży promień na przycisku, zdjęciu, polu i etykiecie.
3. Emoji przy każdym polu, choć podpis wystarcza.
4. Kolorowy cień pod przyciskiem.

**Jak naprawić:** Jedna powierzchnia, grupy rozdzielone odstępem i cienką linią. Cień zostaw rzeczom, które naprawdę leżą nad stroną, na przykład oknom. Jeden mały promień dla elementów, w które się klika.

**Sprawdź:** Czy masz pudełko w pudełku?

**Uważaj:** Nie usuwaj wszystkich granic naraz. Gdy grupy zaczną się zlewać, najpierw zwiększ odstęp, a potem dodaj linię.

**Prompt:** Spłaszcz ten ekran. Zostaw najwyżej jeden poziom kart, pozostałe zamień na odstępy 24 do 32 px i linie 1 px. Usuń cienie z elementów, które nie nakładają się na treść, usuń emoji przy polach. Promień: 6 px tylko na polach i przyciskach. Kwota końcowa ma być największa.

**Źródła:** [Refactoring UI, 7 practical tips](https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886) · [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Każda sekcja taka sama (monotonous section rhythm)

Mały napis, wyśrodkowany nagłówek, podtytuł i trzy pudełka. Potem to samo jeszcze pięć razy. Widać to dopiero z daleka, dlatego tu patrzysz na całą stronę w pomniejszeniu.

```slop fonts="Inter:wght@500;700;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#cbd5e1;font:500 15px/1.4 Inter,sans-serif;color:#0f172a;display:grid;grid-template-columns:1fr 1fr;gap:20px;padding:24px 48px}.p{background:#fff;text-align:center;display:grid;grid-template-rows:repeat(3,1fr)}.p>div{padding:15px 20px;border-bottom:1px solid #eef2f7}.p>div:nth-child(even){background:#f8fafc}.e{color:#6366f1;font-weight:700;font-size:13px;letter-spacing:.14em}b{display:block;font-size:21px;font-weight:800;letter-spacing:-.02em}span{color:#64748b}.g{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px}.g i{height:74px;border-radius:12px;background:#fff;box-shadow:0 4px 14px #6366f126;display:grid;place-items:center}.g i:before{content:"";width:26px;height:26px;border-radius:50%;background:#c7d2fe}</style>
<div class="r"><div class="p"><div><div class="e">FUNKCJE</div><b>Wszystko w jednym miejscu</b><span>Poznaj możliwości</span><div class="g"><i></i><i></i><i></i></div></div><div><div class="e">KORZYŚCI</div><b>Dlaczego warto</b><span>Zobacz, co zyskujesz</span><div class="g"><i></i><i></i><i></i></div></div><div><div class="e">PROCES</div><b>Jak to działa</b><span>Trzy proste kroki</span><div class="g"><i></i><i></i><i></i></div></div></div><div class="p"><div><div class="e">OPINIE</div><b>Co mówią klienci</b><span>Dołącz do zadowolonych</span><div class="g"><i></i><i></i><i></i></div></div><div><div class="e">CENNIK</div><b>Prosty i przejrzysty</b><span>Bez ukrytych kosztów</span><div class="g"><i></i><i></i><i></i></div></div><div><div class="e">BLOG</div><b>Najnowsze wpisy</b><span>Bądź na bieżąco</span><div class="g"><i></i><i></i><i></i></div></div></div><i class="z" style="left:60px;top:32px">1</i><i class="z" style="left:14px;top:300px">2</i><i class="z" style="left:890px;top:130px">3</i></div>
```

```demo fonts="Bricolage Grotesque:wght@400;600;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#a9b8c9;font:400 15px/1.35 "Bricolage Grotesque",sans-serif;color:#1c2340;display:grid;grid-template-columns:1fr 1fr;gap:20px;padding:24px 48px}.p{background:#fff;display:flex;flex-direction:column;overflow:hidden}b{font-weight:800;display:block;line-height:1}.a{background:#ff6b3d;height:228px;padding:20px;position:relative}.a b{font-size:44px;width:260px}.a i{position:absolute;right:-34px;bottom:-46px;width:190px;height:190px;border-radius:50%;background:#1c2340}.c{padding:18px 20px;flex:1}.c div{display:flex;justify-content:space-between;border-top:1px solid #c6cbe0;padding:8px 0}.d{background:#1c2340;color:#fff;padding:18px 20px;height:150px}.d b{font-size:25px;line-height:1.1;font-weight:600}.e{display:grid;grid-template-columns:150px 1fr;height:210px}.e i{background:linear-gradient(#8fc9b5 60%,#3e7d6b 60%)}.e div{padding:18px}.e b{font-size:24px;margin-bottom:8px}.f{background:#ffe08a;flex:1;padding:18px 20px;display:flex;justify-content:space-between}.f b{font-size:62px}.h{padding:14px 20px;background:#fff;display:flex;justify-content:space-between;font-weight:600}</style>
<div class="r"><div class="p"><div class="a"><b>Kino pod chmurą, co piątek</b><i></i></div><div class="c"><b style="font-size:20px;margin-bottom:10px">Lipiec na łące</b><div><span>2 lipca, 21:45</span><span>komedia</span></div><div><span>9 lipca, 21:40</span><span>stary western</span></div><div><span>16 lipca, 21:30</span><span>bajka i ognisko</span></div></div><div class="d"><b>Gdy pada, gramy w stodole. Decyzję ogłaszamy o 18:00.</b></div></div><div class="p"><div class="e"><i></i><div><b>Leżak albo koc</b>Leżaków jest 80 i nie da się ich rezerwować. Koc zawsze się zmieści.</div></div><div class="f"><b>15 zł</b><span style="width:170px">Dzieci do 12 lat wchodzą za darmo. Płacisz przy bramie, także kartą.</span></div><div class="c" style="flex:none"><b style="font-size:20px;margin-bottom:10px">Dojazd</b>Ostatni autobus nr 14 czeka do końca filmu.</div><div class="h"><span>Łąka przy młynie</span><span>Przypomnij mi w piątek</span></div></div></div>
```

**Po czym poznać:**

1. Mały napis wersalikami nad każdym nagłówkiem.
2. Każda sekcja ma tę samą wysokość i ten sam układ.
3. Wszędzie trzy pudełka, niezależnie od treści.

**Jak naprawić:** Pomniejsz stronę do 25% i zmruż oczy. Sąsiednie sekcje mają różnić się wysokością, tłem albo układem. Jedna sekcja to wielkie zdanie, inna lista, jeszcze inna zdjęcie z podpisem. Wspólne zostają krawędzie, kroje i odstępy.

**Sprawdź:** Czy po pomniejszeniu do 25% wszystkie sekcje wyglądają tak samo?

**Uważaj:** Rytm to nie przypadkowe układy. Dwa lub trzy rodzaje sekcji na zmianę wystarczą.

**Prompt:** Pokaż całą stronę w skali 25% i opisz rytm sekcji: wysokość, tło, układ. Usuń małe napisy nad nagłówkami. Przebuduj sekcje tak, żeby żadne dwie sąsiednie nie miały tego samego układu: jedna z samym dużym zdaniem, jedna jako lista lub tabela, jedna ze zdjęciem na pół szerokości. Zachowaj wspólną siatkę i odstępy.

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Cennik z najpopularniejszym planem (default three-tier pricing)

Trzy kolumny, środkowa większa, na niej plakietka „Najpopularniejszy”. Pojawia się nawet tam, gdzie nikt nie sprzedaje abonamentu.

```slop fonts="Inter:wght@400;500;600;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:linear-gradient(#f5f3ff,#fff);font:16px/1.5 Inter,sans-serif;color:#1f2937;text-align:center;padding:34px 60px}h2{font-size:36px;font-weight:800;letter-spacing:-.02em;margin:0}.r>p{color:#6b7280;margin:4px 0 34px}.g{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;align-items:center}.k{position:relative;background:#fff;border:1px solid #e5e7eb;border-radius:22px;padding:26px 22px;box-shadow:0 10px 30px #0000000d}.k.m{background:linear-gradient(160deg,#7c3aed,#4f46e5);color:#fff;padding:40px 22px;box-shadow:0 24px 60px #7c3aed66}.k h3{margin:0;font-size:18px}.k b{display:block;font-size:44px;font-weight:800;margin:6px 0 10px}.k b small{font-size:15px;font-weight:400}.k ul{list-style:none;margin:0 0 18px;padding:0;text-align:left}.k li{padding:4px 0}.k li:before{content:"✓ ";color:#10b981;font-weight:800}.k.m li:before{color:#fff}.k a{display:block;border-radius:12px;padding:11px;font-weight:600;border:1px solid #7c3aed;color:#7c3aed}.k.m a{background:#fff;border:0}.t{position:absolute;top:-15px;left:50%;transform:translateX(-50%);background:#fbbf24;color:#1f2937;border-radius:99px;padding:4px 14px;font-weight:600;font-size:14px;white-space:nowrap}</style>
<div class="r"><h2>Prosty i przejrzysty cennik</h2><p>Wybierz plan idealny dla siebie</p><div class="g"><div class="k"><h3>Starter</h3><b>99 zł<small>/mies.</small></b><ul><li>Podstawowe strzyżenie</li><li>Wsparcie e-mail</li><li>Dostęp do oferty</li></ul><a>Wybierz plan</a></div><div class="k m"><span class="t">🔥 Najpopularniejszy</span><h3>Pro</h3><b>199 zł<small>/mies.</small></b><ul><li>Wszystko ze Starter</li><li>Kąpiel premium</li><li>Priorytetowe wsparcie</li><li>Indywidualne podejście</li></ul><a>Wybierz plan</a></div><div class="k"><h3>Enterprise</h3><b>299 zł<small>/mies.</small></b><ul><li>Wszystko z Pro</li><li>Dedykowany opiekun</li><li>Bez limitów</li></ul><a>Wybierz plan</a></div></div><i class="z" style="left:24px;top:36px">1</i><i class="z" style="left:596px;top:116px">2</i><i class="z" style="left:570px;top:330px">3</i><i class="z" style="left:858px;top:190px">4</i></div>
```

```demo fonts="Gabarito:wght@400;500;700;900"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fbe9ec;font:19px/1.35 Gabarito,sans-serif;color:#33121d;padding:36px 44px}h2{font-weight:900;font-size:50px;line-height:1;margin:0 0 6px;letter-spacing:-.01em}.r>p{margin:0 0 20px;width:560px}table{border-collapse:collapse;width:100%}th{font-weight:500;font-size:17px;text-align:left;vertical-align:bottom;padding:0 0 10px}td{border-top:2px solid #33121d;padding:13px 0;font-size:20px}td:not(:first-child),th:not(:first-child){text-align:center;width:150px}td:not(:first-child){font-weight:700;font-size:25px}td small{display:block;font-size:16px;font-weight:400;color:#7a4553}svg{display:block;margin:0 auto 6px}.b{position:absolute;right:44px;top:42px;background:#c4204b;color:#fff;font-weight:700;padding:15px 22px;border-radius:99px}</style>
<div class="r"><h2>Ile kosztuje czysty pies</h2><p>Cena zależy od wielkości i sierści. Kołtuny rozczesujemy do pół godziny bez dopłaty.</p><span class="b">Umów psa</span><table><tr><th></th><th><svg width="62" height="44" viewBox="0 0 62 44" fill="#33121d"><path d="M14 18h26l8-8 6 2 4 6-8 4v18h-5V30H22v10h-5V28l-5-4-4-10z"/></svg>do 8 kg</th><th><svg width="86" height="60" viewBox="0 0 62 44" fill="#33121d"><path d="M14 18h26l8-8 6 2 4 6-8 4v18h-5V30H22v10h-5V28l-5-4-4-10z"/></svg>8 do 25 kg</th><th><svg width="112" height="78" viewBox="0 0 62 44" fill="#33121d"><path d="M14 18h26l8-8 6 2 4 6-8 4v18h-5V30H22v10h-5V28l-5-4-4-10z"/></svg>ponad 25 kg</th></tr><tr><td>Kąpiel i suszenie<small>około godziny</small></td><td>60 zł</td><td>90 zł</td><td>130 zł</td></tr><tr><td>Kąpiel i strzyżenie<small>około dwóch godzin</small></td><td>120 zł</td><td>160 zł</td><td>220 zł</td></tr><tr><td>Same pazury<small>bez umawiania, do 17:00</small></td><td>25 zł</td><td>25 zł</td><td>30 zł</td></tr></table></div>
```

**Po czym poznać:**

1. „Prosty i przejrzysty” zamiast ceny za konkretną rzecz.
2. Plakietka „Najpopularniejszy” w firmie, która dopiero startuje.
3. Punkty listy, które nic nie znaczą: wsparcie, podejście, opiekun.
4. Nazwy Starter, Pro i Enterprise w salonie dla psów.

**Jak naprawić:** Zapytaj, od czego naprawdę zależy cena, i zrób z tego kolumny. Tutaj to waga psa. Tabela pokazuje dziewięć cen na raz, a klient od razu znajduje swoją.

**Sprawdź:** Czy masz trzy plany, choć sprzedajesz usługę albo jeden produkt?

**Uważaj:** Trzy plany są w porządku w abonamencie, w którym różnice da się policzyć: liczba osób, miejsce, limit.

**Prompt:** Przeprojektuj cennik dla [firma]. Najpierw zapytaj mnie, od czego zależy cena. Potem zrób tabelę, w której te czynniki są kolumnami, a usługi wierszami. Usuń nazwy Starter, Pro i Enterprise, plakietkę „Najpopularniejszy”, powiększoną kolumnę i punkty, których klient nie może sprawdzić.

**Źródła:** [Designing effective pricing plans](https://www.smashingmagazine.com/2022/07/designing-better-pricing-page/)

## Objawy w aplikacji
Panele i listy mają własny zestaw odruchów.

### Panel z czterema liczbami i wykresem (generic dashboard)

Powitanie z machającą ręką, cztery kafelki z zielonymi strzałkami i fioletowy wykres. Wygląda jak panel, ale nie odpowiada na pytanie, co mam dziś zrobić.

```slop fonts="Inter:wght@400;500;600;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f6f7fb;font:15px/1.45 Inter,sans-serif;color:#111827;display:grid;grid-template-columns:180px 1fr}.m{background:#fff;padding:20px 14px;border-right:1px solid #eceef5}.m b{display:block;font-size:19px;margin:0 8px 20px;color:#6d28d9}.m span{display:block;padding:10px 12px;border-radius:12px;color:#6b7280}.m .o{background:linear-gradient(90deg,#7c3aed,#6366f1);color:#fff}.c{padding:24px 26px}h2{margin:0;font-size:25px}.c>p{margin:2px 0 18px;color:#6b7280}.g{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.k{background:#fff;border-radius:18px;padding:16px;box-shadow:0 8px 24px #6366f114}.k u{text-decoration:none;float:right;width:34px;height:34px;border-radius:11px;background:#ede9fe;display:grid;place-items:center}.k b{display:block;font-size:22px}.k i{font-style:normal;color:#16a34a;font-weight:600;font-size:14px}.w{margin-top:16px;height:290px;position:relative}svg{position:absolute;left:0;bottom:0;width:100%;height:220px}</style>
<div class="r"><div class="m"><b>◆ StockFlow</b><span class="o">🏠 Dashboard</span><span>📊 Analityka</span><span>📦 Produkty</span><span>👥 Klienci</span><span>⚙️ Ustawienia</span></div><div class="c"><h2>Witaj ponownie, Janek! 👋</h2><p>Oto, co dzieje się dziś w Twoim biznesie</p><div class="g"><div class="k"><u>💰</u>Przychód<b>48 294 zł</b><i>↑ 12,5%</i></div><div class="k"><u>📦</u>Zamówienia<b>1 429</b><i>↑ 8,2%</i></div><div class="k"><u>👥</u>Klienci<b>892</b><i>↑ 23,1%</i></div><div class="k"><u>⭐</u>Ocena<b>4,9</b><i>↑ 0,3%</i></div></div><div class="k w"><b style="font-size:18px">Przegląd wyników</b><svg viewBox="0 0 700 220" preserveAspectRatio="none"><defs><linearGradient id="sg" x2="0" y2="1"><stop stop-color="#8b5cf6" stop-opacity=".5"/><stop offset="1" stop-color="#8b5cf6" stop-opacity="0"/></linearGradient></defs><path d="M0 170C80 120 120 180 200 130S320 60 400 100 540 30 700 50V220H0z" fill="url(#sg)"/><path d="M0 170C80 120 120 180 200 130S320 60 400 100 540 30 700 50" fill="none" stroke="#7c3aed" stroke-width="4"/></svg></div></div><i class="z" style="left:540px;top:22px">1</i><i class="z" style="left:188px;top:96px">2</i><i class="z" style="left:852px;top:182px">3</i><i class="z" style="left:192px;top:260px">4</i></div>
```

```demo fonts="Hanken Grotesk:wght@400;500;600;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fbfbf8;font:16px/1.4 "Hanken Grotesk",sans-serif;color:#1a211d;display:grid;grid-template-columns:168px 1fr}.m{background:#e9ece4;padding:20px 12px}.m b{display:block;font-size:18px;margin:0 8px 18px}.m span{display:flex;justify-content:space-between;padding:8px}.m .o{background:#1a211d;color:#fff;border-radius:4px;font-weight:600}.c{padding:22px 28px}h2{margin:0 0 14px;font-size:27px;font-weight:700;letter-spacing:-.01em}.w{display:grid;grid-template-columns:1fr 200px 132px;gap:14px;align-items:center;border-top:1px solid #d5d9cf;padding:11px 0}.w b{font-weight:600;font-size:17px;display:block}.w small{font-size:15px;color:#5b665f}.w a{border:1px solid #1a211d;border-radius:4px;text-align:center;padding:8px;font-weight:600}.w .g{background:#b3401f;border-color:#b3401f;color:#fff}.r1{color:#b3401f;font-weight:600}.d{border-top:3px solid #1a211d;margin-top:14px;padding-top:12px;display:grid;grid-template-columns:200px 1fr;gap:20px}.d strong{font-size:30px;font-weight:700;display:block;line-height:1.1}.q{display:flex;align-items:flex-end;gap:8px;height:96px}.q i{flex:1;background:#b9c4ba;position:relative;height:var(--h)}.q i:last-child{background:#1a211d}.q i:after{content:attr(title)}.q span{position:absolute;top:100%}</style>
<div class="r"><div class="m"><b>Magazyn Pnie</b><span class="o">Dzisiaj <i style="font-style:normal">4</i></span><span>Zamówienia</span><span>Towar</span><span>Dostawcy</span><span>Raporty</span></div><div class="c"><h2>Cztery sprawy przed kurierem o 14:00</h2><div class="w"><div><b>Kończy się ziemia do storczyków</b><small>zostało 6 worków, dziennie schodzi 5</small></div><span class="r1">jutro zabraknie</span><a class="g">Zamów 40</a></div><div class="w"><div><b>Trzy paczki bez numeru telefonu</b><small>zamówienia 2217, 2219 i 2224</small></div><span>kurier ich nie przyjmie</span><a>Uzupełnij</a></div><div class="w"><div><b>Zwrot doniczek od pani Iwony</b><small>zdjęcie pęknięcia w załączniku</small></div><span>czeka od wczoraj</span><a>Obejrzyj</a></div><div class="w"><div><b>Dostawca zmienił cenę nawozu</b><small>z 18 na 21 zł, w sklepie nadal 24 zł</small></div><span>marża spadła do 12%</span><a>Zmień cenę</a></div><div class="d"><div><strong>3 120 zł</strong><small>do 11:30, w zeszły czwartek o tej porze 2 890 zł</small></div><div class="q"><i style="--h:54%"></i><i style="--h:62%"></i><i style="--h:48%"></i><i style="--h:80%"></i><i style="--h:96%"></i><i style="--h:30%"></i><i style="--h:58%"></i></div></div></div></div>
```

**Po czym poznać:**

1. Powitanie zajmuje najlepsze miejsce i nic nie wnosi.
2. Cztery równe kafelki. Żaden nie prowadzi do działania.
3. Wszystko rośnie. Prawdziwe dane czasem spadają.
4. Wykres bez osi i pytania, na które odpowiada.

**Jak naprawić:** Zacznij od pytania, z którym człowiek otwiera panel. Najpierw sprawy do załatwienia z przyciskiem obok, liczby niżej i zawsze z porównaniem. Każdy wiersz mówi, co się stanie, jeśli nic nie zrobisz.

**Sprawdź:** Czy panel zaczyna się od powitania i kafelków z liczbami?

**Uważaj:** Kafelki z liczbami mają sens na ekranie wiszącym na ścianie, gdzie nikt nie klika.

**Prompt:** Przebuduj ekran główny panelu dla [kto go otwiera i po co]. Usuń powitanie, emoji i kafelki z samymi liczbami. Na górze lista spraw wymagających działania: co się stało, skutek, termin i jeden przycisk. Niżej najwyżej jedna liczba dnia z porównaniem do tego samego dnia tygodnia. W danych przykładowych pokaż też spadek i zaległość.

**Źródła:** [The 3 dashboard UI flaws](https://www.youtube.com/watch?v=Ksx9C2-3yMo) (nieotwarte)

### Lista z kolorowych kart (pastel card list)

Każdy wiersz jest kartą z kolorowym paskiem z boku i trzema pastelowymi plakietkami. Na ekranie mieszczą się cztery pozycje, a wszystko krzyczy tak samo głośno.

```slop fonts="DM Sans:wght@400;500;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#f8fafc;font:16px/1.45 "DM Sans",sans-serif;color:#0f172a;padding:28px 60px}h2{margin:0 0 16px;font-size:28px}.b{float:right;border-radius:12px;background:linear-gradient(90deg,#8b5cf6,#ec4899);color:#fff;font-weight:700;padding:10px 18px}.k{position:relative;background:#fff;border-radius:16px;border-left:6px solid var(--c);box-shadow:0 6px 20px #0f172a12;padding:16px 20px;margin-bottom:14px;display:grid;grid-template-columns:48px 1fr auto;gap:16px;align-items:center}.k u{text-decoration:none;width:46px;height:46px;border-radius:14px;background:color-mix(in srgb,var(--c) 18%,#fff);display:grid;place-items:center;font-size:21px}.k b{display:block;font-size:18px}.k small{color:#64748b;font-size:15px}.t{display:inline-block;border-radius:99px;padding:4px 12px;font-weight:500;font-size:14px;margin-left:6px}</style>
<div class="r"><span class="b">✨ Dodaj nowe</span><h2>Twoje zlecenia</h2><div class="k" style="--c:#8b5cf6"><u>🔧</u><div><b>Wymiana baterii</b><small>Dodano 2 dni temu przez Admin</small></div><div><span class="t" style="background:#ede9fe;color:#6d28d9">Hydraulika</span><span class="t" style="background:#dcfce7;color:#15803d">Aktywne</span><span class="t" style="background:#fee2e2;color:#b91c1c">Pilne</span></div></div><div class="k" style="--c:#ec4899"><u>⚡</u><div><b>Gniazdko w kuchni</b><small>Dodano 3 dni temu przez Admin</small></div><div><span class="t" style="background:#fce7f3;color:#be185d">Elektryka</span><span class="t" style="background:#dbeafe;color:#1d4ed8">W toku</span><span class="t" style="background:#fef3c7;color:#b45309">Średnie</span></div></div><div class="k" style="--c:#10b981"><u>🎨</u><div><b>Malowanie klatki</b><small>Dodano 5 dni temu przez Admin</small></div><div><span class="t" style="background:#d1fae5;color:#047857">Malowanie</span><span class="t" style="background:#dcfce7;color:#15803d">Aktywne</span><span class="t" style="background:#e0e7ff;color:#4338ca">Niskie</span></div></div><div class="k" style="--c:#f59e0b"><u>🚪</u><div><b>Zamek w piwnicy</b><small>Dodano tydzień temu przez Admin</small></div><div><span class="t" style="background:#fef3c7;color:#b45309">Ślusarz</span><span class="t" style="background:#f1f5f9;color:#475569">Nowe</span><span class="t" style="background:#fee2e2;color:#b91c1c">Pilne</span></div></div><i class="z" style="left:28px;top:112px">1</i><i class="z" style="left:572px;top:78px">2</i><i class="z" style="left:98px;top:212px">3</i><i class="z" style="left:28px;top:508px">4</i></div>
```

```demo fonts="Public Sans:wght@400;500;600;700"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;font:16px/1.35 "Public Sans",sans-serif;color:#16202b;padding:24px 34px}.g{display:flex;align-items:center;gap:20px;margin-bottom:14px}h2{margin:0;font-size:25px;font-weight:700;letter-spacing:-.01em}.g span{color:#52606d}.g .o{color:#16202b;font-weight:600;border-bottom:3px solid #16202b;padding:6px 0}.b{margin-left:auto;background:#16202b;color:#fff!important;font-weight:600;padding:10px 16px;border-radius:4px}table{border-collapse:collapse;width:100%}th{text-align:left;font-weight:500;color:#52606d;font-size:15px;padding:8px 0;border-bottom:2px solid #16202b}td{border-bottom:1px solid #dbe0e5;padding:12px 0}td:first-child{font-weight:600;width:300px}td:last-child,th:last-child{text-align:right;font-variant-numeric:tabular-nums}.p td{background:#fff1ec}.p td:first-child{box-shadow:-34px 0 #fff1ec}.p td:last-child{color:#b02a12;font-weight:700;box-shadow:34px 0 #fff1ec}</style>
<div class="r"><div class="g"><h2>Zlecenia</h2><span class="o">Otwarte 8</span><span>Zakończone 41</span><span class="b">Nowe zlecenie</span></div><table><tr><th>Co</th><th>Gdzie</th><th>Kto</th><th>Termin</th></tr><tr class="p"><td>Cieknąca bateria</td><td>Lipowa 4 m. 12</td><td>Darek</td><td>wczoraj</td></tr><tr class="p"><td>Zamek w piwnicy nie domyka</td><td>Lipowa 4, piwnica</td><td>nikt</td><td>dzisiaj</td></tr><tr><td>Gniazdko w kuchni</td><td>Polna 9 m. 3</td><td>Iza</td><td>jutro, 8:00</td></tr><tr><td>Żarówki na klatce</td><td>Polna 9, piętra 2 i 3</td><td>Darek</td><td>czwartek</td></tr><tr><td>Przegląd domofonu</td><td>Lipowa 6</td><td>firma Dzwonek</td><td>piątek</td></tr><tr><td>Malowanie klatki</td><td>Lipowa 4</td><td>Marek i Olek</td><td>od 3 lutego</td></tr><tr><td>Uszczelka w bramie</td><td>Polna 11</td><td>Darek</td><td>10 lutego</td></tr><tr><td>Nowa ławka</td><td>podwórko</td><td>Iza</td><td>do wiosny</td></tr></table></div>
```

**Po czym poznać:**

1. Gruby kolorowy pasek z boku karty. Kolor nic nie znaczy.
2. Trzy plakietki w wierszu, każda w innym pastelu.
3. Emoji w kwadraciku zamiast informacji.
4. Cztery pozycje na cały ekran, bez adresu i osoby.

**Jak naprawić:** Zwykła tabela mieści osiem pozycji i odpowiada na pytania: co, gdzie, kto i do kiedy. Kolor zostaje tylko dla spraw, które się palą.

**Sprawdź:** Czy na liście jest więcej niż trzy kolory plakietek naraz?

**Uważaj:** Na telefonie tabelę zamień na wiersze z dwiema liniami tekstu, a nie z powrotem na karty.

**Prompt:** Zamień tę listę kart na zwartą tabelę: kolumny [co, gdzie, kto, termin], wiersz około 44 px, liczby i daty do prawej. Usuń paski z boku, emoji i pastelowe plakietki. Kolorem oznacz tylko wiersze po terminie i na dziś, zawsze razem ze słowem. Posortuj od najpilniejszych.

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Iskierki i AI w każdym miejscu (AI sparkle everywhere)

Gwiazdki, fioletowa poświata i słowo „magia” przy zwykłych funkcjach. Człowiek nie wie, co się stanie po kliknięciu ani co z jego danymi.

```slop fonts="Plus Jakarta Sans:wght@400;500;600;800"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fdfcff;font:17px/1.5 "Plus Jakarta Sans",sans-serif;color:#1e1b4b;text-align:center;padding-top:58px}.o{width:92px;height:92px;border-radius:50%;margin:0 auto 18px;background:conic-gradient(#a78bfa,#f472b6,#60a5fa,#a78bfa);filter:blur(3px);box-shadow:0 0 60px #a78bfa}h2{font-size:38px;font-weight:800;letter-spacing:-.02em;margin:0 0 6px;background:linear-gradient(90deg,#7c3aed,#ec4899);-webkit-background-clip:text;color:transparent}p{color:#6b7280;margin:0 0 26px}.i{margin:0 auto;width:640px;border:2px solid transparent;border-radius:22px;background:linear-gradient(#fff,#fff) padding-box,linear-gradient(90deg,#a78bfa,#f472b6,#60a5fa) border-box;padding:18px 20px;display:flex;justify-content:space-between;align-items:center;color:#9ca3af;box-shadow:0 18px 50px #a78bfa44}.i b{background:linear-gradient(90deg,#7c3aed,#ec4899);color:#fff;border-radius:14px;padding:10px 18px}.g{display:grid;grid-template-columns:1fr 1fr;gap:14px;width:640px;margin:22px auto 0}.g span{background:#f5f3ff;border-radius:16px;padding:14px;font-weight:500;font-size:16px}</style>
<div class="r"><div class="o"></div><h2>Cześć! Jestem Twoim asystentem AI ✨</h2><p>Zapytaj mnie o cokolwiek. Razem stworzymy coś niesamowitego.</p><div class="i">Wpisz swoje pytanie…<b>✨ Generuj</b></div><div class="g"><span>✨ Popraw mój przepis</span><span>🪄 Zaskocz mnie</span><span>💡 Daj mi inspirację</span><span>🚀 Zoptymalizuj</span></div><i class="z" style="left:546px;top:58px">1</i><i class="z" style="left:848px;top:168px">2</i><i class="z" style="left:816px;top:306px">3</i><i class="z" style="left:124px;top:420px">4</i></div>
```

```demo fonts="Figtree:wght@400;500;600;700|Fraunces:wght@600"
<style>.r{width:960px;height:600px;overflow:hidden;position:relative;background:#fff;font:18px/1.45 Figtree,sans-serif;color:#2a1c14;display:grid;grid-template-columns:1fr 390px}.l{padding:34px 40px}h2{font:600 40px/1.05 Fraunces,serif;margin:0 0 18px}.w{display:flex;justify-content:space-between;border-bottom:1px solid #e2d8cf;padding:10px 0}.w s{color:#8a7565;margin-right:10px}.w b{font-weight:700}.w.n{background:#fdf0c8;margin:0 -12px;padding:10px 12px}.s{margin:18px 0 0;font-size:17px}.p{background:#f1ece4;padding:34px 28px}.p h3{margin:0 0 14px;font-size:20px}.o{display:block;background:#fff;border:1px solid #cbbcae;border-radius:6px;padding:11px 14px;margin-bottom:9px;font-weight:500}.o.a{border:2px solid #2a1c14;padding:10px 13px}.k{margin:18px 0;font-size:16px;color:#5d4a3c}.b{display:inline-block;background:#2a1c14;color:#fff;font-weight:600;padding:12px 18px;border-radius:6px;margin-right:12px}</style>
<div class="r"><div class="l"><h2>Szarlotka babci Heli, na 6 osób zamiast 12</h2><div class="w n"><span>Jabłka</span><span><s>2 kg</s><b>1 kg</b></span></div><div class="w n"><span>Mąka</span><span><s>500 g</s><b>250 g</b></span></div><div class="w n"><span>Masło</span><span><s>250 g</s><b>125 g</b></span></div><div class="w n"><span>Jajka</span><span><s>3</s><b>1 i żółtko</b></span></div><div class="w"><span>Cynamon</span><b>do smaku</b></div><div class="w"><span>Piekarnik</span><b>180 stopni</b></div><p class="s">Forma 20 cm. Piecz 40 minut, a nie 55, bo ciasto jest niższe.</p></div><div class="p"><h3>Zmień przepis</h3><span class="o a">Przelicz na 6 osób</span><span class="o">Zamień masło na roślinne</span><span class="o">Rozpisz na dwa dni</span><p class="k">Zmienione miejsca są żółte. Oryginał zostaje w zeszycie. Ilości przelicza model językowy, więc zerknij na nie przed pieczeniem.</p><span class="b">Zapisz jako kopię</span>Cofnij</div></div>
```

**Po czym poznać:**

1. Świecąca kula, która nic nie pokazuje.
2. Asystent się przedstawia, zamiast pomóc.
3. Przycisk „Generuj” z iskierką. Nie wiadomo, co powstanie.
4. Podpowiedzi typu „Zaskocz mnie”, które przerzucają myślenie na człowieka.

**Jak naprawić:** Nazwij czynność, a nie technologię. Pokaż wynik w miejscu, którego dotyczy, zaznacz zmiany i daj cofnięcie. Napisz krótko, że liczył to model i co warto sprawdzić.

**Sprawdź:** Czy po usunięciu słowa „AI” przestaje być wiadomo, co robi przycisk?

**Uważaj:** Nie ukrywaj, że wynik pochodzi z modelu. Ma być napisane zwykłym zdaniem, a nie poświatą.

**Prompt:** Przeprojektuj tę funkcję AI jako zwykłe narzędzie. Usuń iskierki, gradienty, świecącą kulę i powitanie. Zamiast pustego pola daj trzy konkretne czynności dla [zadanie użytkownika]. Wynik pokaż w dokumencie, zaznacz zmienione miejsca, dodaj cofnięcie i jedno zdanie o tym, co trzeba sprawdzić.

**Źródła:** wiedza ogólna.
