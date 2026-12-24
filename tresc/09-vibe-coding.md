# Vibe coding: od pomysłu do dopracowanej strony

Model potrafi napisać stronę w kilka minut, ale bez Twoich decyzji wypełni puste miejsca średnią z internetu. Ten rozdział prowadzi od krótkiego briefu, przez pliki, które pilnują stylu, po krytykę na zrzutach i oddanie projektu. Najważniejsza myśl: Ty wybierasz i oceniasz, model wykonuje i liczy, a każda decyzja, którą chcesz utrzymać, musi być zapisana w pliku.

## Zanim powstanie kod

Godzina na tym etapie oszczędza wieczór poprawiania strony, która od początku szła w złą stronę.

### Brief na jedną stronę (project brief)

Brief to krótki tekst, który mówi, dla kogo jest strona, co ta osoba ma zrobić i skąd ma nam uwierzyć. Bez niego model zgaduje odbiorcę, a zgadnięty odbiorca to zawsze „nowoczesna firma technologiczna”. Dobry brief ma też część negatywną: czego nie wolno użyć i czego nie wiemy.

**Jak użyć:** Odpowiedz na siedem pytań, każde jednym lub dwoma zdaniami: kto wchodzi i skąd, co ma zrobić, co go powstrzymuje, jaki mamy dowód, jakie mamy prawdziwe materiały, z czym strona ma się kojarzyć i czego unikamy. Jedna strona ma jedną główną akcję.

**Przykłady:** Dla fryzjera w Wałbrzychu odbiorcą jest ktoś, kto otworzył link z Messengera na telefonie i chce wiedzieć, ile to kosztuje i kiedy jest wolny termin. Z tego zdania wynika cały pierwszy ekran.

**Uważaj:** „Strona ma być nowoczesna i przejrzysta” nie jest briefem, bo pasuje do każdej strony. Jeśli zdanie dałoby się wkleić do briefu konkurencji, skreśl je.

**Prompt:** Zanim napiszesz kod, przeprowadź ze mną wywiad do briefu strony dla [firma lub produkt]. Zadaj najwyżej 7 pytań, po jednym naraz: odbiorca i skąd przychodzi, jedna główna akcja, największa obiekcja, dowód, prawdziwe materiały, skojarzenia, zakazy. Potem zapisz odpowiedzi w pliku BRIEF.md na jedną stronę i wypisz osobno założenia, które przyjąłeś bez mojego potwierdzenia.

