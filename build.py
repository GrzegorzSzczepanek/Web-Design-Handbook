"""Składa handbook: tresc/*.md + dane/*.json -> site/dane/ i obsidian/.
Użycie: python3 build.py [katalog] [--filmy]   (--filmy dociąga miniatury YouTube do site/img)"""
import re,json,glob,os,sys,shutil,unicodedata,urllib.request
from concurrent.futures import ThreadPoolExecutor
A=[a for a in sys.argv[1:] if not a.startswith('--')];os.chdir(A[0] if A else os.path.dirname(os.path.abspath(__file__)))
BL=[];OST=[]
REZ={'start','palety','wada','marki','biblioteka','slownik','galeria','settings','sidebar','customize','upgrade','downloads'}
def slug(s):
    s=unicodedata.normalize('NFKD',s.lower().replace('ł','l')).encode('ascii','ignore').decode()
    s=re.sub(r'[^a-z0-9]+','-',s).strip('-')[:48].strip('-') or 'haslo'
    return s+'-h' if s in REZ or re.match(r'(r|wada|paleta|marka|comment)-',s) else s
LINK=re.compile(r'\[((?:[^\[\]]|\[[^\]]*\])+)\]\(((?:[^()\s]|\([^()]*\))+)\)( \(nieotwarte\))?')
def linki(v,gdzie):
    o=[]
    for t,u,n in LINK.findall(v):
        if not re.match(r'https?://[^\s]+\.[a-z]{2,}',u): BL.append(f'{gdzie}: zły URL {u}')
        o.append({'t':t,'u':u,**({'n':1} if n else {})})
    return o
def pozycja(l,gdzie):
    q=[x.strip() for x in re.split(r'\s+\|\s+',l[2:].strip())];m=linki(q[0],gdzie)
    return {'t':m[0]['t'] if m else re.sub(r'[*_]','',q[0]),'u':m[0]['u'] if m else '','d':[x for x in q[1:] if x],**({'n':1} if m and m[0].get('n') else {})}
