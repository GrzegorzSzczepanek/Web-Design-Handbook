# przyklady.txt -> dane/prawdziwe.json + site/img/pr-*.jpg (kadry) i pc-*.jpg (całe strony)
import json,os,re,sys
from PIL import Image
S={'teadwent':('Teenage Engineering','https://teenage.engineering/'),'graza':('Graza','https://www.graza.co/'),'fishwife':('Fishwife','https://eatfishwife.com/'),'flybyjing':('Fly By Jing','https://flybyjing.com/'),'olipop':('Olipop','https://drinkolipop.com/'),'liquiddeath':('Liquid Death','https://liquiddeath.com/'),'oatly':('Oatly','https://www.oatly.com/'),'nothing':('Nothing','https://nothing.tech/'),'yope':('Yope','https://yope.me/'),'sandbar':('Sandbar','https://www.sandbar.com/'),'mudita':('Mudita','https://mudita.com/'),'apple':('Apple, AirPods Pro','https://www.apple.com/airpods-pro/'),'airpods':('Apple, AirPods Pro','https://www.apple.com/airpods-pro/'),'applehome':('Apple','https://www.apple.com/'),'wise':('Wise','https://wise.com/'),'wisepl':('Wise, opłaty','https://wise.com/pl/pricing/'),'mailchimp':('Mailchimp','https://mailchimp.com/'),'mailchimpcena':('Mailchimp, cennik','https://mailchimp.com/pricing/marketing/'),'duolingo':('Duolingo','https://www.duolingo.com/'),'teenage':('Teenage Engineering','https://teenage.engineering/products'),'teenageop':('Teenage Engineering, OP-XY','https://teenage.engineering/products/op-xy'),'opxy':('Teenage Engineering, OP-XY','https://teenage.engineering/products/op-xy'),'gumroad':('Gumroad','https://gumroad.com/'),'posthog':('PostHog','https://posthog.com/'),'poolsuite':('Poolsuite','https://poolsuite.net/'),'stardew':('Stardew Valley','https://www.stardewvalley.net/'),'cyberpunk':('Cyberpunk 2077','https://www.cyberpunk.net/'),'nendo':('Nendo','https://www.nendo.jp/en/'),'things':('Things','https://culturedcode.com/things/'),'pudding':('The Pudding','https://pudding.cool/'),'locomotive':('Locomotive','https://locomotive.ca/en'),'s37':('37signals','https://37signals.com/'),'hey':('HEY','https://www.hey.com/'),'stripe':('Stripe','https://stripe.com/'),'stripecena':('Stripe, cennik','https://stripe.com/pricing'),'linear':('Linear','https://linear.app/'),'linearcena':('Linear, cennik','https://linear.app/pricing'),'raycast':('Raycast','https://www.raycast.com/'),'raycastcena':('Raycast, cennik','https://www.raycast.com/pricing'),'notion':('Notion','https://www.notion.com/'),'notioncena':('Notion, cennik','https://www.notion.com/pricing'),'cal':('Cal.com','https://cal.com/'),'calcena':('Cal.com, cennik','https://cal.com/pricing'),'tailwind':('Tailwind CSS','https://tailwindcss.com/'),'ghostty':('Ghostty','https://ghostty.org/'),'rauno':('Rauno Freiberg','https://rauno.me/'),'josh':('Josh W. Comeau','https://www.joshwcomeau.com/'),'evil':('Evil Martians','https://evilmartians.com/'),'astro':('Astro','https://astro.build/'),'motion':('Motion','https://motion.dev/'),'radix':('Radix','https://www.radix-ui.com/'),'typeform':('Typeform','https://www.typeform.com/'),'shadcn':('shadcn/ui','https://ui.shadcn.com/'),'vercel':('Vercel','https://vercel.com/'),'framer':('Framer','https://www.framer.com/'),'govuk':('GOV.UK','https://www.gov.uk/'),'govczytaj':('GOV.UK, podatek od auta','https://www.gov.uk/vehicle-tax'),'booking':('Booking.com','https://www.booking.com/'),'airbnb':('Airbnb','https://www.airbnb.com/')}
J=open('narzedzia/praw2.mjs').read();KU={m[0]:m[1] for m in re.findall(r"\['(k-[\w-]+)',S\+'([\w-]+)'",J)};PU=dict(re.findall(r"\['([\w-]+)','(https:[^']+)'",J))
NZ={'t-op1':'Teenage Engineering, OP-1','t-po':'Teenage Engineering, sklep','t-podpis':'Teenage Engineering, projekty','g-pricing':'Gumroad, cennik','g-features':'Gumroad, funkcje','g-discover':'Gumroad, katalog','404-vercel':'Vercel, logowanie','404-linear':'Linear, logowanie','a-porownanie':'Apple, porównanie','m-mdn-toc':'MDN','m-raycast-wyspa':'Raycast Store','m-tailwind-docs':'Tailwind CSS, dokumentacja','e-tasks':'shadcn/ui, przykład listy','e-dashboard':'shadcn/ui, przykład panelu','e-login':'shadcn/ui, przykład rejestracji','e-airbnb-lista':'Airbnb, wyniki'}
KADR={'k-dropdown':(290,40,700),'k-toast':(520,325,760),'k-dialog':(290,170,700),'k-drawer':None,'k-select':(290,325,700),'k-context':(290,290,700),'e-login':None}
def info(b):
    if b.startswith('k-'):return 'shadcn/ui, '+KU[b].replace('-',' '),'https://ui.shadcn.com/docs/components/'+KU[b]
    n=re.sub(r'^(h|mm|mob|m|e|404)-','',b);n=re.sub(r'-(\d|mega|cmdk|kalk|start|lista|wyspa|docs)$','',n);n={'graza2':'graza'}.get(n,n)
    z=S.get(n,('?',''));u=PU.get(b,z[1]);t=NZ.get(b,z[0])
    if b.startswith('404-') and b not in NZ:t+=', strona 404'
    if b in('404-vercel','404-linear'):u=z[1]
    if b.endswith('-mega'):t+=', otwarte menu'
    if re.match('m(m|ob)-',b):t+=' na telefonie'
    return t,u