**Źródła:** [Marketing Examples, przewodnik po landing page](https://marketingexamples.com/landing-page/guide) · [Evil Martians, How to kill conversions](https://evilmartians.com/chronicles/how-to-kill-conversions-on-your-developer-tool-landing-page)

### Kierunek z miejsca i tematu (concept from subject, art direction)

Styl wzięty z tematu trudniej pomylić z szablonem niż styl wzięty z listy trendów. Szukasz przedmiotów, materiałów, dokumentów i miejsc związanych z tematem, a potem przekładasz je na kolor, krój, układ i jeden charakterystyczny element.

**Jak użyć:** Wypisz 15 rzeczowników ze świata klienta: narzędzia, papiery, opakowania, szyldy, budynki. Wybierz jeden i zapytaj, jaki ma kolor, jakie ma litery i jak jest na nim ułożona informacja. Weź z niego dwie lub trzy cechy, nie całe przebranie.

**Przykłady:** Kierunek „Szyb” bierze z kopalni rysunek techniczny i żółć sygnałową, a „Porcelana” bierze z wałbrzyskiej porcelany biel i kobalt. Oba da się obronić jednym zdaniem.

**Uważaj:** Dosłowność szybko zamienia się w kostium. Kopalnia nie wymaga kilofa w logo, wystarczy linia wymiarowa.

**Prompt:** Zaproponuj kierunek wizualny strony dla [temat, miejsce, firma]. Zacznij od listy 15 konkretnych rzeczy z tego świata (przedmioty, dokumenty, materiały, napisy). Wybierz 3 i dla każdej opisz: skąd biorą się kolory (hex), jaki typ kroju pasuje, jak układa się informacja, jaki jest jeden element rozpoznawczy i jakie jest ryzyko. Nie używaj metafor, których klient sam by nie rozpoznał.

**Źródła:** [Claude Cookbook, Prompting for frontend aesthetics](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics)

### Trzy kierunki przed kodem (three directions, divergent exploration)

Pierwsza propozycja modelu jest zwykle najbardziej typowa. Gdy prosisz o trzy naraz i żądasz, żeby różniły się układem, a nie tylko kolorem, dostajesz prawdziwy wybór i słowa, którymi możesz nazwać to, co Ci się podoba.

**Jak użyć:** Poproś o trzy wersje samego hero i jednej sekcji, na tej samej treści. Jedna bezpieczna, jedna odważna, jedna, która łamie konwencję branży. Oceń na telefonie, wybierz jedną i zapisz, czego nie bierzesz z pozostałych.

**Uważaj:** Trzy razy ten sam układ w innym kolorze to jeden kierunek. Nie sklejaj też „najlepszych części” wszystkich trzech, bo wychodzi strona bez charakteru.

**Prompt:** Na podstawie BRIEF.md przygotuj 3 kierunki hero w osobnych plikach HTML, z tą samą treścią. Muszą różnić się układem, krojem pisma, rolą obrazu i nastrojem, a nie samą paletą. A: bezpieczny dla tej branży. B: wyrazisty. C: łamie konwencję branży, ale zachowuje czytelne CTA. Pod każdym napisz jedno zdanie, dla kogo jest, i jedno, co może pójść źle. Nie buduj dalszych sekcji, dopóki nie wybiorę.

**Źródła:** [prg.sh, Why Your AI Keeps Building the Same Purple Gradient Website](https://prg.sh/ramblings/Why-Your-AI-Keeps-Building-the-Same-Purple-Gradient-Website)

### Praca od referencji i zrzutu (reference-driven design)

Zrzut ekranu mówi modelowi więcej niż przymiotniki. Sam obrazek nie wystarczy, bo model nie wie, co w nim cenisz. Dlatego referencję trzeba opisać: co działa, dlaczego i co dokładnie przenosimy.

**Jak użyć:** Zbierz 3 do 5 zrzutów i do każdego dopisz jedną rzecz, którą bierzesz: rytm odstępów, skalę nagłówka, sposób pokazania produktu. Najlepiej łącz źródła spoza branży. Najpierw poproś o analizę, dopiero potem o kod.

**Przykłady:** Gotowe opisy stylu ponad stu znanych stron leżą w repozytorium awesome-design-md. To analizy zewnętrzne, a nie oficjalne dokumenty marek, więc traktuj je jako materiał do nauki.

**Uważaj:** Kopiowanie jeden do jednego daje kłopot prawny i wizualny. Przenoś zasadę, a nie logo, ilustracje, teksty ani układ całej strony.

**Prompt:** Oto zrzuty: [zrzut 1, 2, 3]. Z pierwszego podoba mi się [cecha], z drugiego [cecha], z trzeciego [cecha]. Nie pisz jeszcze kodu. Opisz każdy zrzut językiem projektanta: siatka, skala typografii, odstępy, role kolorów, gęstość, ruch. Potem zaproponuj jeden spójny kierunek dla [mój projekt], który używa tych zasad, ale nie przypomina żadnej z tych stron. Na końcu wypisz, czego celowo nie przenosisz.

**Źródła:** [DeepWiki, awesome-design-md](https://deepwiki.com/VoltAgent/awesome-design-md) · [Webflow, 8 web design trends 2026](https://webflow.com/blog/web-design-trends-2026)

## Pliki, które pilnują stylu

Styl zapisany tylko w rozmowie znika przy następnej sesji. Te cztery pliki przenoszą decyzje między sesjami.

### Szablon DESIGN.md (design spec file)

DESIGN.md to zwykły plik tekstowy z opisem wyglądu, który czyta i człowiek, i agent. Otwarta specyfikacja Google łączy w nim tokeny w YAML z opisem prozą i zaleca stałą kolejność sekcji. Najcenniejsza część to nie lista kolorów, tylko reguły ich użycia i zakazy.

**Jak użyć:** Wklej szablon do głównego folderu projektu, uzupełnij go po wyborze kierunku i nie zaczynaj kolejnych ekranów bez niego. Każdy kolor ma rolę, a nie tylko nazwę. Każdy zakaz dotyczy czegoś, co model naprawdę robi.

**Uważaj:** Plik na dziesięć stron przestaje działać, bo reguły zaczynają sobie przeczyć. Zmieść się w jednej lub dwóch stronach.

```markdown
---
version: alpha
name: [nazwa projektu]
description: [jedno zdanie: z czym ma się kojarzyć i skąd to wynika]
colors:
  canvas: "#F2F3F1"
  surface: "#FFFFFF"
  ink: "#1E2A30"
  ink-muted: "#55626A"
  accent: "#F2B705"
  on-accent: "#1E2A30"
  border: "#C9CED1"
typography:
  display: { fontFamily: "[krój nagłówków]", fontWeight: 600, lineHeight: 1.1 }
  body: { fontFamily: "[krój tekstu]", fontSize: 18px, lineHeight: 1.55 }
rounded: { md: 4px }
spacing: { sm: 8px, md: 16px, lg: 32px, section: 96px }
components:
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.md}"
---

## Overview
Dla kogo, jaki nastrój, skąd pomysł. Jedno zdanie: „To wygląda jak ..., a nie jak ...”.

## Colors
- canvas: tło strony. surface: formularze i zrzuty.
- accent: WYŁĄCZNIE główne CTA, maksymalnie raz na widok.
- Tekst na tle ma kontrast minimum 4,5:1.

## Typography
Dwa kroje, dwie grubości. Skala: 14 / 18 / 22 / 28 / 35 / 44 / 56.
Maksymalnie 68 znaków w wierszu. Liczby tabular-nums.

## Layout
Siatka, szerokość treści, odstępy tylko ze skali. Gdzie łamiemy symetrię i po co.

## Elevation & Depth
Albo cienie, albo obramowania. Najwyżej dwa poziomy.

## Shapes
Jeden promień w całym projekcie i ewentualny wyjątek.

## Motion & Micro-interaction
150 ms na reakcję, 250 ms na zmianę widoku, jedna krzywa.
Jeden zaplanowany moment ruchu: [opis]. prefers-reduced-motion: bez ruchu.

## Voice & Content Strategy
Mówimy na „ty”. Konkrety zamiast przymiotników. Słowa zakazane: [lista].

## Components
Button: primary, secondary, ghost, danger. Stany: hover, focus, pressed, disabled, loading.

## Do's and Don'ts
- Rób: [3 do 5 zasad].
- Nie rób: fioletowych gradientów, trzech identycznych kart z ikoną, emoji jako ikon,
  gradientowego tekstu, wersalików nad każdym nagłówkiem.
```

**Prompt:** Na podstawie wybranego kierunku [A, B lub C] i BRIEF.md napisz DESIGN.md według załączonego szablonu, najwyżej na dwie strony. Każdy kolor ma mieć rolę i policzony kontrast z tłem, na którym leży. W sekcji zakazów wpisz tylko błędy, które grożą temu konkretnemu kierunkowi. Na końcu wypisz decyzje, których nie jesteś pewien.

**Źródła:** [Specyfikacja DESIGN.md, google-labs-code](https://raw.githubusercontent.com/google-labs-code/design.md/main/docs/spec.md) · [DeepWiki, awesome-design-md](https://deepwiki.com/VoltAgent/awesome-design-md)

### Szablon tokens.css (design tokens)

Tokeny to nazwane wartości, z których składa się cały interfejs. Strona wygląda na przypadkową, gdy każdy ekran wymyśla swoje odstępy i odcienie od nowa. Jeden plik sprawia, że zmiana akcentu to jedna linijka.

**Jak użyć:** Nazywaj tokeny według roli (`--accent`), a nie wyglądu (`--yellow`). Trzymaj skalę odstępów 4/8, jeden promień, dwa czasy animacji i najwyżej dwa poziomy cienia. Kolory jednej strony bierz z jednej kombinacji, na przykład Wada 303.

**Uważaj:** Token `--gray-450-alt-2` oznacza, że ktoś ominął system. Lepiej usunąć wyjątek niż go nazwać.

```css
:root {
  color-scheme: light dark;

  /* kolor według roli */
  --canvas:    light-dark(#F2F3F1, #12181B);
  --surface:   light-dark(#FFFFFF, #1A2226);
  --ink:       light-dark(#1E2A30, #EEF1F2);
  --ink-muted: light-dark(#55626A, #A9B4BA);
  --border:    light-dark(#C9CED1, #34414A);
  --accent:    #F2B705;
  --accent-hover: oklch(from var(--accent) calc(l - 0.05) c h);
  --on-accent: #1E2A30;
  --error:     light-dark(#B3261E, #FFB4AB);
  --success:   light-dark(#2E6B3F, #8FD6A3);

  /* typografia: dwa kroje, dwie grubości */
  --font-display: "Barlow Condensed", "Arial Narrow", sans-serif;
  --font-body: "Barlow", system-ui, sans-serif;
  --text-sm: 0.875rem;
  --text-base: 1.125rem;
  --text-lg: 1.375rem;
  --text-xl: 1.75rem;
  --text-2xl: 2.75rem;
  --text-hero: clamp(2.25rem, 1.6rem + 2.8vw, 4rem);
  --measure: 68ch;

  /* odstępy, tylko te wartości */
  --s1: 4px;  --s2: 8px;  --s3: 12px; --s4: 16px; --s5: 24px;
  --s6: 32px; --s7: 48px; --s8: 64px; --s9: 96px;

  /* kształt i ruch */
  --radius: 4px;
  --shadow: 0 1px 3px rgb(30 42 48 / .12);
  --focus: 0 0 0 2px var(--canvas), 0 0 0 4px var(--ink);
  --fast: 150ms;
  --normal: 250ms;
  --ease: cubic-bezier(.2, 0, 0, 1);
}

@media (prefers-reduced-motion: reduce) {
  :root { --fast: 0ms; --normal: 0ms; }
}
```

**Prompt:** Przepisz wszystkie wartości z tego projektu na tokeny w `tokens.css` według ról. Najpierw zrób spis: ile różnych kolorów, odstępów, promieni, cieni i rozmiarów pisma występuje teraz. Potem zaproponuj mniejszy zestaw (jedna skala odstępów, jeden promień, dwie grubości) i tabelę zamian. Po mojej zgodzie zamień wartości w kodzie i pokaż miejsca, które nie pasowały do skali.

**Źródła:** [Evil Martians, OKLCH in CSS](https://evilmartians.com/chronicles/oklch-in-css-why-quit-rgb-hsl) · [Chrome, What's new in web UI](https://developer.chrome.com/blog/new-in-web-ui-io26)

### Reguły dla agenta w CLAUDE.md (agent rules, project memory)

DESIGN.md mówi, jak ma wyglądać strona, a CLAUDE.md mówi, jak agent ma pracować. Krótkie polecenia w tym pliku działają w każdej sesji, więc nie musisz ich powtarzać.

**Jak użyć:** Wpisz tylko reguły, które można sprawdzić. „Dbaj o estetykę” nic nie zmienia, a „nie używaj wartości spoza tokens.css” da się wyłapać. Dopisuj regułę po każdej poprawce, którą robisz drugi raz.

**Uważaj:** Zbyt długi plik rozmywa priorytety. Raz w miesiącu usuń reguły, które już niczego nie pilnują.

```markdown
## Interfejs
- Przed zmianą wyglądu przeczytaj DESIGN.md. Gdy moja prośba mu przeczy, powiedz o tym.
- Używaj tylko wartości z tokens.css. Nowy kolor, rozmiar lub wariant: najpierw zapytaj.
- Jeden komponent na jedną rolę. Zanim stworzysz nowy, sprawdź src/components.
- Jedno CTA w kolorze akcentu na widok. Tekst przycisku mówi, co się stanie.
- Każdy element interaktywny ma hover, focus-visible, pressed, disabled i loading.
- Nie wymyślaj opinii, liczb, logotypów klientów ani nagród. Brak danych oznacz jako [UZUPEŁNIJ].

## Sprawdzanie
- Po zmianie wyglądu zrób zrzut 390 px i 1280 px, obejrzyj oba i popraw, zanim oddasz.
- Wypisz, czego nie sprawdziłeś.
```

**Prompt:** Przejrzyj moje ostatnie poprawki w tym projekcie i zaproponuj najwyżej 8 reguł do CLAUDE.md, które zapobiegłyby ich powtórzeniu. Każda reguła ma być sprawdzalna, mieć jedno zdanie i dotyczyć błędu, który faktycznie wystąpił. Pokaż też reguły, które można usunąć, bo się dublują.

**Źródła:** [Claude Cookbook, Prompting for frontend aesthetics](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics)

### Struktura projektu pod pracę z AI (project structure)

Agent pracuje lepiej, gdy treść, wygląd i logika leżą osobno. Wtedy zmiana tekstu nie rusza układu, a zmiana koloru nie rusza komponentów.

**Jak użyć:** Trzymaj treść w jednym pliku lub folderze, tokeny w jednym pliku, a sekcje strony jako osobne komponenty o nazwach z języka klienta. Zrób też jedną stronę podglądu ze wszystkimi komponentami i stanami.

**Uważaj:** Plik strony na dwa tysiące linii sprawia, że każda drobna zmiana psuje coś obok.

```text
BRIEF.md            po co i dla kogo
DESIGN.md           jak wygląda
CLAUDE.md           jak agent ma pracować
content/strona.json teksty, ceny, opinie
public/zdjecia/     prawdziwe materiały
src/tokens.css      wartości
src/components/     Button, Field, Card
src/sections/       Hero, Uslugi, Realizacje, Kontakt
src/podglad         wszystkie komponenty i stany na jednej stronie
zrzuty/             wersje do porównania
```

**Prompt:** Uporządkuj ten projekt tak, żeby treść, tokeny, komponenty i sekcje były rozdzielone według struktury z załącznika. Rób to krokami i po każdym sprawdź, że strona wygląda tak samo jak na zrzucie sprzed zmian. Na końcu dodaj stronę podglądu ze wszystkimi komponentami w każdym stanie. Nie zmieniaj wyglądu ani tekstów.

**Źródła:** Wiedza ogólna.

## Budowanie i krytyka

Dobra strona powstaje w pętli: zmiana, zrzut, ocena, kolejna zmiana.

### Jeden wymiar naraz (isolate one dimension)

Prośba „popraw design” pozwala modelowi zmienić wszystko, także to, co było dobre. Gdy zmieniasz tylko typografię albo tylko odstępy, widzisz, co naprawdę pomogło.

**Jak użyć:** Kolejność, która zwykle się sprawdza: treść i kolejność sekcji, układ i odstępy, typografia, kolor, obrazy, na końcu ruch. Po każdym kroku zapisz wersję.

**Uważaj:** Dodawanie animacji do słabego układu to najczęstszy sposób na ukrycie problemu, który i tak wróci.

**Prompt:** Zmień wyłącznie [typografię, odstępy, kolor lub ruch]. Nie dotykaj układu, treści ani pozostałych wymiarów. Najpierw wymień trzy największe słabości w tym jednym wymiarze, potem je popraw i pokaż zrzut przed i po. Napisz, które wartości w tokens.css zmieniłeś.

**Źródła:** [Claude Cookbook, Prompting for frontend aesthetics](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics) · [prg.sh, Purple Gradient Website](https://prg.sh/ramblings/Why-Your-AI-Keeps-Building-the-Same-Purple-Gradient-Website)

### Krytyka po zrzucie (screenshot critique, visual QA)

Model, który widzi tylko kod, nie wie, że nagłówek łamie się na cztery linie. Zrzut zamienia ocenę „powinno działać” w ocenę tego, co widać.

**Jak użyć:** Poproś o zrzuty na szerokość 390 i 1280 px. Ocena ma mieć kolejność: co widzę w pierwszej sekundzie, czy wiem, co kliknąć, co jest nierówne, co jest zbędne. Dopiero potem poprawki. Dwie rundy zwykle wystarczą.

**Uważaj:** Model chętnie chwali własną pracę. Każ mu znaleźć konkretną liczbę wad i wskazać miejsce każdej z nich.

**Prompt:** Zrób zrzuty strony w szerokości 390 i 1280 px i obejrzyj je jak wymagający dyrektor artystyczny, który widzi je pierwszy raz. Napisz: 1) co przyciąga wzrok w pierwszej sekundzie i czy to jest właściwa rzecz, 2) pięć najpoważniejszych wad z miejscem na ekranie, 3) trzy elementy, które można usunąć, 4) czy tę stronę dałoby się podpisać nazwą innej firmy. Popraw wady od najpoważniejszej, zrób nowe zrzuty i porównaj.

**Źródła:** Wiedza ogólna.

### Ślady AI slopu i zamienniki (AI slop, anti-patterns)

Slop to wygląd, który powstaje, gdy nikt nie podjął decyzji. Pojedynczy ślad niczego nie przesądza, ale kilka naraz mówi odwiedzającemu, że stronę zrobił automat. Lista rozwija zestaw antywzorców projektu Impeccable.

**Jak użyć:** Zobacz, jak te ślady wyglądają, w rozdziale „AI slop: jak go rozpoznać i naprawić”. Potem przejdź tabelę po każdej większej zmianie. Nie wystarczy usunąć ślad, trzeba wstawić w jego miejsce decyzję.

| Ślad | Co zamiast |
|---|---|
| Gradient fioletowo-niebieski | Kolory pełne z jednej kombinacji, wzięte z tematu |
| Krem, szeryf i terakota | Tło o innej temperaturze i krój z uzasadnieniem |
| Prawie czarne tło z neonem i poświatą | Jasne tło albo ciemne z odcieniem tematu, bez poświaty |
| Inter, Roboto albo Space Grotesk z przyzwyczajenia | Krój wybrany do tematu, sprawdzony na „ąćęłńóśźż” |
| Tekst z gradientem | Skala, grubość albo pozycja |
| Wyśrodkowany hero i trzy karty z ikonami | Układ do lewej, prawdziwy zrzut, usługi jako lista |
| Karta w karcie | Odstęp i jedna linia |
| Wielka liczba z małym podpisem bez źródła | Liczba zmierzona, ze źródłem, albo jej brak |
| Mały napis wersalikami nad każdym nagłówkiem | Nagłówek, który sam mówi, o czym jest sekcja |
| Numery 01, 02, 03 bez kolejności | Numeracja tylko przy prawdziwym procesie |
| Fade-in na każdej sekcji | Jeden zaplanowany moment ruchu |
| Gruby kolorowy pasek z boku karty | Zmiana tła lub nic |
| Emoji jako ikony, ikony w kółkach | Jeden zestaw ikon albo brak ikon |
| Dwa równorzędne przyciski | Jedno główne CTA i link |
| „Bezproblemowo”, „kompleksowo”, „nowoczesne rozwiązania” | Fakt: czas, cena, zakres |

**Uważaj:** Zakaz bez zamiennika przesuwa model do następnego domyślnego stylu. Dlatego zawsze podawaj oba.

**Prompt:** Sprawdź tę stronę pod kątem śladów AI slopu z tabeli w handbooku: [wklej tabelę]. Dla każdego znalezionego śladu podaj miejsce, wyjaśnij, jakiej decyzji tu zabrakło, i zaproponuj zamiennik wynikający z BRIEF.md i DESIGN.md. Nie zamieniaj jednego frazesu na inny. Po mojej akceptacji wprowadź zmiany i pokaż zrzuty.

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns) · [Refactoring UI, 7 practical tips](https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886)

### Prompty naprawcze (repair prompts)

Często czujesz, że coś nie gra, ale nie wiesz, jak to nazwać. Te krótkie prompty zamieniają odczucie w polecenie, które dotyka przyczyny.

**Jak użyć:** Wybierz jeden, wklej ze zrzutem i poproś najpierw o diagnozę. Nie wysyłaj trzech naraz.

- **Za płasko:** Brakuje hierarchii. Zwiększ różnicę między nagłówkiem a tekstem do co najmniej 3 razy, wyróżnij jeden element na ekranie i przygasz resztę. Bez dodawania cieni.
- **Wygląda jak szablon:** Wskaż trzy miejsca, które pasowałyby do dowolnej firmy, i zastąp je czymś, co wynika z tematu: prawdziwym zdjęciem, układem albo faktem.
- **Za ciasno:** Podwój odstępy między grupami, zostaw odstępy wewnątrz grup. Usuń linie, które staną się zbędne.
- **Za pusto:** Nie dodawaj ozdób. Powiększ to, co najważniejsze, i przenieś dowód wyżej.
- **Za dużo się dzieje:** Usuń jedną trzecią elementów na pierwszym ekranie i uzasadnij każdy, który został.
- **Nie wiem, gdzie kliknąć:** Zostaw akcent tylko na jednym przycisku. Resztę akcji zamień na linki lub obrys.
- **Wygląda tanio:** Ogranicz paletę do trzech kolorów, wyrównaj krawędzie do jednej siatki, popraw kadry zdjęć i odstępy wokół tekstu w przyciskach.
- **Kolory się gryzą:** Ustal jeden kolor dominujący, jeden wspierający i jeden akcent. Pozostałe przesuń w stronę odcienia dominującego.
- **Nudno:** Wybierz jeden element i zrób go trzy razy odważniej, większy, w pełnym kolorze albo poza siatką. Reszta zostaje spokojna.
- **Tekst się źle czyta:** Ustaw 17 do 19 px, interlinię 1,5, najwyżej 68 znaków w wierszu i ciemniejszy kolor tekstu.
- **Na telefonie się sypie:** Pokaż zrzut 390 px, wypisz wszystko, co się łamie, wystaje lub jest za małe, i popraw bez zmiany wersji na komputer.
- **Animacje męczą:** Usuń wszystkie animacje wywołane przewijaniem. Zostaw reakcje na kliknięcie do 250 ms i jeden moment na wejściu.
- **Karty wszędzie:** Zamień połowę kart na zwykły układ z odstępami, listę albo tabelę.
- **Brzmi jak reklama:** Zamień każdy przymiotnik na fakt albo go usuń. Brakujące fakty oznacz [UZUPEŁNIJ].
- **Sekcje są takie same:** Zmień rytm: jedna sekcja na pełną szerokość, jedna wąska, jedna asymetryczna. Zachowaj wspólną siatkę.

**Prompt:** Mam wrażenie, że ta strona jest [za płaska, za ciasna, nudna, tania lub inne odczucie]. Na podstawie zrzutu podaj trzy możliwe przyczyny, od najbardziej prawdopodobnej, i dla każdej jedną konkretną zmianę z wartościami. Wprowadź tylko pierwszą zmianę i pokaż zrzut przed i po. Pozostałych nie ruszaj, dopóki nie odpowiem.

**Źródła:** [Refactoring UI, 7 practical tips](https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886) · [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns)

### Iteracja i wersje (iteration, design versioning)

Przy szybkiej pracy z modelem łatwo stracić wersję, która była najlepsza. Zapis po każdym udanym kroku pozwala eksperymentować bez strachu.

**Jak użyć:** Zapisuj zmianę po każdym wymiarze, z opisem decyzji, i odkładaj zrzut do folderu `zrzuty/` z datą. Gdy trzecia poprawka tego samego miejsca nie pomaga, wróć do ostatniej dobrej wersji i zmień polecenie, a nie kod.

**Uważaj:** Dokładanie poprawek na poprawki zostawia martwe style. Po każdej większej rundzie poproś o usunięcie nieużywanego kodu.

**Prompt:** Trzy próby poprawienia [miejsce] nie dały efektu. Wróć do wersji [nazwa lub data]. Napisz, co próbowaliśmy, dlaczego nie zadziałało i jaki błąd był w założeniu. Zaproponuj dwa inne podejścia do problemu, bez kodu, i poczekaj na wybór.

**Źródła:** Wiedza ogólna.

### Kiedy brać gotowe komponenty (component libraries, headless UI)

Niektóre elementy są trudne nie z powodu wyglądu, tylko zachowania: listy rozwijane, okna dialogowe, kalendarze, pola z podpowiedziami. Gotowe biblioteki bez narzuconego wyglądu mają już rozwiązaną klawiaturę i czytniki ekranu.

**Jak użyć:** Zachowanie weź z biblioteki, a wygląd ze swoich tokenów. Sam pisz przyciski, karty, sekcje i układ, bo na nich widać charakter. Przed instalacją sprawdź, czy natywny `<dialog>`, `<details>` albo popover nie wystarczy.

**Przykłady:** Open Props i Radix Colors sprawdzają się jako baza wartości oraz shadcn/ui i Bits UI jako szkielet dla komponentów.

**Uważaj:** Domyślny wygląd shadcn/ui sam stał się rozpoznawalnym szablonem. Podmień promień, krój, odstępy i cienie, zanim zbudujesz drugi ekran.

**Prompt:** Potrzebuję w projekcie [lista elementów]. Dla każdego oceń, czy wystarczy natywny HTML, czy warto wziąć bibliotekę bez stylów, czy napisać własny komponent. Uwzględnij obsługę klawiatury, czytnik ekranu, wagę i utrzymanie. Potem podłącz wybrane elementy do tokens.css tak, żeby nie było widać domyślnego wyglądu biblioteki.

**Źródła:** [Chrome, What's new in web UI](https://developer.chrome.com/blog/new-in-web-ui-io26) · [shadcn/ui](https://ui.shadcn.com/) (nieotwarte) · [Base UI](https://base-ui.com/) (nieotwarte)

## Treść i materiały

Styl niesie stronę przez sekundę, potem decyduje to, co na niej jest.

### Teksty bez waty (plain copy, UX writing)

Model pisze gładko i ogólnie, bo nie zna faktów. Tekst przekonuje dopiero wtedy, gdy zawiera coś, czego konkurencja nie może po prostu skopiować: czas, cenę, zakres, nazwę miejsca, ograniczenie.

**Jak użyć:** Zacznij od surowych faktów, a dopiero potem proś o zdania. Przycisk mówi, co się stanie: „Umów bezpłatną wycenę”, a nie „Dowiedz się więcej”. Komunikat o błędzie mówi, co się stało i co zrobić.

**Przykłady:** „Odpowiadam w 2 dni robocze” zamiast „szybka komunikacja”. Evil Martians opisują zmianę przycisku z „Build with us” na „Hire Martians”, po której klikalność wzrosła z 1,3% do 2,0%.

**Uważaj:** Zmyślone opinie i statystyki to najgorszy rodzaj waty, bo podważają resztę strony. Brak danych oznacz i uzupełnij.

**Prompt:** Napisz teksty sekcji [nazwa] wyłącznie z tych faktów: [lista]. Zakazane słowa: bezproblemowo, kompleksowo, innowacyjny, nowoczesne rozwiązania, wyjątkowy, pasja. Zdania do 20 słów. Każdy nagłówek ma mieć sens bez czytania akapitu pod nim. Brakujące informacje wstaw jako [UZUPEŁNIJ: co]. Na końcu wypisz zdania, które mogłaby użyć dowolna inna firma, i popraw je.

**Źródła:** [Evil Martians, How to kill conversions](https://evilmartians.com/chronicles/how-to-kill-conversions-on-your-developer-tool-landing-page) · [NN/g, Homepage design principles](https://nngroup.com/articles/homepage-design-principles/)

### Prawdziwe materiały (real photos, real screenshots)

Prawdziwe zdjęcie lokalu albo zrzut działającej aplikacji robi więcej niż najlepsza ilustracja, bo jest dowodem. Kierunek, który stoi na materiałach, trzeba zacząć od ich zebrania, a nie od makiety.

**Jak użyć:** Poproś klienta o 10 zdjęć z telefonu według krótkiej listy: wejście, wnętrze, ludzie przy pracy, detal, efekt. Fotografuj w dzień, przy oknie, w poziomie i w pionie. Ujednolić je można jednym kadrem i lekką korektą barwy.

**Uważaj:** Zdjęcie stockowe z uściskiem dłoni od razu obniża zaufanie. Każda osoba na zdjęciu musi zgodzić się na publikację.

**Prompt:** Przygotuj dla klienta [branża] listę 10 ujęć do zrobienia telefonem. Dla każdego podaj: co pokazać, po co to jest na stronie, orientację, porę dnia i częsty błąd. Pisz prostym językiem, żeby dało się to wysłać SMS-em. Dodaj, które ujęcia są konieczne do hero, a które mogą dojść później.

**Źródła:** [NN/g, Homepage design principles](https://nngroup.com/articles/homepage-design-principles/) · [Marketing Examples, przewodnik po landing page](https://marketingexamples.com/landing-page/guide)

### Obrazy z generatora (AI imagery)

Generator sprawdza się przy tłach, fakturach, abstrakcji i obrazach pomysłu. Nie nadaje się do pokazywania produktu, ludzi, lokalu ani efektów pracy, bo wtedy obraz udaje dowód.

**Jak użyć:** Opisz jeden wspólny język dla wszystkich obrazów: technika, światło, paleta z tokenów, kadr, ziarno. Generuj całą serię naraz i odrzuć te, które nie pasują do pozostałych. Zostaw spokojne miejsce na tekst.

**Uważaj:** Błyszczące kule 3D, świecące sieci i plastikowe postacie zdradzają źródło od razu. Sprawdź też dłonie, napisy i odbicia.

**Prompt:** Napisz wspólny opis stylu dla serii [liczba] ilustracji na stronę [temat], a potem prompt do każdej z nich. Wspólne cechy: technika [np. druk ryzograficzny, akwarela, fotografia makro], światło [kierunek], paleta [hexy], kadr z wolnym miejscem po [strona]. Unikaj: połysku 3D, neonów, twarzy, napisów. Wskaż, w których miejscach strony obraz z generatora byłby nieuczciwy i trzeba prawdziwego zdjęcia.

**Źródła:** Wiedza ogólna.

### Ikony z jednego zestawu (icon set, icon consistency)

Ikona pomaga, gdy przyspiesza rozpoznanie: lupa, koszyk, menu. Przy trzech abstrakcyjnych zaletach jest tylko ozdobą. Spójność bierze się z jednego zestawu, jednej grubości linii i jednego rozmiaru.

**Jak użyć:** Wybierz jeden zestaw i jeden rozmiar w danym kontekście, na przykład 20 px w przyciskach i 24 px w menu. Dopasuj grubość linii do grubości pisma. Poza kilkoma powszechnymi symbolami dodawaj podpis.

**Uważaj:** Refactoring UI ostrzega przed powiększaniem ikon narysowanych na 16 do 24 px, bo wyglądają topornie. Unikaj emoji i ikon w kolorowych kółkach.

**Prompt:** Przejrzyj wszystkie ikony w projekcie. Usuń te, które niczego nie wyjaśniają, a pozostałe zamień na zestaw [Lucide, Phosphor lub Tabler] w jednej grubości linii. Ustal rozmiary dla przycisków, menu i list jako tokeny. Ikona bez podpisu ma mieć nazwę dla czytnika ekranu, ozdobna ma być przed nim ukryta. Pokaż listę zmian.

**Źródła:** [Refactoring UI, 7 practical tips](https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886)

## Przegląd i oddanie

Tu odróżnia się prototyp od strony, którą można pokazać klientowi.

### Stany i przypadki brzegowe (UI states, edge cases)

Model pokazuje szczęśliwą ścieżkę: pełne dane, szybki internet, krótkie nazwy. Prawdziwi ludzie trafiają na puste listy, zerwane połączenie i nazwę firmy na 60 znaków.

**Jak użyć:** Dla każdego ekranu wypisz stany: pusty, ładowanie, częściowy, pełny, błąd, brak dostępu, offline. Testuj brzydkimi danymi: polskie znaki, 0 i 10 000 rekordów, bardzo długie słowa. Zamiast okna „Czy na pewno?” daj cofnięcie.

**Uważaj:** Szkielet bez limitu czasu może migać w nieskończoność. Po około 10 do 15 sekundach pokaż błąd i ponowienie.

**Prompt:** Dla ekranu [nazwa] przygotuj tabelę wszystkich stanów: pusty, ładowanie, częściowe dane, pełny, błąd, brak dostępu, offline. Dla każdego podaj, co widzi użytkownik, tekst i akcję. Zaimplementuj brakujące stany i dodaj je do strony podglądu z trudnymi danymi: „Przedsiębiorstwo Usługowo-Handlowe Świętosławskich”, 0 rekordów, 10 000 rekordów, kwota ujemna.

**Źródła:** [AWS Builder Center, loading feedback](https://builder.aws.com/content/3M2CqltW6KlyigfOOolCKaohj0D/stop-treating-a-spinner-as-a-default-design-loading-feedback-by-how-long-the-wait-is) · [prg.sh, Purple Gradient Website](https://prg.sh/ramblings/Why-Your-AI-Keeps-Building-the-Same-Purple-Gradient-Website)

### Przegląd na telefonie (mobile review)

Klient małej firmy zwykle otwiera link na telefonie, często z komunikatora. Zwężone okno przeglądarki nie pokazuje klawiatury, zasięgu kciuka ani wolnego łącza.

**Jak użyć:** Sprawdź na prawdziwym telefonie: czy oferta i CTA widać bez przewijania, czy klawiatura nie zasłania pola, czy numer telefonu dzwoni po dotknięciu, czy nic nie przewija się w bok. Testuj szerokości 360 i 390 px oraz powiększoną czcionkę systemu.

**Uważaj:** Ukrywanie ważnych funkcji na telefonie to nie jest dopasowanie. Zmień układ, zostaw możliwości.

**Prompt:** Sprawdź stronę w szerokości 360 i 390 px. Szukaj: przewijania w bok, tekstu mniejszego niż 16 px w polach, celów dotyku mniejszych niż 44 px, przyklejonych pasków zasłaniających treść, nagłówków dłuższych niż cztery linie, zdjęć z uciętym tematem. Podaj listę z miejscami, popraw i dołącz zrzuty całej strony przed i po.

**Źródła:** [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns) · [W3C, What's New in WCAG 2.2](https://w3.org/WAI/standards-guidelines/wcag/new-in-22/)

### Przegląd dostępności dla vibe codera (accessibility review)

Dostępność to te same decyzje, które pomagają każdemu w słońcu, w pośpiechu i z jedną wolną ręką. Automat wykryje część problemów, resztę znajdziesz klawiaturą.

**Jak użyć:** Odłóż mysz i przejdź stronę klawiszem Tab. Musisz widzieć, gdzie jesteś, i móc wszystko uruchomić. Potem powiększ stronę do 200%. WCAG 2.2 na poziomie AA wymaga celów co najmniej 24 na 24 px, z wyjątkami, a w praktyce celuj w 44 px.

**Uważaj:** `outline: none` bez zamiennika odcina użytkowników klawiatury. Atrybuty ARIA dodane na oślep potrafią pogorszyć sytuację, więc zacznij od właściwego elementu HTML.

**Prompt:** Zrób przegląd dostępności tej strony według WCAG 2.2 AA. Sprawdź: kolejność nagłówków, etykiety pól, kontrast każdej pary kolorów z wyliczoną wartością, obsługę klawiaturą, widoczny focus, który nie chowa się pod paskiem, teksty alternatywne i prefers-reduced-motion. Wyniki podziel na: blokuje użytkownika, utrudnia, kosmetyka. Popraw dwie pierwsze grupy. Napisz, czego nie da się sprawdzić bez człowieka.

**Źródła:** [W3C, What's New in WCAG 2.2](https://w3.org/WAI/standards-guidelines/wcag/new-in-22/)

### Wydajność strony (web performance)

Wolna strona psuje nawet dobry design. Na zwykłej stronie firmowej winne są prawie zawsze trzy rzeczy: ciężkie zdjęcia, za dużo krojów pisma i skrypty dołożone przy okazji.

**Jak użyć:** Zdjęcia zapisuj w AVIF lub WebP i w kilku szerokościach, podawaj wymiary, żeby układ nie skakał, a obrazy poniżej pierwszego ekranu ładuj leniwie. Zostaw najwyżej dwa kroje i potrzebne grubości z zestawem znaków latin-ext. Celuj w minimum 90 w Lighthouse na telefonie.

**Uważaj:** Obraz w hero nie może mieć leniwego ładowania. Biblioteka animacji dla jednego efektu to zły interes, bo często wystarczy CSS.

```html
<img src="lokal-800.webp"
     srcset="lokal-480.webp 480w, lokal-800.webp 800w, lokal-1600.webp 1600w"
     sizes="(max-width: 700px) 100vw, 50vw"
     width="1600" height="1067" fetchpriority="high"
     alt="Wnętrze salonu z trzema stanowiskami przy oknie">
```

**Prompt:** Zmierz tę stronę w Lighthouse dla telefonu i podaj wynik oraz pięć największych kosztów w kilobajtach. Zaproponuj zmiany od najtańszej do najdroższej, z przewidywanym zyskiem. Wprowadź te, które nie zmieniają wyglądu: formaty i rozmiary zdjęć, wymiary obrazów, ograniczenie krojów, odłożenie skryptów. Zmierz ponownie i pokaż oba wyniki, nawet jeśli poprawa jest mała.

**Źródła:** Wiedza ogólna.

### Checklista przed oddaniem (pre-launch checklist)

Lista zawiera też rzeczy, które łatwo przeoczyć tuż przed publikacją. Każdy punkt da się odpowiedzieć „tak” albo „nie”.

**Jak użyć:** Przejdź listę na opublikowanej wersji testowej, a nie na swoim komputerze.

- Kolory, odstępy, promienie i czasy animacji pochodzą z tokenów.
- Na każdym ekranie jest dokładnie jedno CTA w kolorze akcentu.
- Każdy przycisk ma stany hover, focus, pressed, disabled i loading.
- Każda akcja daje reakcję w ciągu 100 ms.
- Formularz pokazuje błędy pod polem, ludzkim językiem, i nie kasuje wpisanych danych.
- Puste stany, błędy sieci i ładowanie są zaprojektowane.
- `prefers-reduced-motion` działa.
- Kontrast tekstu wynosi minimum 4,5:1, a cel dotyku minimum 44 px.
- Nie ma fioletowo-niebieskiego gradientu, emoji jako ikon ani wyśrodkowanych trzech kart.
- Teksty nie mają waty, a liczby i opinie są prawdziwe.
- Zdjęcia i zrzuty są prawdziwe i mają opisy alternatywne.
- Lighthouse pokazuje minimum 90 za wydajność i dostępność na telefonie.
- Formularz naprawdę wysyła wiadomość i ktoś ją odbiera.
- Strona ma tytuł, opis, ikonę i obrazek do udostępniania w Messengerze.
- Strona 404, polityka prywatności i dane firmy są na miejscu.
- W kodzie i treści nie został żaden znacznik [UZUPEŁNIJ].

**Uważaj:** Punkt odhaczony „bo model tak napisał” nie jest sprawdzony. Poproś o zrzut albo wynik.

**Prompt:** Przejdź po kolei tę checklistę na stronie [adres wersji testowej]: [wklej listę]. Przy każdym punkcie napisz tak, nie albo nie sprawdziłem, i podaj dowód: zrzut, wartość albo plik. Nie zaliczaj niczego na podstawie samego kodu, jeśli da się to zobaczyć na stronie. Na końcu wypisz tylko to, co blokuje publikację.

**Źródła:** wiedza ogólna.

### Przekazanie strony klientowi (client handoff)

Klient nie kupuje kodu, tylko stronę, która działa bez Ciebie. Dobre przekazanie zmniejsza liczbę telefonów i zostawia wrażenie porządku.

**Jak użyć:** Pokaż stronę na telefonie klienta i poproś, żeby sam wykonał główną akcję. Potem przekaż jedną stronę instrukcji: jak zmienić tekst i zdjęcie, kto jest właścicielem domeny i kont, co robić przy awarii, co jest w cenie, a co jest dodatkowe.

**Uważaj:** Domena i konta powinny należeć do klienta. Haseł nie wysyłaj zwykłą wiadomością, użyj menedżera haseł.

**Prompt:** Przygotuj dla klienta [firma] jednostronicową instrukcję obsługi strony. Odbiorca nie zna się na technice. Zawrzyj: jak zmienić godziny, cenę i zdjęcie, gdzie trafiają wiadomości z formularza, do kogo należy domena i hosting, co zrobić, gdy strona nie działa, i co obejmuje opieka po oddaniu. Brakujące dane oznacz [UZUPEŁNIJ]. Nie wpisuj żadnych haseł.

**Źródła:** Wiedza ogólna.

## Filmy i wykłady

- [How to make AI-built websites actually look good](https://www.youtube.com/watch?v=QgX6vq4cYV8) | Kevin Powell | poprawianie stron zbudowanych z AI
- [Why everyone can tell you're a vibe coder](https://www.youtube.com/watch?v=NHOCPS1G1xw) | Kole Jain | po czym widać brak decyzji projektowych
- [5 SaaS UI/UX mistakes that SCREAM you Vibe Code](https://www.youtube.com/watch?v=PDcQJOPby1k) | Kole Jain | typowe błędy w aplikacjach
- [The one thing vibe coding CAN'T fix about your website](https://www.youtube.com/watch?v=RCneB_MQ7qs) | Kole Jain | granice pracy z modelem
- [Using Claude Design 2.0 to NOT Produce SLOP](https://www.youtube.com/watch?v=YSYqFBq68Wk) | DesignCourse | praca nad stylem w Claude Design
- [Chef VS Pro Designer Building a Website With AI](https://www.youtube.com/watch?v=cHiFRlzlE5U) | Flux Academy | co wnosi oko projektanta
- [Specs Are The New Source Code](https://www.youtube.com/watch?v=YNe4dJxvT8U) | NNgroup | specyfikacja jako główny efekt pracy
- [The UI Screens You Forgot to Design](https://www.youtube.com/watch?v=3OxMNHG4usM) | Sajid | stany i ekrany poza szczęśliwą ścieżką

## Czytaj dalej

- [Prompting for frontend aesthetics](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics) | Claude Cookbook | gotowy prompt na typografię, kolor, ruch i tła
- [Specyfikacja DESIGN.md](https://raw.githubusercontent.com/google-labs-code/design.md/main/docs/spec.md) | google-labs-code | pełny opis formatu
- [Impeccable, Anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns) | pbakaus | lista antywzorców z zamiennikami
- [Why Your AI Keeps Building the Same Purple Gradient Website](https://prg.sh/ramblings/Why-Your-AI-Keeps-Building-the-Same-Purple-Gradient-Website) | prg.sh | skąd bierze się domyślny wygląd
- [Design.md: the one standard file](https://uxdesign.cc/design-md-the-one-standard-file-carries-your-visual-identity-for-humans-and-agents-9058d5b39d9b) (nieotwarte) | UX Collective | rola pliku w zespole
