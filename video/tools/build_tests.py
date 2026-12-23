import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Hvor mange tests <em>består</em> din side?</div><div class="e s">Vi tester din hjemmeside gratis og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)
CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:#F5F5F2}
#world *{font-variant-numeric:lining-nums tabular-nums}
#drift{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 900px}
.track{position:absolute;left:-100px;top:1380px;width:1300px;height:520px;border-radius:50%;border:26px solid #E8E4DC;opacity:.7}
#sw{position:absolute;left:70px;top:400px;width:300px;height:300px;opacity:0}
#sw .face{position:absolute;inset:0;border-radius:50%;background:#1C1917;box-shadow:0 26px 50px -24px rgba(0,0,0,.5)}
#sw .btn{position:absolute;left:125px;top:-30px;width:50px;height:40px;border-radius:10px;background:#1C1917}
#sw .tm{position:absolute;left:0;width:300px;top:108px;text-align:center;font:800 74px/1 ID;color:#fff;letter-spacing:-1px}
#sw .lp{position:absolute;left:0;width:300px;top:196px;text-align:center;font:700 24px/1 I;color:#6EE7B7;letter-spacing:2px}
#sb{position:absolute;left:400px;top:410px;width:620px;height:280px;border-radius:30px;background:#fff;box-shadow:0 24px 50px -30px rgba(0,0,0,.35);padding:28px 30px;opacity:0}
#sb .tt{display:flex;justify-content:space-between;align-items:center;font:700 30px/1 I}
#sb .tt small{font:600 20px/1 I;color:#A8A29E;border:2px solid #EEE8E1;border-radius:8px;padding:6px 8px}
#sb .slots{display:flex;gap:16px;margin-top:30px}
#sb .sl{width:96px;height:96px;border-radius:50%;background:#F1EEE9;display:flex;align-items:center;justify-content:center;font:800 40px/1 ID;color:#A8A29E;flex:none}
#sb .scr{margin-top:22px;font:700 30px/1 I;color:var(--muted)}
#sb .scr b{color:var(--ink)}
#tc{position:absolute;left:70px;top:740px;width:940px;height:620px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.4);overflow:hidden;opacity:0}
#tc .hd{display:flex;align-items:center;gap:20px;padding:30px 36px 0}
#tc .no{font:800 30px/1 I;letter-spacing:3px;color:#fff;background:#1C1917;padding:12px 18px;border-radius:12px}
#tc .ti{font:700 44px/1.1 PF}
#tc .ar{position:absolute;left:36px;right:36px;top:140px;bottom:120px;border-radius:24px;background:#F7F5F1;overflow:hidden}
#tc .vd{position:absolute;left:36px;right:36px;bottom:30px;height:70px;border-radius:18px;display:flex;align-items:center;gap:16px;padding:0 24px;font:700 36px/1 I;color:#fff;opacity:0}
.mini{position:absolute;left:50%;top:22px;margin-left:-150px;width:300px;height:330px;border-radius:30px;background:#fff;border:8px solid #1C1917;overflow:hidden}
.addr{position:absolute;left:40px;right:40px;top:110px;height:110px;border-radius:55px;background:#fff;border:4px solid #DDD5CB;display:flex;align-items:center;gap:20px;padding:0 34px;font:600 44px/1 I}
.hero{position:absolute;left:60px;right:60px;top:40px;bottom:40px;border-radius:20px;background:#fff;border:3px solid #E7E2DA;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px}
.hero h2{font:700 70px/1 PF;color:#A8A29E}
.ring5{position:absolute;right:20px;top:20px}
.res2{position:absolute;left:40px;right:40px;top:60px;border-radius:20px;background:#fff;border:3px solid #E7E2DA;padding:26px 30px}
.res2 b{display:block;font:700 46px/1.1 I}.res2 small{display:block;font:600 32px/1.3 I;color:#57534E;margin-top:12px}
.tap3{position:absolute;width:90px;height:90px;border-radius:50%;background:rgba(28,25,23,.18);border:4px solid rgba(28,25,23,.4);opacity:0}
#big{position:absolute;left:0;width:1080px;top:820px;text-align:center;font:700 300px/1 PF;color:var(--red);letter-spacing:-6px;opacity:0}
#big small{display:block;font:700 44px/1.2 I;color:var(--ink);letter-spacing:0;margin-top:10px}
#save{position:absolute;left:470px;top:1220px;width:140px;height:140px;border-radius:50%;background:#1C1917;display:flex;align-items:center;justify-content:center;opacity:0}
.comment8{position:absolute;left:70px;top:1290px;width:940px;height:120px;border-radius:60px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0;box-shadow:0 20px 40px -26px rgba(0,0,0,.3)}
'''
XI = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
VI = '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
LOCK = '<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#047857" stroke-width="2.6"><rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 018 0v3"/></svg>'
TESTS = [
 ('TEST 1','Ring med ét tryk', '<div class="mini"><div style="height:60px;background:#F3EEE8"></div><div style="padding:24px;font:700 30px/1.2 I">Hansen Byg</div><div style="margin:0 24px;height:16px;border-radius:8px;background:#EEE8E1"></div><div style="margin:14px 24px 0;height:16px;width:60%;border-radius:8px;background:#EEE8E1"></div><div id="tel" style="margin:40px 24px 0;font:700 30px/1 I;color:#57534E">Tlf. 12 34 56 78</div></div><div class="tap3" id="tap"></div>', 'Ringer ikke op'),
 ('TEST 2','Hængelåsen', '<div class="addr">' + LOCK + '<span>https://hansenbyg.dk</span></div>', 'Hængelås: ja'),
 ('TEST 3','5-sekunders-testen', '<div class="hero"><h2>Velkommen</h2><div style="width:60%;height:18px;border-radius:9px;background:#EEE8E1"></div><div style="width:40%;height:18px;border-radius:9px;background:#EEE8E1"></div></div><svg class="ring5" width="120" height="120" viewBox="0 0 120 120"><circle cx="60" cy="60" r="50" fill="#fff" stroke="#EEE8E1" stroke-width="12"/><circle id="r5" cx="60" cy="60" r="50" fill="none" stroke="#C8321E" stroke-width="12" stroke-linecap="round" transform="rotate(-90 60 60)" stroke-dasharray="314" stroke-dashoffset="314"/><text id="r5t" x="60" y="74" text-anchor="middle" font-family="ID" font-weight="800" font-size="40" fill="#1C1917">5</text></svg>', 'Hvad laver de? Og hvor?'),
 ('TEST 4','Google dig selv', '<div class="res2"><div style="font:500 30px/1 I;color:#78716C;margin-bottom:16px">hansen byg valby</div><b>Hansen Byg</b><small><span style="color:#E5A50A">★ 4,9</span> · Tømrer · Valby</small><small style="color:#047857">Åbent · lukker kl. 16</small></div>', 'Profil og tider: ja'),
 ('TEST 5','Hastigheden', '<svg style="position:absolute;left:50%;top:20px;margin-left:-160px" width="320" height="320" viewBox="0 0 320 320"><circle cx="160" cy="160" r="130" fill="none" stroke="#EEE8E1" stroke-width="26"/><circle id="g5" cx="160" cy="160" r="130" fill="none" stroke="#C8321E" stroke-width="26" stroke-linecap="round" transform="rotate(-90 160 160)" stroke-dasharray="817" stroke-dashoffset="817"/><text id="g5t" x="160" y="178" text-anchor="middle" font-family="ID" font-weight="800" font-size="84" fill="#C8321E">0</text><text x="160" y="222" text-anchor="middle" font-family="I" font-weight="600" font-size="20" fill="#78716C">Mobil · eksempel</text></svg>', 'Rødt = for langsom'),
]
cards = ''.join(f'<div id="tc{i}" class="tcx" style="position:absolute;inset:0;opacity:0"><div class="hd"><span class="no">{n}</span><span class="ti">{ti}</span></div><div class="ar">{body}</div><div class="vd" id="vd{i}">{XI if i in (0,2,4) else VI}<span>{vd}</span></div></div>' for i,(n,ti,body,vd) in enumerate(TESTS))
BODY = '''<div id="world"><div class="track"></div><div id="drift">
<div id="sw"><div class="btn"></div><div class="face"></div><svg style="position:absolute;left:0;top:0" width="300" height="300" viewBox="0 0 300 300"><circle cx="150" cy="150" r="128" fill="none" stroke="#2D2926" stroke-width="16"/><circle id="swr" cx="150" cy="150" r="128" fill="none" stroke="#10B981" stroke-width="16" stroke-linecap="round" transform="rotate(-90 150 150)" stroke-dasharray="804" stroke-dashoffset="804"/></svg><div class="tm" id="swt">0:00</div><div class="lp" id="swl">5 MINUTTER</div></div>
<div id="sb"><div class="tt"><span>Hansen Byg</span><small>Eksempel</small></div><div class="slots">''' + ''.join(f'<div class="sl" id="sl{i}">{i+1}</div>' for i in range(5)) + '''</div><div class="scr">Score: <b id="scn">0</b> / 5</div></div>
<div id="tc">''' + cards + '''</div>
<div id="big">2/5<small>Der smutter kunder</small></div>
<div id="save"><svg width="70" height="70" viewBox="0 0 24 24" fill="#fff"><path d="M6 3h12v18l-6-4-6 4z"/></svg></div>
<div class="comment8" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
</div></div>
'''
CONTENT = '''/* ================= scene content ================= */
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
const SEGS=['s1','s2','s3','s4','s5'];
window.render=function(t){
  t_=t; WIRES=''; TAGS='';
  header(t); caption(t);
  $('drift').style.transform=`scale(${1+.01*Math.sin(t*.35)}) translateY(${Math.sin(t*.5)*4}px)`;
  const h=S('hook'),s6=S('s6'),c=S('cta');
  const VERD=[W('s1','nej'),W('s2','ja'),W('s3','velkommen')+.2,W('s4','bestået'),W('s5','rødt')], PASS=[0,1,0,1,0];
  /* stopwatch + scoreboard */
  const topIn=eo(seg(t,h+.3,h+.8)),topOut=seg(t,s6-.5,s6-.1)*0;
  $('sw').style.opacity=topIn; $('sw').style.transform=`scale(${lerp(.8,1,back(clamp(topIn)))})`;
  $('sb').style.opacity=eo(seg(t,h+.5,h+1)); $('sb').style.transform=`translateX(${(1-eo(seg(t,h+.5,h+1)))*60}px)`;
  let mins=0,k=-1; SEGS.forEach((s,i)=>{if(t>=S(s))k=i}); if(k>=0){mins=k+clamp((t-S(SEGS[k]))/(E(SEGS[k])-S(SEGS[k])))} if(t>=s6)mins=5;
  const sec=Math.round(mins*60); $('swt').textContent=Math.floor(sec/60)+':'+String(sec%60).padStart(2,'0'); $('swr').setAttribute('stroke-dashoffset',804*(1-mins/5));
  $('swl').textContent=k>=0&&t<s6?'TEST '+(k+1)+' AF 5':'5 MINUTTER';
  let score=0; VERD.forEach((a,i)=>{const sl=$('sl'+i),p=seg(t,a,a+.3);if(p>0){sl.style.background=PASS[i]?'var(--green)':'var(--red)';sl.style.color='#fff';sl.innerHTML=PASS[i]?'✓':'✕';sl.style.transform=`scale(${lerp(.6,1,back(p))})`;if(PASS[i])score++}else{sl.style.background='#F1EEE9';sl.style.color='#A8A29E';sl.textContent=i+1;sl.style.transform='none'}});
  $('scn').textContent=score;
  /* test cards */
  const tc=$('tc'),tcIn=eo(seg(t,S('s1')-.5,S('s1')))*(1-eio(seg(t,s6-.5,s6-.1))); tc.style.opacity=tcIn; tc.style.transform=`translateY(${(1-tcIn)*60}px)`;
  SEGS.forEach((s,i)=>{const el=$('tc'+i),a=S(s),b=i<4?S(SEGS[i+1]):s6;const pin=eio(seg(t,a-.45,a)),pout=eio(seg(t,b-.45,b));
    el.style.opacity=(t>=a-.45&&t<b)?1:0;el.style.transform=`translateX(${(1-pin)*940-pout*940}px)`;
    const vd=$('vd'+i),vp=seg(t,VERD[i],VERD[i]+.3);vd.style.opacity=vp;vd.style.background=PASS[i]?'var(--green)':'var(--red)';vd.style.transform=`translateY(${(1-eo(vp))*30}px)`});
  /* test 1 tap */
  const tp=$('tap'),tpp=seg(t,W('s1','ringe'),W('s1','ringe')+.6); tp.style.opacity=Math.sin(tpp*Math.PI); tp.style.left='480px'; tp.style.top='250px'; tp.style.transform=`scale(${lerp(.5,1.1,tpp)})`;
  /* test 3 countdown */
  const c5=seg(t,W('s3','fremmed'),W('s3','fremmed')+2.5); $('r5').setAttribute('stroke-dashoffset',314*(1-c5)); $('r5t').textContent=Math.max(0,5-Math.floor(c5*5));
  /* test 5 gauge */
  const g=38*eio(seg(t,W('s5','~hastighedstest'),W('s5','~hastighedstest')+1.4)); $('g5').setAttribute('stroke-dashoffset',817*(1-g/100)); $('g5t').textContent=Math.round(g);
  /* result */
  const bg=$('big'),bp=seg(t,s6-.1,s6+.3)*(1-seg(t,c-.5,c-.1)); bg.style.opacity=bp; bg.style.transform=`scale(${lerp(.6,1,back(clamp(bp)))})`;
  const sv=$('save'),svp=seg(t,W('s6','~gem')-.1,W('s6','~gem')+.2)*(1-seg(t,c-.5,c-.1)); sv.style.opacity=svp; sv.style.transform=`scale(${lerp(.5,1,back(clamp(svp)))})`;
  /* cta */
  const sk=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,sk-.3,sk)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,sk+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent=t>tj+.35; $('fSend').style.background=sent?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent?ICON.V:ICON.arrow;
''' + tail
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/5-tests.html', 'w').write(html)
print('ok', len(html))
