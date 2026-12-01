/* Северная Волна — общий скрипт внутренних страниц */
(function(){
const $=s=>document.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
window.NW=window.NW||{};
const fmt=n=>Math.round(n).toLocaleString('ru-RU');
NW.fmt=fmt;
const store={get(k,d){try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};

/* header */
const hdr=$('#hdr');
if(hdr){const sc=()=>hdr.classList.toggle('sc',scrollY>10);addEventListener('scroll',sc,{passive:true});sc();
  const mmSet=o=>{hdr.classList.toggle('open',o);document.body.classList.toggle('lock',o);if(o)hdr.style.setProperty('--mmTop',Math.max(0,hdr.getBoundingClientRect().bottom)+'px')};
  document.getElementById('burger').onclick=()=>mmSet(!hdr.classList.contains('open'));
  document.querySelectorAll('#menu a').forEach(a=>a.addEventListener('click',()=>mmSet(false)));
  addEventListener('resize',()=>{if(innerWidth>1140&&hdr.classList.contains('open'))mmSet(false)});}


/* карточка товара (каталог, похожие товары) */
NW.card=(p,i=0)=>{const C=window.NW_CATS||[],c=C.find(x=>x.id===p.c)||{n:''},I=window.NW_IMG||'';const prem=/ПРЕМИУМ/.test(p.n),nm=p.n.replace(/ ?ПРЕМИУМ/,'');
 const tags=(p.f.includes('new')?'<span class="tag new">New</span>':'')+(p.f.includes('sale')?'<span class="tag sale">Sale</span>':'')+(prem?'<span class="tag prem">★ Премиум</span>':'');
 const ab=window.NW_ABBR?Object.keys(NW_ABBR).filter(k=>p.n.includes(k)&&k!=='ПРЕМИУМ').slice(0,4).map(k=>`<span title="${NW_ABBR[k]}">${k}</span>`).join(''):'';
 return `<article class="pc" style="animation-delay:${Math.min(i,12)*35}ms">
 <a class="pc-ph" href="product.html?id=${p.id}" tabindex="-1" aria-hidden="true"><img src="${window.NW_SRC?NW_SRC(p.img,600):I+p.img}" alt="" loading="lazy" onerror="this.remove()"><span class="tags">${tags}</span><span class="qv">Подробнее</span></a>
 <div class="pc-b"><small class="cat">${c.n}</small><h3><a href="product.html?id=${p.id}">${nm}</a></h3><div class="abbr">${ab}</div>
 <div class="bot"><div class="price">${p.f.includes('sale')?'<span class="old">Акция</span>':''}${fmt(p.p)} ₽<small>${p.u?'/ '+p.u:''}</small></div>
 <button class="add" data-add="${p.id}" aria-label="Добавить в заявку: ${nm}"><svg><use href="#i-plus"/></svg><span>В заявку</span></button></div></div></article>`};

/* toast */
const toast=document.createElement('div');toast.className='toast';document.body.appendChild(toast);let tt;
NW.toast=m=>{toast.innerHTML='<svg><use href="#i-check"/></svg>'+m;toast.classList.add('show');clearTimeout(tt);tt=setTimeout(()=>toast.classList.remove('show'),2400)};

/* split h2 into words */
$$('section h2:not(.nosplit)').forEach(h=>{let i=0;
  const walk=n=>[...n.childNodes].forEach(c=>{
    if(c.nodeType===3){const f=document.createDocumentFragment();
      c.textContent.split(/(\s+)/).forEach(p=>{if(!p)return;if(/^\s+$/.test(p)){f.appendChild(document.createTextNode(' '));return}
        const w=document.createElement('span'),s=document.createElement('span');w.className='w';s.textContent=p;s.style.transitionDelay=(i++*70)+'ms';w.appendChild(s);f.appendChild(w)});
      c.replaceWith(f)}else if(c.nodeType===1&&c.tagName.toLowerCase()!=='svg')walk(c)});
  walk(h);h.classList.add('split')});

/* reveal & counters */
const count=el=>{const t=+el.dataset.count,dur=1600,s=performance.now();const f=n=>{const p=Math.min(1,(n-s)/dur);el.textContent=fmt(t*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)};
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const t=e.target;t.classList.add('in');
  t.querySelectorAll('[data-count]').forEach(count);if(t.dataset.count)count(t);io.unobserve(t)}),{threshold:.15});
NW.observe=el=>io.observe(el);
$$('.rv').forEach((el,i)=>{el.style.transitionDelay=((i%3)*90)+'ms';io.observe(el)});
$$('h2.split,.kicker,.io,[data-count]').forEach(el=>io.observe(el));

/* scroll fx */
const pr=$('#progress'),tp=$('#totop');
const onScroll=()=>{const h=document.documentElement.scrollHeight-innerHeight;
  if(pr)pr.style.transform='scaleX('+(h>0?scrollY/h:0)+')';
  if(tp)tp.classList.toggle('show',scrollY>900);
  $$('[data-speed]').forEach(el=>{const r=el.getBoundingClientRect();if(r.bottom<-200||r.top>innerHeight+200)return;
    el.style.translate='0 '+(-(r.top+r.height/2-innerHeight/2)*el.dataset.speed).toFixed(1)+'px'})};
addEventListener('scroll',()=>requestAnimationFrame(onScroll),{passive:true});onScroll();
if(tp)tp.onclick=()=>scrollTo({top:0,behavior:'smooth'});

/* tilt + magnetic */
NW.fine=matchMedia('(hover:hover) and (pointer:fine)').matches;
NW.tilt=els=>{if(!NW.fine)return;els.forEach(c=>{if(c._t)return;c._t=1;const k=c.classList.contains('card')?7:4;
  c.addEventListener('mouseenter',()=>c.style.transition='transform .15s ease-out,box-shadow .3s');
  c.addEventListener('mousemove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
    c.style.transform='perspective(900px) rotateX('+(-y*k)+'deg) rotateY('+(x*k)+'deg) translateY(-4px)'});
  c.addEventListener('mouseleave',()=>{c.style.transition='transform .6s cubic-bezier(.2,.8,.2,1)';c.style.transform=''})})};
