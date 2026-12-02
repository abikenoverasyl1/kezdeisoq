/* ---------- shared text helpers ---------- */
const strip=h=>{const d=document.createElement('div');d.innerHTML=String(h);return d.textContent.replace(/\s+/g,' ').trim()};
const SECN=()=>tr({aim:'Мақсат',theory:'Теория',demo:'Демо',code:'Код',nb:'Дәптер',qa:'Қорғау'},{aim:'Цель',theory:'Теория',demo:'Демо',code:'Код',nb:'Тетрадь',qa:'Защита'});
const store={get(k,d){try{const v=localStorage.getItem(k);return v?JSON.parse(v):d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};

/* ---------- search (Ctrl+K) ---------- */
let IX=null,IXL='',pending=null,sxSel=0,sxRes=[],sxPrev=null;
function buildIndex(){
  const ix=[];LABS.forEach(b=>{const l=lab(b.n);
    ix.push({n:l.n,sec:'aim',t:l.n+'. '+l.title,x:l.sub+' '+l.short+' '+l.chips.join(' · '),w:3});
    ix.push({n:l.n,sec:'aim',t:l.n+'. '+SECN().aim,x:strip(l.aim)+' '+strip(l.variant),w:1});
    l.theory.split(/<\/p>|<\/div>|<\/ul>|<\/ol>/).forEach(p=>{const t=strip(p);if(t.length>18)ix.push({n:l.n,sec:'theory',t:l.n+'. '+SECN().theory,x:t,w:1})});
    l.code.forEach(s=>ix.push({n:l.n,sec:'code',t:l.n+'. '+SECN().code,x:strip(s),w:1}));
    l.nb.forEach(s=>ix.push({n:l.n,sec:'nb',t:l.n+'. '+SECN().nb,x:strip(s),w:1}));
    l.qa.forEach(([q,a],i)=>ix.push({n:l.n,sec:'qa',qi:i,t:strip(q),x:strip(a),w:2}));
  });
  ix.push({page:'trainer',t:tr('Қорғау тренажері','Тренажёр защиты'),x:tr('Карточкалар, таймер, ұпай, ИИ бағалауы','Карточки, таймер, счёт, оценка ИИ'),w:3});
  IX=ix;IXL=LANG;
}
function sxSearch(q){
  if(!IX||IXL!==LANG)buildIndex();
  const terms=q.toLowerCase().split(/\s+/).filter(Boolean);
  if(!terms.length)return IX.filter(i=>i.w===3);
  const out=[];for(const it of IX){const T=it.t.toLowerCase(),X=it.x.toLowerCase();let s=0,ok=true;for(const t of terms){const a=T.includes(t),b=X.includes(t);if(!a&&!b){ok=false;break}s+=(a?6:0)+(b?2:0)}if(ok)out.push([s+it.w,it])}
  return out.sort((a,b)=>b[0]-a[0]).slice(0,30).map(x=>x[1]);
}
function hlTxt(s,terms){let e=esc(s);terms.forEach(t=>{if(t.length<2)return;const re=new RegExp('('+esc(t).replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','gi');e=e.replace(re,'<mark>$1</mark>')});return e}
function snip(x,terms){const L=x.toLowerCase();let i=-1;for(const t of terms){i=L.indexOf(t);if(i>=0)break}if(i<0)return x.slice(0,140)+(x.length>140?'…':'');const a=Math.max(0,i-50);return (a?'…':'')+x.slice(a,a+150)+(a+150<x.length?'…':'')}
function sxRender(){
  const q=$('#sxq').value.trim(),terms=q.toLowerCase().split(/\s+/).filter(Boolean);sxRes=sxSearch(q);sxSel=0;
  const box=$('#sxr');
  if(!sxRes.length){box.innerHTML='<div class="sxe">'+tr('Ештеңе табылмады. Басқа сөзбен көр: «Пирсон», «период», «χ²».','Ничего не найдено. Попробуй другое слово: «Пирсон», «период», «χ²».')+'</div>';return}
  box.innerHTML=(q?'':'<div class="sxh">'+tr('Жылдам өту','Быстрый переход')+'</div>')+sxRes.map((it,i)=>{const where=it.page?tr('Бет','Страница'):tr('Зертхана ','Лаба ')+it.n+' · '+SECN()[it.sec];return '<button type="button" class="sxo'+(i===0?' on':'')+'" role="option" id="sxo'+i+'" aria-selected="'+(i===0)+'" data-i="'+i+'"><span class="sxw">'+esc(where)+'</span><span class="sxt">'+hlTxt(it.t,terms)+'</span><span class="sxx">'+hlTxt(snip(it.x,terms),terms)+'</span></button>'}).join('');
  box.querySelectorAll('.sxo').forEach(b=>{b.onclick=()=>sxGo(+b.dataset.i);b.onmousemove=()=>sxMove(+b.dataset.i,true)});
  $('#sxq').setAttribute('aria-activedescendant','sxo0');
}
function sxMove(i,noScroll){const os=document.querySelectorAll('.sxo');if(!os.length)return;sxSel=(i+os.length)%os.length;os.forEach((o,j)=>{o.classList.toggle('on',j===sxSel);o.setAttribute('aria-selected',j===sxSel)});$('#sxq').setAttribute('aria-activedescendant','sxo'+sxSel);if(!noScroll)os[sxSel].scrollIntoView({block:'nearest'})}
function sxOpen(){const s=$('#sx');if(!s.hidden)return;sxPrev=document.activeElement;s.hidden=false;document.body.classList.add('lock');$('#sxq').placeholder=tr('Формула, термин, сұрақ… мысалы «Колмогоров»','Формула, термин, вопрос… например «Колмогоров»');$('#sxq').value='';sxRender();setTimeout(()=>$('#sxq').focus(),10)}
function sxClose(){const s=$('#sx');if(s.hidden)return;s.hidden=true;document.body.classList.remove('lock');if(sxPrev&&sxPrev.focus)sxPrev.focus()}
function sxGo(i){const it=sxRes[i];if(!it)return;sxClose();if(it.page){location.hash='#'+it.page;return}go(it.n,it.sec,it.qi)}
function go(n,sec,qi){pending={sec,qi};const h='#lab-'+n;if(location.hash===h)doJump();else location.hash=h}
function doJump(){if(!pending)return;const p=pending;pending=null;setTimeout(()=>{const el=document.getElementById(p.sec);if(!el)return;el.querySelectorAll('.rv,.sw').forEach(e=>e.classList.add('in'));let t=el;if(p.qi!=null){const d=el.querySelectorAll('details')[p.qi];if(d){d.open=true;t=d;d.classList.add('flash');setTimeout(()=>d.classList.remove('flash'),2200)}}t.scrollIntoView({behavior:RM?'auto':'smooth',block:p.qi!=null?'center':'start'})},80)}

/* ---------- AI ---------- */
const AI={hist:[],busy:false,last:0,sample:undefined,ctrl:null};
const POLL='https://text.pollinations.ai/openai';
async function aiBackend(){
  if(AI.sample!==undefined)return;
  if(window.claude&&typeof window.claude.use==='function'){try{AI.sample=await window.claude.use('sample')}catch(e){AI.sample=null}}else AI.sample=null;
}
function aiContext(){
  const m=location.hash.match(/^#lab-(\d+)$/);
  let s='SITE: kezdeisoq — tutorial website for the university course "Computer Modeling" (Kazakh: «Компьютерлік модельдеу»), Almaty Technological University. It has 10 lab works, each page has sections: aim, theory, live demo, Python code for Google Colab, what to write in the notebook (тетрадь/дәптер), defense questions. There is also a defense trainer page and Ctrl+K search. All labs are solved for variant 1.\nLABS: '+LABS.map(b=>b.n+'. '+lab(b.n).title+' — '+lab(b.n).short).join('\n');
  if(m&&LABS[m[1]-1]){const l=lab(+m[1]);const py=(document.getElementById((LANG==='ru'?'pyru':'py')+l.n)||{}).textContent||'';const out=(document.getElementById((LANG==='ru'?'outru':'out')+l.n)||{}).textContent||'';
    s+='\n\nTHE STUDENT IS NOW ON LAB '+l.n+': '+l.title+' — '+l.sub+'\nAIM: '+strip(l.aim)+'\nVARIANT NOTE: '+strip(l.variant)+'\nTHEORY: '+strip(l.theory)+'\nCODE STEPS: '+l.code.map(strip).join(' | ')+'\nNOTEBOOK: '+l.nb.map(strip).join(' | ')+'\nDEFENSE Q&A:\n'+l.qa.map(([q,a])=>'Q: '+strip(q)+'\nA: '+strip(a)).join('\n')+'\nPYTHON CODE:\n'+py+'\nEXPECTED OUTPUT:\n'+out;}
  else if(location.hash==='#trainer'||/^#trainer-/.test(location.hash))s+='\n\nThe student is on the defense trainer page.';
  else s+='\n\nThe student is on the home page.';
  return s;
}
function aiSystem(){
  const lang=LANG==='ru'?'Russian':'Kazakh';
  return 'You are «kezdeisoq AI», a friendly tutor on a study website. The student says math is hard for them, so explain very simply, step by step, with everyday analogies when useful. Default answer language: '+lang+' (the site language); if the student writes in another language, answer in that language. Keep answers short (under 150 words) unless the student asks for more. Do not use LaTeX or $ signs; write formulas in plain text, e.g. y(n+1) = a·y(n) mod m, χ² = Σ (nᵢ − N·pᵢ)² / (N·pᵢ). Use **bold** sparingly and "- " for lists. For facts about the labs, variant data and code, rely on the CONTEXT below; if something is not there, say so honestly and give a general explanation. Only help with this course, the labs and the site; politely decline unrelated requests.\n\nCONTEXT:\n'+aiContext();
}
function wait(ms,onTick){return new Promise(res=>{const end=Date.now()+ms;const t=()=>{const r=end-Date.now();if(r<=0){res();return}onTick&&onTick(Math.ceil(r/1000));setTimeout(t,250)};t()})}
async function aiAsk(msgs,onStatus){
  await aiBackend();
  if(AI.sample){
    const conv=msgs.filter(m=>m.role!=='system').map(m=>({role:m.role,content:m.content}));
    conv[0]={role:'user',content:msgs[0].content+'\n\n---\n'+conv[0].content};
    const r=await AI.sample(conv,{cache:false,modelTier:'quick'});return r.text;
  }
  const GAP=46000;AI.last=Math.max(AI.last,store.get('aiLast',0));
  const gap=AI.last+GAP-Date.now();
  if(gap>0)await wait(gap,s=>onStatus&&onStatus(tr('Тегін ИИ: 45 секундта 1 жауап. Кезек: ','Бесплатный ИИ: 1 ответ в 45 секунд. Очередь: ')+s+tr(' с',' с')));
  for(let attempt=0;attempt<3;attempt++){
    onStatus&&onStatus(tr('Ойланып жатыр…','Думает…'));
    AI.ctrl=new AbortController();const to=setTimeout(()=>AI.ctrl.abort(),75000);
    let r,body='';try{r=await fetch(POLL,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({model:'openai',messages:msgs,private:true}),signal:AI.ctrl.signal});body=await r.text()}catch(e){r=null}finally{clearTimeout(to)}
    if(r&&r.ok){AI.last=Date.now();store.set('aiLast',AI.last);let t='';try{const j=JSON.parse(body);t=j.choices[0].message.content}catch(e){}if(t)return t;throw new Error('empty')}
    if(attempt===2)break;
    const m=body.match(/after\s+(\d+)\s*s/i);const ms=r&&(r.status===402||r.status===429)?((m?+m[1]:45)+2)*1000:8000;
    await wait(ms,s=>onStatus&&onStatus(tr('Тегін ИИ лимиті, қайта жіберемін: ','Лимит бесплатного ИИ, повторю через: ')+s+tr(' с',' с')));
  }
  throw new Error('rate');
}
function md(t){
  let s=esc(String(t).replace(/\\\(|\\\)|\\\[|\\\]/g,'').replace(/\$\$?/g,'')).replace(/\r/g,'');
  s=s.replace(/`([^`\n]+)`/g,'<code>$1</code>').replace(/\*\*([^*\n]+)\*\*/g,'<strong>$1</strong>').replace(/^#{1,4}\s*(.+)$/gm,'<strong>$1</strong>');
  s=s.split('\n').map(l=>/^\s*[-*•]\s+/.test(l)?'<span class="li">'+l.replace(/^\s*[-*•]\s+/,'')+'</span>':l).join('\n');
  return s.replace(/\n{2,}/g,'<br><br>').replace(/\n/g,'<br>').replace(/<br>(<span class="li">)/g,'$1').replace(/(<\/span>)<br>/g,'$1');
}
function aiChips(){
  const m=location.hash.match(/^#lab-(\d+)$/);
  if(m)return tr(['Теорияны қарапайым тілмен түсіндір','Мені қорғауға дайында: 3 сұрақ қой','Кодтың әр бөлігі не істейді?','Дәптерге нені жазу керек?'],['Объясни теорию простыми словами','Подготовь к защите: задай 3 вопроса','Что делает каждая часть кода?','Что написать в тетрадь?']);
  return tr(['Қай зертханадан бастаған дұрыс?','Монте-Карло әдісі деген не?','Сайтты қалай қолдану керек?'],['С какой лабы лучше начать?','Что такое метод Монте-Карло?','Как пользоваться сайтом?']);
}
function aiCtxLabel(){const m=location.hash.match(/^#lab-(\d+)$/);return m?tr('Контекст: зертхана ','Контекст: лаба ')+m[1]:tr('Контекст: бүкіл сайт','Контекст: весь сайт')}
function aiRender(){
  $('#aih').textContent=tr('ИИ-көмекші','ИИ-помощник');$('#aictx').textContent=aiCtxLabel();
  $('#aiq').placeholder=tr('Сұрағыңды жаз…','Напиши вопрос…');$('#aisend').setAttribute('aria-label',tr('Жіберу','Отправить'));$('#aiclose').setAttribute('aria-label',tr('Жабу','Закрыть'));$('#aiclr').textContent=tr('Тазалау','Очистить');
  $('#ainote').textContent=tr('Тегін ИИ (Pollinations.ai): 45 секундта 1 жауап, жауаптарда қате болуы мүмкін. Сұрақтар сол сервиске жіберіледі.','Бесплатный ИИ (Pollinations.ai): 1 ответ в 45 секунд, ответы могут ошибаться. Вопросы отправляются в этот сервис.');
  if(AI.sample)$('#ainote').textContent=tr('Claude жауап береді. Жауаптарда қате болуы мүмкін.','Отвечает Claude. Ответы могут ошибаться.');
  const log=$('#ailog');
  if(!AI.hist.length){log.innerHTML='<div class="aiw"><b>'+tr('Сәлем! Мен осы сайт пен зертханалар бойынша көмекшімін.','Привет! Я помощник по этому сайту и лабораторным.')+'</b><br>'+tr('Формуланы түсіндіріп, кодты талдап, қорғауға дайындай аламын. Ашық тұрған зертхана контекстін көремін.','Могу объяснить формулу, разобрать код и подготовить к защите. Я вижу контекст открытой лабы.')+'</div>'}
  else log.innerHTML=AI.hist.map(m=>'<div class="msg '+(m.role==='user'?'me':'bot')+(m.err?' err':'')+'">'+(m.role==='user'?esc(m.content).replace(/\n/g,'<br>'):md(m.content))+'</div>').join('');
  if(AI.busy)log.insertAdjacentHTML('beforeend','<div class="msg bot typing"><span class="dots"><i></i><i></i><i></i></span><span id="aist"></span></div>');
  $('#aichips').innerHTML=AI.hist.length?'':aiChips().map(c=>'<button type="button" class="aic">'+esc(c)+'</button>').join('');
  $('#aichips').querySelectorAll('.aic').forEach(b=>b.onclick=()=>aiSend(b.textContent));
  log.scrollTop=log.scrollHeight;
}
async function aiSend(text){
  text=(text||'').trim();if(!text||AI.busy)return;
  AI.hist.push({role:'user',content:text});AI.busy=true;$('#aiq').value='';aiAutosize();aiRender();
  const msgs=[{role:'system',content:aiSystem()}].concat(AI.hist.filter(m=>!m.err).slice(-8).map(m=>({role:m.role,content:m.content})));
  try{const ans=await aiAsk(msgs,s=>{const e=$('#aist');if(e)e.textContent=s});AI.hist.push({role:'assistant',content:ans})}
  catch(e){AI.hist.push({role:'assistant',err:true,content:tr('ИИ қазір жауап бере алмады. Бірнеше секундтан кейін қайта көр.','ИИ сейчас не ответил. Попробуй ещё раз через несколько секунд.')})}
  AI.busy=false;aiRender();
}
function aiAutosize(){const q=$('#aiq');q.style.height='auto';q.style.height=Math.min(140,q.scrollHeight)+'px'}
function aiOpen(prefill){const p=$('#aip');if(p.hidden){p.hidden=false;$('#aifab').setAttribute('aria-expanded','true');aiRender()}if(prefill){$('#aiq').value=prefill;aiAutosize()}setTimeout(()=>$('#aiq').focus(),20)}
function aiClose(){$('#aip').hidden=true;$('#aifab').setAttribute('aria-expanded','false');$('#aifab').focus()}

/* ---------- trainer ---------- */
const TR={st:'setup',sel:new Set(),count:10,timer:false,deck:[],i:0,ok:[],bad:[],shown:false,tid:0,left:0};
function shuffle(a){for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function trainerPage(){
  return '<section class="wrap tpage"><a class="back" href="#labs">← '+tr('Барлық зертханалар','Все лабораторные')+'</a><h1 class="sw">'+tr('Қорғау тренажері.','Тренажёр защиты.')+'<br><span class="g">'+tr('Оқытушыдан бұрын өзіңді тексер.','Проверь себя раньше преподавателя.')+'</span></h1><div id="tr" class="trbox rv"></div></section>';
}
function trMount(){TR.st='setup';trDraw()}
function trDraw(){
  clearInterval(TR.tid);const box=$('#tr');if(!box)return;
  const best=store.get('trBest',{});
  if(TR.st==='setup'){
    const total=[...TR.sel].reduce((s,n)=>s+lab(n).qa.length,0);
    box.innerHTML='<div class="trs"><h2 class="trh">'+tr('1. Зертханаларды таңда','1. Выбери лабораторные')+'</h2><div class="trl">'+LABS.map(b=>{const l=lab(b.n);const on=TR.sel.has(l.n);return '<button type="button" class="trc'+(on?' on':'')+'" aria-pressed="'+on+'" data-n="'+l.n+'"><span>'+tr('Зертхана ','Лаба ')+l.n+'</span><b>'+l.title+'</b><i>'+l.qa.length+tr(' сұрақ',' вопр.')+(best[l.n]!=null?' · '+tr('ең жақсы ','лучший ')+best[l.n]+'%':'')+'</i></button>'}).join('')+'</div>'
     +'<div class="trrow"><button type="button" class="btn" id="trall">'+tr('Барлығын таңдау','Выбрать все')+'</button><button type="button" class="btn" id="trnone">'+tr('Тазалау','Сбросить')+'</button></div>'
     +'<h2 class="trh">'+tr('2. Баптаулар','2. Настройки')+'</h2><div class="trrow"><label class="trf">'+tr('Сұрақ саны','Число вопросов')+'<select id="trcnt"><option value="5">5</option><option value="10">10</option><option value="20">20</option><option value="999">'+tr('Барлығы','Все')+'</option></select></label><label class="trf trck"><input type="checkbox" id="trtim"'+(TR.timer?' checked':'')+'> '+tr('Таймер: әр сұраққа 60 с','Таймер: 60 с на вопрос')+'</label></div>'
     +'<div class="trgo"><button type="button" class="btn lt" id="trstart">'+tr('Бастау','Начать')+(total?' · '+Math.min(total,TR.count)+tr(' сұрақ',' вопр.'):'')+'</button><span class="trhint" id="trhint">'+(total?'':tr('Кемінде бір зертхананы таңда.','Выбери хотя бы одну лабу.'))+'</span></div></div>';
    $('#trcnt').value=String(TR.count);
    box.querySelectorAll('.trc').forEach(b=>b.onclick=()=>{const n=+b.dataset.n;TR.sel.has(n)?TR.sel.delete(n):TR.sel.add(n);trDraw()});
    $('#trall').onclick=()=>{LABS.forEach(b=>TR.sel.add(b.n));trDraw()};$('#trnone').onclick=()=>{TR.sel.clear();trDraw()};
    $('#trcnt').onchange=e=>{TR.count=+e.target.value;trDraw()};$('#trtim').onchange=e=>{TR.timer=e.target.checked};
    $('#trstart').onclick=()=>{if(!TR.sel.size){$('#trhint').textContent=tr('Кемінде бір зертхананы таңда.','Выбери хотя бы одну лабу.');$('#trhint').classList.add('bad');return}
      const pool=[];[...TR.sel].sort((a,b)=>a-b).forEach(n=>lab(n).qa.forEach(([q,a],i)=>pool.push({n,i})));TR.deck=shuffle(pool).slice(0,TR.count);TR.i=0;TR.ok=[];TR.bad=[];TR.st='card';TR.shown=false;trDraw()};
    return;
  }
  if(TR.st==='card'){
    const c=TR.deck[TR.i],l=lab(c.n),[q,a]=l.qa[c.i];const pct=TR.i/TR.deck.length*100;
    box.innerHTML='<div class="trtop"><span>'+(TR.i+1)+' / '+TR.deck.length+'</span><div class="trbar"><i style="width:'+pct+'%"></i></div><span class="ok">✓ '+TR.ok.length+'</span><span class="bad">✗ '+TR.bad.length+'</span>'+(TR.timer?'<span id="trt" class="trt">60</span>':'')+'</div>'
     +'<div class="card3'+(TR.shown?' flip':'')+'"><div class="cq"><span class="ctag">'+tr('Зертхана ','Лаба ')+l.n+' · '+l.title+'</span><p class="cqq">'+q+'</p>'
     +(TR.shown?'':'<label class="cyl">'+tr('Жауабыңды жаз (міндетті емес, ИИ бағалайды)','Напиши свой ответ (необязательно, ИИ оценит)')+'<textarea id="trans" rows="3">'+esc(c.mine||'')+'</textarea></label>')+'</div>'
     +(TR.shown?'<div class="ca"><span class="ctag">'+tr('Дұрыс жауап','Правильный ответ')+'</span><p>'+a+'</p>'+(c.mine?'<div class="cmine"><span class="ctag">'+tr('Сенің жауабың','Твой ответ')+'</span><p>'+esc(c.mine)+'</p><div id="aigr">'+(c.grade?'<div class="grade">'+md(c.grade)+'</div>':'<button type="button" class="btn" id="trai">'+tr('ИИ бағаласын','Пусть ИИ оценит')+'</button>')+'</div></div>':'')+'</div>':'')+'</div>'
     +'<div class="trrow trbtn">'+(TR.shown?'<button type="button" class="btn bd" id="trno">✗ '+tr('Білмедім','Не знал')+' <kbd>2</kbd></button><button type="button" class="btn lt" id="tryes">✓ '+tr('Білдім','Знал')+' <kbd>1</kbd></button>':'<button type="button" class="btn lt" id="trshow">'+tr('Жауапты ашу','Показать ответ')+' <kbd>Space</kbd></button>')+'<button type="button" class="btn" id="trquit">'+tr('Аяқтау','Завершить')+'</button></div>';
    const ta=$('#trans');if(ta){ta.oninput=()=>{c.mine=ta.value};}
    if(!TR.shown){$('#trshow').onclick=trShow;if(TR.timer){TR.left=60;TR.tid=setInterval(()=>{TR.left--;const e=$('#trt');if(e){e.textContent=TR.left;e.classList.toggle('bad',TR.left<=10)}if(TR.left<=0){clearInterval(TR.tid);trShow()}},1000)}}
    else{$('#tryes').onclick=()=>trMark(true);$('#trno').onclick=()=>trMark(false);const g=$('#trai');if(g)g.onclick=()=>trGrade(c,q,a)}
    $('#trquit').onclick=()=>{TR.st='done';trDraw()};
    return;
  }
  const n=TR.ok.length+TR.bad.length,p=n?Math.round(TR.ok.length/n*100):0;
  if(TR.sel.size===1&&n){const k=[...TR.sel][0];if(best[k]==null||p>best[k]){best[k]=p;store.set('trBest',best)}}
  box.innerHTML='<div class="trdone"><div class="score"><b>'+p+'%</b><span>'+TR.ok.length+' / '+n+tr(' дұрыс',' верно')+'</span></div><p class="lead">'+(p>=85?tr('Керемет! Қорғауға дайынсың.','Отлично! Ты готов к защите.'):p>=60?tr('Жақсы. Қателерді қайталап шық.','Хорошо. Повтори ошибки.'):tr('Теорияны тағы бір рет оқып шық та, қайта көр.','Перечитай теорию и попробуй ещё раз.'))+'</p>'
   +(TR.bad.length?'<h2 class="trh">'+tr('Қайталау керек','Нужно повторить')+'</h2>'+TR.bad.map(c=>{const l=lab(c.n),[q,a]=l.qa[c.i];return '<details><summary>'+tr('Зерт. ','Лаба ')+l.n+': '+q+'</summary><div>'+a+'</div></details>'}).join(''):'')
   +'<div class="trrow" style="margin-top:22px">'+(TR.bad.length?'<button type="button" class="btn lt" id="trretry">'+tr('Қателерді қайталау','Повторить ошибки')+'</button>':'')+'<button type="button" class="btn" id="trnew">'+tr('Жаңа сессия','Новая сессия')+'</button></div></div>';
  const r=$('#trretry');if(r)r.onclick=()=>{TR.deck=shuffle(TR.bad.map(c=>({n:c.n,i:c.i})));TR.i=0;TR.ok=[];TR.bad=[];TR.st='card';TR.shown=false;trDraw()};
  $('#trnew').onclick=()=>{TR.st='setup';trDraw()};
}
function trShow(){clearInterval(TR.tid);const ta=$('#trans');if(ta)TR.deck[TR.i].mine=ta.value.trim();TR.shown=true;trDraw();const y=$('#tryes');if(y)y.focus()}
function trMark(ok){const c=TR.deck[TR.i];(ok?TR.ok:TR.bad).push(c);TR.i++;TR.shown=false;if(TR.i>=TR.deck.length)TR.st='done';trDraw();const s=$('#trshow')||$('#trnew');if(s)s.focus()}
async function trGrade(c,q,a){
  const box=$('#aigr');box.innerHTML='<span class="dots"><i></i><i></i><i></i></span> <span id="grst"></span>';
  const msgs=[{role:'system',content:'You are a strict but kind university examiner. Compare the student answer with the reference answer. Reply in '+(LANG==='ru'?'Russian':'Kazakh')+', no LaTeX, max 60 words: first line a verdict (✅ correct / 🟡 partly correct / ❌ incorrect), then what is missing or wrong, then one tip.'},{role:'user',content:'Question: '+strip(q)+'\nReference answer: '+strip(a)+'\nStudent answer: '+c.mine}];
  try{c.grade=await aiAsk(msgs,s=>{const e=$('#grst');if(e)e.textContent=s})}catch(e){c.grade=tr('ИИ қазір жауап бермеді, кейінірек көр.','ИИ сейчас не ответил, попробуй позже.')}
  if(TR.st==='card'&&TR.deck[TR.i]===c)trDraw();
}
document.addEventListener('keydown',e=>{
  const sx=$('#sx');
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();sx.hidden?sxOpen():sxClose();return}
  if(!sx.hidden){if(e.key==='Escape'){e.preventDefault();sxClose()}else if(e.key==='ArrowDown'){e.preventDefault();sxMove(sxSel+1)}else if(e.key==='ArrowUp'){e.preventDefault();sxMove(sxSel-1)}else if(e.key==='Enter'){e.preventDefault();sxGo(sxSel)}else if(e.key==='Tab'){e.preventDefault();$('#sxq').focus()}return}
  if(e.key==='Escape'&&!$('#aip').hidden){aiClose();return}
  const typing=/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)||document.activeElement.isContentEditable;
  if(!typing&&e.key==='/'){e.preventDefault();sxOpen();return}
  if(!typing&&TR.st==='card'&&$('#tr')){if(!TR.shown&&e.key===' '){e.preventDefault();trShow()}else if(TR.shown&&(e.key==='1'||e.key==='ArrowRight')){e.preventDefault();trMark(true)}else if(TR.shown&&(e.key==='2'||e.key==='ArrowLeft')){e.preventDefault();trMark(false)}}
});
function extrasInit(){
  $('#sx').onclick=e=>{if(e.target.id==='sx')sxClose()};
  $('#sxq').oninput=sxRender;
  $('#sbtn').onclick=sxOpen;
  $('#aifab').onclick=()=>$('#aip').hidden?aiOpen():aiClose();
  $('#aiclose').onclick=aiClose;
  $('#aiclr').onclick=()=>{if(AI.busy)return;AI.hist=[];aiRender()};
  $('#aif').onsubmit=e=>{e.preventDefault();aiSend($('#aiq').value)};
  $('#aiq').oninput=aiAutosize;
  $('#aiq').onkeydown=e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();aiSend($('#aiq').value)}};
  aiBackend();
}
function extrasChrome(){
  $('#sbtn .sl').textContent=tr('Іздеу','Поиск');$('#sbtn').setAttribute('aria-label',tr('Іздеу (Ctrl+K)','Поиск (Ctrl+K)'));
  $('#aifab .fl').textContent=tr('ИИ-көмекші','ИИ-помощник');$('#aifab').setAttribute('aria-label',tr('ИИ-көмекшіні ашу','Открыть ИИ-помощника'));
  $('#sx').setAttribute('aria-label',tr('Сайт бойынша іздеу','Поиск по сайту'));$('#sxf').innerHTML='<span><kbd>↑</kbd><kbd>↓</kbd> '+tr('таңдау','выбор')+'</span><span><kbd>Enter</kbd> '+tr('өту','перейти')+'</span><span><kbd>Esc</kbd> '+tr('жабу','закрыть')+'</span>';
  if(!$('#aip').hidden)aiRender();
}
