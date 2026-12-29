"""Scene 'daarlig-anmeldelse': en gul notesblok med blå linjer og rød margen. Øverst en (fiktiv) 1-stjernes anmeldelse,
nedenunder svaret, der skrives med blæk: et vredt svar streges ud og krølles sammen, mens en række kommende kunder kigger med.
Så skrives et svar på tre nummererede linjer med grøn overstregning, sendes, og kunden får besked. Til sidst en tal-række
(amerikansk undersøgelse), stemplede skabelonsvar, opsummering og kommentarfelt."""
import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Svar <em>roligt</em> – på tre linjer.</div><div class="e s">Vi kigger gratis på din hjemmeside og Google-profil og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)

CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:#EFE7DA}
#world *{font-variant-numeric:lining-nums}
#drift{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 900px}
#pad{position:absolute;left:60px;top:390px;width:960px;height:1070px;border-radius:14px 14px 22px 22px;background:#FFF7CF;
 background-image:linear-gradient(90deg,transparent 98px,#F1A5A5 98px,#F1A5A5 101px,transparent 101px),repeating-linear-gradient(180deg,transparent 0 68px,#BCD2E8 68px 70px);
 background-position:0 0,0 30px;box-shadow:0 34px 60px -34px rgba(70,50,20,.45);overflow:hidden}