NW.tilt($$('.card,.sv,.post,.feat,.val,.term,.cc2'));


/* smooth details */
$$('details').forEach(d=>{const p=d.querySelector(':scope > :not(summary)');if(!p)return;
  d.querySelector('summary').addEventListener('click',e=>{e.preventDefault();
    if(d.open){const h=p.offsetHeight;p.style.overflow='hidden';p.animate([{height:h+'px',opacity:1},{height:'0px',opacity:0}],{duration:300,easing:'ease'}).onfinish=()=>{d.open=false;p.style.overflow=''}}
    else{d.open=true;const h=p.offsetHeight;p.style.overflow='hidden';p.animate([{height:'0px',opacity:0},{height:h+'px',opacity:1}],{duration:380,easing:'cubic-bezier(.2,.8,.2,1)'}).onfinish=()=>p.style.overflow=''}})});

/* tabs */
$$('[data-tabs]').forEach(t=>{const bs=$$('.tab-h button',t),ps=$$('.tab-p',t);
  bs.forEach((b,i)=>b.onclick=()=>{bs.forEach(x=>x.classList.toggle('on',x===b));ps.forEach((p,j)=>p.classList.toggle('on',j===i))})});

/* copy */
document.addEventListener('click',e=>{const b=e.target.closest('[data-copy]');if(!b)return;
  const txt=b.dataset.copy;const done=()=>{const o=b.innerHTML;b.classList.add('done');b.innerHTML='<svg><use href="#i-check"/></svg>Скопировано';setTimeout(()=>{b.classList.remove('done');b.innerHTML=o},1600)};
  (navigator.clipboard?navigator.clipboard.writeText(txt):Promise.reject()).then(done,()=>{const ta=document.createElement('textarea');ta.value=txt;document.body.appendChild(ta);ta.select();try{document.execCommand('copy')}catch(_){}ta.remove();done()})});

/* modal */
const m=$('#modal'),mm=$('#m-main');let last=null;
NW.openModal=(msg,topic)=>{last=document.activeElement;mm.classList.remove('done');
  if(msg!=null)$('#m4').value=msg;
  if(topic){const r=$$('input[name=mtopic]').find(x=>x.value===topic);if(r)r.checked=true}
  m.classList.add('open');m.setAttribute('aria-hidden','false');document.body.classList.add('lock');setTimeout(()=>$('#m1').focus({preventScroll:true}),350)};
const close=()=>{m.classList.remove('open');m.setAttribute('aria-hidden','true');document.body.classList.remove('lock');last&&last.focus&&last.focus({preventScroll:true})};
document.addEventListener('click',e=>{const b=e.target.closest('[data-modal]');if(b){e.preventDefault();NW.openModal(b.dataset.msg??null,b.dataset.topic)}});
m.addEventListener('click',e=>{if(e.target.closest('[data-close]'))close()});
$('#m-form').addEventListener('submit',e=>{e.preventDefault(); // TODO: подключить отправку заявки на почту / в CRM
  mm.classList.add('done');e.target.reset()});

