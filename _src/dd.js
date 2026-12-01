/* Выпадающее меню «Каталог» */
(function(){
const dd=document.getElementById('dd');if(!dd)return;const x=dd.querySelector('.dd-x'),hdr=document.getElementById('hdr');let t;
const desk=()=>matchMedia('(min-width:1141px)').matches;
const set=o=>{dd.classList.toggle('open',o);x.setAttribute('aria-expanded',o)};
dd.addEventListener('mouseenter',()=>{if(desk()){clearTimeout(t);t=setTimeout(()=>set(true),60)}});
dd.addEventListener('mouseleave',()=>{if(desk()){clearTimeout(t);t=setTimeout(()=>set(false),200)}});
x.addEventListener('click',e=>{e.stopPropagation();set(!dd.classList.contains('open'))});
dd.addEventListener('focusout',e=>{if(desk()&&!dd.contains(e.relatedTarget))set(false)});
document.addEventListener('click',e=>{if(desk()&&!dd.contains(e.target))set(false)});
addEventListener('keydown',e=>{if(e.key==='Escape'&&dd.classList.contains('open')){set(false);x.focus()}});
dd.querySelectorAll('.dd-p a').forEach(a=>a.addEventListener('click',()=>{set(false);hdr&&hdr.classList.remove('open')}));
})();
