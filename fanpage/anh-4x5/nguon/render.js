const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
for(const id of process.argv.slice(2)){await p.goto('file:///tmp/anh/tpl.html?id='+id);await p.waitForSelector('body[data-ok]');await p.waitForTimeout(200);
const of=await p.evaluate(()=>{const c=document.getElementById('c');const r=[];c.querySelectorAll('*').forEach(e=>{const b=e.getBoundingClientRect();if(b.right>1081||b.bottom>1351)r.push(e.className+':'+Math.round(b.right)+'x'+Math.round(b.bottom))});const f=document.querySelector('.foot').getBoundingClientRect(),bd=document.querySelector('.body');return {r,bodyOverflow:bd.scrollHeight>bd.clientHeight+2,fonts:[...document.fonts].filter(f=>f.status=='loaded').length}});
console.log(id,JSON.stringify(of));await p.screenshot({path:'/tmp/anh/'+id+'.png'});}
await b.close();})();
