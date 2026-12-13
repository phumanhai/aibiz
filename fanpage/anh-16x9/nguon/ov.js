const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:900}});
await p.goto('file:///tmp/anh/ov01.html');await p.waitForSelector('body[data-ok]');await p.waitForTimeout(200);
await p.screenshot({path:'/tmp/anh/ov01.png',omitBackground:true});
await p.evaluate(()=>document.body.style.background='linear-gradient(135deg,#cfe3ff,#ffffff)');await p.screenshot({path:'/tmp/anh/ov01-prev.png'});await b.close()})();
