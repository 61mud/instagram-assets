import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Hvor mange opkald <em>misser</em> du?</div><div class="e s">Vi kigger gratis på, hvordan du tager imod opkald, og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)
CSS = '''
html,body{background:var(--dark)}
#world *{font-variant-numeric:lining-nums}
#end .h,.hdr{font-variant-numeric:lining-nums}
.brand{color:#fff}.handle{color:#A7F3D0}
.hdr{color:#fff}.hdr.green{color:#6EE7B7}
#cap{color:#fff}#cap em{color:#FCA5A5}#cap.g em{color:#6EE7B7}
#prog{background:#6EE7B7}
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(circle at 50% 38%,#0B5A45 0,#064E3B 48%,#053D2F 100%)}
.ph{position:absolute;width:400px;height:780px;border-radius:64px;background:#FAFAF8;box-shadow:0 40px 80px -30px rgba(0,0,0,.6);padding:16px}
.ph .sc{width:100%;height:100%;border-radius:50px;background:linear-gradient(#1F2937,#111827);position:relative;overflow:hidden;color:#fff;text-align:center}
.ph .av{width:150px;height:150px;border-radius:50%;background:#374151;margin:150px auto 0;display:flex;align-items:center;justify-content:center}
.ph .nm{font:700 40px/1.2 I;margin-top:34px}.ph .st{font:500 28px/1 I;color:#9CA3AF;margin-top:14px}
.ph .bt{position:absolute;bottom:80px;width:110px;height:110px;border-radius:50%;display:flex;align-items:center;justify-content:center}
.ph .miss{position:absolute;left:0;right:0;top:470px;font:700 34px/1 I;color:#F87171;opacity:0}
.ph .ok2{position:absolute;left:0;right:0;top:470px;font:700 34px/1 I;color:#6EE7B7;opacity:0}
.ring{position:absolute;border:5px solid rgba(110,231,183,.6);border-radius:50%}
#counter{position:absolute;left:0;width:1080px;top:1240px;text-align:center;font:700 150px/1 PF;color:#fff;letter-spacing:-2px;opacity:0}
.eq{position:absolute;left:110px;width:860px;opacity:0}
.eq b{display:block;font:700 140px/1 PF;color:#fff;letter-spacing:-2px}
.eq small{display:block;font:600 38px/1.2 I;color:#A7F3D0;margin-top:8px}
.eq i{font-style:normal;color:#6EE7B7;margin-right:20px}
#wk{position:absolute;left:0;width:1080px;top:960px;text-align:center;font:600 52px/1 I;color:#A7F3D0;opacity:0}
#yr{position:absolute;left:0;width:1080px;top:1050px;text-align:center;font:700 190px/1 PF;color:#fff;letter-spacing:-4px;opacity:0}
#yrl{position:absolute;left:0;width:1080px;top:1265px;text-align:center;font:600 34px/1 I;color:#A7F3D0;opacity:0}
.card2{position:absolute;left:80px;width:920px;height:190px;border-radius:30px;background:rgba(255,255,255,.08);border:3px solid rgba(255,255,255,.15);display:flex;align-items:center;gap:28px;padding:0 34px;color:#fff;opacity:0}
.card2 .n{width:76px;height:76px;border-radius:50%;background:rgba(255,255,255,.15);font:800 38px/1 ID;display:flex;align-items:center;justify-content:center;flex:none}
.card2 b{display:block;font:700 42px/1.15 I}.card2 small{display:block;font:500 30px/1.3 I;color:#A7F3D0;margin-top:8px}
.card2.best{background:#047857;border-color:#6EE7B7}
#calc{position:absolute;left:80px;top:460px;width:920px;border-radius:32px;background:#FAFAF8;padding:36px;opacity:0}
#calc h3{font:700 46px/1.1 PF;margin-bottom:24px}
.crow2{display:flex;align-items:center;gap:22px;height:110px;border-top:2px solid #EEE8E1;font:600 36px/1.2 I}
.crow2 .in{width:150px;height:76px;border-radius:16px;border:3px solid #DDD5CB;display:flex;align-items:center;justify-content:center;font:800 44px/1 ID;color:var(--green)}
#calcR{margin-top:18px;font:700 44px/1.2 I;color:var(--dark)}
.comment3{position:absolute;left:80px;top:1190px;width:920px;height:120px;border-radius:60px;background:#fff;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0}
'''
PHONE = lambda pid, name, extra='': f'''<div class="ph" id="{pid}" style="{extra}"><div class="sc"><div class="av"><svg width="80" height="80" viewBox="0 0 24 24" fill="#9CA3AF"><circle cx="12" cy="8" r="4.5"/><path d="M3 21c0-4.4 4-7.5 9-7.5s9 3.1 9 7.5z"/></svg></div><div class="nm">{name}</div><div class="st">Mobil · ringer …</div><div class="miss">Ubesvaret opkald</div><div class="ok2">Opgave booket ✓</div>
<div class="bt" style="left:60px;background:#DC2626"><svg width="50" height="50" viewBox="0 0 24 24" fill="#fff" transform="rotate(135)"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/></svg></div>
<div class="bt" style="right:60px;background:#16A34A"><svg width="50" height="50" viewBox="0 0 24 24" fill="#fff"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/></svg></div></div></div>'''
BODY = '<div id="world">' + PHONE('ph1', 'Ny kunde', 'left:340px;top:420px') + PHONE('ph2', 'Ny kunde', 'left:600px;top:470px;opacity:0') + '''
<div class="ring" id="r1"></div><div class="ring" id="r2"></div>
<svg id="ladder" class="abs" style="left:70px;top:600px;opacity:0" width="200" height="620" viewBox="0 0 200 620"><g stroke="#A7F3D0" stroke-width="16" stroke-linecap="round"><path d="M40 10 L 10 610M160 10 L 190 610"/><path d="M35 90H165M28 190H172M22 290H178M16 390H184M10 490H190"/></g></svg>
<svg id="arc" class="abs" style="left:0;top:0;opacity:0" width="1080" height="1920"><path id="arcP" d="M330 760 C 420 520, 640 520, 740 700" stroke="#FCA5A5" stroke-width="10" fill="none" stroke-dasharray="20 16"/><path d="M712 668 L 748 712 L 760 662" stroke="#FCA5A5" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div id="counter">0 kr.</div>
<div class="eq" id="e0" style="top:460px"><b><span id="e0n">5</span></b><small>missede opkald om ugen</small></div>
<div class="eq" id="e1" style="top:690px"><b><i>×</i>2 af 10</b><small>bliver til en opgave</small></div>
<div class="eq" id="e2" style="top:920px"><b><i>×</i>8.000 kr.</b><small>pr. opgave</small></div>
<div id="wk">= 8.000 kr. om ugen</div><div id="yr">0 kr.</div><div id="yrl">om året · eksempel med 52 uger</div>
<div class="card2" id="k0" style="top:470px"><div class="n">1</div><div><b>Telefonsvarer med løfte</b><small>»Vi ringer tilbage inden for en time«</small></div></div>
<div class="card2" id="k1" style="top:690px"><div class="n">2</div><div><b>Faste ring-tilbage-tider</b><small>Fx kl. 10, 13 og 16</small></div></div>
<div class="card2 best" id="k2" style="top:910px;height:230px"><div class="n">3</div><div><b>AI-receptionist</b><small style="color:#D1FAE5">Svarer altid, tager imod besked, booker tider og sender svære sager videre til dig</small></div></div>
<div id="calc"><h3>Dit eget tal</h3>
 <div class="crow2"><div class="in" id="i0">?</div>missede opkald om ugen</div>
 <div class="crow2"><div class="in" id="i1">?</div>af 10 bliver til en opgave</div>
 <div class="crow2"><div class="in" id="i2">?</div>kr. pr. opgave</div>
 <div id="calcR">= ? kr. om året</div></div>
<div class="comment3" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
</div>
'''
CONTENT = '''/* ================= scene content ================= */
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
const fmt=n=>Math.round(n).toLocaleString('da-DK').replace(/,/g,'.')+' kr.';
const fade=(id,a,b,dy=30)=>{const el=$(id),pin=eo(seg(t_,a,a+.4)),pout=seg(t_,b-.4,b);el.style.opacity=pin*(1-pout);el.style.transform=`translateY(${(1-pin)*dy-pout*20}px)`;return pin*(1-pout)};
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
window.render=function(t){
  t_=t; WIRES=''; TAGS='';
  header(t); caption(t);
  const h=S('hook'), s1=S('s1'), s2=S('s2'), s3=S('s3'), s4=S('s4'), c=S('cta');
  /* hook: phone ringing */
  const ph=$('ph1'), pin=eo(seg(t,0,.5)), missT=W('hook','ringe');
  const ringing=t<missT+.2; const shake=ringing&&t>.5?Math.sin(t*60)*6*(Math.floor(t*2)%2):0;
  /* phone position across phases */
  const toS3=eio(seg(t,s3-.6,s3-.1)), out=seg(t,s1-.6,s1-.1)*(1-seg(t,s3-.7,s3-.2)), gone=seg(t,s4-.6,s4-.1);
  const px=lerp(340,110,toS3), py=lerp(420,560,toS3), sc=lerp(1,.78,toS3);
  ph.style.left=px+'px'; ph.style.top=py+'px'; ph.style.transformOrigin='0 0';
  ph.style.opacity=pin*(1-out)*(1-gone); ph.style.transform=`translate(${shake}px,${(1-pin)*60}px) scale(${sc}) rotate(${shake*.3}deg)`;
  ph.querySelector('.st').style.opacity=ringing?1:0; ph.querySelector('.miss').style.opacity=seg(t,missT+.2,missT+.5);
  ph.querySelectorAll('.bt').forEach(b=>b.style.opacity=ringing?1:.25);
  [['r1',0],['r2',.5]].forEach(([id,o])=>{const el=$(id);const k=((t+o)%1);el.style.opacity=ringing&&t>.5?(1-k)*.8*(1-out):0;const r=lerp(240,420,k);el.style.width=el.style.height=r*2+'px';el.style.left=(540-r)+'px';el.style.top=(810-r)+'px'});
  const ld=$('ladder'),lp=seg(t,W('hook','stige')-.2,W('hook','stige')+.3)*(1-seg(t,s1-.6,s1-.1)); ld.style.opacity=lp; ld.style.transform=`translateX(${(1-eo(lp))*-60}px)`;
  const cnt=$('counter'); cnt.style.opacity=seg(t,W('hook','~kostede'),W('hook','~kostede')+.3)*(1-seg(t,s1-.6,s1-.2)); cnt.textContent='? kr.';
  /* s1 equation */
  const eqOut=seg(t,s3-.6,s3-.2);
  [['e0',W('s1','5')],['e1',W('s1','2')],['e2',W('s1','~8')]].forEach(([id,a],i)=>{const el=$(id),p=eo(seg(t,a-.15,a+.25));
    const shrink=eio(seg(t,s2-.6,s2-.1));el.style.opacity=p*(1-eqOut);
    el.style.top=(lerp(460+i*230,430+i*150,shrink))+'px';el.style.transform=`translateX(${(1-p)*-60}px) scale(${lerp(1,.62,shrink)})`;el.style.transformOrigin='0 0'});
  /* s2 result */
  const wk=$('wk'),wp=eo(seg(t,W('s2','~8')-.1,W('s2','~8')+.3))*(1-eqOut); wk.style.opacity=wp;
  const ya=W('s2','~400')-.3, yp=eio(seg(t,ya,ya+1.6));
  const yr=$('yr'); yr.style.opacity=eo(seg(t,ya-.2,ya+.1))*(1-seg(t,s3-.6,s3-.2)*.75)*(1-gone); yr.textContent=fmt(416000*yp);
  yr.style.top=lerp(1050,380,eio(seg(t,s3-.6,s3-.1)))+'px'; yr.style.transform=`scale(${lerp(1,.55,eio(seg(t,s3-.6,s3-.1)))})`;
  $('yrl').style.opacity=seg(t,ya+1.2,ya+1.6)*(1-seg(t,s3-.6,s3-.2));
  /* s3 competitor */
  const p2=$('ph2'),p2in=eo(seg(t,W('s3','næste')-.3,W('s3','næste')+.2))*(1-gone); p2.style.opacity=p2in; p2.style.left='610px'; p2.style.top='560px'; p2.style.transformOrigin='0 0'; p2.style.transform=`scale(.78) translateY(${(1-p2in)*60}px)`;
  p2.querySelector('.ok2').style.opacity=seg(t,W('s3','næste')+.8,W('s3','næste')+1.1); p2.querySelector('.st').style.opacity=t<W('s3','næste')+.8?1:0;
  const arc=$('arc'),ap=seg(t,W('s3','ringer')-.1,W('s3','ringer')+.5)*(1-gone); arc.style.opacity=ap;
  /* s4 cards */
  [['k0','tilbage'],['k1','missede'],['k2','~ai-receptionist']].forEach(([id,w])=>{const el=$(id),a=W('s4',w),p=eo(seg(t,a-.2,a+.25))*(1-seg(t,c-.5,c-.1));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*40}px) scale(${lerp(.92,1,back(clamp(p)))})`});
  /* cta */
  const cl=$('calc'),cp=eo(seg(t,c-.1,c+.4)); cl.style.opacity=cp; cl.style.transform=`translateY(${(1-cp)*50}px)`;
  ['i0','i1','i2'].forEach((id,i)=>{const el=$(id);el.style.borderColor=(Math.floor(t*2.5)+i)%3===0&&t<W('cta','skriv')?'var(--green)':'#DDD5CB'});
  const sk=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,sk-.3,sk)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,sk+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent=t>tj+.35; $('fSend').style.background=sent?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent?ICON.V:ICON.arrow;
''' + tail
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/ubesvarede-opkald.html', 'w').write(html)
print('ok', len(html))
