const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:900},deviceScaleFactor:1});
for(const id of process.argv.slice(2)){await p.goto('file:///tmp/anh/v2.html?id='+id);await p.waitForSelector('body[data-ok]');await p.waitForTimeout(200);
const r=await p.evaluate(()=>{const r=[];document.querySelectorAll('#c *').forEach(e=>{const b=e.getBoundingClientRect();if(b.width&&(b.right>1601||b.bottom>901||b.left<-1))r.push((e.className.baseVal??e.className)+':'+Math.round(b.right)+'x'+Math.round(b.bottom))});return r});
console.log(id,JSON.stringify(r));await p.screenshot({path:'/tmp/anh/v2/'+id+'.png'});}
await b.close();})();
