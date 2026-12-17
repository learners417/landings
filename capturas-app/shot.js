const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
p.on('pageerror',e=>console.log('ERR',e.message));
for(const s of ['d1','d2','d3','d4','d5','c10','c30','c38','c88']){await p.goto('file://'+__dirname+'/app.html?s='+s);await p.waitForTimeout(500);await p.screenshot({path:__dirname+'/'+s+'.png'})}
await b.close()})();