R=[];seen={}
for f in sorted(glob.glob('tresc/[0-9][0-9]-*.md')):
    n=os.path.basename(f)[:2];c={'n':n,'t':'','intro':'','sek':[]};sek=None;h=None;fence=None;buf=[]
    def tekst(s):
        s=s.strip('\n')
        if not s.strip(): return
        if h is not None: h['md']+=('\n\n' if h['md'] else '')+s
        elif sek is not None: sek['i']+=('\n\n' if sek['i'] else '')+s
        else: c['intro']+=(' ' if c['intro'] else '')+s.replace('\n',' ')
    def zrzuc():
        s='\n'.join(buf);buf.clear();tekst(s)
    for nr,l in enumerate(open(f,encoding='utf-8').read().split('\n'),1):
        if fence is not None:
            if l.strip()=='```':
                if fence[0] in('demo','slop','krok','inny'):
                    if h is None: BL.append(f'{f}:{nr}: demo poza hasłem')
                    else:
                        d='\n'.join(fence[2])
                        for zle in (r'<script',r'\son\w+=',r'<img',r'<iframe',r'url\(\s*["\']?http',r'@import',r'(?:^|[}\s,])(?:html|body|:root)\s*[{,]'):
                            if re.search(zle,d,re.I): OST.append(f'{h["id"]}: demo zawiera {zle}')
                        if fence[0]=='slop': h['slop']=d;h['sfonty']=fence[1]
                        elif fence[0]=='krok': h.setdefault('kroki',[]).append({'n':fence[5],'d':d,'f':fence[1]})
                        elif fence[0]=='inny': h['inny']=d;h['ifonty']=fence[1]
                        elif 'demo' in h: OST.append(f'{h["id"]}: drugie demo pominięte')
                        else:
                            h['demo']=d;h['fonty']=fence[1]
                            if fence[4]: h['wsk']=fence[4]
                            if fence[5]: h['po']=fence[5]
                else: buf+=['```'+fence[1]]+fence[2]+['```']
                fence=None
            else: fence[2].append(l)
            continue
        m=re.match(r'\s*```(\w*)(.*)$',l)
        if m:
            if m.group(1) in('demo','slop','krok','inny'):
                zrzuc();q=re.search(r'fonts="([^"]*)"',m.group(2));w=re.search(r'wsk="([^"]*)"',m.group(2));nz=re.search(r' n="([^"]*)"',m.group(2));fence=(m.group(1),q.group(1) if q else '',[],nr,w.group(1) if w else '',nz.group(1) if nz else '')
            else: fence=('kod',m.group(1),[],nr)
            continue
        if l.startswith('### '):
            zrzuc();s=l[4:].strip();m=re.match(r'(.*?) \(([^()]*)\)$',s);pl,en=m.groups() if m else (s,'')
            k=slug(pl)
            if pl.lower() in seen: BL.append(f'{f}:{nr}: powtórzona nazwa „{pl}” (też w {seen[pl.lower()]})')
            uz={x['id'] for r in R+[c] for s2 in r['sek'] for x in s2['h']}
            if k in uz: k=k+'-'+n
            while k in uz: k+='x'
            seen[pl.lower()]=n
            if sek is None: sek={'t':'','i':'','h':[],'l':[]};c['sek'].append(sek)
            h={'id':k,'pl':pl,'en':en,'md':'','prompt':'','z':[]};sek['h'].append(h)
        elif l.startswith('## '):
            zrzuc();h=None;sek={'t':l[3:].strip(),'i':'','h':[],'l':[]};c['sek'].append(sek)
        elif l.startswith('# ') and not c['t']: c['t']=l[2:].strip()
        elif h is None and sek is not None and l.startswith('- ') and (LINK.match(l[2:]) or ' | ' in l): zrzuc();sek['l'].append(pozycja(l,f'{f}:{nr}'))
        elif not l.strip(): buf.append('')
        else: buf.append(l)
    if fence: BL.append(f'{f}:{fence[3]}: niezamknięty blok ```')
    zrzuc();c['t']=c['t'] or n;R.append(c)
    for s in c['sek']:
        for h2 in s['h']:
            # wyjmij prompt i źródła z treści, pomijając bloki kodu
            cz=re.split(r'(```.*?```)',h2['md'],flags=re.S);o=[]
            for x in cz:
                if not x.startswith('```'):
                    m=re.search(r'\*\*Prompt:\*\*\s*(.*?)(?=\n\s*\n\*\*|\Z)',x,re.S)
                    if m: h2['prompt']=re.sub(r'\s*\n\s*',' ',m.group(1)).strip();x=x[:m.start()]+x[m.end():]
                    m=re.search(r'\*\*Źródła?:\*\*\s*(.*?)(?=\n\s*\n\*\*|\Z)',x,re.S)
                    if m: h2['z']=linki(m.group(1),h2['id']);x=x[:m.start()]+x[m.end():]
                o.append(x)
            h2['md']=re.sub(r'\n{3,}','\n\n',''.join(o)).strip()
            linki(re.sub(r'```.*?```','',h2['md'],flags=re.S),h2['id'])
            if not h2['prompt']: OST.append(f'{h2["id"]}: brak promptu')
            if not h2['z']: OST.append(f'{h2["id"]}: brak źródeł')
H=[(c,s,h) for c in R for s in c['sek'] for h in s['h']]
def dane(n):
    p=f'dane/{n}.json'
    if not os.path.exists(p): OST.append(f'brak {p}');return []
    try: return json.load(open(p,encoding='utf-8'))
    except Exception as e: BL.append(f'{p}: {e}');return []
W,P,M,Z=dane('wada'),dane('palety'),dane('marki'),dane('zadania') if os.path.exists('dane/zadania.json') else []
HEX=re.compile(r'#[0-9a-fA-F]{6}$')
for p in P:
    for r in 'bg sf tx mu ac on a2 ln'.split():
        if not HEX.match(str(p.get(r,''))): BL.append(f'paleta {p.get("id")}: rola {r} = {p.get(r)}')
for m in M: m['k']=[[a,b] for a,b in m['k'] if HEX.match(b) or BL.append(f'marka {m["id"]}: {b}')]
def lum(x):
    v=[int(x[i:i+2],16)/255 for i in(1,3,5)];v=[a/12.92 if a<=.04045 else((a+.055)/1.055)**2.4 for a in v];return .2126*v[0]+.7152*v[1]+.0722*v[2]
def kon(a,b): a,b=sorted((lum(a),lum(b)));return (b+.05)/(a+.05)
for p in P:
    try:
        for a,b,mn in(('tx','bg',4.5),('tx','sf',4.5),('mu','bg',4.5),('on','ac',4.5)):
            if kon(p[a],p[b])<mn: OST.append(f'paleta {p["id"]}: {a}/{b} {kon(p[a],p[b]):.2f}')
    except Exception: pass
zad=[]
for z in Z:
    q=[next((h['id'] for _,_,h in H if h['pl'].lower().startswith(x.lower()) or h['id']==x),None) for x in z['h']]
    for a,b in zip(z['h'],q):
        if not b: OST.append(f'zadanie „{z["t"]}”: nie ma hasła {a}')
    if any(q): zad.append({'t':z['t'],'h':[x for x in q if x]})
