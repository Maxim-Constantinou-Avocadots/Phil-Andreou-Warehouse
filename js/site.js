{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const HASG=typeof gsap!=='undefined'&&typeof ScrollTrigger!=='undefined';
const lenis=(!RM&&typeof Lenis!=='undefined')?new Lenis({duration:1.15,smoothWheel:true}):null;

/* footer wordmark, year */
const fm=$('#fmark');if(fm)fm.innerHTML=[...'Phil. Andreou'].map(c=>`<span>${c===' '?'&nbsp;':c}</span>`).join('');
$$('.yr').forEach(e=>e.textContent=new Date().getFullYear());

/* menu */
const nav=$('#nav'),bg=$('#burger');
const setMenu=v=>{document.body.classList.toggle('menu-open',v);bg.setAttribute('aria-expanded',v);bg.setAttribute('aria-label',v?'Close menu':'Open menu');lenis&&(v?lenis.stop():lenis.start())};
bg.addEventListener('click',()=>setMenu(!document.body.classList.contains('menu-open')));
$('#mm').addEventListener('click',e=>{if(e.target.closest('a'))setMenu(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape')setMenu(false)});
let lastY=0;const mbar=$('#mbar');
function navState(y){nav.classList.toggle('hide',y>lastY&&y>300&&!document.body.classList.contains('menu-open'));lastY=y;mbar&&mbar.classList.toggle('on',y>innerHeight*.6)}

/* in-page anchors through Lenis */
$$('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href');if(id.length<2)return;const t=document.querySelector(id);if(!t)return;e.preventDefault();lenis?lenis.scrollTo(t,{offset:-90}):t.scrollIntoView({behavior:'smooth'})}));

/* product gallery */
const main=$('#galMain');
if(main)$$('.thumbs button').forEach(b=>b.addEventListener('click',()=>{$$('.thumbs button').forEach(x=>x.classList.toggle('on',x===b));main.style.opacity=0;setTimeout(()=>{main.src=b.dataset.src;main.alt=b.dataset.alt;main.style.opacity=1},250)}));

/* project filter */
const flt=$('#flt');
if(flt){
 const items=$$('.pj');
 const apply=k=>{
  $$('#flt button').forEach(b=>{const on=b.dataset.k===k;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});
  items.forEach(it=>{const show=k==='all'||it.dataset.k===k;if(show&&it.classList.contains('out')){it.classList.remove('out');if(HASG&&!RM)gsap.fromTo(it,{opacity:0,y:40},{opacity:1,y:0,duration:.9,ease:'expo.out'})}else if(!show)it.classList.add('out')});
  $('#pjCount').textContent=items.filter(i=>!i.classList.contains('out')).length;
  HASG&&ScrollTrigger.refresh();
 };
 flt.addEventListener('click',e=>{const b=e.target.closest('button');if(b)apply(b.dataset.k)});
 const h=location.hash.slice(1);if(h&&flt.querySelector(`[data-k="${h}"]`))apply(h);
}

/* forms: preview only */
$$('form.lform').forEach(f=>f.addEventListener('submit',e=>{
 e.preventDefault();const er=f.querySelector('.err');er.textContent='';
 for(const i of f.querySelectorAll('[required]')){
  const bad=i.type==='checkbox'?!i.checked:!i.value.trim()||(i.type==='email'&&!/^\S+@\S+\.\S+$/.test(i.value));
  if(bad){er.textContent=i.dataset.msg||'Please fill in the highlighted field.';i.focus();return}
 }
 f.classList.add('done');const s=f.querySelector('.sent');s&&s.focus();
}));

/* legal toc highlight */
const toc=$$('.toc a');
if(toc.length){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)toc.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id))}),{rootMargin:'-20% 0px -70% 0px'});$$('.prose h2[id]').forEach(h=>io.observe(h))}

/* store open now */
$$('[data-open]').forEach(el=>{const d=new Date(),day=d.getDay(),m=d.getHours()*60+d.getMinutes();const open=day>=1&&day<=5&&m>=480&&m<1020;el.classList.toggle('cl',!open);el.querySelector('b').textContent=open?'Open now':'Closed now'});


