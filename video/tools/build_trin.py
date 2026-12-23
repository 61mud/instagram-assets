import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Er din profil <em>komplet</em>?</div><div class="e s">Vi kigger gratis på din Google-profil og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)
CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:linear-gradient(160deg,#F4F1EA 0%,#FAFAF8 45%,#E9F3EE 100%)}
#world *{font-variant-numeric:lining-nums}
#drift{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 900px}
.blobx{position:absolute;border-radius:50%;filter:blur(2px)}
#pbar{position:absolute;left:90px;top:392px;width:900px;opacity:0}
#pbar .tr{height:16px;border-radius:8px;background:#E7E2DA;overflow:hidden}
#pbar .fl{height:16px;border-radius:8px;background:linear-gradient(90deg,#047857,#10B981);width:0}
#pbar .lbl{display:flex;justify-content:space-between;font:600 26px/1 I;color:var(--muted);margin-bottom:12px}
#pbar .lbl b{color:var(--green)}
#card{position:absolute;left:90px;top:450px;width:900px;border-radius:36px;background:#fff;box-shadow:0 40px 80px -40px rgba(6,78,59,.45),0 2px 0 #EEE8E1;padding:22px 34px 18px;opacity:0;transform-origin:50% 50%}
.url{display:inline-flex;align-items:center;gap:12px;padding:12px 20px;border-radius:30px;background:#F1EEE9;font:600 26px/1 I;color:#57534E}
.free{display:inline-block;margin-left:12px;padding:10px 16px;border-radius:12px;background:var(--green);color:#fff;font:700 24px/1 I;opacity:0}
.row3{display:flex;align-items:center;height:98px;border-top:2px solid #F1ECE5;gap:18px}
.row3:first-of-type{border-top:none}
.row3 .k{width:220px;flex:none;font:600 28px/1.1 I;color:var(--muted)}
.row3 .v{flex:1;font:600 34px/1.15 I;position:relative;min-height:40px;display:flex;align-items:center;gap:10px;flex-wrap:nowrap;white-space:nowrap;overflow:visible}
.row3 .bar{width:300px;height:22px;border-radius:11px;background:#F1ECE5}
.row3 .st{width:46px;height:46px;border-radius:50%;background:#EEE8E1;flex:none;display:flex;align-items:center;justify-content:center}
.row3.on{background:linear-gradient(90deg,rgba(16,185,129,.08),transparent 70%)}
.bad{color:var(--red);text-decoration:line-through;text-decoration-thickness:4px}
.pill{padding:10px 16px;border-radius:24px;background:#ECFDF5;color:var(--dark);font:700 26px/1 I;border:2px solid #A7F3D0}
.dd2{position:absolute;left:250px;top:56px;width:420px;border-radius:20px;background:#fff;box-shadow:0 24px 48px -20px rgba(0,0,0,.35);overflow:hidden;z-index:4;opacity:0}
.dd2 div{height:70px;display:flex;align-items:center;padding:0 24px;font:600 30px/1 I;border-top:2px solid #F1ECE5}
.sw{width:76px;height:42px;border-radius:21px;background:#CBD5D1;position:relative;flex:none}
.sw i{position:absolute;top:5px;left:5px;width:32px;height:32px;border-radius:50%;background:#fff;box-shadow:0 2px 6px rgba(0,0,0,.25)}
.vbtn{padding:12px 20px;border-radius:14px;background:var(--blue);color:#fff;font:700 26px/1 I}
.photos2{display:flex;gap:10px}
.photos2 div{width:96px;height:66px;border-radius:12px;overflow:hidden;opacity:0}
#mapx{position:absolute;left:90px;top:450px;width:900px;height:860px;border-radius:36px;overflow:hidden;opacity:0;box-shadow:0 40px 80px -40px rgba(6,78,59,.45)}
#pinx{position:absolute;left:540px;top:900px;width:0;height:0;opacity:0;z-index:5}
#pinx .p{position:absolute;left:-46px;top:-116px;width:92px;height:92px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:var(--green);box-shadow:0 14px 26px -8px rgba(0,0,0,.45)}
#pinx .p i{position:absolute;left:30px;top:30px;width:32px;height:32px;border-radius:50%;background:#fff}
#pinx .nm{position:absolute;left:60px;top:-120px;background:#fff;border-radius:16px;padding:14px 20px;font:700 34px/1 I;white-space:nowrap;box-shadow:0 10px 24px -10px rgba(0,0,0,.35)}
#pinx .nm small{display:block;font:600 24px/1 I;color:#E5A50A;margin-top:8px}
.cpin{position:absolute;width:0;height:0;opacity:0;z-index:4}
.cpin .p{position:absolute;left:-30px;top:-76px;width:60px;height:60px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:var(--red);box-shadow:0 8px 16px -6px rgba(0,0,0,.4);display:flex;align-items:center;justify-content:center}
.cpin .p span{transform:rotate(45deg);color:#fff;font:800 26px/1 ID}
#ghost{position:absolute;left:540px;top:900px;width:0;height:0;opacity:0;z-index:4}
#ghost .p{position:absolute;left:-46px;top:-116px;width:92px;height:92px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);border:6px dashed var(--red);background:rgba(200,50,30,.06);display:flex;align-items:center;justify-content:center}
#ghost .p span{transform:rotate(45deg);color:var(--red);font:800 44px/1 ID}
#qchip{position:absolute;left:130px;top:480px;display:flex;align-items:center;gap:14px;padding:18px 28px;border-radius:40px;background:#fff;box-shadow:0 14px 30px -16px rgba(0,0,0,.35);font:600 36px/1 I;opacity:0;z-index:4}
#shadowx{position:absolute;left:510px;top:892px;width:60px;height:16px;border-radius:50%;background:rgba(0,0,0,.25);opacity:0}
.comment5{position:absolute;left:90px;top:1330px;width:900px;height:120px;border-radius:60px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0;box-shadow:0 20px 40px -26px rgba(0,0,0,.3)}
'''
PH = ['<svg width="100%" height="100%" viewBox="0 0 100 70" preserveAspectRatio="xMidYMid slice"><rect width="100" height="70" fill="#CFE0EE"/><path d="M15 45L50 18l35 27z" fill="#A0522D"/><rect x="24" y="43" width="52" height="27" fill="#F1E3CF"/></svg>',
      '<svg width="100%" height="100%" viewBox="0 0 100 70" preserveAspectRatio="xMidYMid slice"><rect width="100" height="70" fill="#EFE6DA"/><rect x="30" y="10" width="40" height="50" fill="#fff" stroke="#8C7B6B" stroke-width="5"/><path d="M50 10v50M30 35h40" stroke="#8C7B6B" stroke-width="5"/></svg>',
      '<svg width="100%" height="100%" viewBox="0 0 100 70" preserveAspectRatio="xMidYMid slice"><rect width="100" height="70" fill="#E8EEE3"/><rect x="10" y="40" width="80" height="30" fill="#B08968"/><circle cx="30" cy="22" r="10" fill="#F4D27A"/></svg>']
CHK = '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
ROWS = [('rN','Navn'),('rC','Kategori'),('rA','Område'),('rT','Telefon og web'),('rV','Bekræftet'),('rH','Åbningstider'),('rS','Ydelser'),('rP','Billeder')]
rows_html = ''.join(f'<div class="row3" id="{i}"><div class="k">{k}</div><div class="v" id="{i}v"><div class="bar"></div></div><div class="st" id="{i}s">{CHK}</div></div>' for i,k in ROWS)
MAP = '''<svg width="900" height="860" viewBox="0 0 900 860"><rect width="900" height="860" fill="#F2EFE9"/>''' + ''.join(f'<rect x="{x}" y="{y}" width="150" height="130" rx="10" fill="#E8E3DA"/>' for x in range(-40,900,180) for y in range(-30,860,160)) + '''<rect x="560" y="120" width="300" height="220" rx="30" fill="#CFE5C4"/><path d="M0 700 C 300 600, 500 420, 900 380" stroke="#F6DFA0" stroke-width="36" fill="none"/><path d="M0 700 C 300 600, 500 420, 900 380" stroke="#FBEFC8" stroke-width="22" fill="none"/><text x="250" y="230" font-family="I" font-weight="700" font-size="40" letter-spacing="8" fill="#A8A29E">VALBY</text></svg>'''
BODY = '''<div id="world"><div id="drift">
<div class="blobx" style="left:-200px;top:1250px;width:560px;height:560px;background:#E3F1EA"></div><div class="blobx" style="left:780px;top:200px;width:420px;height:420px;background:#EFE9DD"></div>
<div id="pbar"><div class="lbl"><span>Din Google-profil</span><b id="pct">0 % færdig</b></div><div class="tr"><div class="fl" id="fl"></div></div></div>
<div id="mapx">''' + MAP + '''</div>
<div class="cpin" id="cp0" style="left:330px;top:760px"><div class="p"><span>1</span></div></div><div class="cpin" id="cp1" style="left:760px;top:720px"><div class="p"><span>2</span></div></div><div class="cpin" id="cp2" style="left:420px;top:1130px"><div class="p"><span>3</span></div></div><div class="cpin" id="cp3" style="left:820px;top:1080px"><div class="p"><span>4</span></div></div>
<div id="ghost"><div class="p"><span>?</span></div></div>
<div id="qchip"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#064E3B" stroke-width="2.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/></svg>tømrer valby</div>
<div id="card"><div style="height:74px;display:flex;align-items:center"><span class="url"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#57534E" stroke-width="2.4"><rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 018 0v3"/></svg>business.google.com/create</span><span class="free" id="free">Gratis</span></div>''' + rows_html + '''
<div class="dd2" id="dd2"><div>Håndværker</div><div>Byggefirma</div><div id="ddT">Tømrer</div></div></div>
<div id="shadowx"></div><div id="pinx"><div class="p"><i></i></div><div class="nm">Hansen Byg<small>★ Tømrer · Valby</small></div></div>
<div class="comment5" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
</div></div>
'''
CONTENT = '''/* ================= scene content ================= */
label('nokw','red','Ingen søgeord'); label('notthere','red','Her burde du være'); label('onmap','green','Du er på kortet');
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
const PH=''' + repr(PH) + ''';
const ROWS=''' + repr([r[0] for r in ROWS]) + ''';
const CHK=`''' + CHK + '''`;
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
function fillRow(id,a,html){const v=$(id+'v'),s=$(id+'s'),r=$(id);const on=t_>=a;
  if(on&&v.dataset.h!==html){v.innerHTML=html;v.dataset.h=html} if(!on&&v.dataset.h!=='bar'){v.innerHTML='<div class="bar"></div>';v.dataset.h='bar'}
  const p=seg(t_,a,a+.3); v.style.opacity=on?lerp(.2,1,eo(p)):1; s.style.background=on&&p>.6?'var(--green)':'#EEE8E1'; s.style.transform=`scale(${on?lerp(.6,1,back(clamp(p))):1})`;
  r.className='row3'+(on&&p>.6?' on':''); return on}
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; Object.values(LBL).forEach(d=>d.style.opacity=0);
  header(t); caption(t);
  $('drift').style.transform=`scale(${1+.012*Math.sin(t*.35)}) translateY(${Math.sin(t*.5)*4}px)`;
  const h=S('hook'),c=S('cta'),toPin=W('s7','større')+.3;
  /* card in */
  const intro=S('s1')-.6; const cd=$('card'),ci=eo(seg(t,intro,intro+.6)),morph=eio(seg(t,toPin,toPin+.9));
  cd.style.opacity=ci*(1-morph); cd.style.transform=`translateY(${(1-ci)*80}px) scale(${lerp(1,.08,morph)})`;
  $('pbar').style.opacity=eo(seg(t,intro+.2,intro+.7));
  pop($('free'),W('s1','gratis'));
  /* name */
  const n0=S('s2')+.1, kw=W('s2','søgeord'), fix=W('s2','spærre')+.4;
  let nameHtml=null;
  if(t>=n0){ if(t<fix){const full='Hansen Byg – billig tømrer Valby';const tx=typed(full,seg(t,n0,n0+1.2));const base=tx.slice(0,10),rest=tx.slice(10);nameHtml=`${base}<span class="${t>kw?'bad':''}">${rest}</span>`}
    else nameHtml='Hansen Byg'}
  const vN=$('rNv'); if(nameHtml!==null){vN.innerHTML=nameHtml;} else vN.innerHTML='<div class="bar"></div>';
  const okN=t>fix; $('rNs').style.background=okN?'var(--green)':'#EEE8E1'; $('rN').className='row3'+(okN?' on':'');
  showLabel('nokw',620,620,kw,fix+.2,()=>{const r=vN.getBoundingClientRect();return{x:r.left+r.width*.8,y:r.top+4}});
  /* category dropdown */
  const dd=$('dd2'),ddp=seg(t,W('s3','præcise')-.2,W('s3','præcise')+.2)*(1-seg(t,W('s3','er')+.5,W('s3','er')+.8)); dd.style.opacity=ddp; dd.style.top=(74+98+56)+'px';
  $('ddT').style.background=t>W('s3','er')?'#ECFDF5':'#fff'; $('ddT').style.color=t>W('s3','er')?'var(--green)':'';
  fillRow('rC',W('s3','er')+.5,'Tømrer');
  /* area */
  const hideA=W('s4','adressen');
  fillRow('rA',hideA,t<W('s4','områder')?`<span class="sw" style="background:${t>hideA+.3?'#CBD5D1':'var(--green)'}"><i style="left:${t>hideA+.3?5:39}px"></i></span><span style="font-size:28px;color:var(--muted)">Adresse skjult</span>`:'Valby · Vanløse · Frb.');
  /* contact */
  fillRow('rT',W('s5','telefonnummer'),t>W('s5','hjemmeside')?'Ring · hansenbyg.dk':'Ring op');
  /* verify */
  const dv=W('s6','derefter');
  fillRow('rV',S('s6')+.2,t<dv?'<span class="vbtn">Bekræft nu</span>':'<span style="color:var(--green)">Bekræftet</span>');
  if(t<dv){$('rVs').style.background='#EEE8E1';$('rV').className='row3'}
  /* finish */
  fillRow('rH',W('s7','åbningstider'),'Man–fre 7–16');
  fillRow('rS',W('s7','ydelser'),'Tag · Vinduer · Køkken');
  const ph=W('s7','billeder'); const onP=fillRow('rP',ph,'<div class="photos2">'+PH.map((x,i)=>`<div style="opacity:${clamp((t-ph-i*.15)*4)}">${x}</div>`).join('')+'</div>');
  /* progress */
  const done=[t>fix,t>W('s3','er')+.5,t>hideA,t>W('s5','telefonnummer'),t>dv,t>W('s7','åbningstider'),t>W('s7','ydelser'),t>ph].filter(Boolean).length;
  const pct=Math.round(done/8*100); $('fl').style.width=pct+'%'; $('pct').textContent=pct+' % færdig';
  /* morph to pin on map */
  const mp=$('mapx'),mStart=eo(seg(t,h,h+.6))*(1-eio(seg(t,intro-.1,intro+.4))),mEnd=eo(seg(t,toPin+.3,toPin+.9)),mpi=Math.max(mStart,mEnd); mp.style.opacity=mpi; mp.style.transform=`scale(${t<intro+.4?lerp(1,1.06,eio(seg(t,h,intro))):lerp(.94,1,mEnd)})`;
  ['cp0','cp1','cp2','cp3'].forEach((id,i)=>{const a=h+.5+i*.18,p=seg(t,a,a+.3);const el=$(id);el.style.opacity=clamp(p*2)*mpi;el.style.transform=`translateY(${-(1-back(p))*40}px)`});
  const gh=$('ghost'),gp=seg(t,W('hook','ikke'),W('hook','ikke')+.3); gh.style.opacity=gp*(1-eio(seg(t,intro-.1,intro+.4)))+(t>toPin+.4&&t<toPin+.8?mEnd*(1-seg(t,toPin+.6,toPin+.8)):0); gh.style.transform=`scale(${lerp(.6,1,back(clamp(gp)))})`;
  const qc=$('qchip'),qp=eo(seg(t,h+.2,h+.6))*(1-eio(seg(t,intro-.1,intro+.4))); qc.style.opacity=qp; qc.style.transform=`translateY(${(1-qp)*-20}px)`;
  showLabel('notthere',110,640,W('hook','nærheden'),intro-.1,()=>{const r=gh.querySelector('.p').getBoundingClientRect();return{x:r.left-4,y:r.top+r.height/2}});
  const drop=seg(t,toPin+.7,toPin+1.2); const pin=$('pinx'); pin.style.opacity=clamp(drop*3); pin.style.transform=`translateY(${-(1-back(drop))*260}px)`;
  $('shadowx').style.opacity=drop*.9; $('shadowx').style.transform=`scale(${lerp(.3,1,drop)})`;
  showLabel('onmap',150,1170,toPin+1.4,1e9,()=>{const r=pin.querySelector('.p').getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom+12}});
  $('pbar').style.opacity=+$('pbar').style.opacity;
  /* cta */
  const sk=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,sk-.3,sk)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,sk+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent=t>tj+.35; $('fSend').style.background=sent?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent?ICON.V:ICON.arrow;
''' + tail
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/google-maps-trin.html', 'w').write(html)
print('ok', len(html))
