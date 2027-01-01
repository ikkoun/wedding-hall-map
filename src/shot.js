const {chromium}=require(process.argv[2]);(async()=>{const b=await chromium.launch({executablePath:process.argv[3]});
const go=async(w,h,n,f,o={})=>{const c=await b.newContext({viewport:{width:w,height:h},...o}),p=await c.newPage();p.setDefaultTimeout(4000);p.on('pageerror',e=>console.log(n,'ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log(n,m.text()));await p.goto('file:///tmp/w/test.html');await p.waitForTimeout(400);if(f)await f(p);await p.waitForTimeout(900);console.log(n,await p.textContent('#cnt'),await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth));await p.screenshot({path:n+'.png'});await c.close()};

const pre=async p=>{for(const s of['el-convention','rubel','opelriseu-weddingconvention'])await p.evaluate(s=>{const f=JSON.parse(localStorage.getItem('wh-fav')||'[]');f.push(s);localStorage.setItem('wh-fav',JSON.stringify(f));localStorage.setItem('wh-memo','{"rubel":"250명 견적 <b>받음"}')},s);await p.reload();await p.waitForTimeout(300)};
await Promise.all([
go(1280,800,'a'),
go(1280,1300,'b',async p=>{await pre(p);await p.click('#tFav');await p.click('[data-go=el-convention]')}),
go(390,844,'c',async p=>{await pre(p);await p.click('#favTop')}),
go(390,2300,'d',async p=>{await p.click('#fold summary');await p.click('#nohub');await p.click('[data-h="14"]');await p.selectOption('#base','사당')})]);
await b.close()})()