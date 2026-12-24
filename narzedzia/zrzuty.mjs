// Zrzuty bloków demo do site/img/ui-<slug>.jpg. Użycie: node narzedzia/zrzuty.mjs [katalog] [--tylko=slug,slug] [--nowe]
import fs from 'fs';import path from 'path';
import {chromium} from 'playwright';
const a=process.argv.slice(2),kat=a.find(x=>!x.startsWith('--'))||'.',tyl=a.find(x=>x.startsWith('--tylko='))?.slice(8).split(','),nowe=a.includes('--nowe');
process.chdir(kat);
let D=fs.readdirSync('site/dane').filter(f=>/^\d\d\.json$/.test(f)).flatMap(f=>JSON.parse(fs.readFileSync('site/dane/'+f))).filter(h=>h.demo).flatMap(h=>h.slop?[h,{id:h.id+'-slop',demo:h.slop,fonty:h.sfonty,dlugi:1},...(h.kroki||[]).map((k,i)=>({id:h.id+'-k'+i,demo:k.d,fonty:k.f,dlugi:1,po:1})),...(h.inny?[{id:h.id+'-inny',demo:h.inny,fonty:h.ifonty}]:[])]:[h]);
D.forEach(h=>{if(D.some(x=>x.id==h.id+'-slop'))h.dlugi=h.po=1});
const ZN='.z{box-sizing:border-box;position:absolute;z-index:99;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#ffe14d;border:3px solid #000;color:#000;font:800 18px/1 Arial,sans-serif;pointer-events:none}';
if(tyl)D=D.filter(h=>tyl.includes(h.id.replace(/-(slop|inny|k\d)$/,'')));if(nowe)D=D.filter(h=>!fs.existsSync(`site/img/ui-${h.id}.jpg`));
fs.mkdirSync('site/img',{recursive:true});
const px=process.env.HTTPS_PROXY||process.env.https_proxy;
const b=await chromium.launch({args:['--no-sandbox'],...(px?{proxy:{server:px}}:{})});
const link=f=>f?`<link rel="stylesheet" href="https://fonts.googleapis.com/css2?${f.split('|').map(x=>'family='+x.trim().replace(/ /g,'+')).join('&')}&display=block">`:'';
let i=0,ile=0;
const rob=async()=>{const p=await b.newPage({viewport:{width:960,height:600}});let zle=[];
p.on('pageerror',e=>zle.push(e.message));p.on('requestfailed',r=>zle.push('nie pobrano '+r.url().slice(0,90)));p.on('response',r=>r.status()>399&&zle.push(r.status()+' '+r.url().slice(0,140)));
while(i<D.length){const h=D[i++];zle=[];try{
await p.setContent(`<!DOCTYPE html><meta charset="utf-8">${link(h.fonty)}<style>body{margin:0;background:#fff}#x{width:960px;height:600px;overflow:hidden}</style><div id="x"></div>`,{waitUntil:'load',timeout:25000});
const w=await p.evaluate(async([t,zn])=>{const x=document.getElementById('x'),s=x.attachShadow({mode:'open'});s.innerHTML='<style>:host{display:block;width:960px;height:600px;overflow:hidden}.r{box-sizing:border-box}'+zn+'</style>'+t;await document.fonts.ready;await new Promise(r=>setTimeout(r,900));await document.fonts.ready;
const o=[],r=s.querySelector('.r');if(!r)o.push('brak .r');else{const q=r.getBoundingClientRect();if(q.width!=960||q.height!=600)o.push(`.r ma ${q.width}x${q.height}`)}
const tw=document.createTreeWalker(s,NodeFilter.SHOW_TEXT);let n;while(n=tw.nextNode()){if(!n.data.trim()||n.parentElement.closest('style'))continue;const e=n.parentElement,cs=getComputedStyle(e);if(cs.visibility=='hidden'||cs.opacity=='0')continue;const g=document.createRange();g.selectNodeContents(n);const k=g.getBoundingClientRect();if(!k.width)continue;const f=parseFloat(cs.fontSize);if(k.right>962||k.left<-2||k.bottom>602||k.top<-2)o.push(`poza ramką: „${n.data.trim().slice(0,30)}” (${Math.round(k.left)},${Math.round(k.top)},${Math.round(k.right)},${Math.round(k.bottom)})`);if(f<13)o.push(`tekst ${f}px: „${n.data.trim().slice(0,20)}”`)}
return o.slice(0,5)},[h.demo,h.po?ZN+'.z{background:#1d7a46;border-color:#fff;color:#fff}':ZN]);
// długie pary przed/po: cała przewijana strona, nie tylko pierwszy ekran
const cale=h.dlugi&&await p.evaluate(()=>{const s=document.getElementById('x').shadowRoot,r=s.querySelector('.r');if(getComputedStyle(r).overflowY!='auto')return 0;for(const e of[r,document.getElementById('x')])e.style.cssText+='height:auto;overflow:visible';s.firstChild.textContent=s.firstChild.textContent.replace('height:600px;overflow:hidden','');return 1});
await p.screenshot({path:`site/img/ui-${h.id}.jpg`,type:'jpeg',quality:86,fullPage:!!cale});ile++;
if(w.length||zle.length)console.log(h.id+': '+[...w,...new Set(zle)].join(' | '))}catch(e){console.log('BŁĄD '+h.id+': '+e.message.split('\n')[0])}}await p.close()};
await Promise.all(Array.from({length:6},rob));await b.close();console.log(`zrzuty: ${ile}/${D.length}`);