/* ===== Список заявки (корзина без оплаты) ===== */
const P=window.NW_PRODUCTS||[];const byId=id=>P.find(p=>p.id===id);
let list=store.get('nw-req',[]).filter(i=>byId(i.id));
const drw=$('#drw'),body=$('#drw-b'),btn=$('#req-btn'),foot=$('#drw-f');
const unitOf=p=>p.u==='кг'?'кг':(p.u?'шт':'ед.');
NW.unitOf=unitOf;
const save=()=>{store.set('nw-req',list);render()};
const render=()=>{
  const n=list.length;btn.classList.toggle('has',n>0);btn.querySelector('b').textContent=n;
  if(!n){body.innerHTML='<div class="drw-empty"><svg viewBox="0 0 69 55"><use href="#bear"/></svg><b>Список пуст</b><p>Добавляйте позиции из каталога — отправим менеджеру одной заявкой.</p><a class="btn btn-out" href="catalog.html" style="margin-top:20px">В каталог</a></div>';foot.style.display='none';return}
  foot.style.display='';let sum=0,exact=true;
  body.innerHTML=list.map(i=>{const p=byId(i.id);const s=p.p*i.q;sum+=s;if(!p.u)exact=false;
    return `<div class="ri" data-id="${p.id}"><span class="rph">${p.img?`<img src="${window.NW_SRC?NW_SRC(p.img,160):""}" alt="" onerror="this.remove()">`:""}</span><b>${p.n}</b><span class="pr">${fmt(s)} ₽</span>
    <div class="qty"><button data-d="-1" aria-label="Меньше">−</button><input value="${i.q}" inputmode="decimal" aria-label="Количество"><span>${unitOf(p)}</span><button data-d="1" aria-label="Больше">+</button></div>
    <button class="del">Удалить</button></div>`}).join('');
  $('#drw-sum').textContent='≈ '+fmt(sum)+' ₽';
};
NW.add=(id,q=1)=>{const p=byId(id);if(!p)return;const it=list.find(i=>i.id===id);if(it)it.q=+(it.q+q).toFixed(1);else list.push({id,q});save();
  btn.classList.remove('bump');void btn.offsetWidth;btn.classList.add('bump');NW.toast('«'+p.n+'» в списке заявки')};
NW.openDrawer=()=>{foot.classList.remove('sent');drw.classList.add('open');document.body.classList.add('lock')};
const closeD=()=>{drw.classList.remove('open');document.body.classList.remove('lock')};
btn.onclick=NW.openDrawer;
drw.addEventListener('click',e=>{if(e.target.closest('[data-dclose]'))closeD();
  const ri=e.target.closest('.ri');if(!ri)return;const it=list.find(i=>i.id===ri.dataset.id);
  if(e.target.closest('.del')){list=list.filter(i=>i!==it);save()}
  const d=e.target.closest('[data-d]');if(d){it.q=Math.max(1,+(it.q+ +d.dataset.d).toFixed(1));save()}});
drw.addEventListener('change',e=>{const ri=e.target.closest('.ri');if(!ri)return;const it=list.find(i=>i.id===ri.dataset.id);it.q=Math.max(.5,parseFloat(e.target.value.replace(',','.'))||1);save()});
$('#drw-form').addEventListener('submit',e=>{e.preventDefault();
  /* TODO: отправить состав заявки (list) и контакты на почту / в CRM */
  foot.classList.add('sent');list=[];store.set('nw-req',list);
  setTimeout(()=>{render();foot.style.display=''},50)});
document.addEventListener('click',e=>{const a=e.target.closest('[data-add]');if(!a)return;e.preventDefault();
  const q=a.dataset.qty?+document.querySelector(a.dataset.qty).value||1:1;NW.add(a.dataset.add,q);
  a.classList.add('ok');const o=a.innerHTML;a.innerHTML='<svg><use href="#i-check"/></svg>'+(a.classList.contains('btn')?'Добавлено':'');setTimeout(()=>{a.classList.remove('ok');a.innerHTML=o},1300)});
addEventListener('keydown',e=>{if(e.key!=='Escape')return;if(m.classList.contains('open'))close();if(drw.classList.contains('open'))closeD()});
render();
})();
