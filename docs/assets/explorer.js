'use strict';
(() => {
 const byId=id=>document.getElementById(id);
 const node=(tag,value)=>{const e=document.createElement(tag);if(value!==undefined)e.textContent=value;return e;};
 const labels={verified:'原文已核验',metadata_verified:'仅元数据核验',pending:'待核验'};
 let records=[],topics=[],profiles=[];
 const makeLink=(label,url)=>{const a=node('a',label);a.href=url;return a;};
 const getJSON=async url=>{const r=await fetch(url);if(!r.ok)throw Error(url);return r.json();};
 function renderOptions(){const t=byId('track-filter').value,select=byId('research-filter'),previous=select.value;select.replaceChildren(new Option('全部',''));for(const topic of topics.filter(x=>!t||x.id.startsWith(t)))select.add(new Option(topic.id+' · '+topic.title,topic.id));if([...select.options].some(o=>o.value===previous))select.value=previous;}
 function render(){
  const track=byId('track-filter').value,topic=byId('research-filter').value,domain=byId('domain-filter').value,verification=byId('verification-filter').value,q=byId('evidence-query').value.trim().toLowerCase();
  const selected=topics.filter(x=>(!track||x.id.startsWith(track))&&(!topic||x.id===topic));
  const detail=byId('research-detail');detail.replaceChildren();
  for(const x of selected){const item=node('details');item.className='research-item';if(topic)item.open=true;item.append(node('summary',x.id+' · '+x.title+' · '+x.priority));for(const [label,value] of [['Requirement',x.requirement],['Gap / falsification',x.gap],['Working groups',x.groups],['Experiment',x.experiment+' · '+x.kpi]]){const p=node('p');p.append(node('strong',label+': '),document.createTextNode(value));item.append(p);}item.append(makeLink('阅读研究文档 →','#'+x.document));detail.append(item);}
  const filtered=records.filter(r=>(!track||r.research_ids.some(i=>i.startsWith(track)))&&(!topic||r.research_ids.includes(topic))&&(!domain||r.domain===domain)&&(!verification||r.verification===verification)&&(!q||JSON.stringify(r).toLowerCase().includes(q)));
  byId('evidence-count').textContent=filtered.length+' / '+records.length+' 条证据记录';
  const rows=byId('evidence-rows');rows.replaceChildren();
  for(const r of filtered){const tr=node('tr'),source=node('td'),state=node('td'),claim=node('td');source.append(makeLink(r.document,r.url),node('div',r.id+' · '+r.domain+' · '+r.group),node('small',r.research_ids.join(' / ')));state.append(node('strong',labels[r.verification]),node('div',r.status),node('small',r.checked_on||'未核验'));claim.append(node('strong',r.topic),node('p',r.claim),node('small',[r.version,r.section].filter(Boolean).join(' · ')));tr.append(source,state,claim);rows.append(tr);}
  if(!filtered.length){const tr=node('tr'),td=node('td','没有匹配记录');td.colSpan=3;tr.append(td);rows.append(tr);}
 }
 async function init(){try{const [r,t,p]=await Promise.all([getJSON('data/evidence.json'),getJSON('data/research.json'),getJSON('data/traffic-profiles.json')]);records=r;topics=t;profiles=p.profiles;const metrics=byId('evidence-metrics');for(const [label,value] of [['研究课题',topics.length],['证据记录',records.length],['原文已核验',records.filter(x=>x.verification==='verified').length],['仅元数据核验',records.filter(x=>x.verification==='metadata_verified').length],['待核验',records.filter(x=>x.verification==='pending').length]]){const e=node('div');e.append(node('small',label),node('strong',String(value)));metrics.append(e);}renderOptions();render();for(const p of profiles){const e=node('div');e.className='traffic-card';e.append(node('strong',p.id+' · '+p.ue_count+' UE · '+p.deployment),node('p','UL '+p.ul_bytes+' B / DL '+p.dl_bytes+' B · '+p.arrival.period_ms+' ms 周期'),node('p','有效预算 '+(Math.min(p.deadline_ms,p.action_step_ms*p.actions_remaining)-p.guard_ms)+' ms · '+p.compute.kind+' compute · synthetic'));byId('traffic-profiles').append(e);}byId('track-filter').addEventListener('change',()=>{renderOptions();render();});for(const id of ['research-filter','domain-filter','verification-filter'])byId(id).addEventListener('change',render);byId('evidence-query').addEventListener('input',render);}catch(err){byId('evidence-count').textContent='证据索引加载失败：请刷新或直接访问仓库。';}}
 init();
})();
