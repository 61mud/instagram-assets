"""Scene 'ingen-ringer': dashboard (besøg tæller, telefonen er tavs) over en eksempelside, hvor en besøgende leder efter pris, person og bevis."""
import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
from cta import CTA_HTML, CTA_CSS, CTA_SETUP, CTA_RENDER
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Svarer <em>din</em> side på de tre spørgsmål?</div><div class="e s">Vi kigger gratis på din hjemmeside og Google-profil og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)

CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(1200px 900px at 50% 45%,#FFFFFF,#F1EEE8)}
#world *{font-variant-numeric:lining-nums}
#drift{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 900px}
.tile{position:absolute;top:390px;width:465px;height:150px;border-radius:28px;background:#fff;box-shadow:0 24px 50px -32px rgba(0,0,0,.4);padding:22px 30px;opacity:0;overflow:hidden}
.tile .lb{font:700 23px/1 I;letter-spacing:2px;color:var(--muted)}
.tile .num{margin-top:16px;font:800 72px/1 ID;letter-spacing:-1px;display:flex;align-items:center;gap:18px}
#tV{left:60px}#tC{left:555px}
#tV .num{color:var(--ink)}
.spark{position:absolute;right:26px;bottom:26px}
.ph{width:76px;height:76px;border-radius:50%;background:#E7E2DA;display:flex;align-items:center;justify-content:center;flex:none;position:absolute;right:30px;top:37px}
.ring{position:absolute;right:30px;top:37px;width:76px;height:76px;border-radius:50%;border:5px solid var(--green);opacity:0}
.ctx{font:600 28px/1 I;color:var(--muted)}
#page{position:absolute;left:60px;top:580px;width:960px;height:800px;border-radius:30px;background:#fff;border:3px solid var(--line);box-shadow:0 34px 70px -40px rgba(60,40,20,.45);overflow:hidden;opacity:0}
#page .bar{height:70px;background:#F7F5F1;border-bottom:2px solid #EEE8E1;display:flex;align-items:center;gap:12px;padding:0 26px}
#page .bar i{width:16px;height:16px;border-radius:50%;background:#DDD5CB}
#page .bar .u{margin-left:14px;flex:1;height:44px;border-radius:22px;background:#fff;border:2px solid #E7E2DA;display:flex;align-items:center;padding:0 20px;font:600 24px/1 I;color:#57534E}
#page .bar .fx{padding:8px 14px;border-radius:10px;background:#FEF3C7;color:#92400E;font:700 20px/1 I;letter-spacing:1px}
.hero{position:absolute;left:30px;right:30px;top:96px;height:150px;border-radius:22px;background:linear-gradient(120deg,#064E3B,#047857);color:#fff;padding:26px 32px}
.hero h3{font:700 54px/1 PF}
.hero p{margin-top:14px;font:500 28px/1 I;color:#D1FAE5}
.slot{position:absolute;left:30px;right:30px;height:160px;border-radius:22px;background:#F7F5F1;border:4px solid transparent;overflow:hidden}
.slot .sk{position:absolute;left:28px;top:40px;right:28px}
.slot .sk i{display:block;height:16px;border-radius:8px;background:#E7E2DA;margin-bottom:18px}
.slot .st{position:absolute;inset:0;display:flex;align-items:center;gap:24px;padding:0 28px;opacity:0}
.slot .cap{position:absolute;left:28px;top:16px;font:800 20px/1 I;letter-spacing:2px;opacity:0}
.slot.bad{border-color:var(--red);border-style:dashed;background:#FEF2F2}
.slot.good{border-color:var(--green);border-style:solid;background:#ECFDF5}
.qm{width:84px;height:84px;border-radius:50%;border:5px solid var(--red);color:var(--red);font:800 52px/1 ID;display:flex;align-items:center;justify-content:center;flex:none}
.bt{font:700 40px/1.1 I}.bs{font:600 26px/1.25 I;color:#57534E;margin-top:8px}
.room{width:150px;height:110px;border-radius:14px;background:linear-gradient(180deg,#E7E5E4,#D6D3D1);position:relative;flex:none;overflow:hidden}
.room:before{content:"";position:absolute;left:24px;right:24px;bottom:18px;height:34px;border-radius:10px;background:#A8A29E}
.room:after{content:"";position:absolute;left:52px;top:18px;width:46px;height:30px;border-radius:4px;background:#F5F5F4}
.av{width:104px;height:104px;border-radius:50%;background:#FDE68A;position:relative;flex:none;overflow:hidden;border:4px solid #fff;box-shadow:0 6px 14px -6px rgba(0,0,0,.3)}
.av .hd{position:absolute;left:30px;top:18px;width:44px;height:48px;border-radius:50%;background:#C08457}
.av .bd{position:absolute;left:14px;top:66px;width:76px;height:60px;border-radius:38px 38px 0 0;background:#1D4ED8}
.av .cp{position:absolute;left:26px;top:12px;width:52px;height:20px;border-radius:26px 26px 4px 4px;background:#D97706}
.job{width:110px;height:104px;border-radius:14px;flex:none;position:relative;overflow:hidden;background:#D6CFC4}
.job b{position:absolute;left:0;right:0;bottom:0;height:40px;background:repeating-linear-gradient(90deg,#B45309 0 18px,#92400E 18px 22px)}
.job i{position:absolute;left:18px;top:16px;width:40px;height:48px;border:5px solid #fff;border-radius:4px}
.stars{color:#E5A50A;font:800 40px/1 ID;letter-spacing:2px}
.glink{font:700 26px/1 I;color:var(--blue);margin-top:10px}
#cur{position:absolute;left:0;top:0;width:60px;height:60px;opacity:0;z-index:5}
#bub{position:absolute;left:0;top:0;padding:26px 36px;border-radius:40px;background:#fff;border:4px solid var(--ink);font:700 50px/1.05 PF;white-space:nowrap;opacity:0;z-index:6;box-shadow:0 20px 40px -22px rgba(0,0,0,.4)}
#bub .d1,#bub .d2{position:absolute;border-radius:50%;background:#fff;border:4px solid var(--ink)}
#bub .d1{width:30px;height:30px;right:60px;bottom:-40px}#bub .d2{width:18px;height:18px;right:40px;bottom:-66px}
#gone{position:absolute;padding:14px 22px;border-radius:16px;background:var(--red);color:#fff;font:700 32px/1 I;white-space:nowrap;opacity:0;z-index:6;display:flex;align-items:center;gap:10px}
#src{position:absolute;left:60px;top:1396px;width:960px;text-align:center;font:600 24px/1.2 I;color:var(--muted);opacity:0}
'''
XI = '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
PH = lambda c: f'<svg width="40" height="40" viewBox="0 0 24 24" fill="{c}"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/></svg>'
CUR = '<svg width="60" height="60" viewBox="0 0 24 24"><path d="M5 3l14 8-6 1.6L9.6 19z" fill="#1C1917" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/></svg>'
SPARK = '<svg class="spark" width="150" height="56" viewBox="0 0 150 56" fill="none"><path id="spk" d="M4 50 L28 42 L52 46 L76 30 L100 34 L124 18 L146 8" stroke="#047857" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="200" stroke-dashoffset="200"/></svg>'

def slot(i, top, cap, bad, good):
    return (f'<div class="slot" id="sl{i}" style="top:{top}px"><div class="sk" id="sk{i}"><i style="width:70%"></i><i style="width:45%"></i><i style="width:58%"></i></div>'
            f'<div class="cap" id="cp{i}">{cap}</div><div class="st" id="bd{i}">{bad}</div><div class="st" id="gd{i}">{good}</div></div>')

S1 = slot(0, 266, 'PRIS',
          '<div class="qm">?</div><div><div class="bt" style="color:#991B1B">Ring for pris</div><div class="bs">Ingen pris, intet prisniveau</div></div>',
          '<div class="qm" style="border-color:var(--green);color:var(--green);font-size:40px">kr.</div><div><div class="bt">Timepris fra 450 kr.</div><div class="bs">Fast pris på tilbud · eksempel</div></div>')
S2 = slot(1, 444, 'PERSON',
          '<div class="room"></div><div><div class="bt" style="color:#991B1B">Vi er et erfarent team</div><div class="bs">Standardbillede af et færdigt rum</div></div>',
          '<div class="av"><div class="cp"></div><div class="hd"></div><div class="bd"></div></div><div><div class="bt">Mads Hansen, tømrer</div><div class="bs">Billeder fra egne opgaver</div></div><div style="margin-left:auto;display:flex;gap:12px"><div class="job"><i></i><b></b></div></div>')
S3 = slot(2, 622, 'BEVIS',
          '<div class="qm" style="font-size:60px">”</div><div><div class="bt" style="color:#991B1B;font-style:italic">“Super service!” – K.</div><div class="bs">Udtalelse, firmaet selv har valgt</div></div>',
          '<div style="width:84px;height:84px;border-radius:50%;background:#fff;border:3px solid #E7E2DA;display:flex;align-items:center;justify-content:center;font:800 48px/1 ID;color:#1D4ED8;flex:none">G</div><div><div><span class="stars">★★★★★</span> <span class="bt" style="font-size:36px">4,9 på Google</span></div><div class="glink">Se alle anmeldelser på Google →</div></div>')

BODY = '''<div id="world"><div id="drift">
<div class="tile" id="tV"><div class="lb">BESØG I DAG</div><div class="num"><span id="vN">0</span></div>''' + SPARK + '''</div>
<div class="tile" id="tC"><div class="lb">OPKALD I DAG</div><div class="num"><span id="cN">0</span><span class="ctx" id="cTx">tavs</span></div><div class="ph" id="cPh">''' + PH('#A8A29E') + '''</div><div class="ring" id="cR1"></div><div class="ring" id="cR2"></div></div>
<div id="page"><div class="bar"><i></i><i></i><i></i><div class="u">hansenbyg.dk</div><div class="fx">FIKTIVT EKSEMPEL</div></div>
<div class="hero"><h3>Tømrer i Valby</h3><p>Hansen Byg · tag, vinduer og køkken</p></div>
''' + S1 + S2 + S3 + '''</div>
<div id="src">Kilde: Nielsen Norman Group, „Trustworthiness in Web Design“ (2016)</div>
<div id="cur">''' + CUR + '''</div>
<div id="bub"><span id="bubT"></span><i class="d1"></i><i class="d2"></i></div>
<div id="gone">''' + XI + '''Klikket væk</div>
</div></div>
''' + '<div style="position:absolute;left:60px;top:395px;width:960px;height:960px">' + CTA_HTML + '</div>\n'

CONTENT = '''/* ================= scene content ================= */
''' + CTA_SETUP + '''
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
const PAGE_Y=580, SLOT_Y=[266,444,622];
const Q=[['b1','Hvad koster det?','fravalgt','åben'],['b2','Hvem kommer ud til mig?','fyld','fyld'],['b3','Siger andre, de er gode?','udtalelser','side']];
const FIX=[['f1','prisniveau'],['f2','rigtigt'],['f3','~google']];
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; Object.values(LBL).forEach(d=>d.style.opacity=0);
  header(t); caption(t);
  const h=S('hook'), c=S('cta'), sm=S('sum');
  $('drift').style.transform=`scale(${1+.008*Math.sin(t*.4)}) translateY(${Math.sin(t*.5)*4}px)`;
  const wo=1-eio(seg(t,c-.7,c-.2)); $('world').style.opacity=wo;
  /* tiles */
  [['tV',h+.05],['tC',h+.25]].forEach(([id,a])=>{const el=$(id),p=eo(seg(t,a,a+.45));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*-30}px)`});
  const v=Math.round(38*eo(seg(t,h+.3,h+3.2)))+Math.floor(Math.max(0,t-(h+3.2))/2.6);
  $('vN').textContent=v; $('spk').style.strokeDashoffset=200*(1-eo(seg(t,h+.3,h+3.2)));
  /* phone: silent, rings at the end */
  const rg=W('sum','~svarer'), ringing=t>rg-.1;
  const silentPulse=t<rg&&t>W('hook','ikke')&&t<S('b1') ? Math.sin(seg(t,W('hook','ikke'),W('hook','ikke')+.6)*Math.PI) : 0;
  $('tC').style.transform+=` translateX(${silentPulse*-6*Math.sin(t*40)}px)`;
  $('cPh').style.background=ringing?'var(--green)':'#E7E2DA'; $('cPh').innerHTML=ringing?`''' + PH('#fff') + '''`:`''' + PH('#A8A29E') + '''`;
  $('cPh').style.transform=ringing?`rotate(${Math.sin(t*28)*12*(Math.floor(t*1.6)%2===0?1:0)}deg)`:'none';
  $('cN').textContent=ringing?'1':'0'; $('cN').style.color=ringing?'var(--green)':'#A8A29E';
  $('cTx').textContent=ringing?'ringer nu':'tavs'; $('cTx').style.color=ringing?'var(--green)':'var(--muted)';
  ['cR1','cR2'].forEach((id,i)=>{const ph=ringing?((t-rg+i*.5)%1):0;const el=$(id);el.style.opacity=ringing?(1-ph)*.8:0;el.style.transform=`scale(${1+ph*.9})`});
  $('tC').style.borderColor='transparent'; $('tC').style.boxShadow=ringing?'0 0 0 5px rgba(4,120,87,.35),0 24px 50px -32px rgba(0,0,0,.4)':'';
  /* page */
  const pg=$('page'),pp=eo(seg(t,h+.6,h+1.2)); pg.style.opacity=pp; pg.style.transform=`translateY(${(1-pp)*50}px)`;
  /* slots */
  for(let i=0;i<3;i++){
    const [bk,,rev]=Q[i], [fk,fw]=FIX[i];
    const tb=W(bk,rev)-.15, tf=W(fk,fw)-.2;
    const el=$('sl'+i), isBad=t>=tb&&t<tf, isGood=t>=tf;
    el.className='slot'+(isBad?' bad':isGood?' good':'');
    $('sk'+i).style.opacity=t<tb?1:0;
    const bp=eo(seg(t,tb,tb+.35)), gp=eo(seg(t,tf,tf+.35));
    $('bd'+i).style.opacity=isBad?bp:0; $('bd'+i).style.transform=`translateX(${(1-bp)*30}px)`;
    $('gd'+i).style.opacity=isGood?gp:0; $('gd'+i).style.transform=`scale(${lerp(.9,1,back(gp))})`;
    $('cp'+i).style.opacity=0;
    const hot=t>=S(bk)-.1&&t<tf;
    el.style.boxShadow=hot&&!isBad?'0 0 0 6px rgba(28,25,23,.12)':'none';
    /* summary highlight */
    const sw=['pris','person','bevis'][i], sa=W('sum',sw);
    const sp=Math.sin(seg(t,sa-.1,sa+.5)*Math.PI); el.style.transform=`scale(${1+sp*.04})`;
  }
  /* visitor: cursor + thought bubble per question */
  let cx=-100,cy=-100,co=0,bo=0,bt='',bx=0,by=0,go=0,gx=0,gy=0;
  for(let i=0;i<3;i++){
    const [bk,q,rev,ex]=Q[i]; const a=S(bk), fk=FIX[i][0];
    if(t<a-.4||t>S(fk)+.2) continue;
    const sy=PAGE_Y+SLOT_Y[i];
    const ent=eio(seg(t,a-.4,a+.4)), to=eio(seg(t,a+.6,a+1.6));
    const exA=(i===1?WE(bk,ex)+.2:WE(bk,ex)), exP=eio(seg(t,exA,exA+.7));
    cx=lerp(lerp(1100,820,ent),780,to)+exP*420; cy=lerp(lerp(sy-60,sy-40,ent),sy+70,to);
    co=1-seg(t,exA+.5,exA+.7);
    bt=q; const bp=eo(seg(t,a-.2,a+.25))*(1-seg(t,exA,exA+.3)); bo=bp;
    bx=Math.min(1000,cx+40)-40; by=sy-150;
    const gpp=seg(t,exA+.2,exA+.45)*(1-seg(t,S(fk)-.2,S(fk)+.1)); go=gpp; gx=745; gy=sy-36;
  }
  const cu=$('cur'); cu.style.opacity=co; cu.style.left=cx+'px'; cu.style.top=cy+'px';
  const bb=$('bub'); $('bubT').textContent=bt; bb.style.opacity=bo;
  const bw=bb.offsetWidth; bb.style.left=Math.max(60,Math.min(1020-bw,bx-bw+40))+'px'; bb.style.top=by+'px';
  bb.style.transform=`scale(${lerp(.8,1,back(clamp(bo)))})`; bb.style.transformOrigin='85% 100%';
  const gn=$('gone'); gn.style.opacity=go; gn.style.left=gx+'px'; gn.style.top=gy+'px'; gn.style.transform=`scale(${lerp(.7,1,back(clamp(go)))})`;
  /* source line during the study claims */
  const so=seg(t,W('b1','~nielsen')-.2,W('b1','~nielsen')+.2)*(1-seg(t,S('f1')-.3,S('f1')))+seg(t,W('b3','~undersøgelse')-.2,W('b3','~undersøgelse')+.2)*(1-seg(t,S('f3')-.3,S('f3')));
  $('src').style.opacity=so;
''' + CTA_RENDER + tail
html = head.replace('/* caption */', CSS + CTA_CSS + '\n/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/ingen-ringer.html', 'w').write(html)
print('ok', len(html))