# --- strona
os.makedirs('site/dane',exist_ok=True);os.makedirs('site/img',exist_ok=True)
PR=json.load(open('dane/prawdziwe.json',encoding='utf-8')) if os.path.exists('dane/prawdziwe.json') else {'cale':[],'kadry':[]};pid={h['id']:h for _,_,h in H}
for x in PR['cale']: x['ob']=int(os.path.exists(f'site/img/pc-{x["img"]}.jpg'))
for x in PR['kadry']:
    x['ob']=int(os.path.exists(f'site/img/pr-{x["img"]}.jpg'))  # bez zrzutu zostaje link z opisem
    for i in x['h']:
        if i not in pid: BL.append(f'prawdziwe: nie ma hasła {i}');continue
        pid[i].setdefault('praw',[]).append({k:x[k] for k in('img','st','u','op','ob','w') if k in x})
def wiersze(p,l): open(p,'w',encoding='utf-8').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False) for x in l)+'\n]\n')
for f in glob.glob('site/dane/*.json'): os.remove(f)
filmy={}
for c in R:
    rec=[{'typ':'rozdzial','n':c['n'],'t':c['t'],'intro':c['intro']}]
    for s in c['sek']:
        rec.append({'typ':'sekcja','t':s['t'],'i':s['i']});rec+=[{'typ':'haslo',**h} for h in s['h']];rec+=[{'typ':'poz',**x} for x in s['l']]
        for x in s['l']:
            m=re.search(r'(?:watch\?v=|youtu\.be/)([\w-]{11})',x['u'])
            if m: filmy[m.group(1)]=x
    wiersze(f'site/dane/{c["n"]}.json',rec)
wiersze('site/dane/palety.json',P);wiersze('site/dane/wada.json',W);wiersze('site/dane/marki.json',M)
if '--filmy' in sys.argv:
    def pob(i):
        p=f'site/img/yt-{i}.jpg'
        if os.path.exists(p): return
        try: open(p,'wb').write(urllib.request.urlopen(f'https://i.ytimg.com/vi/{i}/mqdefault.jpg',timeout=20).read())
        except Exception as e:
            OST.append(f'film {i}: {e}')
            if os.path.exists(p): os.remove(p)
    with ThreadPoolExecutor(8) as ex: list(ex.map(pob,filmy))
stat={'hasla':len(H),'dema':sum('demo' in h for _,_,h in H),'slop':sum('slop' in h for _,_,h in H),'palety':len(P),'wada':len(W),'marki':len(M),'filmy':len(filmy),'prawdziwe':len(PR['cale'])+len(PR['kadry']),
 'zrodla':len({z['u'] for _,_,h in H for z in h['z']}|{x['u'] for c in R for s in c['sek'] for x in s['l'] if x['u']})}
