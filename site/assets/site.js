{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const KEY='lumecrest-shortlist';
let list=[];try{const v=JSON.parse(localStorage.getItem(KEY));if(Array.isArray(v))list=v.filter(x=>typeof x==='string')}catch{}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(list))}catch{}paint()};
const toggle=v=>{list=list.includes(v)?list.filter(x=>x!==v):[...list,v];save()};

// menu
const menu=$('.menu'),nav=$('.top nav');
menu.onclick=()=>{const on=nav.classList.toggle('on');menu.setAttribute('aria-expanded',on);menu.textContent=on?'Close':'Menu'};

// live blind
const viz=$('.viz');let current='';
if(viz){
  const data=JSON.parse($('#viz-data').textContent),st=$('.stage',viz),dots=$('.dots',viz),H=$('#height'),B=$('#bands');
  const dens={'Blackout':1,'Room darkening':.85,'Light filtering':.42,'Solar screen':.4};
  const draw=()=>{
    const type=$('input[name=type]:checked').value,f=data[type][+$('input[name=fab]:checked').value],h=H.value/100,t=B.value/100;
    const cover=type==='zebra'?Math.min(1,.58+t*.5):1;
    st.className='stage '+type;
    st.style.setProperty('--c',f[2]);st.style.setProperty('--h',Math.max(.05,h));st.style.setProperty('--t',t);
    st.style.setProperty('--o',{'Blackout':1,'Room darkening':1,'Light filtering':.94,'Solar screen':.8}[f[3]]);
    st.style.setProperty('--dim',(h*dens[f[3]]*cover**2).toFixed(3));
    $('#bandwrap').hidden=type!=='zebra';
    current=`${type[0].toUpperCase()+type.slice(1)}: ${f[0]} ${f[1]}`;
    $('#fabname').textContent=`${f[1]}, ${f[3].toLowerCase()}`;paint();
  };
  const fill=()=>{
    const type=$('input[name=type]:checked').value;
    dots.replaceChildren(...data[type].map((f,i)=>{const l=document.createElement('label'),r=document.createElement('input');l.style.setProperty('--c',f[2]);l.title=f[1];r.type='radio';r.name='fab';r.value=i;r.checked=!i;r.setAttribute('aria-label',`${f[1]}, ${f[3]}`);l.append(r);return l}));draw();
  };
  viz.addEventListener('input',e=>e.target.name==='type'?fill():draw());
  $('#save').onclick=()=>toggle(current);
  const v=$('.view',viz),move=e=>{const r=v.getBoundingClientRect();H.value=Math.round((e.clientY-r.top)/r.height*100);draw()};
  v.onpointerdown=e=>{if(e.pointerType==='mouse'){v.setPointerCapture(e.pointerId);move(e)}};
  v.onpointermove=e=>{if(v.hasPointerCapture(e.pointerId))move(e)};
  window.addEventListener('pageshow',()=>fill());fill();
}

// fabric library
$$('.add').forEach(b=>b.onclick=()=>toggle(b.dataset.f));
const big=$('#big');let at=null;
const show=fb=>{
  at=fb;const im=$('img',fb),name=$('.zoom',fb).childNodes[1].textContent;
  $('#bigimg').src=im.getAttribute('src').replace('fabric/','fabric/large/');$('#bigimg').alt=name+' fabric';
  $('#bigname').textContent=name;$('#bigsub').textContent=$('small',fb)?.textContent||'';$('#bigrange').textContent=$('h3',fb.closest('.fg')).textContent;
  paint();if(!big.open)big.showModal();
};
const step=n=>{const v=$$('.fg:not([hidden]) .fb');show(v[(v.indexOf(at)+n+v.length)%v.length])};
if(big){
  $$('.zoom').forEach(b=>b.onclick=()=>show(b.parentNode));
  $('#prev').onclick=()=>step(-1);$('#next').onclick=()=>step(1);$('#bigx').onclick=()=>big.close();
  $('#bigadd').onclick=()=>toggle($('.add',at).dataset.f);
  big.onclick=e=>{if(e.target===big)big.close()};
  big.onkeydown=e=>{if(e.key==='ArrowLeft')step(-1);if(e.key==='ArrowRight')step(1)};
  big.onclose=()=>$('.zoom',at).focus();
}
$$('.chips .chip').forEach(c=>c.onclick=()=>{$$('.chips .chip').forEach(x=>x.setAttribute('aria-pressed',x===c));$$('.fg').forEach(g=>g.hidden=c.dataset.k!=='all'&&g.dataset.k!==c.dataset.k)});

function paint(){
  $$('.add').forEach(b=>b.setAttribute('aria-pressed',list.includes(b.dataset.f)));
  if(at)$('#bigadd').textContent=list.includes($('.add',at).dataset.f)?'✓ On your shortlist. Remove':'+ Add to my shortlist';
  const s=$('#save');if(s)s.textContent=list.includes(current)?'Saved to your shortlist. Remove':'Save this fabric for my quote';
  const tr=$('.tray');if(tr){tr.hidden=!list.length;$('span',tr).textContent=`${list.length} fabric${list.length===1?'':'s'} on your shortlist`}
  const q=$('#short');if(q){q.replaceChildren(...list.map(v=>{const li=document.createElement('li'),b=document.createElement('button');b.type='button';b.textContent=v+'  ×';b.setAttribute('aria-label','Remove '+v);b.onclick=()=>toggle(v);li.append(b);return li}));$('#noshort').hidden=!!list.length}
}

// quote form
const form=$('#quote');
if(form){
  const wins=$('#wins'),tpl=$('#wintpl');
  const add=()=>{const n=tpl.content.cloneNode(true);$('button',n).onclick=e=>{const w=e.currentTarget.closest('.win');if(wins.children.length>1)w.remove();else $$('input',w).forEach(i=>i.value='')};wins.append(n)};
  add();$('#addwin').onclick=()=>{add();$('input',wins.lastElementChild).focus()};
  const want=new URLSearchParams(location.search).get('type');if(want)$$('#type option').forEach(o=>{if(o.value.toLowerCase()===want)o.selected=true});
  form.onsubmit=e=>{
    e.preventDefault();const d=new FormData(form),g=k=>(d.get(k)||'').trim(),L=[];
    for(const [k,l] of [['name','Name'],['phone','Phone'],['email','Email'],['place','Location'],['type','Blind type'],['control','Control']])if(g(k))L.push(`${l}: ${g(k)}`);
    const w=$$('.win',wins).map(r=>$$('input,select',r).map(i=>i.value.trim())).filter(r=>r[0]||r[1]||r[2]).map((r,i)=>`${i+1}. ${r[0]||'Window'}: ${r[1]||'?'} W x ${r[2]||'?'} H in, ${r[3]}`);
    if(w.length)L.push('','Windows:',...w);
    if(list.length)L.push('','Fabrics I like:',...list.map(x=>'- '+x));
    if(g('notes'))L.push('','Notes:',g('notes'));
    const body=L.join('\r\n');$('#msg').textContent=body;$('#done').hidden=false;$('#done').scrollIntoView({block:'nearest'});
    location.href=`mailto:${form.dataset.to}?subject=${encodeURIComponent('Quote request: '+g('name'))}&body=${encodeURIComponent(body)}`;
  };
  $('#copy').onclick=async e=>{const b=e.currentTarget;try{await navigator.clipboard.writeText($('#msg').textContent);b.textContent='Copied'}catch{getSelection().selectAllChildren($('#msg'));b.textContent='Selected. Press Ctrl+C'}};
}
paint();
}
