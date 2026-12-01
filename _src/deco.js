/* Декор фона: пятна, волны, точки, кольца — только на светлых блоках без собственного фона */
(function(){
const W='<svg viewBox="0 0 1800 260" preserveAspectRatio="none"><path d="M0 40C150 10 300 10 450 40S750 70 900 40S1200 10 1350 40S1650 70 1800 40M0 90C150 60 300 60 450 90S750 120 900 90S1200 60 1350 90S1650 120 1800 90M0 140C150 110 300 110 450 140S750 170 900 140S1200 110 1350 140S1650 170 1800 140M0 190C150 160 300 160 450 190S750 220 900 190S1200 160 1350 190S1650 220 1800 190M0 240C150 210 300 210 450 240S750 270 900 240S1200 210 1350 240S1650 270 1800 240"/></svg>';
const F='<svg viewBox="0 0 24 24"><path d="M2 12c3-5 10-6 15 0-5 6-12 5-15 0zM17 12l5-4v8z" fill="currentColor"/></svg>';
const B='<svg viewBox="0 0 69 55"><use href="#bear"/></svg>';
const V=[
 `<i class="wl" style="right:-120px;bottom:30px">${W}</i><i class="dt" style="left:4%;top:60px"></i><i class="rg" style="width:90px;height:90px;right:8%;top:18%"></i><i class="rg f" style="width:18px;height:18px;right:14%;top:12%;animation-delay:-2s"></i>`,
 `<i class="wl" style="left:-160px;top:40px;transform:scaleY(.7)">${W}</i><i class="fs" style="left:9%;bottom:16%">${F}</i>`,
 `<i class="dt" style="right:5%;bottom:70px"></i><i class="wl" style="left:10%;top:-70px;transform:scaleY(.6) scaleX(-1)">${W}</i><i class="rg f" style="width:24px;height:24px;left:6%;top:30%;animation-delay:-4s"></i><i class="fs" style="right:12%;top:22%;transform:scaleX(-1);animation-delay:-6s">${F}</i>`
];
const light=el=>{const cs=getComputedStyle(el);if(cs.backgroundImage!=='none')return false;
 const m=cs.backgroundColor.match(/\d+(\.\d+)?/g);if(!m)return true;const [r,g,b,a]=m.map(Number);if(a===0||m.length===4&&a===0)return true;return (r+g+b)/3>225};
let k=0;
document.querySelectorAll('main section, body > section, .clients').forEach(s=>{
 if(s.querySelector(':scope > .deco, :scope > .topo, :scope > svg.topo')||s.classList.contains('promo')||s.offsetHeight<220||!light(s))return;
 const d=document.createElement('div');d.className='deco';d.setAttribute('aria-hidden','true');
 const cs=getComputedStyle(s).backgroundColor;if(!/255, 255, 255|rgba\(0, 0, 0, 0\)/.test(cs))d.classList.add('soft');else s.classList.add('bgv'+(k%5+1));
 d.innerHTML=V[k++%V.length];s.classList.add('has-deco');s.prepend(d)});
})();