src=[json.loads(l.rstrip(',\n')) for f in sorted(os.listdir('site/dane')) if re.match(r'\d\d\.json',f) for l in open('site/dane/'+f) if l.startswith('{')]
ID=[h['id'] for h in src if h.get('typ')=='haslo'];O=[];C=[];zle=[]
os.system('rm -f site/img/pr-*.jpg site/img/pc-*.jpg')
for l in open('dane/przyklady.txt'):
    if l.startswith('#') or not l.strip():continue
    b,h,op=[x.strip() for x in l.split('|',2)]
    if b.startswith('c '):
        n=b[2:]
        if not os.path.exists(f'praw/c-{n}.jpg'):print('brak zrzutu strony',n);C.append({'img':n,'st':S[n][0],'u':S[n][1],'op':op,'h':2800});continue
        a=Image.open(f'praw/c-{n}.jpg').convert('RGB');a=a.resize((640,a.height//2),Image.LANCZOS);a.save(f'site/img/pc-{n}.jpg',quality=74,progressive=True);C.append({'img':n,'st':S[n][0],'u':S[n][1],'op':op,'h':a.height});continue
    st,u=info(b)
    if st.startswith('?') or not u:zle.append('strona '+b)
    if os.path.exists(f'praw/{b}.jpg'):
        a=Image.open(f'praw/{b}.jpg').convert('RGB')
        if a.width<a.height:
            t=Image.new('RGB',(1280,800),'#dfe3dc');q=a.resize((int(a.width*760/a.height),760),Image.LANCZOS);t.paste(q,((1280-q.width)//2,40));a=t
        k=KADR.get(b,(290,235,700) if b.startswith('k-') else None)
        if k:x,y,w=k;a=a.crop((x,y,x+w,min(800,y+w*5//8)))
        a.thumbnail((960,600),Image.LANCZOS);a.save(f'site/img/pr-{b}.jpg',quality=78,progressive=True)
    else:print('brak zrzutu',b)
    H=[]
    for x in h.split(','):
        m=[i for i in ID if i.startswith(x.strip())]
        if len(m)!=1:zle.append(f'{b}: {x} -> {m}')
        H+=m[:1]
    O.append({'img':b,'h':H,'st':st,'u':u,'op':op})
json.dump({'cale':C,'kadry':O},open('dane/prawdziwe.json','w'),ensure_ascii=False,indent=0)
ma={i for o in O for i in o['h']};print(len(C),'całych,',len(O),'kadrów,',len(ma),'z',len(ID),'haseł');print('\n'.join(zle));print('bez:',' '.join(i for i in ID if i not in ma))
