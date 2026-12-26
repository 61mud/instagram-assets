"""Scene for 'Hvorfor 4,7 stjerner kan slå 5,0': en stor guld-stjerneskala med bakke-kurve, anmeldelseskort, kunde-filter og søjler."""
import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Hvordan står det til med <em>dine</em> stjerner?</div><div class="e s">Vi kigger gratis på din hjemmeside og Google-profil og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)
GOLD = '#F2B01E'
STAR = lambda s, c=GOLD, extra='': f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" {extra}><path d="M12 2.2l2.95 6.2 6.8.85-5 4.7 1.3 6.75L12 17.4l-6.05 3.3 1.3-6.75-5-4.7 6.8-.85z" fill="{c}"/></svg>'
CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(1200px 900px at 50% 45%,#FFF8E8 0%,#FAF6EE 55%,#F4EEE3 100%)}
#world *{font-variant-numeric:lining-nums}
#sky{position:absolute;inset:0}
#sky svg{position:absolute;opacity:.10}
#drift{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 900px}
#big{position:absolute;left:0;width:1080px;top:430px;text-align:center;opacity:0}
#big .n{font:800 330px/1 ID;letter-spacing:-8px;color:var(--ink)}
#big .st{display:flex;justify-content:center;gap:14px;margin-top:10px}
#big .q{position:absolute;right:120px;top:-10px;width:150px;height:150px;border-radius:50%;background:var(--red);color:#fff;font:800 110px/150px ID;text-align:center;opacity:0}
#big .sub{margin-top:34px;font:600 40px/1.2 I;color:var(--muted)}
#chart{position:absolute;left:50px;top:400px;width:980px;height:1000px;border-radius:36px;background:#fff;box-shadow:0 30px 60px -34px rgba(90,60,10,.35);opacity:0}
#chart .tg{position:absolute;right:28px;top:28px;font:600 22px/1 I;color:#A8A29E;border:2px solid #EEE8E1;border-radius:8px;padding:6px 10px}
#chart .yl{position:absolute;left:30px;top:34px;font:700 34px/1 I;color:var(--ink)}
#chart .src{position:absolute;left:30px;bottom:26px;font:500 24px/1.3 I;color:var(--muted)}
#rv{position:absolute;left:0;top:0}
.pcard{position:absolute;left:90px;top:430px;width:900px;height:250px;border-radius:30px;background:#fff;box-shadow:0 26px 50px -30px rgba(0,0,0,.35);display:flex;align-items:center;gap:34px;padding:0 40px;opacity:0}
.pcard .r{font:800 130px/1 ID;letter-spacing:-3px}
.pcard .stx{display:flex;gap:6px}
.pcard small{display:block;font:600 30px/1.2 I;color:var(--muted);margin-top:12px}
.stamp{position:absolute;right:26px;top:-34px;padding:12px 20px;border:6px solid var(--red);border-radius:16px;color:var(--red);font:800 36px/1.05 ID;letter-spacing:1px;background:rgba(255,255,255,.95);opacity:0;text-align:center}
.rc{position:absolute;left:90px;width:900px;height:150px;border-radius:24px;background:#fff;box-shadow:0 18px 36px -26px rgba(0,0,0,.35);display:flex;align-items:center;gap:24px;padding:0 30px;opacity:0;border:4px solid transparent}
.rc .av{width:76px;height:76px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;color:#fff;font:800 34px/1 ID}
.rc .sx{display:flex;gap:3px}
.rc p{font:500 30px/1.25 I;color:var(--ink);margin-top:8px}
.cu{position:absolute;width:120px;height:120px;border-radius:50%;opacity:0;display:flex;align-items:center;justify-content:center}
#funnel{position:absolute;left:300px;top:760px;width:480px;height:200px;opacity:0}
#gp{position:absolute;left:240px;top:1070px;width:600px;height:250px;border-radius:30px;background:#fff;box-shadow:0 26px 50px -30px rgba(0,0,0,.35);opacity:0;padding:26px 34px}
#gp .t{font:700 32px/1 I;color:var(--muted)}
#gp .v{display:flex;align-items:center;gap:16px;margin-top:22px;font:800 110px/1 ID}
#mini{position:absolute;right:30px;top:86px;width:210px;display:flex;flex-wrap:wrap;gap:8px 10px}#mini span{width:58px;height:58px;opacity:0}
#gp .fk{position:absolute;right:24px;top:24px;font:700 20px/1 I;letter-spacing:1.5px;color:#fff;background:#A8A29E;border-radius:8px;padding:7px 10px;opacity:0}
.pbar{position:absolute;bottom:560px;width:300px;border-radius:26px 26px 10px 10px;opacity:0}
.barl{position:absolute;top:1380px;width:300px;text-align:center;font:700 34px/1.2 I;opacity:0}
#pct{position:absolute;left:470px;width:600px;white-space:nowrap;text-align:center;font:800 120px/1 ID;color:var(--green);opacity:0}
#steps{position:absolute;left:60px;top:420px;width:960px;height:980px;border-radius:36px;background:#fff;box-shadow:0 30px 60px -34px rgba(90,60,10,.35);opacity:0}
#steps .yl{position:absolute;left:34px;top:34px;font:700 34px/1 I}
#steps .tg{position:absolute;right:28px;top:28px;font:600 22px/1 I;color:#A8A29E;border:2px solid #EEE8E1;border-radius:8px;padding:6px 10px}
.sb{position:absolute;bottom:150px;width:64px;border-radius:14px 14px 6px 6px}
.sn{position:absolute;bottom:96px;width:64px;text-align:center;font:700 30px/1 I;color:var(--muted)}
#steps .xl{position:absolute;left:0;width:960px;bottom:34px;text-align:center;font:600 28px/1 I;color:var(--muted)}
.cmp{position:absolute;left:90px;width:900px;height:260px;border-radius:30px;background:#fff;box-shadow:0 26px 50px -30px rgba(0,0,0,.35);display:flex;align-items:center;gap:30px;padding:0 40px;opacity:0;border:5px solid transparent}
.cmp .r{font:800 120px/1 ID;letter-spacing:-3px;display:flex;align-items:center;gap:12px}
.cmp b{display:block;font:700 40px/1.1 I}.cmp small{display:block;font:500 30px/1.2 I;color:var(--muted);margin-top:8px}
.cmp .ok{margin-left:auto;width:84px;height:84px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;flex:none;opacity:0}
#fk2{position:absolute;left:90px;top:1330px;font:700 24px/1 I;letter-spacing:1.5px;color:#fff;background:#A8A29E;border-radius:8px;padding:8px 12px;opacity:0}
#ctaCard{position:absolute;left:90px;top:440px;width:900px;height:700px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.35);opacity:0}
#ctaCard .hd{height:110px;display:flex;align-items:center;gap:16px;padding:0 36px;font:700 38px/1 I;border-bottom:3px solid #F1ECE5}
.crow{position:absolute;left:36px;width:828px;height:150px;border-radius:22px;background:#F7F5F1;display:flex;align-items:center;gap:24px;padding:0 26px;opacity:0}
.crow .n{width:64px;height:64px;border-radius:50%;background:var(--dark);color:#fff;font:800 32px/1 ID;display:flex;align-items:center;justify-content:center;flex:none}
.crow b{display:block;font:700 40px/1.1 I}.crow small{display:block;font:500 28px/1.3 I;color:var(--muted);margin-top:8px}
.crow .ok{margin-left:auto;width:60px;height:60px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;opacity:0}
.comment8{position:absolute;left:90px;top:1200px;width:900px;height:120px;border-radius:60px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0;box-shadow:0 20px 40px -26px rgba(0,0,0,.3)}
'''
CHK = lambda s=34: f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
def stars(n, size, half=None, grey='#E7E2DA'):
    out = ''
    for i in range(5):
        out += STAR(size, GOLD if i < n else grey)
    return out
FACE_H = '<svg width="120" height="120" viewBox="0 0 60 60"><circle cx="30" cy="30" r="28" fill="{c}"/><circle cx="21" cy="25" r="3.4" fill="#fff"/><circle cx="39" cy="25" r="3.4" fill="#fff"/><path d="M19 36c3 5 7 7 11 7s8-2 11-7" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/></svg>'
FACE_N = '<svg width="120" height="120" viewBox="0 0 60 60"><circle cx="30" cy="30" r="28" fill="{c}"/><circle cx="21" cy="25" r="3.4" fill="#fff"/><circle cx="39" cy="25" r="3.4" fill="#fff"/><path d="M20 40h20" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/></svg>'
CUST = [('h', '#10B981'), ('n', '#78716C'), ('h', '#0EA5E9'), ('h', '#F59E0B'), ('n', '#A16207'), ('h', '#8B5CF6')]
REV = [(5, 'Mette', '#0EA5E9', 'Hurtigt og pænt arbejde.'), (5, 'Ali', '#10B981', 'Kom til tiden. Kan anbefales.'),
       (3, 'Jonas', '#A16207', 'Godt resultat, men en dag forsinket.'), (5, 'Sofie', '#8B5CF6', 'Rigtig glad for det nye køkken.')]
SKY = ''.join(f'<svg style="left:{x}px;top:{y}px" id="sk{i}" width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 2.2l2.95 6.2 6.8.85-5 4.7 1.3 6.75L12 17.4l-6.05 3.3 1.3-6.75-5-4.7 6.8-.85z" fill="{GOLD}"/></svg>'
              for i, (x, y, s) in enumerate([(-60, 380, 260), (820, 300, 200), (900, 1180, 300), (-90, 1350, 220), (420, 1700, 160)]))
BODY = '''<div id="world"><div id="sky">''' + SKY + '''</div><div id="drift">
<div id="big"><div class="n" id="bigN">5,0</div><div class="st">''' + stars(5, 120) + '''</div><div class="q" id="bigQ">?</div><div class="sub" id="bigS">Den perfekte karakter</div></div>
<div id="chart"><div class="yl">Lyst til at købe</div><div class="tg">Illustration</div>
<svg id="cs" width="980" height="1000" viewBox="0 0 980 1000"></svg>
<div class="src">Varer i webshops, USA · Spiegel Research Center,<br>Northwestern University</div></div>
<div class="pcard" id="pc"><div class="r">5,0</div><div><div class="stx">''' + stars(5, 64) + '''</div><small>Den perfekte karakter</small></div><div class="stamp" id="stamp">FOR GODT TIL AT<br>VÆRE SANDT?</div></div>
''' + ''.join(f'<div class="rc" id="rc{i}" style="top:{760+i*168}px"><div class="av" style="background:{c}">{n[0]}</div><div><div class="sx">{stars(k, 40)}</div><p><b>{n}</b> · {t}</p></div></div>' for i, (k, n, c, t) in enumerate(REV)) + '''
''' + ''.join(f'<div class="cu" id="cu{i}">{(FACE_H if k=="h" else FACE_N).format(c=c)}</div>' for i, (k, c) in enumerate(CUST)) + '''
<svg id="funnel" viewBox="0 0 480 200"><path d="M10 10 H470 L300 150 V195 H180 V150 Z" fill="#FEE2E2" stroke="#C8321E" stroke-width="6" stroke-linejoin="round"/><text x="240" y="72" text-anchor="middle" font-family="I" font-weight="700" font-size="34" fill="#C8321E">Kun de glade</text></svg>
<div id="gp"><div class="t">Din Google-profil</div><div class="v"><span id="gpv">5,0</span>''' + STAR(96) + '''</div><div class="fk" id="gpfk">FIKTIVT EKSEMPEL</div><div id="mini">''' + ''.join(f'<span id="mi{i}">{(FACE_H if k=="h" else FACE_N).format(c=c).replace(chr(34)+"120"+chr(34),chr(34)+"58"+chr(34))}</span>' for i,(k,c) in enumerate(CUST)) + '''</div></div>
<div class="pbar" id="bar0" style="left:160px;background:#D6CEC4"></div><div class="pbar" id="bar1" style="left:620px;background:var(--green)"></div>
<div class="barl" id="bl0" style="left:160px">0 anmeldelser</div><div class="barl" id="bl1" style="left:620px">5 anmeldelser</div>
<div id="ghost1" style="position:absolute;left:620px;width:300px;border:6px dashed #CFC6B8;border-radius:26px 26px 10px 10px;opacity:0;display:flex;align-items:center;justify-content:center;font:800 150px/1 ID;color:#D6CEC4">?</div><div id="bt" style="position:absolute;left:0;width:1080px;top:440px;text-align:center;font:700 44px/1.2 I;opacity:0">Lyst til at købe en vare<br><span style="font:500 30px/1.4 I;color:var(--muted)">Spiegel Research Center, USA</span></div><div id="pct">+270 %</div>
<div id="steps"><div class="yl">Hvor meget hver ny anmeldelse flytter</div><div class="tg">Illustration</div>
''' + ''.join(f'<div class="sb" id="sb{i}" style="left:{70+i*86}px"></div><div class="sn" style="left:{70+i*86}px">{i+1}</div>' for i in range(10)) + '''<div class="xl">Anmeldelse nr.</div></div>
<div class="cmp" id="cm0" style="top:520px"><div class="r">5,0''' + STAR(80) + '''</div><div><b>2 anmeldelser</b><small>Perfekt, men tyndt</small></div></div>
<div class="cmp" id="cm1" style="top:860px"><div class="r">4,7''' + STAR(80) + '''</div><div><b>38 anmeldelser</b><small>Fra alle kunderne</small></div><div class="ok" id="cmok">''' + CHK(46) + '''</div></div>
<div id="fk2">FIKTIVT EKSEMPEL</div>
<div id="ctaCard"><div class="hd">''' + STAR(44) + '''Gratis tjek</div>
<div class="crow" id="cr0" style="top:140px"><div class="n">1</div><div><b>Google-profil</b><small>Kategori, åbningstider, billeder</small></div><div class="ok" id="ck0">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr1" style="top:320px"><div class="n">2</div><div><b>Anmeldelser</b><small>Antal, svar og link</small></div><div class="ok" id="ck1">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr2" style="top:500px"><div class="n">3</div><div><b>Hjemmeside</b><small>Sidetitel og mobil</small></div><div class="ok" id="ck2">''' + CHK(28) + '''</div></div></div>
<div class="comment8" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
</div></div>
'''
CONTENT = '''/* ================= scene content ================= */
label('real','green','Viser, at de er ægte'); label('rule','red','Imod Googles regler'); label('first','green','De første fem flytter mest'); label('avg','green','Ægte gennemsnit');
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
/* chart geometry */
const X0=120,X1=900,YB=780,YT=200; const RX=r=>X0+(r-3)/2*(X1-X0), RY=v=>YB-v*(YB-YT);
const F=r=>r<=4.35?0.12+0.78*(1-Math.pow(1-(r-3)/1.35,2.2)):0.9-0.42*Math.pow((r-4.35)/0.65,1.7);
const STP='M12 2.2l2.95 6.2 6.8.85-5 4.7 1.3 6.75L12 17.4l-6.05 3.3 1.3-6.75-5-4.7 6.8-.85z';
function chartSVG(rm,band,red){let s=`<line x1="${X0}" y1="${YB}" x2="${X1+20}" y2="${YB}" stroke="#E7E2DA" stroke-width="5"/><line x1="${X0}" y1="${YB}" x2="${X0}" y2="${YT-40}" stroke="#E7E2DA" stroke-width="5"/>`;
  if(band>0){const a=RX(4),b=RX(4.7);s+=`<rect x="${a}" y="${YT-40}" width="${b-a}" height="${(YB-YT+40)*band}" fill="rgba(16,185,129,.14)" rx="14"/><text x="${(a+b)/2}" y="${YB-24}" text-anchor="middle" font-family="I" font-weight="700" font-size="32" fill="#047857" opacity="${band}">Toppen</text>`}
  [3,3.5,4,4.5,5].forEach(r=>{s+=`<text x="${RX(r)}" y="${YB+62}" text-anchor="middle" font-family="ID" font-weight="800" font-size="40" fill="#1C1917">${r.toFixed(1).replace('.',',')}</text><path d="${STP}" transform="translate(${RX(r)-14},${YB+80}) scale(1.15)" fill="${GOLD}"/>`});
  if(rm>3){let d='',dr='';const n=Math.round((rm-3)*60);for(let i=0;i<=n;i++){const r=3+(rm-3)*i/n;const p=`${RX(r).toFixed(1)} ${RY(F(r)).toFixed(1)}`;if(r<=4.7)d+=(d?'L':'M')+p+' ';else{if(!dr)dr='M'+`${RX(4.7).toFixed(1)} ${RY(F(4.7)).toFixed(1)} `;dr+='L'+p+' '}}
    s+=`<path d="${d}" stroke="#047857" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
    if(dr)s+=`<path d="${dr}" stroke="${red?'#C8321E':'#047857'}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
    const mx=RX(rm),my=RY(F(rm));s+=`<g transform="translate(${mx},${my})"><path d="${STP}" transform="translate(-36,-38) scale(3)" fill="${GOLD}" stroke="#fff" stroke-width=".8"/><rect x="-62" y="-120" width="124" height="60" rx="16" fill="#1C1917"/><text x="0" y="-77" text-anchor="middle" font-family="ID" font-weight="800" font-size="38" fill="#fff">${rm.toFixed(1).replace('.',',')}</text></g>`}
  return s}
const GOLD="''' + GOLD + '''";
/* customer positions */
const CX=[90,250,410,570,730,890].map(x=>x-60+0);
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; Object.values(LBL).forEach(d=>d.style.opacity=0);
  header(t); caption(t);
  $('drift').style.transform=`scale(${1+.01*Math.sin(t*.35)}) translateY(${Math.sin(t*.5)*4}px)`;
  for(let i=0;i<5;i++){$('sk'+i).style.transform=`rotate(${t*(i%2?6:-5)+i*20}deg) translateY(${Math.sin(t*.6+i)*12}px)`}
  const h=S('hook'),s1=S('s1'),s2=S('s2'),b1=S('b1'),f1=S('f1'),b2=S('b2'),f2=S('f2'),sm=S('sum'),c=S('cta');
  /* hook: big 5,0 */
  const bp=eo(seg(t,h+.05,h+.5))*(1-eio(seg(t,s1-.5,s1-.05))); const bg=$('big'); bg.style.opacity=bp; bg.style.transform=`scale(${lerp(.8,1,back(clamp(eo(seg(t,h+.05,h+.6)))))})`;
  const q=$('bigQ'),qp=seg(t,W('hook','ikke')-.1,W('hook','ikke')+.2); q.style.opacity=qp; q.style.transform=`scale(${lerp(2,1,eo(qp))}) rotate(${(1-qp)*-20}deg)`;
  $('bigS').textContent=t<W('hook','ikke')-.1?'Den perfekte karakter':'… men ikke den, folk helst køber'; $('bigS').style.color=t<W('hook','ikke')-.1?'var(--muted)':'var(--red)';
  /* s1 chart */
  const cp=eo(seg(t,s1-.3,s1+.2))*(1-eio(seg(t,s2-.4,s2+.05))); const ch=$('chart'); ch.style.opacity=cp; ch.style.transform=`translateY(${(1-cp)*40}px)`;
  if(cp>0){const st=W('s1','steg'),fa=WE('s1','falde');let rm=3;if(t>st-.2)rm=t<W('s1','toppede')?lerp(3,4,eio(seg(t,st-.2,W('s1','toppede')))):(t<W('s1','fem')?lerp(4,4.7,eio(seg(t,W('s1','toppede'),W('s1','fem')))):lerp(4.7,5,eio(seg(t,W('s1','fem'),fa))));
    $('cs').innerHTML=chartSVG(rm,eo(seg(t,W('s1','fire')-.1,W('s1','fire')+.4)),t>W('s1','fem'))}
  /* s2 perfect card + reviews */
  const pp=eo(seg(t,s2-.1,s2+.35))*(1-eio(seg(t,b1-.5,b1-.05))); const pc=$('pc'); pc.style.opacity=pp; pc.style.transform=`translateY(${(1-pp)*-30}px)`;
  const sp=seg(t,W('s2','for')-.05,W('s2','for')+.25); $('stamp').style.opacity=sp; $('stamp').style.transform=`rotate(6deg) scale(${lerp(2,1,eo(sp))})`;
  REVN.forEach((k,i)=>{const el=$('rc'+i),a=W('s2','dårlig')-1.1+i*.22,p=eo(seg(t,a,a+.35))*(1-eio(seg(t,b1-.5,b1-.05)));el.style.opacity=p;el.style.transform=`translateX(${(1-p)*80}px)`;
    if(i===2){const g=seg(t,W('s2','ægte')-.2,W('s2','ægte')+.2);el.style.borderColor=g>0?'var(--green)':'transparent';el.style.transform+=` scale(${1+.04*Math.sin(g*Math.PI)})`}});
  showLabel('real',540,1435,W('s2','ægte')-.1,b1-.5,()=>{const r=$('rc2').getBoundingClientRect();return{x:r.right-120,y:r.bottom-6}});
  /* b1/f1 customers + filter */
  const inC=t>b1-.3&&t<b2-.2, cuOut=eio(seg(t,b2-.6,b2-.15));
  const fp=eo(seg(t,W('b1','kun')-.3,W('b1','kun')+.1))*(1-eio(seg(t,f1-.1,f1+.4))); const fn=$('funnel'); fn.style.opacity=fp; fn.style.transform=`scale(${lerp(.8,1,fp)})`;
  const gpp=eo(seg(t,b1+.5,b1+.9))*(1-cuOut); const gp=$('gp'); gp.style.opacity=gpp; gp.style.transform=`translateY(${(1-gpp)*40}px)`;
  $('gpv').textContent=t>W('f1','oplevet')?'4,7':'5,0'; $('gpfk').style.opacity=seg(t,b1+.5,b1+.9);
  CUST.forEach((k,i)=>{const el=$('cu'+i),a=b1+.1+i*.1,p=eo(seg(t,a,a+.35));let x=CX[i],y=540,o=p*(1-cuOut),sc=1,f='none';
    const go1=seg(t,W('b1','kun')+.2+i*.18,W('b1','kun')+1.2+i*.18), go2=seg(t,W('f1','alle')+i*.3,W('f1','alle')+1.3+i*.3);
    if(k==='h'&&go1>0&&t<f1){const e=eio(go1);x=lerp(CX[i],480,e);y=lerp(540,1090,e);sc=lerp(1,.45,e);o*=1-seg(go1,.85,1)}
    if(k==='n'&&go1>0&&t<f1){const e=eo(seg(go1,0,.6));y=540+Math.sin(e*Math.PI)*120;f=go1>.5?'grayscale(1) opacity(.5)':'none'}
    if(t>=f1){if(go2>0){const e=eio(go2);x=lerp(CX[i],480,e);y=lerp(540,1090,e);sc=lerp(1,.45,e);o*=1-seg(go2,.85,1)}else if(k==='h'){o*=seg(t,f1,f1+.4)}}
    const arr=(t<f1?(k==='h'&&go1>=.85):go2>=.85); $('mi'+i).style.opacity=arr?1:0; $('mi'+i).style.transform=`scale(${arr?1:.5})`;
    el.style.left=x+'px';el.style.top=y+'px';el.style.opacity=inC?o:0;el.style.transform=`scale(${sc})`;el.style.filter=f});
  showLabel('rule',560,700,W('b1','positive')-.1,f1-.1,()=>{const r=$('funnel').getBoundingClientRect();return{x:r.right-60,y:r.top+30}});
  showLabel('avg',300,1360,W('f1','troværdige')-.2,b2-.6,()=>{const r=$('gp').getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom+4}});
  /* b2 bars */
  const bOut=eio(seg(t,f2-.5,f2-.05));
  const h0=150,h1=150*3.7; const g0=eo(seg(t,b2+.2,b2+.7)),g1=eo(seg(t,W('b2','~270')-.4,W('b2','~270')+.6));
  [[ 'bar0',g0*h0,g0],['bar1',g1*h1,seg(t,W('b2','~270')-.4,W('b2','~270')-.2)]].forEach(([id,hh,o])=>{const el=$(id);el.style.height=hh+'px';el.style.top=(1360-hh)+'px';el.style.bottom='auto';el.style.opacity=o*(1-bOut)});
  const gh=$('ghost1'),ghp=eo(seg(t,b2+.5,b2+1))*(1-seg(t,W('b2','~270')-.3,W('b2','~270')+.1))*(1-bOut); gh.style.opacity=ghp; gh.style.height=h1+'px'; gh.style.top=(1360-h1)+'px';
  $('bt').style.opacity=g0*(1-bOut);
  $('bl0').style.opacity=g0*(1-bOut); $('bl1').style.opacity=Math.max(ghp,seg(t,W('b2','~270')-.4,W('b2','~270')))*(1-bOut);
  const pq=seg(t,W('b2','~270')+.2,W('b2','~270')+.5); const pc2=$('pct'); pc2.style.top=(1360-h1-150)+'px'; pc2.style.opacity=pq*(1-bOut); pc2.style.transform=`scale(${lerp(.6,1,back(pq))})`;
  /* f2 diminishing steps */
  const stp=eo(seg(t,f2-.2,f2+.3))*(1-eio(seg(t,sm-.5,sm-.05))); $('steps').style.opacity=stp;
  for(let i=0;i<10;i++){const v=i<5?[1,.82,.66,.52,.4][i]:.16-(i-5)*.02;const a=f2+.2+i*.12,p=eo(seg(t,a,a+.4));const el=$('sb'+i);el.style.height=(v*540*p)+'px';
    const hot=i<5&&t>W('f2','mest')-.2; el.style.background=i<5?(hot?'var(--green)':'#6EE7B7'):'#E7E2DA'}
  showLabel('first',150,600,W('f2','mest')-.1,sm-.5,()=>{const r=$('sb2').getBoundingClientRect();return{x:r.left+32,y:r.top-12}});
  /* sum compare */
  const so=1-eio(seg(t,c-.5,c-.05));
  [['cm0',sm+.1],['cm1',W('sum','mange')-.2]].forEach(([id,a])=>{const el=$(id),p=eo(seg(t,a,a+.4));el.style.opacity=p*so;el.style.transform=`translateY(${(1-p)*40}px)`});
  $('cm0').style.filter=t>W('sum','mange')+.2?'grayscale(.9) opacity(.6)':'none'; $('cm1').style.borderColor=t>W('sum','mange')+.2?'var(--green)':'transparent';
  pop($('cmok'),W('sum','mange')+.3); $('cmok').style.opacity=+$('cmok').style.opacity*so; $('fk2').style.opacity=seg(t,sm+.1,sm+.5)*so;
  /* cta */
  const cc=eo(seg(t,c-.2,c+.3)); $('ctaCard').style.opacity=cc; $('ctaCard').style.transform=`translateY(${(1-cc)*40}px)`;
  [0,1,2].forEach(i=>{const el=$('cr'+i),p=eo(seg(t,c+.3+i*.25,c+.65+i*.25));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*24}px)`;pop($('ck'+i),W('cta','tre')+i*.25)});
  const sk=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,sk-.3,sk)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,sk+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent=t>tj+.35; $('fSend').style.background=sent?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent?ICON.V:ICON.arrow;
''' + tail
CONTENT = CONTENT.replace('/* customer positions */', 'const CUST=' + str([k for k, _ in CUST]).replace("'", '"') + '; const REVN=[0,1,2,3];\n/* customer positions */')
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/stjerner-4-7.html', 'w').write(html)
print('ok', len(html))
