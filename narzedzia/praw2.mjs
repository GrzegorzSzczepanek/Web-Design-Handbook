// Zrzuty stanów, które trzeba otworzyć: menu, okna, wyszukiwarki. Użycie: node narzedzia/praw2.mjs [nazwa,nazwa]

import {chromium} from 'playwright';
import fs from 'fs';fs.mkdirSync('praw',{recursive:true});
const S='https://ui.shadcn.com/docs/components/';
// klik w podgląd komponentu shadcn
const pod=async(p,t,o={})=>{const b=p.locator('[data-slot=preview],[data-slot=component-preview]').first().getByRole(o.r||'button',t?{name:t}:{}).first();await b.scrollIntoViewIfNeeded();o.hover?await b.hover():await b.click();await p.waitForTimeout(900)};
const odm=async p=>{for(const t of [/^decline( all)?$/i,/^reject( all| additional cookies)?/i,/stay here/i,/stay on/i,/^only necessary/i]){const b=p.getByRole('button',{name:t}).or(p.getByRole('link',{name:t})).first();if(await b.isVisible().catch(()=>0)){await b.click({timeout:3000}).catch(()=>{});await p.waitForTimeout(700)}}};
const L=[
['m-stripe-mega','https://stripe.com/',async p=>{await p.getByRole('button',{name:'Products'}).first().hover();await p.getByRole('button',{name:'Products'}).first().click().catch(()=>{})}],
['m-vercel-mega','https://vercel.com/',async p=>{await p.getByRole('button',{name:'Products'}).first().hover()}],
['m-notion-mega','https://www.notion.com/',async p=>{await p.locator('header,nav').getByText('Product',{exact:true}).first().hover()}],
['m-linear-mega','https://linear.app/',async p=>{await p.locator('header').getByText('Product',{exact:true}).first().hover()}],
['m-framer-mega','https://www.framer.com/',async p=>{await p.getByText('Platform',{exact:true}).first().hover()}],
['m-apple-mega','https://www.apple.com/',async p=>{await p.locator('#globalnav a[aria-label="Mac"]').first().hover();await p.waitForTimeout(900)}],
['m-locomotive','https://locomotive.ca/en',async p=>{}],
['m-fishwife-mega','https://eatfishwife.com/',async p=>{await p.getByText('Shop',{exact:true}).first().hover()}],
['m-tailwind-cmdk','https://tailwindcss.com/docs/installation/using-vite',async p=>{await p.keyboard.press('Control+k');await p.waitForTimeout(700);await p.keyboard.type('grid');await p.waitForTimeout(1500)}],
['m-shadcn-cmdk','https://ui.shadcn.com/',async p=>{await p.keyboard.press('Control+k');await p.waitForTimeout(1200)}],
['m-mdn-toc','https://developer.mozilla.org/en-US/docs/Web/CSS/grid',async p=>{await p.mouse.wheel(0,900)}],
['m-tailwind-docs','https://tailwindcss.com/docs/grid-template-columns',async p=>{}],
['m-raycast-wyspa','https://www.raycast.com/store',async p=>{await p.mouse.wheel(0,500)}],
['k-dropdown',S+'dropdown-menu',async p=>pod(p)],
['k-context',S+'context-menu',async p=>{const b=p.getByText(/right click here/i).first();await b.click({button:'right'})}],
['k-menubar',S+'menubar',async p=>pod(p,'File',{r:'menuitem'})],
['k-navmenu',S+'navigation-menu',async p=>pod(p)],
['k-tabs',S+'tabs',async p=>{}],['k-sidebar',S+'sidebar',async p=>{}],
['k-dialog',S+'dialog',async p=>pod(p)],['k-drawer',S+'sheet',async p=>pod(p)],['k-popover',S+'popover',async p=>pod(p)],
['k-toast',S+'sonner',async p=>pod(p)],['k-tooltip',S+'tooltip',async p=>pod(p,null,{hover:1})],
['k-kalendarz',S+'date-picker',async p=>pod(p)],['k-przyciski',S+'button',async p=>{await p.mouse.wheel(0,900)}],
['k-pole',S+'field',async p=>{}],['k-switch',S+'radio-group',async p=>{}],['k-karta',S+'card',async p=>{}],['k-tabela',S+'data-table',async p=>{}],['k-badge',S+'badge',async p=>{}],['k-empty',S+'empty',async p=>{}],['k-skeleton',S+'skeleton',async p=>{}],['k-alert',S+'alert',async p=>{}],['k-accordion',S+'accordion',async p=>{}],['k-spinner',S+'spinner',async p=>{}],['k-select',S+'select',async p=>pod(p,null,{r:'combobox'})],['k-command',S+'command',async p=>{}],
['e-tasks','https://ui.shadcn.com/examples/tasks',async p=>{await p.mouse.wheel(0,330)}],
['e-dashboard','https://ui.shadcn.com/examples/dashboard',async p=>{await p.mouse.wheel(0,420)}],
['e-login','https://ui.shadcn.com/examples/authentication',async p=>{await p.mouse.wheel(0,400)}],
['e-cal-termin','https://cal.com/bailey',async p=>{}],
['e-duolingo-start','https://www.duolingo.com/register',async p=>{await p.waitForTimeout(3000)}],
['e-wise-kalk','https://wise.com/',async p=>{await p.mouse.wheel(0,560)}],
['e-airbnb','https://www.airbnb.com/',async p=>{await p.getByText('Where',{exact:true}).first().click()}],
['e-airbnb-lista','https://www.airbnb.com/s/Krakow--Poland/homes',async p=>{await p.waitForTimeout(3000);await p.keyboard.press('Escape')}],
['e-booking','https://www.booking.com/',async p=>{await p.keyboard.press('Escape');await p.getByRole('button',{name:/dismiss/i}).first().click({timeout:3000}).catch(()=>{});await p.waitForTimeout(600);await p.getByText(/check-in date/i).first().click({timeout:3000}).catch(()=>{})}],
['404-vercel','https://vercel.com/nie-ma-takiej-strony',async p=>{}],['404-stripe','https://stripe.com/nie-ma',async p=>{}],['404-duolingo','https://www.duolingo.com/nie-ma-tego',async p=>{}],['404-astro','https://astro.build/nie-ma-tego',async p=>{}],['404-mailchimp','https://mailchimp.com/nie-ma-tego/',async p=>{}],['404-linear','https://linear.app/nie-ma/tego/x',async p=>{}],['404-gumroad','https://gumroad.com/l/nie-ma-tego-xx',async p=>{}],['404-graza','https://www.graza.co/nie-ma',async p=>{}],
['h-graza','https://www.graza.co/',async p=>{}],['h-graza2','https://www.graza.co/',async p=>{await p.mouse.wheel(0,1600)}],
['h-fishwife','https://eatfishwife.com/',async p=>{}],['h-oatly','https://www.oatly.com/',async p=>{}],['h-nothing','https://nothing.tech/',async p=>{}],['h-yope','https://yope.me/',async p=>{await p.keyboard.press('Escape');await p.mouse.click(8,400)}],['h-posthog','https://posthog.com/',async p=>{}],['h-poolsuite','https://poolsuite.net/',async p=>{await p.waitForTimeout(12000)}],['h-govuk','https://www.gov.uk/',async p=>{}],['h-govczytaj','https://www.gov.uk/vehicle-tax',async p=>{}],
['a-porownanie','https://www.apple.com/iphone/compare/',async p=>{await p.mouse.wheel(0,500)}],['a-konfig','https://www.apple.com/shop/buy-mac/macbook-air',async p=>{await p.mouse.wheel(0,300)}],
['t-op1','https://teenage.engineering/products/op-1',async p=>{}],['t-po','https://teenage.engineering/store',async p=>{}],['t-podpis','https://teenage.engineering/designs',async p=>{}],
['p-wada','https://pudding.cool/2024/06/hallmark/',async p=>{await p.waitForTimeout(1500)}],
['g-pricing','https://gumroad.com/pricing',async p=>{}],['g-features','https://gumroad.com/features',async p=>{}],['g-discover','https://gumroad.com/discover',async p=>{await p.waitForTimeout(2000)}],
];
const tyl=process.argv[2]?.split(',');const Q=tyl?L.filter(x=>tyl.includes(x[0])):L.slice();
const px=process.env.HTTPS_PROXY||process.env.https_proxy;
const b=await chromium.launch({args:['--no-sandbox'],...(px?{proxy:{server:px}}:{})});
await Promise.all([0,1,2,3].map(async()=>{let q;while(q=Q.shift()){const [n,u,f]=q,p=await b.newPage({viewport:{width:1280,height:800},locale:'en-US'});
try{const w=await Promise.race([(async()=>{const r=await p.goto(u,{waitUntil:'domcontentloaded',timeout:30000});await p.waitForTimeout(4500);await odm(p);let z='';await f(p).catch(e=>{z=' AKCJA: '+e.message.split('\n')[0].slice(0,90)});await p.waitForTimeout(1200);await p.screenshot({path:`praw/${n}.jpg`,type:'jpeg',quality:80});return r?.status()+z})(),new Promise((_,x)=>setTimeout(()=>x(Error('za długo')),60000))]);if(w!='200')console.log(n,w)}catch(e){console.log('BŁĄD',n,e.message.split('\n')[0])}await p.close().catch(()=>{})}}));await b.close();
