import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(circle at 80% 30%,#E3F1EA 0,#FAFAF8 55%)}
.blob{position:absolute;border-radius:50%;background:#E8F3EE}
#phone{position:absolute;left:245px;top:385px;width:590px;height:1070px;border-radius:78px;background:#1C1917;box-shadow:0 50px 90px -40px rgba(6,78,59,.55)}
#scr{position:absolute;left:18px;top:18px;width:554px;height:1034px;border-radius:62px;background:#fff;overflow:hidden}
.notch{position:absolute;left:207px;top:14px;width:140px;height:38px;border-radius:20px;background:#1C1917;z-index:3}
.sbar{position:absolute;left:44px;top:20px;font:700 26px/1 I;z-index:2}
.view{position:absolute;left:0;top:0;width:554px;height:1034px;background:#fff}
.vh{position:absolute;left:0;top:0;width:554px;height:150px;border-bottom:2px solid #F1ECE5;padding:78px 34px 0;font:700 32px/1 I;display:flex;align-items:center;gap:16px}
.av{width:56px;height:56px;border-radius:50%;background:#E7F3EE;color:var(--green);display:flex;align-items:center;justify-content:center;font:800 26px/1 ID;flex:none}
.bub{position:absolute;max-width:400px;padding:20px 24px;border-radius:28px;font:500 28px/1.35 I;opacity:0}
.bub.me{right:24px;background:var(--green);color:#fff;border-bottom-right-radius:8px}
.bub.them{left:24px;background:#F1EEE9;border-bottom-left-radius:8px}
.bub a{color:#D1FAE5;text-decoration:underline;font-weight:700}
.hlw{position:relative;border-radius:6px}
.ts{position:absolute;left:0;width:554px;text-align:center;font:600 22px/1 I;color:#A8A29E;opacity:0}
.gp h2{position:absolute;left:34px;top:180px;font:800 50px/1 ID;letter-spacing:-1px}
.gp .r{position:absolute;left:34px;top:248px;font:600 30px/1 I;color:#57534E}
.gp .r b{color:#E5A50A}
.gp .btns{position:absolute;left:34px;top:310px;display:flex;gap:14px}
.gp .btns span{padding:14px 22px;border-radius:30px;border:2px solid #DDD5CB;font:600 26px/1 I;color:var(--blue)}
.rv{position:absolute;left:34px;width:486px;padding:22px 0;border-top:2px solid #F1ECE5}
.rv .who{font:700 28px/1 I}.rv .st{color:#E5A50A;font-size:26px;margin-top:8px}.rv .tx{font:500 26px/1.35 I;color:#57534E;margin-top:8px}
.coupon{position:absolute;left:40px;top:800px;width:474px;padding:26px;border-radius:24px;background:#FEF3C7;border:4px dashed #E5A50A;font:800 38px/1.15 ID;color:#92400E;text-align:center;opacity:0}
.stamp{position:absolute;left:70px;top:812px;width:414px;padding:22px 0;border:8px solid var(--red);border-radius:18px;color:var(--red);font:800 70px/1 ID;letter-spacing:4px;text-align:center;opacity:0}
.res{position:absolute;left:34px;width:486px;padding:26px;border-radius:24px;border:3px solid #EEE8E1;background:#fff}
.res b{display:block;font:700 34px/1.1 I}.res small{display:block;font:600 28px/1.2 I;color:#57534E;margin-top:10px}.res small i{font-style:normal;color:#E5A50A}
.tap{position:absolute;width:110px;height:110px;border-radius:50%;background:rgba(28,25,23,.18);border:4px solid rgba(28,25,23,.35);opacity:0}
.big20{position:absolute;left:140px;top:700px;width:270px;height:270px;border-radius:50%;background:var(--red);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;font:800 120px/1 ID;opacity:0}
.big20 small{font:700 26px/1 I;margin-top:6px}
.stars{position:absolute;left:0;width:554px;top:430px;display:flex;justify-content:center;gap:12px}
.stars svg{width:84px;height:84px}
.rating{position:absolute;left:770px;top:450px;white-space:nowrap;background:#fff;border-radius:22px;padding:18px 24px;box-shadow:0 20px 40px -20px rgba(0,0,0,.3);font:700 32px/1 I;display:flex;align-items:center;gap:10px;opacity:0;z-index:2}
.rating b{color:#E5A50A}
.ctag{position:absolute;background:var(--green);color:#fff;font:700 24px/1 I;padding:8px 12px;border-radius:10px;opacity:0}
.typing{display:inline-block;width:2px;height:28px;background:currentColor;vertical-align:middle}
.cbox{position:absolute;left:24px;top:930px;width:506px;height:80px;border-radius:40px;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 10px 0 28px;font:700 36px/1 I;opacity:0}
.cbox .send{width:60px;height:60px;margin-left:auto}
.frow2{position:absolute;left:24px;width:506px;height:120px;border-radius:20px;background:#F7F5F1;display:flex;align-items:center;gap:18px;padding:0 20px;opacity:0}
.frow2 .n{width:50px;height:50px;border-radius:50%;background:var(--dark);color:#fff;font:800 26px/1 ID;display:flex;align-items:center;justify-content:center;flex:none}
.frow2 b{display:block;font:700 30px/1.1 I}.frow2 small{display:block;font:500 22px/1.3 I;color:var(--muted);margin-top:6px}
.frow2 .ok{margin-left:auto;width:46px;height:46px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;opacity:0}
'''
STAR = '<svg viewBox="0 0 24 24"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4L2.8 9.5l6.4-.8z" fill="#E7E2DA" id="SID"/></svg>'
BODY = '''<div id="world"><div class="blob" style="left:-160px;top:1200px;width:520px;height:520px"></div><div class="blob" style="left:820px;top:280px;width:380px;height:380px"></div>
<div id="phone"><div id="scr"><div class="notch"></div><div class="sbar">15:42</div>
 <!-- profile -->
 <div class="view gp" id="vProf"><div class="vh"><div class="av">G</div>Google-profil</div>
  <h2>Hansen Byg</h2><div class="r"><b>★ 4,9</b> · <span id="pN">6</span> anmeldelser · Tømrer</div>
  <div class="btns"><span>Ring</span><span>Rute</span><span>Website</span></div>
  <div class="rv" id="pr1" style="top:400px"><div class="who">Mette K.</div><div class="st">★★★★★</div><div class="tx">Hurtige og grundige. Flot arbejde.</div></div>
  <div class="rv" id="pr2" style="top:590px"><div class="who">Peter L.</div><div class="st">★★★★★</div><div class="tx">Kan varmt anbefales.</div></div>
  <div class="coupon" id="coupon">10 % RABAT<br><span style="font:600 26px/1.3 I">for en 5-stjernet anmeldelse</span></div>
  <div class="stamp" id="stamp">FORBUDT</div>
 </div>
 <!-- compare -->
 <div class="view" id="vCmp"><div class="vh"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#78716C" stroke-width="2.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/></svg><span style="font:500 30px/1 I">tømrer valby</span></div>
  <div class="res" id="cA" style="top:200px"><b>Hansen Byg</b><small><i>★ 4,9</i> · 6 anmeldelser</small></div>
  <div class="res" id="cB" style="top:380px"><b>Tømrer Jensen</b><small><i>★ 4,7</i> · 48 anmeldelser</small></div>
  <div class="tap" id="tap1" style="left:380px;top:420px"></div>
  <div class="big20" id="big20">20<small>anmeldelser</small></div>
 </div>
 <!-- chat -->
 <div class="view" id="vChat"><div class="vh"><div class="av">M</div><div>Mette<div style="font:500 22px/1 I;color:var(--muted);margin-top:6px">Kunde · nye vinduer</div></div></div>
  <div class="ts" id="ts1" style="top:180px">I dag 15:40</div>
  <div class="bub me" id="b1" style="top:220px"><svg width="352" height="190" viewBox="0 0 352 190" style="display:block;border-radius:16px;margin-bottom:12px"><rect width="352" height="190" fill="#EFE6DA"/><rect x="96" y="20" width="160" height="150" fill="#fff" stroke="#8C7B6B" stroke-width="10"/><path d="M176 20v150M96 95h160" stroke="#8C7B6B" stroke-width="10"/><rect x="104" y="28" width="64" height="60" fill="#BFD7EA"/><rect x="184" y="28" width="64" height="60" fill="#BFD7EA"/></svg>Så er de nye vinduer sat i.</div>
  <div class="bub them" id="b2" style="top:520px">Wow, det blev flot! Tusind tak.</div>
  <div class="bub me" id="b3" style="top:640px">Hej <span class="hlw" id="hName">Mette</span>! Tak for i dag med <span class="hlw" id="hJob">vinduerne</span>. Har du 30 sek. til en anmeldelse? <a>g.page/r/hansenbyg</a></div>
  <div class="tap" id="tap2" style="left:300px;top:820px"></div>
  <div class="ts" id="ts2" style="top:640px;color:var(--red);font-size:34px"><s>Om 3 uger …</s></div>
 </div>
 <!-- stars -->
 <div class="view" id="vStar"><div class="vh"><div class="av">G</div>Hansen Byg</div>
  <div style="position:absolute;left:0;width:554px;top:250px;text-align:center;font:700 38px/1.2 I">Bedøm din oplevelse</div>
  <div class="stars">''' + ''.join(STAR.replace('SID', f's{i}') for i in range(5)) + '''</div>
  <div style="position:absolute;left:40px;top:580px;width:474px;height:200px;border:3px solid #EEE8E1;border-radius:20px;padding:22px;font:500 28px/1.4 I;color:#57534E" id="sTxt"></div>
 </div>
 <!-- reply -->
 <div class="view" id="vRep"><div class="vh"><div class="av">G</div>Anmeldelser</div>
  <div class="rv" style="top:190px"><div class="who">Lars P.</div><div class="st">★★<span style="color:#E7E2DA">★★★</span></div><div class="tx">Kom en time for sent.</div></div>
  <div class="bub me" id="b4" style="top:420px;right:24px;max-width:440px;background:#F1EEE9;color:var(--ink);border:3px solid var(--green)"><div style="font:700 22px/1 I;color:var(--green);margin-bottom:10px">Svar fra ejeren</div><span id="repTx"></span></div>
 </div>
 <!-- cta -->
 <div class="view" id="vCta"><div class="vh"><div class="av" style="background:var(--dark);color:#fff">C</div>Gratis tjek af din profil</div><div id="fRows"></div>
  <div class="cbox" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:40px"></span><div class="send" id="fSend"></div></div>
 </div>
</div></div>
<div class="rating" id="rating"><b>★ 4,9</b>&nbsp;·&nbsp;<span id="rN">6</span></div>
<div class="ctag" id="tName">navn</div><div class="ctag" id="tJob">opgave</div>
</div>
'''
CONTENT = '''/* ================= scene content ================= */
label('del','red','Kan blive fjernet'); label('us','green','Kilde: amerikansk undersøgelse'); label('link','green','Direkte link'); label('calm','green','Kort, roligt, løsning');
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
const FROWS=[['Kategori og ydelser','Passer profilen?'],['Anmeldelser','Hvor mange, og svarer du?'],['Billeder og tider','Ser profilen levende ud?']];
$('fRows').innerHTML=FROWS.map((r,i)=>`<div class="frow2" id="fR${i}" style="top:${190+i*140}px"><div class="n">${i+1}</div><div><b>${r[0]}</b><small>${r[1]}</small></div><div class="ok" id="fK${i}">${ICON.V26}</div></div>`).join('');
const VIEWS=[['vProf',0,S('s0')],['vCmp',S('s0'),S('s1')],['vChat',S('s1'),W('s2','stjernerne')-.2],['vStar',W('s2','stjernerne')-.2,S('s3')],['vChat',S('s3'),S('s4')],['vRep',S('s4'),S('cta')],['vCta',S('cta'),1e9]];
function views(t){const vis={};VIEWS.forEach(([id,a,b])=>{const pin=a===0?1:eio(seg(t,a-.45,a)),pout=eio(seg(t,b-.45,b));const v=t>=a-.45&&t<b?pin:0;
  if(t>=a-.45&&t<b){vis[id]={p:pin,o:pout}}});
  ['vProf','vCmp','vChat','vStar','vRep','vCta'].forEach(id=>{const v=vis[id],el=$(id);if(!v){el.style.opacity=0;el.style.transform='translateX(0)';return}
    el.style.opacity=1;el.style.transform=`translateX(${(1-v.p)*554-v.o*554*.3}px)`;el.style.zIndex=Math.round(v.p*10)})}
const REP='Hej Lars. Det er vi kede af. Vi ringer i morgen og finder en løsning. / Hansen Byg';
const REV='Hurtige, flinke og et flot resultat. Kan varmt anbefales.';
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; Object.values(LBL).forEach(d=>d.style.opacity=0);
  header(t); caption(t);
  const ph=$('phone'),pp=eo(seg(t,0,.6)); ph.style.opacity=pp; ph.style.transform=`translateY(${(1-pp)*80}px) rotate(${(1-pp)*-4}deg)`;
  views(t);
  /* hook: coupon, stamp, removed */
  const cu=$('coupon'),cp=seg(t,W('hook','rabat')-.1,W('hook','rabat')+.25); cu.style.opacity=clamp(cp*2); cu.style.transform=`scale(${lerp(.6,1,back(cp))}) rotate(-3deg)`;
  const stp=$('stamp'),sp=seg(t,W('hook','forbyder'),W('hook','forbyder')+.25); stp.style.opacity=sp; stp.style.transform=`scale(${lerp(2.2,1,eo(sp))}) rotate(-8deg)`; cu.style.opacity=clamp(cp*2)*(1-.6*sp); stp.style.background=`rgba(255,255,255,${.85*sp})`;
  const rm=seg(t,W('hook','fjernet')-.1,W('hook','fjernet')+.4); ['pr1','pr2'].forEach((id,i)=>{$(id).style.opacity=1-rm*.85;$(id).style.filter=`blur(${rm*3}px)`});
  showLabel('del',330,990,W('hook','fjernet'),S('s0')-.4,()=>{const r=$('pr2').getBoundingClientRect();return{x:r.right-30,y:r.top+30}});
  /* s0 compare */
  ['cA','cB'].forEach((id,i)=>{const p=eo(seg(t,S('s0')+.1+i*.2,S('s0')+.45+i*.2));$(id).style.opacity=p;$(id).style.transform=`translateY(${(1-p)*30}px)`});
  const tp=seg(t,W('s0','fravælger')-.1,W('s0','fravælger')+.5); $('tap1').style.opacity=Math.sin(tp*Math.PI); $('tap1').style.transform=`scale(${lerp(.5,1.1,tp)})`;
  $('cB').style.borderColor=t>W('s0','fravælger')+.2?'var(--green)':'#EEE8E1'; $('cA').style.opacity=+$('cA').style.opacity*(t>W('s0','fravælger')+.2?.5:1);
  const b2=$('big20'),bp=seg(t,W('s0','20')-.1,W('s0','20')+.3); b2.style.opacity=clamp(bp*2); b2.style.transform=`scale(${lerp(.5,1,back(bp))})`;
  showLabel('us',330,1300,W('s0','amerikansk'),S('s1')-.4,null);
  /* rating chip counts up from s1 */
  const rc=$('rating'),rp=eo(seg(t,S('s1'),S('s1')+.4))*(1-seg(t,S('cta')-.4,S('cta'))); rc.style.opacity=rp; rc.style.transform=`translateX(${(1-rp)*40}px)`;
  const n=Math.round(6+3*eio(seg(t,W('s1','glad'),W('s1','glad')+.6))+6*eio(seg(t,W('s2','stjernerne'),W('s2','stjernerne')+1))+5*eio(seg(t,W('s3','opgaven'),W('s3','opgaven')+.6))+5*eio(seg(t,W('s4','løsning'),W('s4','løsning')+.6)));
  $('rN').textContent=n; $('pN').textContent=6;
  /* s1 chat */
  $('ts1').style.opacity=seg(t,S('s1')+.1,S('s1')+.4);
  [['b1',S('s1')+.2],['b2',W('s1','glad')]].forEach(([id,a])=>{const el=$(id),p=seg(t,a,a+.3);el.style.opacity=p;el.style.transform=`translateY(${(1-eo(p))*20}px) scale(${lerp(.9,1,back(p))})`});
  const t2=$('ts2'),tsp=seg(t,W('s1','efter')-.1,W('s1','efter')+.3)*(1-seg(t,S('s2')-.4,S('s2'))); t2.style.opacity=tsp;
  /* s2 link message */
  const b3=$('b3'),b3p=seg(t,W('s2','direkte')-.1,W('s2','direkte')+.3); b3.style.opacity=b3p; b3.style.transform=`translateY(${(1-eo(b3p))*20}px)`;
  const up2=eo(seg(t,W('s2','direkte')-.1,W('s2','direkte')+.3));
  $('b1').style.opacity=+$('b1').style.opacity*(1-up2); $('b1').style.transform+=` translateY(${-up2*120}px)`;
  $('b2').style.transform+=` translateY(${-up2*320}px)`;
  b3.style.top=lerp(640,340,up2)+'px';
  const tp2=seg(t,W('s2','stjernerne')-.6,W('s2','stjernerne')-.15); $('tap2').style.opacity=Math.sin(tp2*Math.PI); $('tap2').style.transform=`scale(${lerp(.5,1.1,tp2)})`; $('tap2').style.top=(b3.offsetTop+b3.offsetHeight-60)+'px';
  showLabel('link',90,1330,W('s2','~anmeldelser')-.1,W('s2','stjernerne')-.3,()=>{const a=b3.querySelector('a').getBoundingClientRect();return{x:a.left+40,y:a.bottom+6}});
  /* stars */
  for(let i=0;i<5;i++){const a=W('s2','stjernerne')+.1+i*.14,p=seg(t,a,a+.2);const el=$('s'+i);el.setAttribute('fill',p>0?'#E5A50A':'#E7E2DA');el.parentNode.style.transform=`scale(${1+.25*Math.sin(p*Math.PI)})`}
  $('sTxt').textContent=typed(REV,seg(t,W('s2','stjernerne')+.9,W('s2','stjernerne')+2.6));
  /* s3 highlights on the link message */
  [['hName','tName','navn'],['hJob','tJob','opgaven']].forEach(([h,tg,w])=>{const p=seg(t,W('s3',w)-.1,W('s3',w)+.2)*(1-seg(t,S('s4')-.5,S('s4')-.1));
    const he=$(h);he.style.background=p>0?`rgba(209,250,229,${.9*p})`:'transparent';he.style.color=p>.5?'var(--dark)':'';
    const r=he.getBoundingClientRect(),te=$(tg);te.style.opacity=p;te.style.left=(r.left+r.width/2-40)+'px';te.style.top=(r.bottom+10)+'px';te.style.transform=`scale(${lerp(.6,1,back(p))})`});
  /* s4 reply */
  const b4=$('b4'),b4p=seg(t,W('s4','dårlige')-.2,W('s4','dårlige')+.2); b4.style.opacity=b4p; b4.style.transform=`translateY(${(1-eo(b4p))*20}px)`;
  $('repTx').textContent=typed(REP,seg(t,W('s4','dårlige'),W('s4','løsning')+.4));
  showLabel('calm',360,1300,W('s4','løsning'),S('cta')-.4,()=>{const r=b4.getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom+6}});
  /* cta */
  const tre=W('cta','tre'),sk=W('cta','skriv'),tj=WE('cta','tjek');
  FROWS.forEach((r,i)=>{const el=$('fR'+i),p=eo(seg(t,S('cta')+.2+i*.25,S('cta')+.55+i*.25));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*24}px)`;pop($('fK'+i),tre+i*.25)});
  const cm=$('fComment'),cp3=eo(seg(t,sk-.3,sk)); cm.style.opacity=cp3;
  $('fTxt').textContent=typed('TJEK',seg(t,sk+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent=t>tj+.35; $('fSend').style.background=sent?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent?ICON.V26:ICON.arrow.replace(/40/g,'30');
''' + tail
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/google-anmeldelser.html', 'w').write(html)
print('ok', len(html))
