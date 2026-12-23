import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Bruger din side <em>kundernes</em> ord?</div><div class="e s">Vi kigger gratis på din hjemmeside og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)
CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background-color:#FAFAF8;background-image:radial-gradient(#E4DED5 2px,transparent 2.5px);background-size:44px 44px}
#world *{font-variant-numeric:lining-nums}
.cardx{position:absolute;top:440px;width:450px;height:430px;border-radius:30px;background:#fff;box-shadow:0 24px 50px -28px rgba(0,0,0,.35);padding:34px;opacity:0}
.cardx .lb{font:700 26px/1 I;letter-spacing:2px;color:var(--muted)}
.cardx .big{font:700 58px/1.1 PF;margin-top:40px;word-break:break-word}
.cardx .sb2{margin-top:40px;height:96px;border:3px solid #DDD5CB;border-radius:48px;display:flex;align-items:center;padding:0 26px;font:600 40px/1 I;gap:14px}
.neq{position:absolute;left:480px;top:600px;width:120px;height:120px;border-radius:50%;background:var(--red);color:#fff;font:800 70px/1 ID;display:flex;align-items:center;justify-content:center;opacity:0;z-index:3}
#sb{position:absolute;left:60px;top:430px;width:960px;height:130px;border-radius:65px;background:#fff;border:4px solid var(--dark);display:flex;align-items:center;gap:24px;padding:0 40px;font:600 54px/1 I;opacity:0;box-shadow:0 20px 40px -26px rgba(0,0,0,.35)}
#dd{position:absolute;left:60px;top:580px;width:960px;border-radius:30px;background:#fff;box-shadow:0 24px 50px -28px rgba(0,0,0,.35);overflow:hidden;opacity:0}
.ddr{height:92px;display:flex;align-items:center;gap:22px;padding:0 40px;font:500 40px/1 I;border-top:2px solid #F1ECE5;opacity:0}
.ddr b{font-weight:700}
.ddr .plus{margin-left:auto;width:52px;height:52px;border-radius:50%;background:var(--green);color:#fff;font:800 34px/1 ID;display:flex;align-items:center;justify-content:center;opacity:0}
#rel{position:absolute;left:60px;top:440px;width:960px;border-radius:30px;background:#fff;box-shadow:0 24px 50px -28px rgba(0,0,0,.35);padding:30px 34px;opacity:0}
#rel h4{font:700 32px/1 I;color:var(--muted);margin-bottom:20px}
.chips{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.chip2{height:96px;border-radius:48px;background:#F1EEE9;display:flex;align-items:center;gap:16px;padding:0 26px;font:600 34px/1 I;opacity:0}
#gsc{position:absolute;left:60px;top:440px;width:960px;border-radius:30px;background:#fff;box-shadow:0 24px 50px -28px rgba(0,0,0,.35);padding:30px 34px;opacity:0}
#gsc h4{font:700 32px/1 I;margin-bottom:14px}
.gr{display:flex;justify-content:space-between;height:74px;align-items:center;border-top:2px solid #F1ECE5;font:500 36px/1 I}
.gr span:last-child{font-weight:700;color:var(--green)}
#bub{position:absolute;left:120px;top:760px;max-width:840px;padding:30px 38px;border-radius:40px;border-bottom-left-radius:10px;background:var(--dark);color:#fff;font:700 44px/1.25 I;opacity:0}
#np{position:absolute;left:150px;top:960px;width:780px;height:470px;border-radius:12px;background:#FFF9E6;box-shadow:0 26px 50px -26px rgba(0,0,0,.35);transform-origin:50% 0;opacity:0;background-image:repeating-linear-gradient(#FFF9E6 0 69px,#EADFC0 69px 71px);background-position:0 92px}
#np h3{position:absolute;left:40px;top:28px;font:700 40px/1 PF;color:var(--dark)}
#np .ln{position:absolute;left:96px;font:600 38px/1 I;color:#1C1917;white-space:nowrap;opacity:0}
#np .ln:before{content:'';position:absolute;left:-44px;top:4px;width:26px;height:26px;border-radius:50%;background:var(--green)}
#np .redline{position:absolute;left:70px;top:0;bottom:0;width:3px;background:#F3B7B0}
.tgt{position:absolute;left:60px;width:960px;height:110px;border-radius:24px;background:#fff;border:4px solid var(--green);display:flex;align-items:center;gap:22px;padding:0 30px;font:600 34px/1.2 I;opacity:0}
.tgt b{font:800 26px/1 I;letter-spacing:1.5px;color:var(--green);width:250px;flex:none}
.comment4{position:absolute;left:60px;top:1330px;width:960px;height:120px;border-radius:60px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0}
'''
MAG = '<svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="#064E3B" stroke-width="2.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/></svg>'
SUG = [('maler valby', ' pris'), ('maler valby', ' anmeldelser'), ('male hus', ' pris pr m2'), ('maler valby', ' i dag')]
REL = ['facademaling pris', 'male vinduer udvendigt', 'malerfirma københavn', 'male træhus']
GSC = [('maler valby', '12 klik'), ('male hus valby', '7 klik'), ('maler pris', '4 klik')]
NOTE = ['maler valby pris', 'male hus pris pr m2', 'facademaling pris', 'male vinduer udvendigt', 'male hus valby', 'maler i nærheden']
BODY = '''<div id="world">
<div class="cardx" id="cA" style="left:60px"><div class="lb">DIN HJEMMESIDE</div><div class="big" id="cAt">Facade&shy;renovering</div></div>
<div class="cardx" id="cB" style="left:570px"><div class="lb">KUNDEN SKRIVER</div><div class="sb2">''' + MAG.replace('50', '38') + '''<span id="cBq"></span></div><div class="big" id="cBt" style="font-size:52px;color:var(--green);opacity:0">male hus</div></div>
<div class="neq" id="neq">≠</div>
<div id="sb">''' + MAG + '''<span id="sbq"></span><span class="caret" id="sbc"></span></div>
<div id="dd">''' + ''.join(f'<div class="ddr" id="d{i}">{MAG.replace("50","34")}<span>{a}<b>{b}</b></span><div class="plus" id="dp{i}">+</div></div>' for i, (a, b) in enumerate(SUG)) + '''</div>
<div id="rel"><h4>Relaterede søgninger</h4><div class="chips">''' + ''.join(f'<div class="chip2" id="r{i}">{MAG.replace("50","32")}{t}</div>' for i, t in enumerate(REL)) + '''</div></div>
<div id="gsc"><h4>Search Console · det, folk finder dig på</h4>''' + ''.join(f'<div class="gr" id="g{i}"><span>{a}</span><span>{b}</span></div>' for i, (a, b) in enumerate(GSC)) + '''</div>
<div id="bub">»Hvad skrev du, da du fandt os?«</div>
<div id="np"><div class="redline"></div><h3>Mine søgeord</h3>''' + ''.join(f'<div class="ln" id="n{i}" style="top:{118+i*70}px">{t}</div>' for i, t in enumerate(NOTE)) + '''</div>
<div class="tgt" id="t0" style="top:1000px"><b>SIDETITEL</b>Male hus i Valby – Hansen Maler</div>
<div class="tgt" id="t1" style="top:1130px"><b>OVERSKRIFT</b>Vi maler dit hus i Valby</div>
<div class="tgt" id="t2" style="top:1260px"><b>SIDE PR. YDELSE</b>/male-hus · /facade · /vinduer</div>
<div class="comment4" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
</div>
'''
CONTENT = '''/* ================= scene content ================= */
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
const win=(id,a,b,dy=40)=>{const el=$(id),pin=eo(seg(t_,a-.3,a+.15)),pout=eio(seg(t_,b-.55,b-.15));el.style.opacity=pin*(1-pout);el.style.transform=`translateY(${(1-pin)*dy-pout*20}px)`;return pin*(1-pout)};
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
window.render=function(t){
  t_=t; WIRES=''; TAGS='';
  header(t); caption(t);
  const h=S('hook'),s1=S('s1'),s2=S('s2'),s3=S('s3'),s4=S('s4'),s5=S('s5'),c=S('cta');
  /* hook + s1: two cards */
  win('cA',h+.4,s2); win('cB',W('hook','skriver'),s2);
  $('cBq').textContent=typed('male hus valby',seg(t,W('hook','skriver'),WE('hook','hus')));
  const nq=$('neq'),np=seg(t,W('hook','dig')-.1,W('hook','dig')+.25)*(1-seg(t,s1-.4,s1)); nq.style.opacity=np; nq.style.transform=`scale(${lerp(.4,1,back(clamp(np)))})`;
  const kal=W('s1','kalder'); $('cAt').style.textDecoration=t>kal?'line-through':'none'; $('cAt').style.color=t>kal?'#A8A29E':'';
  const cb=$('cBt'),cbp=seg(t,W('s1','skriver')-.1,W('s1','skriver')+.3); cb.style.opacity=cbp; cb.style.transform=`scale(${lerp(.7,1,back(clamp(cbp)))})`;
  /* notepad: appears in s2, moves up in s5 */
  const npEl=$('np'),nIn=eo(seg(t,s2+.3,s2+.8)),up=eio(seg(t,s5-.5,s5+.1));
  npEl.style.opacity=nIn; npEl.style.top=lerp(960,450,up)+'px'; npEl.style.transform=`rotate(${lerp(-2,0,up)}deg) translateY(${(1-nIn)*60}px)`;
  const addAt=[W('s2','foreslår')+.9,W('s2','foreslår')+1.5,W('s3','søgninger')+.4,W('s3','søgninger')+1.0,W('s4','allerede')+.4,W('s4','fandt')+.3];
  addAt.forEach((a,i)=>{const el=$('n'+i),p=eo(seg(t,a,a+.35));el.style.opacity=p;el.style.transform=`translateX(${(1-p)*40}px)`});
  /* s2 search + suggestions */
  win('sb',s2+.1,s3+.1); $('sbq').textContent=typed('maler valby',seg(t,W('s2','~ydelse'),W('s2','~ydelse')+1.0)); $('sbc').style.opacity=Math.floor(t*3)%2===0?1:0;
  win('dd',W('s2','foreslår')-.2,s3+.1,20);
  for(let i=0;i<4;i++){const a=W('s2','foreslår')+i*.15,el=$('d'+i);el.style.opacity=eo(seg(t,a,a+.25));
    const pick=i===0?addAt[0]:i===2?addAt[1]:null;const pl=$('dp'+i);pl.style.opacity=pick?seg(t,pick-.4,pick-.2):0;el.style.background=pick&&t>pick-.2?'#ECFDF5':'#fff'}
  /* s3 related */
  win('rel',W('s3','bunden'),s4);
  for(let i=0;i<4;i++){const a=W('s3','bunden')+.2+i*.15,el=$('r'+i);el.style.opacity=eo(seg(t,a,a+.25));const pick=i===0?addAt[2]:i===1?addAt[3]:null;
    el.style.background=pick&&t>pick-.2?'#D1FAE5':'#F1EEE9';el.style.outline=pick&&t>pick-.2?'3px solid var(--green)':'none'}
  /* s4 search console + bubble */
  win('gsc',s4+.2,s5);
  for(let i=0;i<3;i++){const a=W('s4','allerede')-.4+i*.15;$('g'+i).style.opacity=eo(seg(t,a,a+.25));$('g'+i).style.background=i===1&&t>addAt[4]-.2?'#ECFDF5':'transparent'}
  const bb=$('bub'),bp=eo(seg(t,W('s4','~kunder')-.2,W('s4','~kunder')+.2))*(1-seg(t,s5-.5,s5-.1)); bb.style.opacity=bp; bb.style.transform=`translateY(${(1-bp)*30}px) scale(${lerp(.9,1,back(clamp(bp)))})`;
  $('gsc').style.opacity=+$('gsc').style.opacity*(t>W('s4','~kunder')-.2?.35:1);
  /* s5 targets */
  [['t0','sidetitel'],['t1','overskriften'],['t2','side']].forEach(([id,w])=>{const a=W('s5',w),el=$(id),p=eo(seg(t,a-.2,a+.2))*(1-seg(t,c-.5,c-.1));el.style.opacity=p;el.style.transform=`translateX(${(1-p)*-60}px)`});
  /* cta */
  const sk=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,sk-.3,sk)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,sk+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent=t>tj+.35; $('fSend').style.background=sent?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent?ICON.V:ICON.arrow;
''' + tail
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/soegeord.html', 'w').write(html)
print('ok', len(html))
