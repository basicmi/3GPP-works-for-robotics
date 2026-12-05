'use strict';
(() => {
 const $=id=>document.getElementById(id);
 const el=(tag,text,cls)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e;};
 const link=(text,href,cls)=>{const a=el('a',text,cls);a.href=href;return a;};
 const get=async p=>{const r=await fetch(p);if(!r.ok)throw Error(p);return r.json();};
 let modules=[],evidence=new Map(),research=new Map(),concepts=new Map(),ready=false;
 const labels={verified:'原文已核验',metadata_verified:'仅元数据核验',pending:'待核验'};
 const route=()=>location.hash.startsWith('#technology/')?location.hash.slice(12):null;
 function sources(ids){return ids.map(id=>evidence.get(id)).filter(Boolean);}
 function filtered(){const q=$('tech-query').value.trim().toLowerCase(),track=$('tech-track').value,status=$('tech-verification').value;return modules.filter(m=>(!q||JSON.stringify(m).toLowerCase().includes(q))&&(!track||m.research_ids.some(id=>id.startsWith(track)))&&(!status||sources([...m.nr_evidence,...m.study_evidence]).some(e=>e.verification===status)));}
 function list(items){const ul=el('ul');for(const item of items)ul.append(el('li',item));return ul;}
 function chips(ids,kind){const wrap=el('div',undefined,'tech-chips');for(const id of ids){if(kind==='research')wrap.append(link(id+' · '+research.get(id).title,'?topic='+encodeURIComponent(id)+'#explorer'));else if(kind==='concept')wrap.append(link(concepts.get(id).term,'#concept/'+id));else wrap.append(el('span',id));}return wrap;}
 function render(){if(!ready)return;const found=filtered(),rows=$('tech-rows'),id=route();rows.replaceChildren();$('tech-count').textContent=found.length+' / '+modules.length+' 个技术模块 · 状态筛选匹配关联证据，不表示整个模块已核验';
 for(const m of found){const tr=el('tr');if(id===m.id)tr.className='tech-selected';const a=link(m.title,'#technology/'+m.id);if(id===m.id)a.setAttribute('aria-current','page');const c=el('td');c.append(a,el('small',m.subtitle));const nr=el('td');nr.append(list(m.nr));const study=el('td');study.append(list(m.study));const refs=el('td');refs.append(chips(m.research_ids,'short'));tr.append(c,nr,study,refs);rows.append(tr);}
 if(!found.length){const tr=el('tr'),td=el('td','没有匹配模块。');td.colSpan=4;tr.append(td);rows.append(tr);}
 renderDetail();}
 function evidencePanel(title,ids){const panel=el('div',undefined,'tech-evidence-panel');panel.append(el('h3',title));for(const e of sources(ids)){const item=el('div',undefined,'concept-evidence');const badge=el('span',labels[e.verification],'evidence-status '+e.verification);item.append(link(e.document,e.url),badge,el('p',e.claim),el('small',[e.id,e.version,e.section].filter(Boolean).join(' · ')));panel.append(item);}return panel;}
 function renderDetail(){const panel=$('tech-detail');panel.replaceChildren();const id=route(),m=modules.find(x=>x.id===id);if(!m){panel.append(el('h2',id?'未找到技术模块':'选择一个技术模块'),el('p','点击矩阵中的模块，查看研究缺口、候选设计、停止条件、关联证据和实验。'));return;}
 panel.append(el('p','MODULE / '+m.id.toUpperCase(),'eyebrow'),el('h2',m.title),el('p',m.subtitle+' · '+m.groups,'micro'));
 const compare=el('div',undefined,'tech-compare');for(const [title,items,cls] of [['NR baseline',m.nr,'nr'],['6G study · 未确认为 agreement',m.study,'study']]){const block=el('div',undefined,'tech-block '+cls);block.append(el('h3',title),list(items));compare.append(block);}panel.append(compare);
 for(const [title,body,cls] of [['研究缺口',m.gap,''],['候选设计 / hypothesis',m.candidate,''],['停止条件 / falsification gate',m.gate,'gate'],['评估 KPI',m.kpi,'']]){const block=el('div',undefined,'tech-block '+cls);block.append(el('h3',title),el('p',body));panel.append(block);}
 panel.append(el('h3','关联研究与实验'),chips(m.research_ids,'research'),chips(m.experiment_ids,'short'),link('实验评估体系 →','#evaluation'),el('h3','关联技术概念'),chips(m.concept_ids,'concept'));
 const evidenceGrid=el('div',undefined,'tech-compare');evidenceGrid.append(evidencePanel('NR evidence',m.nr_evidence),evidencePanel('6G evidence / leads',m.study_evidence));panel.append(evidenceGrid,link('查看 PHY/MAC 过程实验室 →','#procedures'));
 }
 function onRoute(){if(!ready)return;if(location.hash==='#technology'||location.hash.startsWith('#technology/')){render();if(route()&&modules.some(m=>m.id===route()))requestAnimationFrame(()=>{if(route()&&!$('technology').hidden)$('tech-detail').scrollIntoView({block:'start'});});}}
 async function init(){try{const [data,ev,rs,cs]=await Promise.all([get('data/technology-matrix.json'),get('data/evidence.json'),get('data/research.json'),get('data/concepts.json')]);modules=data.modules;evidence=new Map(ev.map(x=>[x.id,x]));research=new Map(rs.map(x=>[x.id,x]));concepts=new Map(cs.concepts.map(x=>[x.id,x]));$('tech-query').addEventListener('input',render);for(const id of ['tech-track','tech-verification'])$(id).addEventListener('change',render);$('tech-reset').addEventListener('click',()=>{for(const id of ['tech-query','tech-track','tech-verification'])$(id).value='';render();});ready=true;onRoute();}catch(e){$('tech-count').textContent='技术矩阵加载失败，请刷新。';}}
 document.addEventListener('research:route',onRoute);init();
})();
