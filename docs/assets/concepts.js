'use strict';
(() => {
 const $=id=>document.getElementById(id);
 const el=(tag,text,cls)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e;};
 const link=(text,href,cls)=>{const a=el('a',text,cls);a.href=href;return a;};
 const get=async p=>{const r=await fetch(p);if(!r.ok)throw Error(p);return r.json();};
 const labels={nr:'NR 机制',study:'研究方向',hypothesis:'项目假设',general:'通用概念'};
 const categories={AI:'AI 与业务',Spectrum:'频谱与双工',Control:'控制信令',MAC:'MAC 与 HARQ',PHY:'物理层',Energy:'节能',Access:'接入与同步'};
 let concepts=[],evidence=[],research=[],byId=new Map(),matcher=null,terms=new Map(),ready=false,activeTip=null;
 function badge(c){return el('span',labels[c.status],'concept-badge '+c.status);}
 function url(id){return '#concept/'+id;}
 function current(){return location.hash.startsWith('#concept/')?location.hash.slice(9):null;}
 function filter(){const q=$('concept-query').value.trim().toLowerCase(),cat=$('concept-category').value,s=$('concept-status').value;
 return concepts.filter(c=>(!cat||c.category===cat)&&(!s||c.status===s)&&(!q||[c.term,c.full,c.definition,c.relevance,...c.aliases].join(' ').toLowerCase().includes(q)));}
 function renderList(){if(!ready)return;const found=filter(),list=$('concept-list');list.replaceChildren();$('concept-count').textContent=found.length+' / '+concepts.length+' 个概念';const selected=current();for(const c of found){const a=link('',url(c.id),'concept-card');if(selected===c.id)a.setAttribute('aria-current','page');a.append(el('strong',c.term),badge(c),el('span',c.full,'concept-full'),el('p',c.definition));list.append(a);}if(!found.length)list.append(el('p','没有匹配概念。'));renderDetail();}
 function renderDetail(){const target=$('concept-detail');target.replaceChildren();const id=current();const c=byId.get(id);if(!c){target.append(el('p','CONCEPT READER','eyebrow'),el('h2',id?'未找到该概念':'选择一个概念'),el('p','点击卡片或文档中的术语，查看解释、研究关联和证据。'));return;}
 target.append(el('p',categories[c.category],'eyebrow'),el('h2',c.term),el('p',c.full,'concept-full'),badge(c),el('h3','概念解释'),el('p',c.definition),el('h3','与本项目的关系'),el('p',c.relevance));
 target.append(el('h3','关联概念'));const rel=el('div',undefined,'concept-links');for(const id of c.related)rel.append(link(byId.get(id).term,url(id)));target.append(rel);
 target.append(el('h3','关联研究课题'));const refs=el('div',undefined,'concept-links');for(const id of c.research_ids){const t=research.find(x=>x.id===id);if(t)refs.append(link(id+' · '+t.title,'?topic='+encodeURIComponent(id)+'#explorer'));}target.append(refs);
 target.append(el('h3','关联证据'));if(!c.evidence_ids.length)target.append(el('p','暂无直接关联的证据记录。','micro'));for(const id of c.evidence_ids){const e=evidence.find(x=>x.id===id);if(!e)continue;const block=el('div',undefined,'concept-evidence');block.append(link(e.document,e.url),el('span',e.verification==='verified'?'原文已核验':e.verification==='metadata_verified'?'仅元数据核验':'待核验','micro'),el('p',e.claim));target.append(block);}
 }
 function hideTip(){const tip=$('concept-tooltip');if(activeTip)activeTip.removeAttribute('aria-describedby');activeTip=null;tip.hidden=true;}
 function showTip(a){const c=byId.get(a.dataset.concept);if(!c)return;hideTip();activeTip=a;const tip=$('concept-tooltip');tip.replaceChildren(el('strong',c.term+' · '+labels[c.status]),el('p',c.definition),el('small','点击进入概念图谱'));tip.hidden=false;a.setAttribute('aria-describedby','concept-tooltip');const r=a.getBoundingClientRect(),w=tip.offsetWidth,h=tip.offsetHeight;tip.style.left=Math.max(8,Math.min(r.left,window.innerWidth-w-8))+'px';tip.style.top=(r.bottom+h+12<=window.innerHeight?r.bottom+6:Math.max(8,r.top-h-6))+'px';}
 function annotate(){if(!matcher)return;const article=$('article');const walker=document.createTreeWalker(article,NodeFilter.SHOW_TEXT,{acceptNode(n){return n.parentElement.closest('a,button,code,pre,h1,h2,h3,h4,figcaption')?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT;}});const nodes=[];while(walker.nextNode())nodes.push(walker.currentNode);
 for(const n of nodes){const text=n.nodeValue;matcher.lastIndex=0;let cursor=0,hit=false;const frag=document.createDocumentFragment();for(const m of text.matchAll(matcher)){const start=m.index,word=m[0];const prev=text[start-1]||'',next=text[start+word.length]||'';if(/[A-Za-z0-9_]/.test(prev)||/[A-Za-z0-9_]/.test(next))continue;const c=terms.get(word.toLowerCase());if(!c)continue;frag.append(document.createTextNode(text.slice(cursor,start)));const a=link(word,url(c.id),'concept-inline');a.dataset.concept=c.id;a.addEventListener('mouseenter',()=>showTip(a));a.addEventListener('mouseleave',hideTip);a.addEventListener('focus',()=>showTip(a));a.addEventListener('blur',hideTip);frag.append(a);cursor=start+word.length;hit=true;}if(hit){frag.append(document.createTextNode(text.slice(cursor)));n.replaceWith(frag);}}
 }
 function onRoute(){hideTip();if(!ready)return;if(location.hash==='#concepts'||location.hash.startsWith('#concept/'))renderList();}
 document.addEventListener('research:document',()=>{hideTip();annotate();});document.addEventListener('research:route',onRoute);
 window.addEventListener('scroll',hideTip,{passive:true});window.addEventListener('resize',hideTip);document.addEventListener('keydown',e=>{if(e.key==='Escape')hideTip();});
 async function init(){try{const [data,ev,rs]=await Promise.all([get('data/concepts.json'),get('data/evidence.json'),get('data/research.json')]);concepts=data.concepts;evidence=ev;research=rs;byId=new Map(concepts.map(c=>[c.id,c]));for(const c of concepts)for(const t of [c.term,...c.aliases])terms.set(t.toLowerCase(),c);
 const special='.*+?^$()[]{}|\\';const escaped=[...terms.keys()].sort((a,b)=>b.length-a.length).map(t=>[...t].map(ch=>special.includes(ch)?'\\'+ch:ch).join(''));matcher=new RegExp(escaped.join('|'),'gi');
 for(const [key,label] of Object.entries(categories))$('concept-category').add(new Option(label,key));
 $('concept-query').addEventListener('input',renderList);for(const id of ['concept-category','concept-status'])$(id).addEventListener('change',renderList);$('concept-reset').addEventListener('click',()=>{for(const id of ['concept-query','concept-category','concept-status'])$(id).value='';renderList();});
 ready=true;annotate();onRoute();
 }catch(e){$('concept-count').textContent='概念索引加载失败，请刷新。';}}
 init();
})();