#pad .bind{position:absolute;left:0;top:0;width:100%;height:58px;background:#064E3B}
#pad .bind i{position:absolute;top:18px;width:22px;height:22px;border-radius:50%;background:#D1FAE5;opacity:.6}
#rev{position:absolute;left:100px;top:478px;width:880px;height:292px;border-radius:26px;background:#fff;box-shadow:0 22px 44px -26px rgba(0,0,0,.4);opacity:0}
#rev .av{position:absolute;left:32px;top:30px;width:84px;height:84px;border-radius:50%;background:#FDE68A;color:#92400E;font:800 44px/84px ID;text-align:center}
#rev .nm{position:absolute;left:138px;top:36px;font:700 40px/1 I}
#rev .tg{position:absolute;right:28px;top:30px;font:600 22px/1 I;color:#A8A29E;border:2px solid #EEE8E1;border-radius:8px;padding:6px 10px}
#stars{position:absolute;left:138px;top:88px;display:flex;gap:6px}
#rev .dt{position:absolute;left:400px;top:96px;font:500 28px/1 I;color:var(--muted);white-space:nowrap}
#rev .tx{position:absolute;left:32px;top:156px;width:820px;font:500 40px/1.3 I;color:#292524}
#stbox{position:absolute;left:124px;top:78px;width:262px;height:62px;border-radius:14px;border:4px dashed var(--green);opacity:0}
#pen{position:absolute;left:0;top:0;width:60px;height:60px;opacity:0;z-index:6}
#rl{position:absolute;left:190px;top:800px;font:800 24px/1 I;letter-spacing:3px;color:#A16207;opacity:0}
.ink{position:absolute;left:190px;width:800px;font:600 44px/70px I;white-space:pre-wrap}
#badr{top:842px;color:#9F1239;transform-origin:300px 70px}
#badr .ln{position:relative;display:inline-block;font-size:56px}
.strike{position:absolute;left:-10px;right:-10px;top:34px;height:9px;border-radius:5px;background:var(--red);transform-origin:0 50%;transform:scaleX(0)}
#ball{position:absolute;left:0;top:0;width:150px;height:150px;opacity:0;z-index:3}
#caret{display:inline-block;width:4px;height:50px;background:#1C1917;vertical-align:-8px;margin-left:2px}
#readers{position:absolute;left:150px;top:1110px;width:780px;opacity:0}
.face{position:absolute;top:0;width:124px;height:124px;border-radius:50%;background:#F5DEC4;border:4px solid #E4C29E}
.face .eye{position:absolute;top:34px;width:30px;height:30px;border-radius:50%;background:#fff;border:3px solid #D9B48C;overflow:hidden}
.face .eye i{position:absolute;width:14px;height:14px;border-radius:50%;background:#1C1917}
.face svg{position:absolute;left:30px;top:72px}
#readers .cap{position:absolute;left:0;top:150px;width:780px;text-align:center;font:700 30px/1 I;color:#78716C}
.qcard{position:absolute;left:100px;top:1110px;width:880px;border-radius:28px;background:#fff;box-shadow:0 26px 50px -32px rgba(0,0,0,.35);padding:32px 38px 28px 38px;opacity:0;border-left:12px solid var(--dark);z-index:4}
.qcard p{font:600 44px/1.25 PF;color:var(--ink)}
.qcard small{display:block;margin-top:16px;font:600 26px/1.3 I;color:var(--muted)}
.num{position:absolute;left:96px;width:66px;height:66px;border-radius:50%;background:var(--green);color:#fff;font:800 38px/66px ID;text-align:center;opacity:0}
#g1{top:832px}#g2{top:982px}#g3{top:1222px}
#n1{top:836px}#n2{top:986px}#n3{top:1226px}
.ink.g{color:#065F46}
.mk{background-image:linear-gradient(transparent 58%,#A7F3D0 58%,#A7F3D0 92%,transparent 92%);background-repeat:no-repeat;background-size:0% 100%}
#sendb{position:absolute;left:770px;top:1372px;width:210px;height:72px;border-radius:36px;background:var(--dark);color:#fff;font:700 32px/72px I;text-align:center;opacity:0;display:flex;align-items:center;justify-content:center;gap:10px}
#notif{position:absolute;left:120px;top:400px;width:840px;height:118px;border-radius:30px;background:#1C1917;color:#fff;display:flex;align-items:center;gap:22px;padding:0 30px;font:600 34px/1.2 I;opacity:0;z-index:7;box-shadow:0 30px 50px -24px rgba(0,0,0,.6)}
#notif .bi{width:68px;height:68px;border-radius:18px;background:#047857;display:flex;align-items:center;justify-content:center;flex:none}
#stat{position:absolute;left:100px;top:820px;width:880px;height:600px;border-radius:30px;background:#fff;box-shadow:0 26px 50px -32px rgba(0,0,0,.35);opacity:0;z-index:4}
#stat .src{position:absolute;left:0;width:880px;top:34px;text-align:center;font:600 26px/1.3 I;color:var(--muted)}
#people{position:absolute;left:80px;top:100px;width:720px;height:170px;display:flex;justify-content:space-between}
#people svg{width:128px;height:170px}
#stat .big{position:absolute;left:0;width:880px;top:300px;text-align:center;font:800 130px/1 ID;color:var(--green);letter-spacing:-3px;opacity:0}
#stat .sub{position:absolute;left:60px;width:760px;top:450px;text-align:center;font:600 36px/1.3 I;color:#44403C;opacity:0}
.tp{position:absolute;left:150px;width:780px;height:150px;border-radius:24px;background:#fff;border:3px solid #E7E2DA;box-shadow:0 16px 30px -22px rgba(0,0,0,.35);padding:24px 30px;font:600 34px/1.3 I;color:#57534E;opacity:0;z-index:4}
.tp b{display:block;font:800 22px/1 I;letter-spacing:2px;color:#A8A29E;margin-bottom:10px}
#stamp{position:absolute;left:420px;top:960px;padding:14px 30px;border:7px solid var(--red);border-radius:14px;color:var(--red);font:800 64px/1 ID;letter-spacing:4px;opacity:0;z-index:5;background:rgba(255,255,255,.6)}
#sumc{position:absolute;left:90px;top:430px;width:900px;height:720px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.35);opacity:0;z-index:6}
#sumc .hd,#ctaCard .hd{height:110px;display:flex;align-items:center;gap:16px;padding:0 36px;font:700 40px/1 PF;border-bottom:3px solid #F1ECE5}
.crow{position:absolute;left:36px;width:828px;height:150px;border-radius:22px;background:#F7F5F1;display:flex;align-items:center;gap:24px;padding:0 26px;opacity:0}
.crow .n{width:64px;height:64px;border-radius:50%;background:var(--dark);color:#fff;font:800 32px/1 ID;display:flex;align-items:center;justify-content:center;flex:none}
.crow b{display:block;font:700 40px/1.1 I}.crow small{display:block;font:500 28px/1.3 I;color:var(--muted);margin-top:8px}
.crow .ok{margin-left:auto;width:60px;height:60px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;opacity:0;flex:none}
#ctaCard{position:absolute;left:90px;top:430px;width:900px;height:700px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.35);opacity:0;z-index:6}
.comment8{position:absolute;left:90px;top:1200px;width:900px;height:120px;border-radius:60px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0;box-shadow:0 20px 40px -26px rgba(0,0,0,.3);z-index:6}
'''
CHK = lambda s=34: f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
STAR = lambda i: f'<svg id="sv{i}" width="46" height="46" viewBox="0 0 24 24"><path d="M12 2.5l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.1 1.2-6.5L2.5 9.4l6.6-.9z" fill="{"#F59E0B" if i == 0 else "#E7E5E4"}"/></svg>'
PEN = '<svg width="60" height="60" viewBox="0 0 24 24"><path d="M4 20l1.2-4.6L15.8 4.8a2 2 0 012.8 0l.6.6a2 2 0 010 2.8L8.6 18.8z" fill="#FBBF24" stroke="#1C1917" stroke-width="1.3" stroke-linejoin="round"/><path d="M4 20l1.2-4.6 3.4 3.4z" fill="#1C1917"/></svg>'
BALL = '<svg width="150" height="150" viewBox="0 0 100 100"><path d="M50 6l14 9 17-2 5 16 11 12-8 15 2 17-16 7-10 13-15-6-17 3-6-16L13 63l4-16-8-14 14-10 8-14z" fill="#FFF7CF" stroke="#C9A94F" stroke-width="2.5"/><path d="M30 30l18 12-6 18 20 8M55 22l4 20 20 4M28 66l18-6M62 70l-2 14" fill="none" stroke="#C9A94F" stroke-width="2"/></svg>'
BELL = '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 16V11a6 6 0 0112 0v5l2 2H4z"/><path d="M10 21h4"/></svg>'
PERSON = lambda i: f'<svg id="pp{i}" viewBox="0 0 32 42"><circle cx="16" cy="9" r="7.5" fill="#D6D3D1"/><path d="M2 41c0-10 6-17 14-17s14 7 14 17z" fill="#D6D3D1"/></svg>'

def face(i):
    return (f'<div class="face" id="fc{i}" style="left:{i * 164}px"><div class="eye" style="left:24px"><i></i></div><div class="eye" style="left:64px"><i></i></div>'
            f'<svg width="64" height="30" viewBox="0 0 64 30"><path id="mo{i}" d="M10 14 Q32 14 54 14" fill="none" stroke="#7C4A2D" stroke-width="5" stroke-linecap="round"/></svg></div>')

TPL = 'Tak for din feedback! Vi sætter pris på alle vores kunder.'
BODY = '''<div id="world"><div id="drift">
<div id="pad"><div class="bind">''' + ''.join(f'<i style="left:{x}px"></i>' for x in (120, 300, 480, 660, 840)) + '''</div></div>
<div id="rev"><div class="av">M</div><div class="nm">Mette K.</div><div class="tg">Fiktivt eksempel</div>
<div id="stars">''' + ''.join(STAR(i) for i in range(5)) + '''</div><div id="stbox"></div><div class="dt" id="dt">for 2 dage siden</div>
<div class="tx">Kom en time for sent og tog ikke telefonen.</div></div>
<div id="rl">SVAR FRA EJEREN</div>
<div class="ink" id="badr"><span class="ln" id="bl0"><span id="bt0"></span><span class="strike" id="st0"></span></span><br><span class="ln" id="bl1"><span id="bt1"></span><span class="strike" id="st1"></span></span></div>
<div id="ball">''' + BALL + '''</div>
<div id="readers">''' + ''.join(face(i) for i in range(5)) + '''<div class="cap">Dine næste kunder</div></div>
<div class="qcard" id="q1"><p>»Del aldrig en anmelders private oplysninger, og gå ikke til personlige angreb.«</p><small>Google, tips til svar på anmeldelser (oversat)</small></div>
<div class="num" id="n1">1</div><div class="num" id="n2">2</div><div class="num" id="n3">3</div>
<div class="ink g" id="g1"></div><div class="ink g" id="g2"></div><div class="ink g" id="g3"></div>
<div id="sendb"><span id="sendt">Svar</span></div>
<div id="pen">''' + PEN + '''</div>
<div id="notif"><div class="bi">''' + BELL + '''</div><div>Mette har fået besked om dit svar</div></div>
<div id="stat"><div class="src">Amerikansk undersøgelse · BrightLocal 2026 · 1.002 forbrugere</div>
<div id="people">''' + ''.join(PERSON(i) for i in range(5)) + '''</div>
<div class="big" id="sbig">4 ud af 5</div><div class="sub" id="ssub">vil sandsynligvis bruge en virksomhed, der svarer på alle sine anmeldelser</div></div>
''' + ''.join(f'<div class="tp" id="tp{i}" style="top:{860 + i * 175}px"><b>SVAR FRA EJEREN</b><span id="tpt{i}">{TPL}</span></div>' for i in range(3)) + '''
<div id="stamp">SKABELON</div>
<div id="sumc"><div class="hd">''' + PEN.replace('width="60" height="60"','width="48" height="48"') + '''Svaret på tre linjer</div>
<div class="crow" id="sr0" style="top:140px"><div class="n">1</div><div><b>Navn og undskyld</b><small>Hej Mette, det er jeg ked af</small></div><div class="ok" id="sk0">''' + CHK(30) + '''</div></div>
<div class="crow" id="sr1" style="top:330px"><div class="n">2</div><div><b>Ærligt, og hvad du gør nu</b><small>Fremover ringer vi</small></div><div class="ok" id="sk1">''' + CHK(30) + '''</div></div>
<div class="crow" id="sr2" style="top:520px"><div class="n">3</div><div><b>En invitation til en snak</b><small>Ring til mig – og dit navn</small></div><div class="ok" id="sk2">''' + CHK(30) + '''</div></div></div>
<div id="ctaCard"><div class="hd"><div style="width:54px;height:54px;border-radius:50%;border:3px solid #E7E2DA;display:flex;align-items:center;justify-content:center;font:800 30px/1 ID;color:#1D4ED8">G</div>Gratis tjek</div>
<div class="crow" id="cr0" style="top:140px"><div class="n">1</div><div><b>Google-profil</b><small>Kategori, åbningstider, billeder</small></div><div class="ok" id="ck0">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr1" style="top:320px"><div class="n">2</div><div><b>Anmeldelser</b><small>Antal, svar og link</small></div><div class="ok" id="ck1">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr2" style="top:500px"><div class="n">3</div><div><b>Hjemmeside</b><small>Sidetitel og mobil</small></div><div class="ok" id="ck2">''' + CHK(28) + '''</div></div></div>
<div class="comment8" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
</div></div>
'''
G1 = [['Hej ', 0], ['Mette', 1], [', det er jeg virkelig ', 0], ['ked af', 1], ['.', 0]]
G2 = [['Vi blev forsinket på en anden opgave. ', 0], ['Fremover ringer vi', 1], [', hvis vi bliver forsinket.', 0]]
G3 = [['Ring til mig', 1], [', så finder vi en løsning.', 0]]
CONTENT = '''/* ================= scene content ================= */
label('pub','red','Alle kan læse svaret'); label('chg','green','Kan ændres efter dit svar'); label('half','red','Skræmmer halvdelen væk');
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
const G1=''' + str(G1) + ''', G2=''' + str(G2) + ''', G3=''' + str(G3) + ''';
const TPL=''' + repr(TPL) + ''', OWN='Hej Mette, det er jeg ked af. Ring til mig, så finder vi en løsning. – Jens';
const fade=(t,a,b,o=.4)=>eo(seg(t,a,a+o))*(1-eio(seg(t,b-o,b)));
function ink(el,parts,p,mk){const tot=parts.reduce((a,x)=>a+x[0].length,0);let n=Math.round(tot*clamp(p)),h='';
  parts.forEach(([s,m],i)=>{const k=Math.min(n,s.length);n-=k;if(k<=0&&!m)return;const sub=s.slice(0,k);
   h+=m?`<span class="mk" style="background-size:${(mk||0)*100}% 100%">${sub}</span>`:sub});
  el.innerHTML=h+(p>0&&p<1?'<span id="caret"></span>':'')}
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; Object.values(LBL).forEach(d=>d.style.opacity=0);
  header(t); caption(t);
  $('drift').style.transform=`scale(${1+.008*Math.sin(t*.35)}) translateY(${Math.sin(t*.5)*4}px)`;
  const h=S('hook'),b=S('bad'),w=S('why'),it=S('intro'),l1=S('l1'),l2=S('l2'),l3=S('l3'),la=S('later'),st=S('stat'),tp=S('tpl'),sm=S('sum'),c=S('cta');
  /* pad + review card */
  const pv=eo(seg(t,0,.5))*(1-eio(seg(t,sm-.5,sm))); $('pad').style.opacity=pv; $('pad').style.transform=`translateY(${(1-eo(seg(t,0,.5)))*40}px)`;
  const rv=eo(seg(t,.2,.8))*(1-eio(seg(t,sm-.5,sm))); const R=$('rev'); R.style.opacity=rv; R.style.transform=`translateY(${(1-eo(seg(t,.2,.8)))*40}px) rotate(${-.6}deg)`;
  $('sv0').style.transform=`scale(${1+.25*Math.sin(clamp(seg(t,.9,1.6))*Math.PI)})`;
  $('rl').style.opacity=eo(seg(t,.8,1.2))*(1-eio(seg(t,st-.5,st)));
  /* angry typing in hook (just a caret + first letters), then the real angry reply in bad */
  const B0=$('bt0'),B1=$('bt1');
  const a0=seg(t,W('bad','det'),WE('bad','ikke')), a1=seg(t,W('bad','du',2),WE('bad','umulig'));
  B0.innerHTML=typed('Det passer ikke.',a0)+(a0>0&&a0<1?'<span id="caret"></span>':''); B1.innerHTML=typed('Du var selv umulig!',a1)+(a1>0&&a1<1?'<span id="caret"></span>':'');
  if(t>W('hook','igen')-.3&&t<b+.2){const k=Math.floor((t-W('hook','igen'))*3)%2; B0.innerHTML=k?'<span id="caret"></span>':''}
  $('st0').style.transform=`scaleX(${eio(seg(t,W('why','google')-.3,W('why','google')+.2))})`;
  $('st1').style.transform=`scaleX(${eio(seg(t,W('why','google'),W('why','google')+.5))})`;
  const cr=seg(t,W('why','personen')-.2,WE('why','personen')+.3), bd=$('badr');
  bd.style.opacity=1-seg(cr,.55,.7); bd.style.transform=`scale(${lerp(1,.2,eio(cr))}) rotate(${cr*-30}deg)`;
  const ball=$('ball'), bp=seg(t,WE('why','personen')+.05,it-.1);
  ball.style.opacity=cr>.55&&bp<1?1:0; ball.style.left=lerp(310,900,eio(bp))+'px'; ball.style.top=(lerp(860,1080,bp)-Math.sin(bp*Math.PI)*260)+'px'; ball.style.transform=`rotate(${bp*400}deg) scale(${lerp(1,.6,bp)})`;
  showLabel('pub',560,720,W('hook','offentligt')-.1,W('hook','næste')-.2,()=>{const r=$('rl').getBoundingClientRect();return{x:r.right+10,y:r.top+12}});
  /* readers */
  const rd=fade(t,W('hook','næste')-.3,W('why','google')-.1,.45); $('readers').style.opacity=rd; $('readers').style.transform=`translateY(${(1-rd)*40}px)`;
  const frown=eio(seg(t,W('why','skændes')-.3,W('why','skændes')+.3));
  for(let i=0;i<5;i++){const look=Math.sin(t*1.3+i)*.5+.5;document.querySelectorAll('#fc'+i+' .eye i').forEach(e=>{e.style.left=(5+look*6)+'px';e.style.top=(2+frown*6)+'px'});
    const y=14+frown*-10,cy=14+frown*12; $('mo'+i).setAttribute('d',`M10 ${14+frown*6} Q32 ${14-frown*12} 54 ${14+frown*6}`);
    $('fc'+i).style.transform=`translateY(${Math.sin(t*2+i*1.3)*3}px)`}
  const q1=fade(t,W('why','google')-.2,it-.1,.45); $('q1').style.opacity=q1; $('q1').style.transform=`translateY(${(1-q1)*30}px)`;
  /* three numbered lines */
  const ngo=st-.4;
  [['n1',W('intro','tre')],['n2',W('intro','tre')+.2],['n3',W('intro','tre')+.4]].forEach(([id,a])=>{const el=$(id),p=seg(t,a,a+.3);el.style.opacity=clamp(p*2)*(1-seg(t,ngo,ngo+.4));el.style.transform=`scale(${lerp(.6,1,back(p))})`});
  const act=k=>{const s=S(k),e=E(k);return t>=s-.3&&t<e?1:.45};
  ['n1','n2','n3'].forEach((id,i)=>{if(t>l1-.3&&t<la){$(id).style.background=act(['l1','l2','l3'][i])===1?'var(--green)':'#6EA98F'}});
  const gOut=1-seg(t,ngo,ngo+.4);
  ink($('g1'),G1,seg(t,W('l1','hej'),WE('l1','af')),eo(seg(t,W('l1','navn')-.1,W('l1','navn')+.5))); $('g1').style.opacity=gOut;
  ink($('g2'),G2,seg(t,W('l2','vi'),WE('l2','forsinket',1)),eo(seg(t,W('l2','ringer')-.1,W('l2','ringer')+.6))); $('g2').style.opacity=gOut;
  ink($('g3'),G3,seg(t,W('l3','ring'),WE('l3','løsning')),eo(seg(t,W('l3','væk')-.1,W('l3','væk')+.5)));
  if(t>W('l3','navn')){$('g3').innerHTML+='<br>– '+typed('Jens',seg(t,W('l3','navn'),W('l3','navn')+.5))} $('g3').style.opacity=gOut;
  /* send button: with angry reply in bad (red), then with good reply */
  const sb=$('sendb'); const s1=fade(t,W('bad','umulig'),W('why','personen'),.3), s2=eo(seg(t,W('l3','navn')+.3,W('l3','navn')+.7))*(1-seg(t,ngo,ngo+.4));
  sb.style.opacity=Math.max(s1,s2); const sent=t>W('later','kunden')-.2;
  sb.style.background=s1>0&&t<it?'var(--red)':(sent?'var(--green)':'var(--dark)'); $('sendt').innerHTML=sent?ICON.V26+' Sendt':'Svar';
  sb.style.transform=`scale(${1-.08*Math.sin(clamp(seg(t,W('later','kunden')-.4,W('later','kunden')))*Math.PI)})`;
  /* notification + review can change */
  const nf=fade(t,W('later','besked')-.3,W('later','ændre')-.2,.4); $('notif').style.opacity=nf; $('notif').style.transform=`translateY(${(1-nf)*-60}px)`;
  const ch=fade(t,W('later','ændre')-.2,st-.1,.35); $('stbox').style.opacity=ch;
  $('dt').textContent=t>W('later','ændre')+.6&&t<st?'Kan opdateres':'for 2 dage siden';
  const pe=$('pen'); const pp=seg(t,W('later','ændre')-.2,st-.1); pe.style.opacity=ch; pe.style.left=(300+Math.sin(pp*9)*90)+'px'; pe.style.top=(548+Math.cos(pp*9)*6)+'px';
  showLabel('chg',520,782,W('later','ændre')+.2,st-.2,()=>{const r=$('stbox').getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom+4}});
  /* stat */
  const so=fade(t,st-.2,tp-.05,.45); $('stat').style.opacity=so; $('stat').style.transform=`translateY(${(1-so)*40}px)`;
  const s4=W('stat','4 ud af 5');
  for(let i=0;i<5;i++){const on=i<4&&t>s4-.2+i*.18; $('pp'+i).querySelectorAll('circle,path').forEach(e=>e.setAttribute('fill',on?'#047857':'#D6D3D1'));
    $('pp'+i).style.transform=`scale(${on?lerp(.85,1,back(clamp(seg(t,s4-.2+i*.18,s4+.1+i*.18)))):1})`}
  const bg=eo(seg(t,s4+.4,s4+.9)); $('sbig').style.opacity=bg; $('sbig').style.transform=`scale(${lerp(.8,1,back(bg))})`;
  $('ssub').style.opacity=eo(seg(t,W('stat','alle')-.8,W('stat','alle')-.3));
  /* template cards */
  for(let i=0;i<3;i++){const el=$('tp'+i),p=fade(t,tp+.1+i*.25,sm-.05,.4);el.style.opacity=p;el.style.transform=`translateX(${(1-p)*60}px) rotate(${(i-1)*1.2}deg)`}
  const sk=W('tpl','skabelon'), sp=seg(t,sk-.1,sk+.25); const stp=$('stamp'); stp.style.opacity=clamp(sp*3)*(1-seg(t,W('tpl','opskrift')-.3,W('tpl','opskrift')));
  stp.style.transform=`rotate(-12deg) scale(${lerp(1.8,1,eo(sp))})`;
  showLabel('half',330,1400,W('tpl','halvdelen')-.1,W('tpl','opskrift')-.3,()=>{const r=$('tp2').getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom}});
  const own=seg(t,W('tpl','opskrift'),WE('tpl','ord')), t0=$('tpt0');
  if(own>0){t0.textContent=typed(OWN,own);$('tp0').style.borderColor='var(--green)';t0.style.color='#065F46'}else{t0.textContent=TPL;$('tp0').style.borderColor='#E7E2DA';t0.style.color=''}
  [1,2].forEach(i=>{$('tp'+i).style.opacity=+$('tp'+i).style.opacity*(1-.6*seg(t,W('tpl','opskrift'),W('tpl','opskrift')+.4))});
  /* sum */
  const so2=fade(t,sm-.1,c-.05,.4); $('sumc').style.opacity=so2; $('sumc').style.transform=`translateY(${(1-so2)*40}px)`;
  const SW=[W('sum','navn'),W('sum','ærligt'),W('sum','invitation')];
  [0,1,2].forEach(i=>{const el=$('sr'+i),p=eo(seg(t,SW[i]-.25,SW[i]+.1));el.style.opacity=p*so2;el.style.transform=`translateY(${(1-p)*24}px)`;pop($('sk'+i),SW[i]+.5);$('sk'+i).style.opacity=+$('sk'+i).style.opacity*so2});
  /* cta */
  const cc=eo(seg(t,c-.2,c+.3)); $('ctaCard').style.opacity=cc; $('ctaCard').style.transform=`translateY(${(1-cc)*40}px)`;
  [0,1,2].forEach(i=>{const el=$('cr'+i),p=eo(seg(t,c+.3+i*.25,c+.65+i*.25));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*24}px)`;pop($('ck'+i),W('cta','tre')+i*.25)});
  const ks=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,ks-.3,ks)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,ks+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent2=t>tj+.35; $('fSend').style.background=sent2?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent2?ICON.V:ICON.arrow;
''' + tail
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/daarlig-anmeldelse.html', 'w').write(html)
print('ok', len(html))
