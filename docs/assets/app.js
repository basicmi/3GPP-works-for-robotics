'use strict';
const $=id=>document.getElementById(id);
let catalog=[], bodies=new Map();
const failedDocuments = new Set();
const el=(tag,text)=>{const n=document.createElement(tag);if(text!==undefined)n.textContent=text;return n;};
function inline(target,text){
 const pattern=/\[([^\]]+)\]\((https:\/\/[^\s)]+|[a-zA-Z0-9_./-]+\.md|#[a-z0-9-]+)\)/g;
 let start=0;for(const m of text.matchAll(pattern)){target.append(document.createTextNode(text.slice(start,m.index)));const a=el('a',m[1]);a.href=m[2];target.append(a);start=m.index+m[0].length;}target.append(document.createTextNode(text.slice(start)));
}
function renderMarkdown(text){
 const out=document.createDocumentFragment();const lines=text.split(/\r?\n/);
 for(let i=0;i<lines.length;){const s=lines[i].trim();if(!s){i++;continue;}
 if(/^#{1,6} /.test(s)){const level=s.match(/^#+/)[0].length;const n=el('h'+level);inline(n,s.slice(level+1));out.append(n);i++;continue;}
 if(s.startsWith('|')&&i+1<lines.length&&/^\|[\s:|-]+\|$/.test(lines[i+1].trim())){const wrap=el('div');wrap.className='table-wrap';const table=el('table');const row=(line,tag)=>{const tr=el('tr');line.trim().slice(1,-1).split('|').forEach(v=>{const cell=el(tag);inline(cell,v.trim());if(tag==='th')cell.scope='col';tr.append(cell);});return tr;};const head=el('thead');head.append(row(s,'th'));table.append(head);const body=el('tbody');i+=2;while(i<lines.length&&lines[i].trim().startsWith('|'))body.append(row(lines[i++],'td'));table.append(body);wrap.append(table);out.append(wrap);continue;}
 if(/^(- |\d+\. )/.test(s)){const ordered=/^\d/.test(s);const list=el(ordered?'ol':'ul');const re=ordered?/^\d+\. /:/^- /;while(i<lines.length&&re.test(lines[i].trim())){const li=el('li');inline(li,lines[i++].trim().replace(re,''));list.append(li);}out.append(list);continue;}
 const p=el('p');inline(p,s);out.append(p);i++;
 }return out;
}
function navLink(d){const a=el('a',d.title);a.href='#'+d.id;a.dataset.route=d.id;return a;}
function route(){const id=location.hash.slice(1)||'home';const d=catalog.find(x=>x.id===id);const explorer=id==='explorer',sandbox=id==='sandbox',concepts=id==='concepts'||id.startsWith('concept/'),technology=id==='technology'||id.startsWith('technology/'),procedures=id==='procedures'||id.startsWith('procedure/'),sources=id==='sources'||id.startsWith('source/'),simulation=id==='simulation';$('simulation').hidden=!simulation;$('sources').hidden=!sources;$('procedures').hidden=!procedures;$('technology').hidden=!technology;$('concepts').hidden=!concepts;$('explorer').hidden=!explorer;$('hero').hidden=!!d||explorer||sandbox||concepts||technology||procedures||sources||simulation;$('lab').hidden=!!d||explorer||concepts||technology||procedures||sources||simulation;const snapshot=document.getElementById(id);
const showSnapshot=snapshot?.classList.contains('research-snapshot')&&!bodies.has(id);
if(snapshot?.classList.contains('research-snapshot'))snapshot.hidden=!showSnapshot;
$('reader').hidden=!d||showSnapshot;$('results').hidden=true;document.querySelectorAll('nav a').forEach(a=>{if(a.getAttribute('href')==='#'+(sources?'sources':procedures?'procedures':technology?'technology':concepts?'concepts':id))a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});if(d&&!showSnapshot){$('article').replaceChildren(renderMarkdown(bodies.get(id)||(failedDocuments.has(id)?'文档加载失败，可通过下方链接阅读原文。':'正在加载文档…')));const a=el('a','查看原始 Markdown ↗');a.href=failedDocuments.has(id)?'https://github.com/basicmi/3GPP-works-for-robotics/blob/main/docs/'+d.path:d.path;a.className='source';$('article').append(a);document.title=d.title+' | Robotics Radio Lab';document.dispatchEvent(new CustomEvent('research:document',{detail:d}));}else document.title=showSnapshot?snapshot.querySelector('h1').textContent+' | Robotics Radio Lab':simulation?'Simulation Dashboard | Robotics Radio Lab':sources?'Source Research Center | Robotics Radio Lab':procedures?'Procedure Studio | Robotics Radio Lab':technology?'Technology Explorer | Robotics Radio Lab':concepts?'Concept Atlas | Robotics Radio Lab':explorer?'Research Explorer | Robotics Radio Lab':'Robotics Radio Lab | 3GPP Research';if(id!=='home'&&window.matchMedia('(max-width:650px)').matches)$('main-content').scrollIntoView();else window.scrollTo(0,0);document.dispatchEvent(new CustomEvent('research:route',{detail:id}));}
function search(){const q=$('search').value.trim().toLowerCase();const out=$('results');if(!q){out.hidden=true;return;}const found=catalog.filter(d=>(d.title+' '+d.summary+' '+(bodies.get(d.id)||'')).toLowerCase().includes(q));out.replaceChildren(el('h2','检索结果 · '+found.length));for(const d of found){const a=navLink(d);a.append(document.createTextNode(' — '+d.summary));a.addEventListener('click',()=>{$('search').value='';out.hidden=true;});out.append(a);}if(!found.length)out.append(el('p','没有匹配文档。'));out.hidden=false;}
function calculate(){const ids=['actions','step','ul','compute','dl','guard','size'];const values=ids.map(id=>$ (id).valueAsNumber);const [n,s,u,c,d,g,b]=values;const valid=values.every(Number.isFinite)&&Number.isInteger(n)&&n>0&&s>0&&u>0&&[c,d,g,b].every(v=>v>=0);if(!valid){for(const id of ['latency','slack','rate'])$(id).textContent='—';$('verdict').textContent='请输入有效的非负数，动作数为正整数，间隔和 UL 时长大于 0。';$('verdict').className='bad';return;}const t=u+c+d+g,slack=n*s-t;$('latency').textContent=t.toFixed(1)+' ms';$('slack').textContent=slack.toFixed(1)+' ms';$('rate').textContent=(8000*b/u).toFixed(1)+' Mbps';$('verdict').className=slack<0?'bad':'good';$('verdict').textContent=slack<0?'当前假设下无法按时完成，需本地降级或调整任务。':'当前简化假设下可以按时返回；仍需验证动作有效期。';}
async function loadDocument(d){
 try {
  const response=await fetch(d.path);
  if(!response.ok)throw Error(d.path);
  bodies.set(d.id,await response.text());
 } catch {
  failedDocuments.add(d.id);
 }
 if(location.hash==='#'+d.id)route();
 if($('search').value.trim())search();
}

async function boot(){
 try {
  const response=await fetch('catalog.json',{cache:'no-cache'});
  if(!response.ok)throw Error('catalog');
  catalog=await response.json();
  let group='';for(const d of catalog){if(group!==d.group){group=d.group;$('nav').append(el('h3',group));}$('nav').append(navLink(d));if(d.id.startsWith('track-')){const a=navLink(d);a.className='track';const label=el('span','TRACK '+d.id.slice(-1).toUpperCase());label.className='track-kicker';const figure=el('img');figure.src='assets/figures/'+d.id+'.svg';figure.alt='技术机制示意';figure.className='track-figure';const action=el('span','阅读研究专题 →');action.className='track-action';a.replaceChildren(label,el('strong',d.title.replace(/^[ABC] · /,'')),figure,el('p',d.summary),action);$('tracks').append(a);}}
  route();
  const current=catalog.find(d=>location.hash==='#'+d.id);
  const documents=current?[current,...catalog.filter(d=>d!==current)]:catalog;
  await Promise.all(documents.map(loadDocument));
  if(failedDocuments.size)$('nav').append(el('p','部分文档加载失败，请刷新或访问 GitHub。'));
 } catch {
  $('tracks').append(el('p','研究目录加载失败。请通过 GitHub Pages 或本地 HTTP 服务访问。'));
 }
}
window.addEventListener('hashchange',route);$('search').addEventListener('input',search);document.querySelectorAll('#lab input').forEach(n=>n.addEventListener('input',calculate));calculate();boot();
