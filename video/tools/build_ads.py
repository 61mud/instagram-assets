import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Er din side <em>klar</em> til besøg?</div><div class="e s">Vi kigger gratis på din hjemmeside og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)
CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:linear-gradient(180deg,#FAFAF8 0%,#F3EFE7 100%)}
#world *{font-variant-numeric:lining-nums}
#drift{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 900px}
.lane{position:absolute;top:440px;width:470px;height:800px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(6,78,59,.4);opacity:0;padding:28px 26px}
.lane h3{display:flex;align-items:center;gap:14px;font:700 40px/1 PF}
.lane .ic{width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none}
.lane .tag{position:absolute;right:22px;top:36px;font:600 20px/1 I;color:#A8A29E;border:2px solid #EEE8E1;border-radius:8px;padding:6px 8px}
.lane svg.ch{position:absolute;left:26px;top:130px}
.lane .mo{position:absolute;left:26px;top:548px;width:418px;text-align:center;font:600 28px/1 I;color:var(--muted)}
.lane .q{position:absolute;left:0;width:470px;top:280px;text-align:center;font:800 140px/1 ID;color:#E7E2DA}
.lane .ex{position:absolute;left:26px;width:418px;top:590px;height:190px;display:flex;align-items:center;justify-content:center;flex-direction:column;gap:12px}
.money{display:flex;flex-direction:column;align-items:center;gap:14px}
.money .stack{display:flex;gap:6px;height:44px}
.money .lbl2{font:700 30px/1.2 I;color:var(--ink);text-align:center}
.money small{display:block;font:600 24px/1.2 I;color:var(--muted);text-align:center;margin-top:8px}
#site{position:absolute;left:190px;top:640px;width:700px;height:520px;border-radius:30px;background:#fff;border:4px solid #E7E2DA;box-shadow:0 30px 60px -34px rgba(0,0,0,.35);opacity:0;overflow:visible}
#site .bar{height:56px;background:#F3EEE8;border-radius:26px 26px 0 0;display:flex;align-items:center;gap:10px;padding:0 22px}
#site .bar i{width:14px;height:14px;border-radius:50%;background:#D6CEC4}
#site .ln{height:22px;border-radius:11px;background:#EEE8E1;margin:26px 40px 0}
.hole{position:absolute;bottom:-14px;width:46px;height:28px;border-radius:50%;background:#1C1917}
.coin{position:absolute;width:56px;height:56px;border-radius:50%;background:#F4D27A;border:6px solid #E2B850;display:flex;align-items:center;justify-content:center;font:800 22px/1 ID;color:#8A6A12;opacity:0}
#stat{position:absolute;left:190px;top:1200px;width:700px;display:flex;justify-content:space-between;opacity:0}
#stat div{width:330px;height:150px;border-radius:24px;background:#fff;box-shadow:0 20px 40px -26px rgba(0,0,0,.3);display:flex;flex-direction:column;align-items:center;justify-content:center;font:600 28px/1 I;color:var(--muted)}
#stat b{font:800 64px/1 ID;color:var(--ink);margin-bottom:8px}
.blk{position:absolute;left:50%;height:170px;border-radius:26px;display:flex;align-items:center;gap:22px;padding:0 34px;color:#fff;opacity:0;box-shadow:0 26px 50px -30px rgba(0,0,0,.45)}
.blk .n{width:72px;height:72px;border-radius:50%;background:rgba(255,255,255,.2);font:800 36px/1 ID;display:flex;align-items:center;justify-content:center;flex:none}
.blk b{display:block;font:700 42px/1.1 I}.blk small{display:block;font:500 28px/1.25 I;opacity:.85;margin-top:6px}
.ghostb{position:absolute;left:50%;height:170px;border-radius:26px;border:5px dashed #CFC6B8;opacity:0}
.comment6{position:absolute;left:90px;top:1300px;width:900px;height:120px;border-radius:60px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0;box-shadow:0 20px 40px -26px rgba(0,0,0,.3)}
'''
COIN = '<svg width="40" height="40" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="#F4D27A" stroke="#E2B850" stroke-width="2"/><text x="12" y="16" text-anchor="middle" font-family="ID" font-weight="800" font-size="10" fill="#8A6A12">kr</text></svg>'
SPROUT = '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#047857" stroke-width="2.4" stroke-linecap="round"><path d="M12 21V11"/><path d="M12 13c0-4-3-6-7-6 0 4 3 6 7 6zM12 11c0-4 3-6 7-6 0 4-3 6-7 6z" fill="#A7F3D0"/></svg>'
TREE = '<svg id="tree" width="200" height="220" viewBox="0 0 100 110"><rect x="45" y="60" width="10" height="45" rx="3" fill="#8B5E3C"/><circle cx="50" cy="45" r="32" fill="#10B981"/><circle cx="32" cy="55" r="18" fill="#047857"/><circle cx="68" cy="55" r="18" fill="#047857"/><rect x="20" y="104" width="60" height="6" rx="3" fill="#D6CEC4"/></svg>'
def chart(cid):
    return f'''<svg class="ch" width="418" height="400" viewBox="0 0 418 400"><path d="M10 380 H 410 M10 380 V 10" stroke="#E7E2DA" stroke-width="4" fill="none"/><path id="{cid}A" d="" fill="rgba(16,185,129,.12)"/><path id="{cid}" d="" stroke="#047857" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle id="{cid}D" r="10" fill="#047857" stroke="#fff" stroke-width="4" cx="-20" cy="-20"/></svg>'''
BODY = '''<div id="world"><div id="drift">
<div class="lane" id="lA" style="left:60px"><h3><span class="ic" style="background:#FEF3C7">''' + COIN + '''</span>Google Ads</h3><div class="tag">Illustration</div><div class="q" id="qA">?</div>''' + chart('cA') + '''<div class="mo" id="moA">Måned 1</div><div class="ex"><div class="money" id="mA"><div class="stack" id="stk"></div><div class="lbl2" id="mAl">Du betaler for hvert klik</div></div></div></div>
<div class="lane" id="lB" style="left:550px"><h3><span class="ic" style="background:#ECFDF5">''' + SPROUT + '''</span>SEO</h3><div class="tag">Illustration</div><div class="q" id="qB">?</div>''' + chart('cB') + '''<div class="mo" id="moB">Måned 1</div><div class="ex" id="exB">''' + TREE + '''</div></div>
<div id="site"><div class="bar"><i></i><i></i><i></i></div><div class="ln" style="width:60%"></div><div class="ln" style="width:80%"></div><div class="ln" style="width:45%"></div><div class="ln" style="width:70%;height:60px;border-radius:14px;background:#F7F3EE"></div>
<div class="hole" style="left:140px"></div><div class="hole" style="left:330px"></div><div class="hole" style="left:520px"></div></div>
<div id="coins"></div>
<div id="stat"><div><b id="clk">0</b>betalte klik</div><div><b style="color:var(--red)">0</b>opkald</div></div>
<div class="ghostb" id="g0" style="top:1060px;width:940px;margin-left:-470px"></div><div class="ghostb" id="g1" style="top:870px;width:800px;margin-left:-400px"></div><div class="ghostb" id="g2" style="top:680px;width:660px;margin-left:-330px"></div>
<div class="blk" id="b0" style="top:1060px;width:940px;margin-left:-470px;background:var(--dark)"><div class="n">1</div><div><b>Hjemmeside + Google-profil</b><small>Fundamentet. Profilen er gratis.</small></div></div>
<div class="blk" id="b1" style="top:870px;width:800px;margin-left:-400px;background:var(--green)"><div class="n">2</div><div><b>SEO</b><small>Bygger op og bliver stående</small></div></div>
<div class="blk" id="b2" style="top:680px;width:660px;margin-left:-330px;background:#10B981"><div class="n">3</div><div><b>Annoncer</b><small>Når du har brug for kunder nu</small></div></div>
<div class="comment6" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
</div></div>
'''
CONTENT = '''/* ================= scene content ================= */
label('day1','green','Øverst fra dag 1'); label('stop','red','Betaling stoppet'); label('stay','green','Bliver stående'); label('leak','red','Betalte klik, ingen opkald');
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
const X=m=>10+m/12*400, Y=v=>380-v*350;
const adsV=m=>m<0.6?m/0.6*0.78:(m<7?0.78+0.03*Math.sin(m*3):(m<7.6?0.78*(1-(m-7)/0.6):0));
const seoV=m=>0.9*Math.pow(m/12,2.1);
function draw(id,f,pm){let d='',a='';const n=Math.max(2,Math.round(pm*12));for(let i=0;i<=n;i++){const m=pm*i/n;const x=X(m),y=Y(f(m));d+=(i?'L':'M')+x.toFixed(1)+' '+y.toFixed(1)+' '}
  a=d+`L${X(pm).toFixed(1)} 380 L10 380 Z`;$(id).setAttribute('d',pm>0?d:'');$(id+'A').setAttribute('d',pm>0?a:'');const dot=$(id+'D');dot.setAttribute('cx',pm>0?X(pm):-20);dot.setAttribute('cy',pm>0?Y(f(pm)):-20)}
let COINS=[];for(let i=0;i<14;i++)COINS.push({x:240+((i*137)%560),d:i*.18});
$('coins').innerHTML=COINS.map((c,i)=>`<div class="coin" id="co${i}">kr</div>`).join('');
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; Object.values(LBL).forEach(d=>d.style.opacity=0);
  header(t); caption(t);
  $('drift').style.transform=`scale(${1+.01*Math.sin(t*.35)}) translateY(${Math.sin(t*.5)*4}px)`;
  const h=S('hook'),s1=S('s1'),s2=S('s2'),s3=S('s3'),s4=S('s4'),c=S('cta');
  /* lanes */
  const lOut=eio(seg(t,s3-.35,s3+.1));
  [['lA',h+.3],['lB',h+.5]].forEach(([id,a])=>{const el=$(id),p=eo(seg(t,a,a+.5));el.style.opacity=p*(1-lOut);el.style.transform=`translateY(${(1-p)*60+lOut*-40}px)`});
  $('lA').style.boxShadow=t>s1-.3&&t<s2-.3?'0 0 0 6px rgba(16,185,129,.35),0 30px 60px -34px rgba(6,78,59,.4)':'';
  $('lB').style.boxShadow=t>s2-.3&&t<s3-.3?'0 0 0 6px rgba(16,185,129,.35),0 30px 60px -34px rgba(6,78,59,.4)':'';
  const v=W('s1','væk'); let pmA=0; if(t>s1+.2){pmA=t<v?lerp(0,7,seg(t,s1+.2,v)):lerp(7,12,seg(t,v,v+1.2))}
  draw('cA',adsV,pmA); $('qA').style.opacity=pmA>0?0:1; $('moA').textContent='Måned '+Math.max(1,Math.ceil(pmA));
  const nC=Math.min(7,Math.ceil(Math.min(pmA,7))); $('stk').innerHTML=Array.from({length:nC},()=>`''' + COIN.replace('40','44') + '''`).join('');
  const stopped=pmA>7.2; $('mAl').textContent=stopped?'Ingen betaling = ingen besøg':'Du betaler for hvert klik'; $('mAl').style.color=stopped?'var(--red)':'var(--ink)'; $('stk').style.opacity=stopped?.35:1;
  $('mA').style.opacity=seg(t,W('s1','klikker')-.2,W('s1','klikker'));
  const pmB=12*eio(seg(t,s2+.1,W('s2','stående')-.2)); draw('cB',seoV,pmB); $('qB').style.opacity=pmB>0?0:1; $('moB').textContent='Måned '+Math.max(1,Math.ceil(pmB));
  const tr=$('tree'),tp=seg(t,s2+.1,W('s2','stående')-.2); tr.style.opacity=tp>0?1:0; tr.style.transform=`scale(${lerp(.15,1,eo(tp))})`; tr.style.transformOrigin='50% 100%';
  showLabel('day1',90,1270,W('s1','morgen'),v-.1,()=>{const r=$('cAD').getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom+4}});
  showLabel('stop',90,1270,v+.3,s2-.3,()=>{const r=$('cAD').getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom+4}});
  showLabel('stay',620,1270,W('s2','stående'),s3-.4,()=>{const r=$('cBD').getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom+4}});
  /* s3 leaky site */
  const st=$('site'),sp=eo(seg(t,s3+.1,s3+.6))*(1-seg(t,s4-.5,s4-.1)); st.style.opacity=sp; st.style.transform=`translateY(${(1-sp)*50}px)`;
  let clicks=0; COINS.forEach((co,i)=>{const el=$('co'+i);const a=s3+.6+co.d;const p=(t-a)/1.4;if(p<0||sp<.05){el.style.opacity=0;return}const pp=clamp(p);clicks++;
    const y=lerp(470,1240,pp);el.style.left=co.x+'px';el.style.top=y+'px';el.style.opacity=(pp<1?1:0)*sp;el.style.transform=`rotate(${pp*360}deg)`});
  $('clk').textContent=Math.min(14,clicks); const stp=$('stat'),stv=eo(seg(t,s3+.6,s3+1))*(1-seg(t,s4-.5,s4-.1)); stp.style.opacity=stv;
  showLabel('leak',560,560,W('s3','ringer'),s4-.4,()=>{const r=st.getBoundingClientRect();return{x:r.right-40,y:r.top+20}});
  /* s4 blocks */
  const fadeB=seg(t,c-.4,c)*.75;
  [['b0','gratis'],['b1','seo'],['b2','annoncer']].forEach(([id,w])=>{const a=W('s4',w),el=$(id),p=seg(t,a-.3,a+.15);el.style.opacity=clamp(p*2)*(1-fadeB);el.style.transform=`translateY(${-(1-back(p))*120}px)`});
  ['g0','g1','g2'].forEach((id,i)=>{const p=eo(seg(t,s4-.2+i*.12,s4+.2+i*.12))*(1-seg(t,c-.4,c));$(id).style.opacity=p})
  /* cta */
  const sk=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,sk-.3,sk)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,sk+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent=t>tj+.35; $('fSend').style.background=sent?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent?ICON.V:ICON.arrow;
''' + tail
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/ads-eller-seo.html', 'w').write(html)
print('ok', len(html))
