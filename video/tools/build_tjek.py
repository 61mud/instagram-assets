import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Hvordan klarer <em>din</em> side sig?</div><div class="e s">Vi kigger gratis på din hjemmeside og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)
CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:linear-gradient(180deg,#FAFAF8,#F2EFE8)}
#world *{font-variant-numeric:lining-nums}
#drift{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 900px}
.how{position:absolute;left:60px;top:395px;width:960px;height:100px;border-radius:50px;background:var(--dark);color:#fff;display:flex;align-items:center;gap:20px;padding:0 34px;font:600 32px/1.15 I;opacity:0}
.how b{font:800 22px/1 I;letter-spacing:2px;color:#6EE7B7;flex:none}
.cd{position:absolute;top:530px;width:465px;height:780px;border-radius:32px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.4);overflow:hidden;opacity:0;border:5px solid transparent}
.cd.bad{left:60px;border-color:#F3B7B0}.cd.good{left:555px;border-color:#A7F3D0}
.cd .lb{position:absolute;left:24px;top:22px;display:flex;align-items:center;gap:10px;padding:10px 16px;border-radius:14px;font:800 26px/1 I;letter-spacing:2px;color:#fff}
.cd.bad .lb{background:var(--red)}.cd.good .lb{background:var(--green)}
.cd .il{position:absolute;left:20px;right:20px;top:96px;height:420px;border-radius:22px;background:#F7F5F1;overflow:hidden}
.cd .cq{position:absolute;left:20px;right:20px;bottom:20px;height:200px;border-radius:22px;display:flex;align-items:center;gap:14px;padding:0 24px;font:700 36px/1.2 I;opacity:0}
.cd.bad .cq{background:#FEF2F2;color:#991B1B}.cd.good .cq{background:#ECFDF5;color:var(--dark)}
.ph5{position:absolute;left:50%;top:26px;margin-left:-125px;width:250px;height:370px;border-radius:30px;background:#fff;border:7px solid #1C1917;overflow:hidden}
.ph5 .t{padding:22px 18px 0;font:700 26px/1.2 I}
.ph5 .l{margin:12px 18px 0;height:12px;border-radius:6px;background:#EEE8E1}
.callb{margin:34px 18px 0;height:70px;border-radius:16px;background:var(--green);color:#fff;font:700 28px/1 I;display:flex;align-items:center;justify-content:center;gap:10px}
.adr{position:absolute;left:14px;right:14px;top:150px;height:100px;border-radius:50px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;gap:8px;padding:0 14px;font:600 21px/1.1 I;white-space:nowrap;overflow:hidden}
.hero2{position:absolute;left:24px;right:24px;top:40px;bottom:40px;border-radius:18px;background:#fff;border:3px solid #E7E2DA;display:flex;flex-direction:column;justify-content:center;padding:0 26px;gap:14px}
.hero2 h4{font:700 42px/1.1 PF}
.hero2 .l{height:14px;border-radius:7px;background:#EEE8E1}
.hero2 .bt{align-self:flex-start;padding:14px 20px;border-radius:14px;background:var(--green);color:#fff;font:700 24px/1 I}
.prof{position:absolute;left:24px;right:24px;top:70px;border-radius:18px;background:#fff;border:3px solid #E7E2DA;padding:24px}
.prof b{display:block;font:700 38px/1.1 I}.prof small{display:block;font:600 26px/1.3 I;margin-top:10px;color:#57534E}
.gauge{position:absolute;left:50%;top:40px;margin-left:-170px}
.comment9{position:absolute;left:60px;top:1290px;width:960px;height:120px;border-radius:60px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0;box-shadow:0 20px 40px -26px rgba(0,0,0,.3)}
#sum{position:absolute;left:60px;top:430px;width:960px;opacity:0}
.srow{height:120px;border-radius:24px;background:#fff;margin-bottom:18px;display:flex;align-items:center;gap:22px;padding:0 30px;font:700 38px/1 I;box-shadow:0 16px 34px -24px rgba(0,0,0,.3);opacity:0}
.srow .n{width:64px;height:64px;border-radius:50%;background:#F1EEE9;font:800 30px/1 ID;display:flex;align-items:center;justify-content:center;color:var(--muted)}
.srow .x{margin-left:auto;font:700 28px/1 I;color:var(--red)}
'''
XI = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
VI = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
ARR_R = '<span style="font:800 40px/1 ID">→</span>'
LOCK = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#047857" stroke-width="2.6"><rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 018 0v3"/></svg>'
WARN = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#C8321E" stroke-width="2.6" stroke-linejoin="round"><path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/></svg>'
PHONE = '<svg width="28" height="28" viewBox="0 0 24 24" fill="#fff"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/></svg>'
def gauge(v, col):
    import math
    off = 817*(1-v/100)
    return f'<svg class="gauge" width="340" height="340" viewBox="0 0 320 320"><circle cx="160" cy="160" r="130" fill="none" stroke="#EEE8E1" stroke-width="26"/><circle cx="160" cy="160" r="130" fill="none" stroke="{col}" stroke-width="26" stroke-linecap="round" transform="rotate(-90 160 160)" stroke-dasharray="817" stroke-dashoffset="{off:.0f}"/><text x="160" y="180" text-anchor="middle" font-family="ID" font-weight="800" font-size="84" fill="{col}">{v}</text><text x="160" y="222" text-anchor="middle" font-family="I" font-weight="600" font-size="20" fill="#78716C">Mobil · eksempel</text></svg>'
T = {
 't1':('Tryk på nummeret på din mobil',
   '<div class="ph5"><div class="t">Hansen Byg</div><div class="l"></div><div class="l" style="width:60%"></div><div style="margin:34px 18px 0;font:600 26px/1.2 I;color:#57534E">Tlf. 12 34 56 78</div></div>','Kunden ringer til en anden',
   '<div class="ph5"><div class="t">Hansen Byg</div><div class="l"></div><div class="l" style="width:60%"></div><div class="callb">'+PHONE+'Ring nu</div></div>','Kunden ringer til dig'),
 't2':('Kig i adresselinjen',
   '<div class="adr">'+WARN+'<span style="color:#C8321E">Ikke sikker</span><span style="color:#A8A29E">|</span><span>hansenbyg.dk</span></div>','Folk tør ikke skrive til dig',
   '<div class="adr">'+LOCK+'<span>https://hansenbyg.dk</span></div>','Folk stoler på siden'),
 't3':('Læs din overskrift som en fremmed',
   '<div class="hero2"><h4 style="color:#A8A29E">Velkommen til vores hjemmeside</h4><div class="l"></div><div class="l" style="width:60%"></div></div>','De klikker videre',
   '<div class="hero2"><h4>Tømrer i Valby</h4><div style="font:600 26px/1.2 I;color:#57534E">Fast pris på tilbud</div><div class="bt">Få et tilbud</div></div>','De ved, de er det rigtige sted'),
 't4':('Søg på firmanavn + by',
   '<div class="prof"><b>Hansen Byg</b><small><span style="color:#E5A50A">★ 4,9</span> · Tømrer</small><small style="color:#C8321E;text-decoration:line-through">Lukket i dag</small><small style="color:#A8A29E">Intet telefonnummer</small></div>','Kunden kører forgæves',
   '<div class="prof"><b>Hansen Byg</b><small><span style="color:#E5A50A">★ 4,9</span> · Tømrer</small><small style="color:#047857">Åbent · lukker kl. 16</small><small style="color:#1D4ED8">Ring op</small></div>','Kunden ringer eller kommer'),
 't5':('Googles gratis hastighedstest – mobil',
   gauge(38,'#C8321E'),'Mange går, før siden er åben',
   gauge(92,'#047857'),'Siden er klar med det samme'),
}
blocks=''
for k,(how,bi,bc,gi,gc) in T.items():
    blocks += f'''<div class="how" id="how{k}"><b>SÅDAN</b>{how}</div>
<div class="cd bad" id="bad{k}"><div class="lb">{XI}FORKERT</div><div class="il">{bi}</div><div class="cq" id="bq{k}">{ARR_R}{bc}</div></div>
<div class="cd good" id="good{k}"><div class="lb">{VI}RIGTIGT</div><div class="il">{gi}</div><div class="cq" id="gq{k}">{ARR_R}{gc}</div></div>'''
SUM = ['Telefonnummeret','Hængelåsen','Overskriften','Google-profilen','Hastigheden']
BODY = '''<div id="world"><div id="drift">''' + blocks + '''
<div id="sum">''' + ''.join(f'<div class="srow" id="sr{i}"><div class="n">{i+1}</div>{s}<span class="x">koster kunder hver dag</span></div>' for i,s in enumerate(SUM)) + '''</div>
<div class="comment9" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
</div></div>
'''
CONTENT = '''/* ================= scene content ================= */
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
const KS=['t1','t2','t3','t4','t5'], CONS={t1:'~nemmere',t2:'~tør',t3:'~klikker',t4:'~forgæves',t5:'~mange'};
window.render=function(t){
  t_=t; WIRES=''; TAGS='';
  header(t); caption(t);
  $('drift').style.transform=`scale(${1+.01*Math.sin(t*.35)}) translateY(${Math.sin(t*.5)*4}px)`;
  const h=S('hook'),s6=S('s6'),c=S('cta');
  KS.forEach((k,i)=>{const a=S(k),b=i<4?S(KS[i+1]):s6;const pin=eo(seg(t,a-.45,a+.05)),pout=eio(seg(t,b-.55,b-.1));
    const vis=t>=a-.45&&t<b;
    const hw=$('how'+k);hw.style.opacity=vis?pin*(1-pout):0;hw.style.transform=`translateY(${(1-pin)*-20}px)`;
    const bd=$('bad'+k),gd=$('good'+k);const pb=eo(seg(t,a+.2,a+.7)),pg=eo(seg(t,a+.45,a+.95));
    bd.style.opacity=vis?pb*(1-pout):0;gd.style.opacity=vis?pg*(1-pout):0;
    bd.style.transform=`translateX(${(1-pb)*-80-pout*60}px) rotate(${(1-pb)*-3}deg)`;gd.style.transform=`translateX(${(1-pg)*80+pout*60}px) rotate(${(1-pg)*3}deg)`;
    const cq=W(k,CONS[k]);const pc=eo(seg(t,cq-.3,cq+.1));$('bq'+k).style.opacity=pc;$('gq'+k).style.opacity=pc;
    $('bq'+k).style.transform=`translateY(${(1-pc)*30}px)`;$('gq'+k).style.transform=`translateY(${(1-pc)*30}px)`});
  /* hook: preview strip of the five */
  const sm=$('sum'),smHook=t<S('t1')-.3, smS6=t>=s6-.4;
  sm.style.opacity=smHook?eo(seg(t,h+.2,h+.6))*(1-seg(t,S('t1')-.7,S('t1')-.3)):smS6?eo(seg(t,s6-.4,s6))*(1-.65*seg(t,c-.5,c-.1)):0;
  for(let i=0;i<5;i++){const el=$('sr'+i);const a=smHook?h+.3+i*.22:s6+i*.18;const p=eo(seg(t,a,a+.3));el.style.opacity=p;el.style.transform=`translateX(${(1-p)*-60}px)`;
    el.querySelector('.x').style.opacity=smS6?seg(t,W('s6','hver')-.2+i*.1,W('s6','hver')+.1+i*.1):0}
  /* cta */
  const sk=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,sk-.3,sk)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,sk+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent=t>tj+.35; $('fSend').style.background=sent?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent?ICON.V:ICON.arrow;
''' + tail
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/5-tjek.html', 'w').write(html)
print('ok', len(html))