json.dump({'stat':stat,'zadania':zad,'prawdziwe':PR,'yt':[i for i in filmy if os.path.exists(f'site/img/yt-{i}.jpg')],
 'rozdzialy':[{'n':c['n'],'t':c['t'],'ile':sum(len(s['h']) for s in c['sek']),'poz':sum(len(s['l']) for s in c['sek'])} for c in R]},open('site/dane/spis.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
# --- Obsidian
V='obsidian';shutil.rmtree(V,ignore_errors=True);os.makedirs(V+'/obrazki')
czysc=lambda s:re.sub(r'\s+',' ',re.sub(r'[:/\\?*"<>|#^\[\]]','',s)).strip()
plik=lambda c:f"{c['n']} {czysc(c['t'])}"
nag=lambda h:h['pl']+(f" ({h['en']})" if h['en'] else '')
kot=lambda s:re.sub(r'\s+',' ',re.sub(r'[:#|^\[\]]',' ',s)).strip()
wh={h['id']:(c,h) for c,_,h in H}
def wl(i): c,h=wh[i];return f"[[{plik(c)}#{kot(nag(h))}|{h['pl']}]]"
def obr(i):
    for e in('png','jpg'):
        p=f'site/img/ui-{i}.{e}'
        if os.path.exists(p): shutil.copy(p,V+'/obrazki/');return f'ui-{i}.{e}'
cyt=lambda s:'\n'.join(('> '+l).rstrip() for l in s.split('\n'))
nieo=lambda s:s.replace('(nieotwarte)','(do doczytania)')
lnk=lambda z:f"[{z['t']}]({z['u']})"+(' (do doczytania)' if z.get('n') else '')
def zapisz(n,s,dop=False): open(f'{V}/{n}.md','a' if dop else 'w',encoding='utf-8').write(s)
FM='---\ntags: [handbook, ui-ux]\n---\n';bez=[]
for c in R:
    o=[FM+f"# {c['t']}",c['intro']]
    for s in c['sek']:
        if s['t']: o.append('## '+s['t'])
        if s['i']: o.append(nieo(s['i']))
        for h in s['h']:
            o.append('### '+nag(h));cz=h['md'].split('\n\n',1);o.append(nieo(cz[0]))
            def prawdziwe(x):
                if not x['ob']: o.append(f"- [{x['st']}]({x['u']}): {x['op']}");return
                sk='publiczny szablon, stan na 24 grudnia 2026' if x['img'].startswith('sl-') else 'zrzut z grudnia 2026'
                shutil.copy(f"site/img/pr-{x['img']}.jpg",V+'/obrazki/');o.append(f"![[pr-{x['img']}.jpg]]\n*[{x['st']}]({x['u']}), {sk}. {x['op']}*")
            if 'slop' not in h:
                for x in h.get('praw',[]): prawdziwe(x)
            if 'demo' in h:
                g=obr(h['id'])
                if 'slop' in h and (gs:=obr(h['id']+'-slop')): o.append(f'**Slop, zrobiony celowo źle przez nas:**\n![[{gs}]]')
                for i,k in enumerate(h.get('kroki',[])):
                    if ks:=obr(f"{h['id']}-k{i}"): o.append(f"**{k['n']}:**\n![[{ks}]]")
                if 'slop' in h: o.append(f"**{h.get('po','Po poprawce, ten sam układ')}:**")
                if g: o.append(f'![[{g}]]\n*Nasz przykład, nie istniejąca strona.*'+(f"\n\n{h['wsk']}" if 'wsk' in h else ''))
                else: bez.append(h['id'])
            if len(cz)>1: o.append(nieo(cz[1]))
            if 'inny' in h and (gi:=obr(h['id']+'-inny')): o.append(f'**Inny kierunek, projekt od zera:**\n![[{gi}]]')
            if 'slop' in h:
                for w,t in(('zle','Zły wzorzec, na prawdziwych szablonach'),('dobrze','Ta sama cecha użyta dobrze')):
                    if l:=[x for x in h.get('praw',[]) if x.get('w')==w]:
                        o.append(f'**{t}:**')
                        for x in l: prawdziwe(x)
            if 'demo' in h: o.append('> [!code]- Kod przykładu'+(f" (fonty: {h['fonty']})" if h['fonty'] else '')+'\n> ```html\n'+cyt(re.sub(r'<i class="z"[^>]*>\d</i>','',h['demo']))+'\n> ```')
            if h['prompt']: o.append('> [!example]+ Prompt\n> '+h['prompt'])
            if h['z']: o.append('**Źródła:** '+' · '.join(lnk(z) for z in h['z']))
        l=[]
        for x in s['l']:
            t=f"- {lnk(x) if x['u'] else '**'+x['t']+'**'}"+(' · '+' · '.join(x['d']) if x['d'] else '')
            if re.search(r'watch\?v=|youtu\.be/',x['u']): t+=f"\n\n  ![]({x['u']})\n"
            l.append(t)
        if l: o.append('\n'.join(l))
    zapisz(plik(c),'\n\n'.join(x for x in o if x)+'\n')
if PR['cale']:
    o=[FM+'# Prawdziwe strony','Całe landing page\'e zrzucone w grudniu 2026, od góry do dołu. Dłuższe strony są ucięte po siedmiu ekranach.']
    for x in PR['cale']:
        o.append(f"## {x['st']}\n\n{x['op']} [Otwórz stronę]({x['u']})")
        if x['ob']: shutil.copy(f"site/img/pc-{x['img']}.jpg",V+'/obrazki/');o.append(f"![[pc-{x['img']}.jpg|420]]")
    zapisz('Prawdziwe strony','\n\n'.join(o)+'\n')
sw=lambda x,w=46:f'<span style="display:inline-block;width:{w}px;height:30px;background:{x}"></span>'
ROLE=[('bg','tło'),('sf','powierzchnia'),('tx','tekst'),('mu','tekst drugorzędny'),('ac','akcent'),('on','tekst na akcencie'),('a2','drugi akcent'),('ln','linia')]
if P:
    o=[FM+'# Palety',f'{len(P)} palety z przypisanymi rolami. Skopiuj blok css do `tokens.css` i używaj tylko zmiennych. Kombinacje Sanzo Wady: [[Palety Wady]]. Kolory znanych marek: [[Marki]].']
    for p in P:
        o+=[f"## {p['n']}",''.join(sw(p[r]) for r,_ in ROLE),p.get('o','')+(f"\n\n**Do czego:** {p['do']}" if p.get('do') else '')+('\n\n**Nastrój:** '+', '.join(p['t']) if p.get('t') else '')+(f"\n\n**Z kombinacji Wady:** {p['w']}" if p.get('w') else ''),
         '```css\n:root {\n'+'\n'.join(f'  --{r}: {p[r]}; /* {n} */' for r,n in ROLE)+'\n}\n```']
    n='04 Palety';zapisz(n,('\n\n' if os.path.exists(f'{V}/{n}.md') else '')+'\n\n'.join(x for x in o if x)+'\n',os.path.exists(f'{V}/{n}.md'))
if W:
    o=[FM+'# Palety Wady',f'{len(W)} kombinacji z „A Dictionary of Color Combinations” Sanzo Wady. Dane: [mattdesl/dictionary-of-colour-combinations](https://github.com/mattdesl/dictionary-of-colour-combinations) (MIT).']
    for w in sorted(W,key=lambda w:(str(w['id'])!='303',int(w['id']))):
        o.append(f"**{w['id']}**{'' if str(w['id'])=='303' else ''} {''.join(sw(x) for _,x in w['k'])}<br>"+' · '.join(f'{a} `{x}`' for a,x in w['k']))
    zapisz('Palety Wady','\n\n'.join(o)+'\n')
if M:
    o=[FM+'# Marki','Kolory i kroje odczytane z publicznych stron przez [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) (MIT). To analiza osób trzecich, a nie oficjalne księgi marek.']
    for kat in dict.fromkeys(m.get('kat','') for m in M):
        o.append('## '+(kat or 'Inne'))
        for m in [m for m in M if m.get('kat','')==kat]:
            t=f"[{m['n']}]({m['u']})" if m.get('u') else m['n']
            o.append(f"**{t}** {''.join(sw(x,30) for _,x in m['k'])}<br>{m.get('op','')}<br>"+' · '.join(f'{a} `{x}`' for a,x in m['k'])+(f"<br>Kroje: {', '.join(m['f'])}" if m.get('f') else '')+(f" · promień: {m['r']}" if m.get('r') else ''))
    zapisz('Marki','\n\n'.join(o)+'\n')
kl=lambda t:unicodedata.normalize('NFKD',t.lower().replace('ł','l')).encode('ascii','ignore')
if H: zapisz('Słownik',FM+'# Słownik angielsko-polski\n\n| Po angielsku | Hasło |\n|---|---|\n'+'\n'.join(f"| {(h['en'] or h['pl']).replace('|','/')} | {wl(h['id']).replace('|',chr(92)+'|')} |" for _,_,h in sorted(H,key=lambda x:kl(x[2]['en'] or x[2]['pl'])))+'\n')
o=[FM+'# Handbook UI/UX',f"{stat['hasla']} haseł, {stat['dema']} przykładów z kodem, {stat['palety']} palety, {stat['wada']} kombinacji Wady, {stat['marki']} marek, {stat['filmy']} filmy."]
o.append('## Rozdziały\n\n'+'\n'.join([f"- [[{plik(c)}]]"+(f": {sum(len(s['h']) for s in c['sek'])} haseł" if any(s['h'] for s in c['sek']) else '') for c in R]+[f'- [[{a}]]' for a,b in(('Prawdziwe strony',PR['cale']),('04 Palety',P),('Palety Wady',W),('Marki',M),('Słownik',H)) if b]))
if zad: o.append('## Co chcesz zrobić?\n\n'+'\n'.join(f"- **{z['t']}**: "+', '.join(wl(i) for i in z['h']) for z in zad))
o.append('## Jak to rozbudowywać\n\nKażde hasło ma ten sam układ: wyjaśnienie, jak użyć, przykłady, na co uważać, przykład z kodem, prompt i źródła. Dopisek „(do doczytania)” oznacza link, którego treści jeszcze nie sprawdzono. Filmy są opisane po tytułach.')
zapisz('00 Start','\n\n'.join(o)+'\n')
print(json.dumps(stat,ensure_ascii=False))
if bez: print(f'bez zrzutu dema: {len(bez)}')
for x in OST: print('UWAGA',x)
for x in BL: print('BŁĄD ',x)
sys.exit(1 if BL else 0)
