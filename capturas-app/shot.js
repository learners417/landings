const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
for(const d of [1,2,3,4,5,10,30,38,88]){await p.goto('file:///tmp/claude-0/l/app3/app.html?d='+d);await p.waitForTimeout(400);await p.screenshot({path:'/tmp/claude-0/l/app3/dia'+d+'.png'})}
await b.close()})();
