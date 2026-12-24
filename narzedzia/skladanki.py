# Składanki 1280x800 z surowych zrzutów: pary, serie klatek i opisane strony. Wynik: praw/s-*.jpg
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from contextlib import contextmanager
@contextmanager
def blok():  # brak zrzutu pomija jedną składankę, a nie całą resztę
    try:yield
    except FileNotFoundError as e:print("pominięta składanka, brak",e.filename)
F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
BG,INK,ACC='#eceee6','#1b2418','#f15a30'
def I(n):return Image.open(f'praw/{n}.jpg').convert('RGB')
def P():S=Image.new('RGB',(1280,800),BG);return S,ImageDraw.Draw(S)
def dop(a,w,h):a=a.copy();a.thumbnail((w,h),Image.LANCZOS);return a
def rowne(out,el,podp,w=None):  # równe kadry w rzędzie/siatce z podpisami
    S,d=P();n=len(el);kol=2 if n==4 else n;wi=(1280-24*(kol+1))//kol;wie=(n+kol-1)//kol
    hi=max(dop(a,wi,700).height for a in el);razem=wie*(hi+64);y0=(800-razem)//2
    for i,a in enumerate(el):
        a=dop(a,wi,700);x=24+i%kol*(wi+24);y=y0+i//kol*(hi+64);d.text((x,y+6),podp[i],font=F(24 if kol<3 else 20),fill=INK);S.paste(a,(x,y+44))
    S.save(f'praw/{out}.jpg',quality=90)
def cz(a,x,y,w,h):return a.crop((x,y,x+w,y+h))
# test pięciu sekund: hero, to samo rozmyte, odpowiedzi
def test5(out,n,odp):
    a=I(n);S,d=P();m=dop(a,604,400);S.paste(m,(24,96));S.paste(dop(a.filter(ImageFilter.GaussianBlur(14)),604,400),(652,96))
    d.text((24,48),'0 do 5 sekund: patrzysz',font=F(26),fill=INK);d.text((652,48),'po zasłonięciu: co zostaje',font=F(26),fill=INK)
    for i,(p,o) in enumerate(odp):
        y=520+i*86;d.text((24,y),p,font=F(24,0),fill='#56614f');d.text((330,y-4),o,font=F(30),fill=INK)
    S.save(f'praw/{out}.jpg',quality=90)
with blok():test5('s-test-wise','wise-0',[('Co to jest?','przelewy za granicę'),('Dla kogo?','dla każdego, kto wysyła pieniądze'),('Co mam zrobić?','założyć konto albo policzyć kwotę')])
with blok():test5('s-test-playdate','pl-playdate',[('Co to jest?','mała żółta konsola'),('Dla kogo?','dla kogoś, kto lubi gry i gadżety'),('Co mam zrobić?','kupić, 199 dolarów, jest w sklepie')])
# szkielet: strona pocięta na kolumny, sekcje podpisane
def szkielet(out,n,H,sek,kol):
    a=I(n).crop((0,0,1280,H));k=(1280-24)/kol;skala=(k-150)/1280;ph=int(740/skala);S,d=P()
    for c in range(kol):
        if c*ph>=H:break
        fr=a.crop((0,c*ph,1280,min(H,(c+1)*ph)))
        if fr.height<5:continue
        x=int(24+c*k);S.paste(fr.resize((int(1280*skala),max(1,int(fr.height*skala)))),(x,30))
        for y,t in sek:
            if c*ph<=y<(c+1)*ph:
                yy=30+int((y-c*ph)*skala);xx=x+int(1280*skala)+6;d.line((x,yy,xx+120,yy),fill=ACC,width=3)
                for j,l in enumerate(t.split('\n')):d.text((xx,yy+5+j*19),l,font=F(15),fill=INK)
    S.save(f'praw/{out}.jpg',quality=91)
