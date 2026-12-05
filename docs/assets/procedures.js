'use strict';
(() => {
 const $=id=>document.getElementById(id);
 const el=(tag,text,cls)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e;};
 const link=(text,href,cls)=>{const a=el('a',text,cls);a.href=href;return a;};
 const get=async p=>{const r=await fetch(p);if(!r.ok)throw Error(p);return r.json();};
 const NS='http://www.w3.org/2000/svg';
 function svg(tag,attrs={},text){const n=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,String(v));if(text!==undefined)n.textContent=text;return n;}
 let data,byId=new Map(),evidence=new Map(),research=new Map(),selected=null,activePath=null,index=-1,timer=null;
 const activeRoute=()=>location.hash==='#procedures'||location.hash.startsWith('#procedure/');
 const positions={ue:100,ran:340,edge:580};
 const palette={ue:'#668da9',ran:'#628d80',edge:'#b39767'};
 const statusLabels={verified:'原文已核验',metadata_verified:'仅元数据核验',pending:'待核验'};
 function stop(){if(timer!==null){clearInterval(timer);timer=null;}$('proc-play').textContent='播放';}
 function setIndex(n){if(!activePath)return;index=Math.max(-1,Math.min(activePath.steps.length-1,n));renderStep();if(index===activePath.steps.length-1)stop();}
 function renderSequence(){const steps=activePath.steps,w=680,h=84+steps.length*62;const diagram=svg('svg',{viewBox:'0 0 '+w+' '+h,role:'img','aria-label':'流程事件时序图，当前步骤 '+(index+1)+' / '+steps.length});
 const defs=svg('defs');for(const [id,color] of Object.entries(palette)){const marker=svg('marker',{id:'proc-arrow-'+id,viewBox:'0 0 10 10',refX:9,refY:5,markerWidth:6,markerHeight:6,orient:'auto-start-reverse'});marker.append(svg('path',{d:'M0 0L10 5L0 10Z',fill:color}));defs.append(marker);}diagram.append(defs);
 for(const a of data.actors){const x=positions[a.id];diagram.append(svg('rect',{x:x-82,y:9,width:164,height:37,rx:6,fill:palette[a.id],'fill-opacity':.14,stroke:palette[a.id]}),svg('text',{x,y:32,'text-anchor':'middle','font-size':14,'font-weight':700,fill:'#20343e'},a.label),svg('line',{x1:x,x2:x,y1:47,y2:h-10,stroke:'#a8b6b1','stroke-dasharray':'4 5'}));}
 steps.forEach((s,i)=>{const y=77+i*62,x1=positions[s.from],x2=positions[s.to],color=palette[s.from],opacity=i>index?.35:1;const group=svg('g',{opacity,'data-step':i,class:i===index?'proc-active-step':''});
 if(i===index)group.append(svg('rect',{x:7,y:y-22,width:w-14,height:55,rx:6,fill:'#e6efe9',stroke:'#94b3a6'}));
 group.append(svg('text',{x:18,y:y+11,'font-size':12,fill:'#5f7179'},String(i+1).padStart(2,'0')));
 if(s.from===s.to){group.append(svg('path',{d:'M'+x1+' '+y+' h56 v18 h-56',fill:'none',stroke:color,'stroke-width':2,'marker-end':'url(#proc-arrow-'+s.from+')'}));}
 else group.append(svg('line',{x1,x2,y1:y,y2:y,stroke:color,'stroke-width':2,'marker-end':'url(#proc-arrow-'+s.from+')'}));
 const labelX=s.from===s.to?(s.from==='edge'?x1-6:x1+4):(x1+x2)/2;
 const anchor=s.from===s.to?(s.from==='edge'?'end':'start'):'middle';
 group.append(svg('text',{x:labelX,y:y-7,'text-anchor':anchor,'font-size':12,'font-weight':i===index?700:500,fill:'#20343e'},s.signal));
 group.append(svg('text',{x:(x1+x2)/2,y:y+29,'text-anchor':'middle','font-size':10,fill:'#5f7179'},s.layer));
 diagram.append(group);});
 $('proc-sequence').replaceChildren(diagram);}
 function renderStep(){const n=activePath.steps.length,s=activePath.steps[index];$('proc-progress').textContent='步骤 '+(index+1)+' / '+n+' · '+(index===n-1?'路径结束：'+activePath.outcome:index<0?'尚未执行事件':'当前：'+s.signal);
 $('proc-prev').disabled=index<0;$('proc-next').disabled=index>=n-1;$('proc-play').disabled=index>=n-1;
 const current=$('proc-current');current.replaceChildren();if(s){current.append(el('p',s.layer,'eyebrow'),el('h4',s.signal),el('p',s.detail),el('p',s.from===s.to?'本地事件 · '+data.actors.find(a=>a.id===s.from).label:data.actors.find(a=>a.id===s.from).label+' → '+data.actors.find(a=>a.id===s.to).label,'micro'));}else current.append(el('p','点击下一步或播放，从第一个事件开始。'));
 const states=$('proc-states');states.replaceChildren();for(const a of data.actors){const box=el('div',undefined,'proc-state');box.style.borderLeftColor=palette[a.id];box.append(el('small',a.label),el('strong',s?s.state[a.id]:'未开始'));states.append(box);}renderSequence();}
 function selectPath(id){stop();activePath=selected.paths.find(p=>p.id===id)||selected.paths[0];$('proc-path').value=activePath.id;setIndex(-1);}
 function renderSelected(p){stop();selected=p;$('proc-workspace').hidden=false;$('proc-title').textContent=p.title;$('proc-tech-link').href='#technology/'+p.module;
 const compare=$('proc-compare');compare.replaceChildren();for(const [title,body,cls] of [['NR baseline · 简化示意',p.baseline,'nr'],['Candidate · hypothesis',p.candidate,'study']]){const block=el('div',undefined,'tech-block '+cls);block.append(el('h3',title),el('p',body));compare.append(block);}
 const select=$('proc-path');select.replaceChildren(...p.paths.map(q=>new Option(q.title,q.id)));
 const refs=$('proc-refs');refs.replaceChildren(el('h3','关联研究、实验与证据'));const chips=el('div',undefined,'tech-chips');for(const id of p.research_ids)chips.append(link(id+' · '+research.get(id).title,'?topic='+encodeURIComponent(id)+'#explorer'));for(const id of p.experiment_ids)chips.append(link(id+' · 实验计划','#evaluation'));refs.append(chips);
 for(const id of p.evidence_ids){const e=evidence.get(id),box=el('div',undefined,'concept-evidence');box.append(link(e.document,e.url),el('span',statusLabels[e.verification],'micro'),el('p',e.claim));refs.append(box);}selectPath(p.paths[0].id);
 }
 function onRoute(){stop();if(!data||!activeRoute())return;const id=location.hash.startsWith('#procedure/')?location.hash.slice(11):data.procedures[0].id,p=byId.get(id);for(const a of $('proc-library').querySelectorAll('a')){if(a.dataset.id===id)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');}if(!p){$('proc-workspace').hidden=true;$('proc-status').textContent='未找到指定流程，请选择一个流程。';return;}$('proc-status').textContent=data.procedures.length+' 类流程 · '+data.procedures.reduce((n,p)=>n+p.paths.length,0)+' 条解释性路径';renderSelected(p);}
 async function init(){try{const [d,ev,rs]=await Promise.all([get('data/procedures.json'),get('data/evidence.json'),get('data/research.json')]);data=d;byId=new Map(d.procedures.map(p=>[p.id,p]));evidence=new Map(ev.map(e=>[e.id,e]));research=new Map(rs.map(r=>[r.id,r]));for(const p of d.procedures){const a=link('','#procedure/'+p.id,'proc-card');a.dataset.id=p.id;a.append(el('small',p.research_ids.join(' / ')),el('strong',p.title),el('span',p.paths.length+' 条路径 · '+p.experiment_ids.join(' / '),'micro'));$('proc-library').append(a);}
 $('proc-path').addEventListener('change',e=>selectPath(e.target.value));$('proc-reset').addEventListener('click',()=>{stop();setIndex(-1);});$('proc-prev').addEventListener('click',()=>{stop();setIndex(index-1);});$('proc-next').addEventListener('click',()=>{stop();setIndex(index+1);});$('proc-play').addEventListener('click',()=>{if(timer!==null){stop();return;}if(!activePath||index>=activePath.steps.length-1)return;$('proc-play').textContent='暂停';timer=setInterval(()=>setIndex(index+1),950);});onRoute();
 }catch(e){$('proc-status').textContent='流程数据加载失败，请刷新。';}}
 document.addEventListener('research:route',onRoute);init();
})();
