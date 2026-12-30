// widths x phone text size (WebView textZoom): which text forces the email wider than the screen
const pw=require('/Users/rsk/RSK/Iplex project/.qa-tools/webkit/node_modules/playwright-core'),fs=require('fs'),em=require('path');
const eml=process.argv[2]||'t4.html';
(async()=>{const b=await pw.chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
const jobs=[];for(const w of [280,300,316,360,412])for(const z of [1,1.5,2,2.5,3,3.5])jobs.push([w,z]);
const out=await Promise.all(jobs.map(async([w,z])=>{const p=await b.newPage({viewport:{width:w,height:800}});await p.goto('file://'+process.cwd()+'/'+eml,{waitUntil:'load',timeout:20000});
const r=await p.evaluate(z=>{const W=innerWidth;const all=[...document.body.querySelectorAll('*')];const fs=all.map(e=>{const c=getComputedStyle(e);return[parseFloat(c.fontSize),c.lineHeight]});all.forEach((e,i)=>{e.style.setProperty('font-size',fs[i][0]*z+'px','important')});
const vis=[...document.images].filter(i=>i.offsetWidth>150).map(i=>i.getBoundingClientRect());const L=Math.min(...vis.map(r=>r.left)),R=Math.max(...vis.map(r=>r.right));
const bad=all.filter(e=>!e.children.length&&e.offsetWidth&&e.getBoundingClientRect().right>W+1).map(e=>e.tagName+':'+(e.textContent.trim()||e.alt||'').slice(0,28)+' '+Math.round(e.offsetWidth));
return{s:document.documentElement.scrollWidth,L:Math.round(L),R:Math.round(R),bad:bad.slice(0,3)}},z);await p.close();return`${w} x${z}: scroll ${r.s} pics ${r.L}-${r.R} ${r.s>w+1?'BAD '+r.bad.join(' | '):'ok'}`}));
console.log(out.join('\n'));await b.close()})()