with blok():szkielet('s-szkielet-hey','d-hey',10317,[(0,'1. Obietnica\nCo to jest?'),(1130,'2. Opinie\nCzy inni ufają?'),(2280,'3. Funkcja\nCo zyskam?'),(3230,'4. Funkcja\nna sekcję'),(4120,'5. I kolejna'),(5010,'6. Rytm trwa'),(5960,'7. Kalendarz'),(6850,'8. List szefa\nKto to robi?'),(8800,'9. Mocny kolor\nCTA'),(9380,'10. Stopka')],3)
with blok():szkielet('s-szkielet-wise','d-wise',10982,[(0,'1. Kalkulator\nIle dostanę?'),(1580,'2. Trzy powody'),(2500,'3. Porównanie\nCzy to taniej?'),(3620,'4. Co jeszcze'),(4600,'5. Czy to\nbezpieczne?'),(5380,'6. Opinie'),(6030,'7. Dla firm'),(6820,'8. Aplikacja'),(7750,'9. Kraje'),(9500,'10. Stopka')],3)
# źródło ruchu: trzy wejścia, trzy nagłówki
with blok():rowne('s-zrodlo-wise',[I('wise-0'),I('n-swpoland'),I('n-swbiznes'),I('wisepl-0')],['wpisuje „wise”: ogólna obietnica','szuka przelewu do Polski: kwota w złotych','prowadzi firmę: konto firmowe','pyta o koszty: strona o opłatach'])
# długość strony, ta sama skala
with blok():
    S,d=P();x=26;k=0.112;W=int(1280*k);T=5900
    for n,h,t,u,ile in [('ghostty',800,'Ghostty','1 ekran',1),('duolingo',7641,'Duolingo','10 ekranów',2),('wise',10982,'Wise','14 ekranów',2),('airpods',29141,'AirPods Pro','36 ekranów',2)]:
        a=I('d-'+n);d.text((x,24),t,font=F(24),fill=INK);d.text((x,58),u,font=F(18,0),fill='#56614f')
        for i in range(ile):
            q=a.crop((0,i*T,1280,min(h,(i+1)*T)));q=q.resize((W,int(q.height*k)),Image.LANCZOS);S.paste(q,(x,98));x+=W+8
        if ile==1:x+=20
        x+=26
    d.text((x-2*W-42,768),'a to dopiero 15 z 36 ekranów',font=F(16),fill=ACC)
    S.save('praw/s-dlugosc.jpg',quality=90)
with blok():rowne('s-pin-airpods',[I(f'pin-apple_com_airpods_pro_-0{i}') for i in range(4)],['1. przewijasz, a obraz stoi','2. słuchawka się obraca','3. obudowa robi się przezroczysta','4. pojawia się nowy opis'])
with blok():rowne('s-pin-vision',[I(f'pin-apple_com_apple_vision_p-0{i}') for i in range(4)],['1. zdjęcie stoi w miejscu','2. tekst wjeżdża na nie','3. zdjęcie znika we mgle','4. zostaje sam tekst'])
with blok():rowne('s-pin-kino',[I(f'pin-apple_com_apple_vision_p-1{i}') for i in range(4)],['1. fotel i mały ekran','2. kamera się cofa','3. tytuł odjeżdża','4. wchodzi nowa scena'])
with blok():rowne('s-wolno',[I('w-gov-1'),I('w-gov-2'),I('w-mailchimp-1'),I('w-mailchimp-2')],['GOV.UK po 2 s: bez tekstu','GOV.UK po 2,6 s: gotowe','Mailchimp po 2,5 s: bez ocen','Mailchimp po 3,9 s: gotowe'])
def pare(out,k,t,u=('komputer','telefon')):
    S,d=P();a=dop(I(k),850,560);b=dop(I(t),400,690);S.paste(a,(24,130));S.paste(b,(910+(346-b.width)//2,70));d.text((24,82),u[0],font=F(24),fill=INK);d.text((910+(346-b.width)//2,28),u[1],font=F(24),fill=INK);S.save(f'praw/{out}.jpg',quality=90)
with blok():pare('s-dwa-stripe','stripe-0','mob-stripe-0')
with blok():pare('s-dwa-wise','wise-0','mob-wise-0')
with blok():pare('s-dwa-duolingo','duolingo-0','mob-duolingo-0')
with blok():pare('s-dwa-gumroad','gumroad-0','mob-gumroad-0')
def pol(out,n):
    a,b=I(f't-{n}-light'),I(f't-{n}-dark');a.paste(b.crop((640,0,1280,800)),(640,0));a.save(f'praw/{out}.jpg',quality=90)
with blok():pol('s-motyw-vercel','vercel')
with blok():pol('s-motyw-radix','radix')
with blok():pol('s-motyw-shadcn','shadcn')
# kadry z całych stron
with blok():h=I('d-hey');h.crop((0,7060,1280,7860)).save('praw/s-list-hey.jpg',quality=90)
with blok():w=I('d-wise');w.crop((0,3650,1280,4450)).save('praw/s-powody-wise.jpg',quality=90)
# odmiany przycisków w jednym kadrze
with blok():
    S=Image.new('RGB',(1280,800),'#fff')
    for i,n in enumerate(['default','outline','secondary','ghost','destructive','link']):
        a=I('prz-'+n);w,h=a.size;S.paste(a.crop((w//2-70,h//2-45,w//2+70,h//2+45)).resize((420,270),Image.LANCZOS),(5+i%3*427,120+i//3*280))
    S.save('praw/k-przyciski.jpg',quality=92)
