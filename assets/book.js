/* HETAW — book.html: call-request calendar. Runs entirely in the browser; nothing is stored or sent. Edit the settings in C. */
{
/* ---- Settings: edit these to change availability ---- */
const C={
  tz:'Europe/Berlin',
  email:'fahrnaz@hetaw.de',
  minutes:30,
  windows:[['10:00','12:00'],['17:00','19:00']],
  weekdays:[1,2,3,4,5],
  weeks:5,
  noticeHours:12,
  blocked:{
    '2026-12-16':'Away','2026-12-24':'Holiday','2026-12-25':'Holiday','2026-12-26':'Holiday','2026-12-31':'Holiday',
    '2027-01-01':'Holiday','2027-03-08':'Holiday','2027-03-26':'Holiday','2027-03-29':'Holiday','2027-05-06':'Holiday',
    '2027-05-17':'Holiday','2027-12-24':'Holiday','2027-12-31':'Holiday'
  },
  booked:[ /* confirmed calls: 'YYYY-MM-DD HH:MM' in Berlin time, e.g. '2026-12-10 10:30' */ ]
};

const $=id=>document.getElementById(id);
const pad=n=>String(n).padStart(2,'0');
const DAY=864e5;
const LTZ=(()=>{try{return Intl.DateTimeFormat().resolvedOptions().timeZone||C.tz}catch(e){return C.tz}})();
const pf={};
function parts(ms,tz){
  const f=pf[tz]||(pf[tz]=new Intl.DateTimeFormat('en-US',{timeZone:tz,hourCycle:'h23',year:'numeric',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric',second:'numeric'}));
  const o={};for(const p of f.formatToParts(new Date(ms)))o[p.type]=+p.value||0;
  return {y:o.year,m:o.month,d:o.day,h:o.hour%24,mi:o.minute,s:o.second};
}
function offMin(ms,tz){const p=parts(ms,tz);return Math.round((Date.UTC(p.y,p.m-1,p.d,p.h,p.mi,p.s)-Math.floor(ms/1000)*1000)/6e4)}
function wallToUtc(y,m,d,h,mi){const g=Date.UTC(y,m-1,d,h,mi);let t=g-offMin(g,C.tz)*6e4;t=g-offMin(t,C.tz)*6e4;return t}
const keyOf=(y,m,d)=>y+'-'+pad(m)+'-'+pad(d);
const toMin=s=>{const [h,m]=s.split(':').map(Number);return h*60+m};
const hm=min=>pad(Math.floor(min/60))+':'+pad(min%60);
const fDay=new Intl.DateTimeFormat('en-GB',{weekday:'long',day:'numeric',month:'long',timeZone:'UTC'});
const fDayY=new Intl.DateTimeFormat('en-GB',{weekday:'long',day:'numeric',month:'long',year:'numeric',timeZone:'UTC'});
const fMon=new Intl.DateTimeFormat('en-GB',{month:'short',timeZone:'UTC'});
const fMonY=new Intl.DateTimeFormat('en-GB',{month:'long',year:'numeric',timeZone:'UTC'});
const fLoc=new Intl.DateTimeFormat('en-GB',{hour:'2-digit',minute:'2-digit',timeZone:LTZ});
const fLocD=new Intl.DateTimeFormat('en-GB',{weekday:'short',hour:'2-digit',minute:'2-digit',timeZone:LTZ});
const zName=ms=>{try{return new Intl.DateTimeFormat('en-GB',{timeZone:C.tz,timeZoneName:'short'}).formatToParts(new Date(ms)).find(p=>p.type==='timeZoneName').value}catch(e){return 'Berlin'}};
const cityOf=tz=>tz.split('/').pop().replace(/_/g,' ');
const booked=new Set(C.booked);

function slotsFor(y,m,d,now){
  const k=keyOf(y,m,d),out=[];
  for(const [a,b] of C.windows){
    for(let t=toMin(a);t+C.minutes<=toMin(b);t+=C.minutes){
      const utc=wallToUtc(y,m,d,Math.floor(t/60),t%60);
      if(utc<now+C.noticeHours*36e5||booked.has(k+' '+hm(t)))continue;
      out.push({start:hm(t),end:hm(t+C.minutes),utc,eve:t>=toMin('14:00')});
    }
  }
  return out;
}
function localLabel(slot,y,m,d){
  if(offMin(slot.utc,LTZ)===offMin(slot.utc,C.tz))return '';
  const lp=parts(slot.utc,LTZ);
  const same=lp.y===y&&lp.m===m&&lp.d===d;
  return (same?fLoc:fLocD).format(new Date(slot.utc))+' your time';
}

const now=Date.now();
const t=parts(now,C.tz);
const todayKey=keyOf(t.y,t.m,t.d);
let base=Date.UTC(t.y,t.m-1,t.d);
const wd0=new Date(base).getUTCDay();
if(wd0===6)base+=2*DAY;else if(wd0===0)base+=DAY;
const monday=base-((new Date(base).getUTCDay()+6)%7)*DAY;

const days=[];
for(let i=0;i<C.weeks*7;i++){
  const ms=monday+i*DAY,dt=new Date(ms),wd=dt.getUTCDay();
  if(!C.weekdays.includes(wd))continue;
  const y=dt.getUTCFullYear(),m=dt.getUTCMonth()+1,d=dt.getUTCDate(),k=keyOf(y,m,d);
  let status='',slots=[];
  if(k<=todayKey)status='past';
  else if(C.blocked[k])status=C.blocked[k];
  else{slots=slotsFor(y,m,d,now);if(!slots.length)status='Full';}
  days.push({ms,y,m,d,k,status,slots});
}
const sel={day:null,slot:null};

function renderCal(){
  const first=days[0],last=days[days.length-1];
  const a=fMonY.format(new Date(first.ms)),b=fMonY.format(new Date(last.ms));
  $('range').textContent=a===b?a:a.split(' ')[0]+(first.y===last.y?'':' '+first.y)+' – '+b;
  let h=['Mon','Tue','Wed','Thu','Fri'].map(w=>'<div class="bk-wd" aria-hidden="true">'+w+'</div>').join('');
  h+=days.map((x,i)=>{
    const showM=i===0||x.d===1||(i>0&&days[i-1].m!==x.m);
    const label=x.status==='past'?'–':x.status?x.status:(x.slots.length+' free');
    const aria=fDay.format(new Date(x.ms))+', '+(x.status==='past'?'past':x.status?x.status.toLowerCase():x.slots.length+' times free');
    return '<button type="button" class="bk-day" data-i="'+i+'" aria-label="'+aria+'" aria-pressed="'+(sel.day===i)+'"'+(x.slots.length?'':' disabled')+'>'+
      '<span class="bk-n">'+x.d+'</span><span class="bk-m">'+(showM?fMon.format(new Date(x.ms)):'&nbsp;')+'</span><span class="bk-c">'+label+'</span></button>';
  }).join('');
  $('cal').innerHTML=h;
}
function renderSlots(){
  const x=days[sel.day];
  if(!x){$('dayname').textContent='';$('slots').innerHTML='<p class="bk-empty">No open times in the coming weeks. Please write to '+C.email+'.</p>';return}
  $('dayname').textContent=fDay.format(new Date(x.ms));
  const grp=(name,list)=>list.length?'<div class="bk-grp">'+name+'</div><div class="bk-slots">'+list.map(s=>{
    const loc=localLabel(s,x.y,x.m,x.d);
    return '<button type="button" class="bk-slot" data-u="'+s.utc+'" aria-label="'+s.start+' to '+s.end+' Berlin time'+(loc?', '+loc:'')+'"><b>'+s.start+'</b><span>'+(loc||('to '+s.end))+'</span></button>';
  }).join('')+'</div>':'';
  $('slots').innerHTML=grp('Morning',x.slots.filter(s=>!s.eve))+grp('Evening',x.slots.filter(s=>s.eve));
}
function whenText(){const x=days[sel.day],s=sel.slot;return fDayY.format(new Date(x.ms))+', '+s.start+'–'+s.end}
function zoneText(){return zName(sel.slot.utc)+' (Berlin time)'}
function show(id){for(const v of ['pick','details','done'])$(v).hidden=v!==id;document.querySelector('.bk-main').scrollIntoView({block:'nearest'})}

$('cal').addEventListener('click',e=>{const b=e.target.closest('.bk-day');if(!b||b.disabled)return;sel.day=+b.dataset.i;renderCal();renderSlots();});
$('slots').addEventListener('click',e=>{
  const b=e.target.closest('.bk-slot');if(!b)return;
  const x=days[sel.day];sel.slot=x.slots.find(s=>String(s.utc)===b.dataset.u);
  const loc=localLabel(sel.slot,x.y,x.m,x.d);
  $('c-when').textContent=whenText();
  $('c-local').textContent=zoneText()+(loc?' · '+loc:'');
  show('details');$('f-name').focus({preventScroll:true});
});
$('change').addEventListener('click',()=>show('pick'));
$('back').addEventListener('click',()=>show('pick'));
$('again').addEventListener('click',()=>show('pick'));

$('form').addEventListener('submit',e=>{
  e.preventDefault();
  const req=['f-name','f-email','f-topic'];let ok=true;
  for(const id of req){const el=$(id);const good=el.value.trim()&&el.checkValidity();el.classList.toggle('bk-bad',!good);if(!good)ok=false;}
  if(!ok){$('err').textContent='Please add your name, a valid email address and the topic.';return}
  $('err').textContent='';
  const v=id=>$(id).value.trim();
  const x=days[sel.day],loc=localLabel(sel.slot,x.y,x.m,x.d);
  const subject='Call request: '+whenText()+' Berlin time, '+v('f-name');
  const lines=['Hi Fahrnaz,','','I would like to book a '+C.minutes+'-minute call.','',
    'Time: '+whenText()+' '+zoneText()];
  if(loc)lines.push('My local time: '+loc.replace(' your time','')+' ('+cityOf(LTZ)+')');
  lines.push('Name: '+v('f-name'),'Email: '+v('f-email'));
  if(v('f-org'))lines.push('Organisation and role: '+v('f-org'));
  lines.push('Topic: '+v('f-topic'),'Meeting: '+v('f-video'));
  if(v('f-note'))lines.push('','Note: '+v('f-note'));
  lines.push('','Best regards,',v('f-name'));
  const body=lines.join('\n');
  $('msg').textContent='To: '+C.email+'\nSubject: '+subject+'\n\n'+body;
  $('mail').href='mailto:'+C.email+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);
  $('d-when').textContent=whenText();
  $('d-local').textContent=zoneText()+(loc?' · '+loc:'');
  $('copy').textContent='Copy message';
  show('done');
});
$('form').addEventListener('input',e=>{if(e.target.classList)e.target.classList.remove('bk-bad')});
$('copy').addEventListener('click',async()=>{
  const txt=$('msg').textContent;
  try{await navigator.clipboard.writeText(txt);$('copy').textContent='Copied';}
  catch(err){const r=document.createRange();r.selectNodeContents($('msg'));const s=getSelection();s.removeAllRanges();s.addRange(r);$('copy').textContent='Selected: press Ctrl+C or Cmd+C';}
});

$('addr').textContent=C.email;
const zn=zName(now+DAY);
$('tz').textContent=LTZ===C.tz||offMin(now,LTZ)===offMin(now,C.tz)
  ?'Times are in Berlin time ('+zn+').'
  :'Times are in Berlin time ('+zn+'). Your time zone is '+cityOf(LTZ)+', so your local time is shown under each slot.';
sel.day=days.findIndex(x=>x.slots.length);if(sel.day<0)sel.day=null;
renderCal();renderSlots();
}
