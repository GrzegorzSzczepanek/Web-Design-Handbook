// Zrzuty prawdziwych stron: praw/<nazwa>-N.jpg (ekrany co 800 px) i praw/<nazwa>-cala.jpg.
// Użycie: node narzedzia/praw.mjs lista.txt [--mobile]   (linie: nazwa adres [liczba ekranów])
import fs from 'fs';
import {chromium} from 'playwright';
const mob=process.argv.includes('--mobile');
const Q=fs.readFileSync(process.argv[2],'utf8').split('\n').map(l=>l.trim().split(/\s+/)).filter(l=>l[1]);
const px=process.env.HTTPS_PROXY||process.env.https_proxy;
const b=await chromium.launch({args:['--no-sandbox','--use-gl=swiftshader','--enable-unsafe-swiftshader'],...(px?{proxy:{server:px}}:{})});
fs.mkdirSync('praw',{recursive:true});
await Promise.all([0,1,2,3].map(async()=>{let q;while(q=Q.shift()){const [n,u,ile=3]=q,p=await b.newPage({viewport:mob?{width:390,height:844}:{width:1280,height:800},locale:'en-US',isMobile:mob,deviceScaleFactor:mob?2:1});const zb={};
p.on('requestfailed',r=>{const h=new URL(r.url()).host;if(/image|font|stylesheet|media/.test(r.resourceType()))zb[h]=(zb[h]||0)+1});
const praca=async()=>{const r=await p.goto(u,{waitUntil:'domcontentloaded',timeout:30000});await p.waitForTimeout(5000);
for(let i=0;i<ile;i++){await p.screenshot({path:`praw/${n}-${i}.jpg`,type:'jpeg',quality:80,timeout:15000});await p.mouse.wheel(0,mob?844:800);await p.waitForTimeout(1500)}
return r?.status()+' '+(await p.title()).slice(0,60)};
try{const w=await Promise.race([praca(),new Promise((_,x)=>setTimeout(()=>x(Error('za długo')),60000))]);console.log(n,w,'| brak:',Object.entries(zb).map(x=>x.join(' x')).slice(0,5).join(', '))}catch(e){console.log('BŁĄD',n,e.message.split('\n')[0])}await p.close().catch(()=>{})}}));await b.close();