/* footer: needs, magnetic button, 3-step form (same as homepage) */
const needsEl=$('#needs');
if(needsEl){
 needsEl.innerHTML=['Pallet racking','Mezzanine floor','Shelving','Cantilever','Drive-in','Inspection','Not sure yet'].map((n,i)=>`<label><input type="checkbox" value="${n}" id="nd${i}"><span>${n}</span></label>`).join('');
 const mag=$('#mag');
 if(mag)mag.addEventListener('pointermove',e=>{const r=mag.getBoundingClientRect();const x=e.clientX-r.left-r.width/2,y=e.clientY-r.top-r.height/2;mag.style.transform=`translate(${x*.3}px,${y*.3}px)`;mag.firstChild.style.transform=`translate(${x*.12}px,${y*.12}px)`});
 if(mag)mag.addEventListener('pointerleave',()=>{mag.style.transition='transform .8s cubic-bezier(.22,1,.36,1),background .4s';mag.style.transform='';mag.firstChild.style.transform='';setTimeout(()=>mag.style.transition='',800)});
 let st=1;const fs=$$('#form .fs'),tabs=$$('#form .fst span'),err=$('#err'),bk=$('#fBack');
 const go=n=>{st=n;fs.forEach(f=>f.classList.toggle('on',+f.dataset.f===n));tabs.forEach(t=>t.classList.toggle('on',+t.dataset.i<=n));bk.hidden=n===1||n===4;err.textContent='';$('#fNt').textContent=n===3?'Book a free site survey':n===2?'Next: your details':'Next: your space';$('#fnv').style.display=n===4?'none':'flex'};
 $('#form').addEventListener('submit',e=>{e.preventDefault();
  if(st===1&&!$$('#needs input:checked').length){err.textContent='Choose at least one so we send the right engineer.';return}
  if(st===3){const nm=$('#fName').value.trim(),tel=$('#fTel').value.trim(),em=$('#fMail').value.trim();if(!nm){err.textContent='Please add your name.';$('#fName').focus();return}if(!tel&&!/^\S+@\S+\.\S+$/.test(em)){err.textContent='Add a phone number or a valid email.';$('#fTel').focus();return}{const d=new Date();do{d.setDate(d.getDate()+1)}while(d.getDay()===0||d.getDay()===6);$('#okT').textContent=`Thanks, ${nm.split(' ')[0]}.`;$('#okP').textContent=`An engineer will call you by ${d.toLocaleDateString('en-GB',{weekday:'long'})} to book your survey.`}}
  go(st+1)});
 bk.addEventListener('click',()=>go(st-1));
}
/* motion */
function reveal(){$$('.l>span').forEach(s=>s.style.transform='none')}
if(!HASG||RM){reveal();addEventListener('scroll',()=>navState(scrollY),{passive:true})}
else{
 gsap.registerPlugin(ScrollTrigger);
 if(lenis){lenis.on('scroll',e=>{ScrollTrigger.update();navState(e.scroll)});gsap.ticker.add(t=>lenis.raf(t*1000));gsap.ticker.lagSmoothing(0)}
 else addEventListener('scroll',()=>navState(scrollY),{passive:true});
 // photo hero
 if($('#pbg')){
  gsap.fromTo('#pbg',{clipPath:'inset(0% 0% 100% 0%)'},{clipPath:'inset(0% 0% 0% 0%)',duration:1.5,ease:'expo.inOut'});
  gsap.fromTo('#pbg img',{scale:1.25},{scale:1,duration:2.6,ease:'expo.out'});
  gsap.to('#pbg img',{yPercent:12,ease:'none',scrollTrigger:{trigger:'.ph2',start:'top top',end:'bottom top',scrub:true}});
  gsap.to('.ph2 .pbody',{yPercent:-10,opacity:.2,ease:'none',scrollTrigger:{trigger:'.ph2',start:'40% top',end:'bottom top',scrub:true}});
 }
 // page title lines
 gsap.to('.phero .l>span,.ph2 .l>span,.pinf .l>span',{y:0,duration:1.4,stagger:.08,ease:'expo.out',delay:$('#pbg')?.6:.1});
 gsap.from('.phero [data-in],.ph2 [data-in]',{y:30,opacity:0,duration:1.2,stagger:.08,ease:'expo.out',delay:$('#pbg')?.9:.45});
 // all other headings
 $$('h2,h3').forEach(h=>{if(h.closest('.phero,.ph2'))return;const sp=h.querySelectorAll('.l>span');if(!sp.length)return;gsap.to(sp,{y:0,duration:1.3,stagger:.08,ease:'expo.out',scrollTrigger:{trigger:h,start:'top 88%'}})});
 // fade-ups
 $$('[data-rv]').forEach(g=>gsap.from(g.children,{y:50,opacity:0,duration:1.2,stagger:.08,ease:'expo.out',scrollTrigger:{trigger:g,start:'top 88%'}}));
 // clip reveals + parallax
 $$('[data-clip]').forEach(el=>{gsap.fromTo(el,{clipPath:'inset(14% 10% 14% 10%)'},{clipPath:'inset(0% 0% 0% 0%)',duration:1.6,ease:'expo.out',scrollTrigger:{trigger:el,start:'top 88%'}})});
 $$('[data-par] img').forEach(img=>gsap.fromTo(img,{yPercent:-6},{yPercent:6,ease:'none',scrollTrigger:{trigger:img.parentElement,start:'top bottom',end:'bottom top',scrub:true}}));
 $$('.bleed').forEach(b=>gsap.fromTo(b,{clipPath:'inset(0% 6% 0% 6%)'},{clipPath:'inset(0% 0% 0% 0%)',ease:'none',scrollTrigger:{trigger:b,start:'top bottom',end:'top 30%',scrub:true}}));
 // counters
 $$('[data-c]').forEach(c=>{const v=+c.dataset.c,o={v:0};ScrollTrigger.create({trigger:c,start:'top 90%',once:true,onEnter:()=>gsap.to(o,{v,duration:1.8,ease:'expo.out',onUpdate:()=>c.textContent=Math.round(o.v).toLocaleString('en-GB')})})});
 if($('.mag'))gsap.from('.mag',{scale:0,rotate:-90,duration:1.4,ease:'expo.out',scrollTrigger:{trigger:'.ctg',start:'top 85%'}});
 if($('.frm'))gsap.from('.frm',{y:60,opacity:0,duration:1.4,ease:'expo.out',scrollTrigger:{trigger:'.ctg',start:'top 85%'}});
 if(fm)gsap.from('#fmark span',{yPercent:110,duration:1.4,stagger:.035,ease:'expo.out',scrollTrigger:{trigger:'.fmark',start:'top 95%'}});
 addEventListener('load',()=>ScrollTrigger.refresh());
}
$$('[data-c]').forEach(c=>{if(!HASG||RM)c.textContent=(+c.dataset.c).toLocaleString('en-GB')});
navState(scrollY);
/* contact page enquiry form */
const ef=$('#eform');
if(ef){
 const er=$('#eErr');
 ef.addEventListener('submit',e=>{e.preventDefault();er.textContent='';
  const nm=$('#eName').value.trim(),tel=$('#eTel').value.trim(),em=$('#eMail').value.trim();
  if(!nm){er.textContent='Please add your name.';$('#eName').focus();return}
  if(!tel&&!/^\S+@\S+\.\S+$/.test(em)){er.textContent='Add a phone number or a valid email.';$('#eTel').focus();return}
  if(!$('#eOk').checked){er.textContent='Please accept the privacy policy so we can reply.';$('#eOk').focus();return}
  $$('#eform fieldset').forEach(f=>f.classList.toggle('on',false));$('#enav').style.display='none';
  $('#eT').textContent=`Thanks, ${nm.split(' ')[0]}.`;const d=$('#eDone');d.classList.add('on');d.focus()});
}
/* projects list hover preview */
const pl=$('#plist'),pv=$('#pprev');
if(pl&&pv&&matchMedia('(hover:hover) and (pointer:fine)').matches){
 const im=pv.querySelector('img');let x=0,y=0,tx=0,ty=0,raf=0;
 const loop=()=>{x+=(tx-x)*.18;y+=(ty-y)*.18;pv.style.transform=`translate3d(${x}px,${y}px,0) translate(-50%,-50%)`;raf=Math.abs(tx-x)+Math.abs(ty-y)>.3?requestAnimationFrame(loop):0};
 pl.addEventListener('mousemove',e=>{tx=e.clientX+40;ty=e.clientY;if(!pv.classList.contains('on')){x=tx;y=ty}if(!raf)raf=requestAnimationFrame(loop)});
 $$('#plist li').forEach(li=>li.addEventListener('mouseenter',()=>{if(im.getAttribute('src')!==li.dataset.img)im.src=li.dataset.img;pv.classList.add('on')}));
 pl.addEventListener('mouseleave',()=>pv.classList.toggle('on',false));
}
}
