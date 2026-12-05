const assert = require('node:assert/strict');
const {spawn} = require('node:child_process');
const {chromium} = require('playwright');
const server=spawn('python3',['-m','http.server','4173','--bind','127.0.0.1'],{stdio:'ignore'});
const url='http://127.0.0.1:4173/docs/';
(async()=>{
 let browser;
 try {
  let ready=false;
  for(let i=0;i<50;i++){try{if((await fetch(url)).ok){ready=true;break;}}catch{}await new Promise(r=>setTimeout(r,100));}
  assert(ready,'HTTP server did not start');
  browser=await chromium.launch({headless:true});
  const page=await browser.newPage({viewport:{width:1440,height:900}});
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  page.on('response',r=>{if(r.url().startsWith(url)&&r.status()>=400)errors.push(r.status()+' '+r.url());});
  await page.goto(url);
  await page.locator('#tracks .track').last().waitFor({state:'visible'});
  assert.equal(await page.locator('#tracks .track').count(),3);
  assert.equal(await page.locator('#slack').textContent(),'20.0 ms');
  await page.locator('#compute').fill('120');
  assert.equal(await page.locator('#slack').textContent(),'-40.0 ms');
  await page.locator('#search').fill('SCMC');
  await page.locator('#results a[href="#track-a"]').waitFor({state:'visible'});
  await page.locator('#results a[href="#track-a"]').click();
  await page.locator('#article h1').waitFor({state:'visible'});
  assert.match(await page.locator('#article h1').textContent(),/UL-centric/);
  const catalog=await (await fetch(url+'catalog.json')).json();
  for(const d of catalog){await page.locator('nav a[href="#'+d.id+'"]').click();await page.locator('#article a.source[href="'+d.path+'"]').waitFor({state:'visible'});assert.equal(await page.locator('#article a.source').getAttribute('href'),d.path);}
  await page.locator('nav a[href="#explorer"]').click();
  await page.locator('#evidence-rows tr').first().waitFor({state:'visible'});
  assert.equal(await page.locator('#research-detail details').count(),15);
  await page.locator('#track-filter').selectOption('C');
  await page.locator('#research-filter').selectOption('C1');
  assert.equal(await page.locator('#research-detail details').count(),1);
  await page.locator('#domain-filter').selectOption('Patent');
  assert.match(await page.locator('#evidence-rows').textContent(),/CN120787461A/);
  await page.locator('#verification-filter').selectOption('verified');
  assert.match(await page.locator('#evidence-rows').textContent(),/没有匹配记录/);
  assert.equal(await page.locator('#traffic-profiles .traffic-card').count(),3);
  await page.setViewportSize({width:390,height:844});
  await page.goto(url+'#home');
  await page.locator('#tracks .track').last().waitFor({state:'visible'});
  assert(await page.locator('#lab').isVisible());
  assert.equal(errors.length,0,errors.join('\n'));
  console.log('Browser smoke: home, search, documents, calculator, mobile viewport passed');
 } finally {if(browser)await browser.close();server.kill();}
})().catch(e=>{console.error(e);process.exitCode=1;});
