{
/* WhatsApp number: confirm before launch */
const WA='35725865000';
const waUrl='https://wa.me/'+WA+'?text='+encodeURIComponent('Hello, I would like to ask about warehouse storage.');
const I={
 ph:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>',
 wa:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a9.9 9.9 0 0 0-8.5 15l-1.4 5 5.2-1.4A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3.1.8.8-3-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3a.5.5 0 0 0 0-.4l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.4-.3z"/></svg>'
};
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
$$('a[data-wa]').forEach(a=>{a.href=waUrl;a.target='_blank';a.rel='noopener'});

/* nav icons: WhatsApp everywhere, call on small screens */
const nr=$('.nav .nr'),bg=$('#burger');
if(nr&&bg){
 const w=document.createElement('a');w.className='nic';w.href=waUrl;w.target='_blank';w.rel='noopener';w.setAttribute('aria-label','Message us on WhatsApp');w.innerHTML=I.wa;
 const c=document.createElement('a');c.className='nic call';c.href='tel:+35725865000';c.setAttribute('aria-label','Call +357 25 865 000');c.innerHTML=I.ph;
 nr.insertBefore(c,nr.querySelector('.btn')||bg);nr.insertBefore(w,c);
}

/* mobile bar */
const mb=$('#mbar');
if(mb)mb.innerHTML=`<a class="i" href="tel:+35725865000" aria-label="Call us">${I.ph}</a><a class="i" href="${waUrl}" target="_blank" rel="noopener" aria-label="WhatsApp us">${I.wa}</a><a class="q" href="${location.pathname.endsWith('index.html')||!/\.html$/.test(location.pathname)?'#contact':'#form'}">Book a free site survey</a>`;

/* callback dialog */
const d=document.createElement('div');d.className='cbm';d.setAttribute('role','dialog');d.setAttribute('aria-modal','true');d.setAttribute('aria-labelledby','cbT');
d.innerHTML=`<div class="box"><button class="x" type="button" aria-label="Close">×</button>
<div class="intro"><h2 id="cbT">We’ll call you</h2><p>Leave a number and a time. An engineer calls back, usually the same working day.</p></div>
<form novalidate><label>Name<input name="n" autocomplete="name"></label><label>Phone<input name="t" type="tel" autocomplete="tel" inputmode="tel"></label>
<div><span style="font-size:14px;color:#6b6d70">Best time</span><div class="tms" style="margin-top:8px"><label><input type="radio" name="w" value="this morning" checked><span>Morning</span></label><label><input type="radio" name="w" value="this afternoon"><span>Afternoon</span></label><label><input type="radio" name="w" value="as soon as possible"><span>Any time</span></label></div></div>
<p class="e" role="alert"></p><button class="go" type="submit">Call me back</button><p class="fine">Mon to Fri, 08:00 to 17:00. We only use your number to call you back.</p></form>
<div class="done" tabindex="-1"><h2>Thanks<span id="cbN"></span>.</h2><p id="cbM"></p><p class="fine">Design preview: this form is not connected yet, so nothing was sent.</p></div></div>`;
document.body.appendChild(d);
let last;
const open=()=>{last=document.activeElement;d.classList.remove('sent');d.querySelector('form').reset();d.querySelector('.e').textContent='';d.classList.add('on');setTimeout(()=>d.querySelector('input[name=n]').focus(),50)};
const close=()=>{d.classList.remove('on');last&&last.focus()};
document.addEventListener('click',e=>{const t=e.target.closest('[data-cb]');if(t){e.preventDefault();open()}});
d.addEventListener('click',e=>{if(e.target===d||e.target.closest('.x'))close()});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&d.classList.contains('on'))close()});
d.querySelector('form').addEventListener('submit',e=>{e.preventDefault();const f=e.target,n=f.n.value.trim(),t=f.t.value.trim();
 if(!n){d.querySelector('.e').textContent='Please add your name.';f.n.focus();return}
 if(t.replace(/\D/g,'').length<8){d.querySelector('.e').textContent='Please add a phone number we can call.';f.t.focus();return}
 document.getElementById('cbN').textContent=', '+n.split(' ')[0];document.getElementById('cbM').textContent=`We’ll call ${t} ${f.w.value}. If it’s after 17:00, we’ll call the next working day.`;
 d.classList.add('sent');d.querySelector('.done').focus()});
}
