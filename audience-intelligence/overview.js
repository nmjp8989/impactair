// Marketing preview only. Everything below is fictional and kept in browser memory.
const events=[
 {name:"Harbour Picnic",city:"Toronto",type:"Food",date:"Jun 12",visits:45000,rate:1900,x:488,y:372},
 {name:"Sunset Sessions",city:"Hamilton",type:"Music",date:"Jul 17",visits:32000,rate:1450,x:136,y:829},
 {name:"River Arts Day",city:"Kitchener",type:"Culture",date:"Aug 21",visits:18500,rate:1200,x:-400,y:609}
];
const features=[
 ["Overview","Which festivals <em>fit your brief?</em>","Filter the sample network by category. Select festivals to see how the estimated visits and cost of your campaign change."],
 ["Map","Start with <em>your market.</em>","Select a pin to see which sample festival is nearby. Add it to your plan or remove it to focus on a different community."],
 ["Calendar","Find your <em>campaign window.</em>","Compare dates against your launch schedule. These example dates are fictional. In the private planner, check date status before booking."],
 ["Insights","Compare <em>festival audiences.</em>","See which festivals attract the most visits. Historical attendance can include repeat visits and does not measure unique people or billboard impressions."],
 ["Planner","Make your <em>budget count.</em>","Add or remove festivals to compare estimated spend. Each sample rate covers one billboard for one event day. Actual pricing requires a quote."],
 ["Proposal","Share your <em>shortlist.</em>","Review the markets, dates and estimated cost together. Download a sample campaign summary to see what you could share with your client."]
];
const $=s=>document.querySelector(s);
const icon=name=>'<svg aria-hidden="true" class="icon"><use href="#'+name+'"/></svg>';
const fmt=v=>v.toLocaleString("en-CA");
const picked=new Set([0,1]);
let current=0, category="All categories",market=0;
const tiles=[...document.querySelectorAll(".tiles button")];
features.forEach(([name],i)=>{
 $(".tabs").insertAdjacentHTML("beforeend",`<button data-tab="${i}" title="${name}" aria-label="${name}">${tiles[i].querySelector("svg").outerHTML}<span>${name}</span></button>`);
 $("#pager").insertAdjacentHTML("beforeend",`<button data-tab="${i}" aria-label="${name}" title="${name}"></button>`);
});
function totals(){
 const list=events.filter((v,i)=>picked.has(i));
 return {list,visits:list.reduce((v,e)=>v+e.visits,0),cost:list.reduce((v,e)=>v+e.rate,0)};
}
function show(i){
 current=i;
 $("#title").innerHTML=features[i][1];$("#copy").textContent=features[i][2];
 document.querySelectorAll("[data-tab]").forEach(b=>b.setAttribute("aria-pressed",+b.dataset.tab===i));
 const {list,visits,cost}=totals();
 const head=["Sample festivals","Sample locations","Sample calendar · 2027","Estimated visits","Sample media plan","Sample proposal"][i];
 let body='<div class="bar"><strong>'+head+'</strong>';
 if(!i) body+='<select aria-label="Festival category" id="category">'+["All categories","Food","Music","Culture"].map(c=>'<option '+(c===category?'selected':'')+'>'+c+'</option>').join("")+'</select>';
 else body+='<span>'+ (i===5?'2027':i===4?'CAD':'Ontario')+'</span>';
 body+='</div>';
 if(i===1){
  body+='<div class="minimap">'+events.map((e,j)=>`<button class="pin" data-pin="${j}" aria-pressed="${market===j}" aria-label="${e.city}" title="${e.city}" style="left:${(e.x+1500)/36.1}%;top:${50+(e.y-445)/36.1*2.55}%">${icon('MapPin')}</button>`).join('')+'</div>';
 }
 body+='<div class="rows">';
 events.forEach((e,j)=>{
  if((i===0&&category!=="All categories"&&e.type!==category)||(i===1&&j!==market)||(i===5&&!picked.has(j)))return;
  const sub=i===5||i===2?e.city+' · '+e.date:e.city+' · '+e.type;
  const name='<div><b>'+e.name+'</b><span>'+sub+'</span></div>';
  const check=`<label><input type="checkbox" data-check="${j}" ${picked.has(j)?"checked":""}>${name}</label>`;
  const visits='<b>'+fmt(e.visits)+'</b><span>Est. visits</span>';
  const rate='<b>$'+fmt(e.rate)+'</b><span>One day</span>';
  body+='<div class="row">'+(i===3?'<div class="grow"><b>'+e.name+'</b><div class="meter"><div style="width:'+e.visits/450+'%"></div></div></div>':i===5?name:check)+'<div class="end">'+(i>3?rate:visits)+'</div></div>';
 });
 if(i===5&&!list.length)body+='<div class="row">Select at least one festival in Planner to create a proposal.</div>';
 body+='</div><div class="summary"><div aria-live="polite" id="totals"></div>';
 if(i===5&&list.length)body+='<button class="small" id="download">'+icon('Download')+' Download sample</button>';
 else body+='<button class="small" data-tab="'+(i===4?5:4)+'">'+(i===4?"View proposal":"Edit plan")+'</button>';
 $("#display").innerHTML=body+'</div>';
 summary();alignMap();
}
function summary(){
 const {list,visits,cost}=totals();
 $("#totals").innerHTML=current===3?'<span>Sample figures · All three festivals</span>':'<b>'+list.length+' selected · $'+fmt(cost)+' CAD</b><br><span>'+fmt(visits)+' estimated visits</span>';
}
function alignMap(){
 const area=$('.minimap');if(!area)return;
 area.querySelectorAll('.pin').forEach((p,j)=>p.style.top=(50+(events[j].y-445)/36.1*area.clientWidth/area.clientHeight)+'%');
}
window.addEventListener("resize",alignMap);
function download(){
 const {list,cost,visits}=totals();
 const text=['IMPACTAIR | Audience Intelligence™','2027 sample campaign proposal','Illustration only. All events, dates, attendance and rates are fictional.','',...list.map(e=>e.name+' · '+e.city+' · '+e.date+', 2027\n'+fmt(e.visits)+' estimated visits · $'+fmt(e.rate)+' CAD'),'',fmt(visits)+' total estimated visits · $'+fmt(cost)+' CAD','One billboard per event for one day. Visits may include repeat visits.','This sample is not a quote or reservation.','Contact info@impactair.ca for a tailored plan.'].join('\r\n');
 const link=document.createElement('a');link.href=URL.createObjectURL(new Blob([text],{type:'text/plain;charset=utf-8'}));link.download='IMPACTAIR-Sample-Proposal.txt';document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(link.href),30000);
}
function menu(open){
 $("#links").classList.toggle('open',open);$(".mobile").setAttribute("aria-expanded",open);$(".mobile").innerHTML=icon(open?'X':'Menu');
}
document.addEventListener("click",e=>{
 const b=e.target.closest('button,a');
 if(!b){if(e.target===$("#demo")){const r=e.target.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)e.target.close()}return}
 const d=b.dataset;
 menu(b.matches('.mobile')&&!$("#links").classList.contains('open'));
 if('view'in d){show(+d.view);$("#explore").scrollIntoView();$('.tabs [aria-pressed=true]').focus({preventScroll:true})}
 if('tab'in d){show(+d.tab);if(!document.contains(b))$('.tabs [aria-pressed=true]').focus({preventScroll:true})}
 if('pin'in d){market=+d.pin;show(1);$('.pin[aria-pressed=true]').focus({preventScroll:true})}
 if(b.id==='download')download();
 if('demo'in d)$("#demo").showModal();
 if(b.matches('.close'))$("#demo").close();
});
document.addEventListener('keydown',e=>{if(e.key==='Escape')menu(false)});
$('#display').addEventListener('change',({target:t})=>{
 if(t.id==='category'){category=t.value;show(0);$('#category').focus({preventScroll:true})}
 if('check'in t.dataset){const j=+t.dataset.check;if(t.checked)picked.add(j);else picked.delete(j);summary()}
});
function nav(){
 const current=['how','features','overview'].find(id=>$('#'+id).getBoundingClientRect().top<window.innerHeight*.32)||'overview';
 document.querySelectorAll('#links a').forEach(a=>a.hash==='#'+current?a.setAttribute('aria-current','location'):a.removeAttribute('aria-current'));
}
window.addEventListener('scroll',nav,{passive:true});
show(0);nav();
const form=$('form');
function requestText(){
 const data=Object.fromEntries(new FormData(form));
 return `Hello IMPACTAIR,\n\nI would like a demonstration of Audience Intelligence™ for ${data.agency}. Please contact me at ${data.email} to arrange a time.\n\n${data.brief.trim()}\n\nThank you,\n${data.contact}`;
}
form.addEventListener('submit',e=>{
 e.preventDefault();
 const f=$('#fallback');
 f.value=requestText();f.hidden=false;
 $('#copyEmail').hidden=false;
 $('#notice').textContent='Your draft is ready. Copy and send it to info@impactair.ca to request a demo.';
 f.focus();f.select();
});
$('#copyEmail').onclick=async()=>{
 if(!form.reportValidity())return;
 try{await navigator.clipboard.writeText(requestText());$('#notice').textContent='Copied. Paste into an email to info@impactair.ca and send.'}
 catch{$('#notice').textContent='Copy the selected text and email info@impactair.ca.';const f=$('#fallback');f.focus();f.select()}
};
form.oninput=()=>{$('#notice').textContent='';$('#fallback').hidden=true;$('#copyEmail').hidden=true};
