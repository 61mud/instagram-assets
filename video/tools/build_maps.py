import sys, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
random.seed(7)
W, H = 2400, 3200
# --- procedural map canvas ---
svg = [f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">',
       f'<rect width="{W}" height="{H}" fill="#F2EFE9"/>']
for gx in range(0, W, 180):            # city blocks
    for gy in range(0, H, 160):
        if random.random() < .82:
            c = random.choice(['#E8E3DA', '#EAE5DC', '#E5E0D6'])
            svg.append(f'<rect x="{gx+16}" y="{gy+16}" width="{148}" height="{128}" rx="10" fill="{c}"/>')
for (x, y, w, h) in [(560, 900, 520, 300), (1700, 2200, 380, 420), (300, 2500, 420, 260), (1500, 600, 300, 200)]:
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="40" fill="#CFE5C4"/>')
svg.append('<path d="M1750 1050 C 2050 980, 2350 1150, 2400 1300 L 2400 1900 C 2200 1800, 1900 1700, 1820 1450 Z" fill="#B9DAEC"/>')
for gx in range(0, W, 180):
    svg.append(f'<rect x="{gx-6}" y="0" width="12" height="{H}" fill="#fff"/>')
for gy in range(0, H, 160):
    svg.append(f'<rect x="0" y="{gy-6}" width="{W}" height="12" fill="#fff"/>')
svg.append('<path d="M0 2900 C 700 2500, 1100 1900, 1500 1500 S 2200 600, 2400 300" stroke="#F6DFA0" stroke-width="40" fill="none"/>')
svg.append('<path d="M0 2900 C 700 2500, 1100 1900, 1500 1500 S 2200 600, 2400 300" stroke="#FBEFC8" stroke-width="26" fill="none"/>')
svg.append('<path d="M200 0 C 400 900, 900 1500, 1000 3200" stroke="#fff" stroke-width="30" fill="none"/>')
for (x, y, t) in [(1240, 1250, 'VALBY'), (760, 2150, 'VANLØSE'), (1900, 820, 'FREDERIKSBERG'), (600, 700, 'BRØNSHØJ')]:
    svg.append(f'<text x="{x}" y="{y}" font-family="I" font-weight="700" font-size="44" letter-spacing="8" fill="#A8A29E" text-anchor="middle">{t}</text>')
svg.append('<g id="mLinks" opacity="0"></g><g id="mDist" opacity="0"></g></svg>')
SVG = ''.join(svg)

CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:#F2EFE9}
#cam{position:absolute;left:0;top:0;width:2400px;height:3200px;transform-origin:0 0}
.bandT{position:absolute;left:0;top:0;width:1080px;height:420px;background:linear-gradient(var(--bg) 78%,rgba(250,250,248,0))}
.bandB{position:absolute;left:0;top:1400px;width:1080px;height:520px;background:linear-gradient(rgba(250,250,248,0),var(--bg) 16%)}
.mpin{position:absolute;width:0;height:0}
.mpin .p{position:absolute;left:-30px;top:-74px;width:60px;height:60px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:var(--red);box-shadow:0 6px 14px -4px rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center}
.mpin .p span{transform:rotate(45deg);color:#fff;font:800 28px/1 ID}
.mpin.me .p{background:var(--green);width:76px;height:76px;left:-38px;top:-94px}
.mpin .nm{position:absolute;left:46px;top:-90px;background:#fff;border-radius:14px;padding:10px 16px;font:700 30px/1 I;white-space:nowrap;box-shadow:0 6px 16px -8px rgba(0,0,0,.3)}
.seeker{position:absolute;width:0;height:0}
.seeker i{position:absolute;left:-20px;top:-20px;width:40px;height:40px;border-radius:50%;background:#2563EB;border:7px solid #fff;box-shadow:0 0 0 14px rgba(37,99,235,.2)}
.chip3{position:absolute;top:560px;width:300px;height:230px;border-radius:30px;background:#fff;box-shadow:0 20px 40px -20px rgba(0,0,0,.35);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;font:700 38px/1 I;opacity:0}
.chip3 .ci{width:96px;height:96px;border-radius:50%;display:flex;align-items:center;justify-content:center}
#sheet{position:absolute;left:60px;top:1100px;width:960px;height:280px;border-radius:32px;background:#fff;box-shadow:0 24px 50px -24px rgba(0,0,0,.4);opacity:0}
#sheet .q{position:absolute;left:40px;top:34px;font:600 30px/1 I;color:var(--muted)}
#sheet .rk{position:absolute;left:40px;top:84px;font:800 150px/1 ID;letter-spacing:-4px}
#sheet .nm2{position:absolute;left:300px;top:110px;font:700 46px/1.1 I}
#sheet .sub{position:absolute;left:300px;top:172px;font:500 30px/1.3 I;color:var(--muted)}
#sheet .ex{position:absolute;right:34px;top:30px;font:600 24px/1 I;color:#A8A29E;border:2px solid #E7E2DA;border-radius:10px;padding:8px 12px}
.card{position:absolute;left:60px;top:440px;width:700px;border-radius:30px;background:#fff;box-shadow:0 24px 50px -24px rgba(0,0,0,.4);padding:34px 36px;opacity:0}
.card h3{font:700 40px/1.1 PF;margin-bottom:20px}
.crow{display:flex;align-items:center;gap:20px;height:96px;border-top:2px solid #F1ECE5;font:600 34px/1.2 I}
.crow small{display:block;font:500 26px/1.2 I;color:var(--muted);margin-top:4px}
.crow .ok{margin-left:auto;width:52px;height:52px;opacity:0}
.coin2{position:absolute;left:380px;top:560px;width:320px;height:320px;border-radius:50%;background:#F4D27A;border:14px solid #E2B850;display:flex;align-items:center;justify-content:center;font:800 110px/1 ID;color:#8A6A12;opacity:0;box-shadow:0 30px 60px -30px rgba(0,0,0,.4)}
.coin2 svg{position:absolute;left:-44px;top:-44px}
#ctaCard{position:absolute;left:60px;top:430px;width:960px;border-radius:32px;background:#fff;box-shadow:0 24px 50px -24px rgba(0,0,0,.4);padding:34px 30px 30px;opacity:0}
#ctaCard h3{font:700 44px/1.1 PF;margin:0 0 20px 6px}
#ctaCard .frow{position:relative;left:0;width:auto;margin-top:16px}
.comment2{position:absolute;left:60px;top:1180px;width:960px;height:120px;border:3px solid #DDD5CB;border-radius:60px;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;background:#fff;opacity:0}
'''
BODY = '''<div id="world"><div id="cam">''' + SVG + '''<div id="pins"></div></div>
 <div class="seeker" id="seeker" style="opacity:0"><i></i></div>
 <div class="bandT"></div><div class="bandB"></div>
 <div class="chip3" id="c0" style="left:60px"><div class="ci" style="background:#E7F3EE"><svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#047857" stroke-width="2.4"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5" fill="#047857"/></svg></div>Relevans</div>
 <div class="chip3" id="c1" style="left:390px"><div class="ci" style="background:#E8EFFD"><svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2.4" stroke-linecap="round"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0119 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg></div>Afstand</div>
 <div class="chip3" id="c2" style="left:720px"><div class="ci" style="background:#FDF3DC"><svg width="56" height="56" viewBox="0 0 24 24" fill="#E5A50A"><path d="M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.4L12 17.2l-5.7 3.1 1.2-6.4L2.8 9.5l6.4-.8z"/></svg></div>Kendthed</div>
 <div id="sheet"><div class="q">Placering for »tømrer valby«</div><div class="ex">Eksempel</div><div class="rk" id="rk">#7</div><div class="nm2">Hansen Byg</div><div class="sub" id="rkSub">★ 4,9 · <span id="rkN">6</span> anmeldelser</div></div>
 <div class="card" id="cRel"><h3>Din Google-profil</h3>
   <div class="crow">Kategori<small style="margin-left:14px">Tømrer</small><div class="ok" id="k0"></div></div>
   <div class="crow">Ydelser<small style="margin-left:14px">Vinduer · Tag · Køkken</small><div class="ok" id="k1"></div></div>
   <div class="crow">Åbningstider<small style="margin-left:14px;color:var(--green)">Åbent nu</small><div class="ok" id="k2"></div></div></div>
 <div class="card" id="cKen"><h3>Kendthed</h3>
   <div class="crow">Anmeldelser<small style="margin-left:14px">★ 4,9 · <span id="kN">6</span></small><div class="ok" id="k3"></div></div>
   <div class="crow">Svar på alle<small style="margin-left:14px">»Tak, Mette!«</small><div class="ok" id="k4"></div></div>
   <div class="crow">Links til hjemmesiden<small style="margin-left:14px">lokale sider</small><div class="ok" id="k5"></div></div></div>
 <div class="coin2" id="coin">kr<svg width="408" height="408" viewBox="0 0 408 408"><circle cx="204" cy="204" r="186" fill="none" stroke="#C8321E" stroke-width="22"/><path d="M72 336L336 72" stroke="#C8321E" stroke-width="22"/></svg></div>
 <div id="ctaCard"><h3>Gratis tjek af din profil</h3><div id="fRows"></div></div>
 <div class="comment2" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
</div>
'''
CONTENT = '''/* ================= scene content ================= */
label('far','red','Langt væk'); label('ikke','red','Kan ikke ændres'); label('buy','red','Kan ikke købes');
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
const FROWS=[['Kategori og ydelser','Passer profilen til søgningen?'],['Anmeldelser og svar','Hvor mange, og svarer du?'],['Hjemmesiden','Bynavn, sidetitel, links']];
$('fRows').innerHTML=FROWS.map((r,i)=>`<div class="frow" id="fR${i}"><div class="n">${i+1}</div><div><b>${r[0]}</b><small>${r[1]}</small></div><div class="ok" id="fK${i}">${ICON.V26}</div></div>`).join('');
['k0','k1','k2','k3','k4','k5'].forEach(id=>{$(id).innerHTML=`<div style="width:52px;height:52px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center">${ICON.V26}</div>`});
const ME=[1300,1500];
const COMP=[[1150,1380],[1420,1330],[1250,1650],[1500,1580],[1080,1560],[1390,1720]];
const NEAR=[[760,2240],[900,2380],[640,2380]];
$('pins').innerHTML=COMP.map((p,i)=>`<div class="mpin" id="cp${i}" style="left:${p[0]}px;top:${p[1]}px"><div class="p"><span>${i+1}</span></div></div>`).join('')
 +NEAR.map((p,i)=>`<div class="mpin" id="np${i}" style="left:${p[0]}px;top:${p[1]}px;opacity:0"><div class="p" style="background:#78716C"><span></span></div></div>`).join('')
 +`<div class="mpin me" id="mePin" style="left:${ME[0]}px;top:${ME[1]}px"><div class="p"><span>7</span></div><div class="nm" id="meNm">Hansen Byg</div></div>`;
const SEEK=[760,2310];
/* camera keyframes: [time, centerX, centerY, scale] */
function camKeys(){return [
 [0,1300,1450,.62],[S('hook')+2.2,1300,1520,1.05],[S('s1')-.4,1300,1520,1.05],[S('s2')+.6,1050,1950,.5],[S('s3')-.6,1050,1950,.5],[S('s3')+.4,1420,1370,.95],
 [S('s5')-.4,1420,1370,.95],[S('s5')+.4,1300,1500,.75],[S('cta')-.4,1300,1500,.75],[S('cta')+.6,1300,1500,.6]]}
let CK=null;
function camera(t){CK=CK||camKeys();let i=0;while(i<CK.length-1&&t>CK[i+1][0])i++;const a=CK[i],b=CK[Math.min(i+1,CK.length-1)];
  const p=b===a?1:eio(clamp((t-a[0])/(b[0]-a[0])));const x=lerp(a[1],b[1],p),y=lerp(a[2],b[2],p),s=lerp(a[3],b[3],p);
  CAM={tx:540-x*s,ty:900-y*s,s};$('cam').style.transform=`translate(${CAM.tx}px,${CAM.ty}px) scale(${s})`;return s}
let CAM={tx:0,ty:0,s:1};
const rankAt=t=>t<W('s3','opdateret')+.3?7:t<W('s4','linker')+.4?5:3;
function setRank(t){const r=rankAt(t);$('rk').textContent='#'+r;$('rk').style.color=r===7?'var(--red)':r===5?'var(--orange)':'var(--green)';
  $('mePin').querySelector('span').textContent=r;}

window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; Object.values(LBL).forEach(d=>d.style.opacity=0);
  header(t); caption(t);
  const s=camera(t);
  document.querySelectorAll('.mpin').forEach(el=>{el.style.transform=`scale(${1/s})`});
  const h=S('hook');
  COMP.forEach((p,i)=>{const pp=seg(t,h+.3+i*.12,h+.6+i*.12);const el=$('cp'+i);el.style.opacity=pp;el.querySelector('.p').style.transform=`rotate(-45deg) translate(${(1-back(pp))*-14}px,${(1-back(pp))*14}px)`});
  const mp=seg(t,h+1.2,h+1.6); $('mePin').style.opacity=mp; $('meNm').style.opacity=seg(t,h+1.5,h+1.8);
  const grow=eo(seg(t,W('s4','linker'),W('s4','linker')+.5)); $('mePin').querySelector('.p').style.transform=`rotate(-45deg) scale(${1+.25*grow})`;
  /* sheet */
  const sh=$('sheet'),shp=eo(seg(t,W('hook','syv')-.3,W('hook','syv')+.1))*(1-seg(t,S('cta')-.5,S('cta')-.1));
  sh.style.opacity=shp; sh.style.transform=`translateY(${(1-shp)*60}px)`; setRank(t);
  const bump=Math.max(0,1-Math.abs(t-(W('s3','opdateret')+.3))*3)+Math.max(0,1-Math.abs(t-(W('s4','linker')+.4))*3);
  $('rk').style.transform=`scale(${1+.18*bump})`; $('rk').style.transformOrigin='left center';
  /* s1 chips */
  [['c0','passer'],['c1','tæt'],['c2','kendt']].forEach(([id,w],i)=>{const el=$(id),p=seg(t,W('s1',w)-.15,W('s1',w)+.2)*(1-seg(t,S('s2')-.6,S('s2')-.2));
    el.style.opacity=clamp(p*2);el.style.transform=`translateY(${(1-eo(p))*40}px) scale(${lerp(.8,1,back(p))})`});
  /* s2 distance */
  const dIn=seg(t,S('s2')+.2,S('s2')+.6)*(1-seg(t,S('s3')-.6,S('s3')-.2));
  const sk=$('seeker'); sk.style.opacity=dIn; sk.style.left=(CAM.tx+SEEK[0]*s)+'px'; sk.style.top=(CAM.ty+SEEK[1]*s)+'px';
  NEAR.forEach((p,i)=>{const pp=seg(t,W('s2','tættere')-.2+i*.12,W('s2','tættere')+.1+i*.12)*(1-seg(t,S('s3')-.6,S('s3')-.2));$('np'+i).style.opacity=pp});
  $('mDist').setAttribute('opacity',dIn);
  $('mDist').innerHTML=`<path d="M${SEEK[0]} ${SEEK[1]} L ${ME[0]} ${ME[1]}" stroke="#C8321E" stroke-width="${8/s}" stroke-dasharray="${26/s} ${18/s}" fill="none"/>`;
  showLabel('far',600,1150,W('s2','~byen'),S('s3')-.4,()=>{const r=$('mePin').getBoundingClientRect();return{x:r.left-4,y:r.top+10}});
  showLabel('ikke',90,1020,W('s2','glemme'),S('s3')-.4,null);
  /* s3 relevance card */
  const cr=$('cRel'),crp=eo(seg(t,S('s3')+.1,S('s3')+.5))*(1-seg(t,S('s4')-.5,S('s4')-.1)); cr.style.opacity=crp; cr.style.transform=`translateX(${(1-crp)*-80}px)`;
  [['k0','kategori'],['k1','ydelser'],['k2','opdateret']].forEach(([id,w])=>pop($(id),W('s3',w)));
  /* s4 prominence card + links */
  const ck=$('cKen'),ckp=eo(seg(t,S('s4')+.1,S('s4')+.5))*(1-seg(t,S('s5')-.5,S('s5')-.1)); ck.style.opacity=ckp; ck.style.transform=`translateX(${(1-ckp)*-80}px)`;
  [['k3','anmeldelser'],['k4','dem'],['k5','linker']].forEach(([id,w])=>pop($(id),W('s4',w)));
  const n=Math.round(lerp(6,31,eio(seg(t,W('s4','anmeldelser'),W('s4','anmeldelser')+1.2)))); $('kN').textContent=n; $('rkN').textContent=n;
  const lk=seg(t,W('s4','linker')-.2,W('s4','linker')+.3)*(1-seg(t,S('s5')-.5,S('s5')-.1)); $('mLinks').setAttribute('opacity',lk);
  $('mLinks').innerHTML=[[1700,1250],[1650,1800],[1950,1500]].map(([x,y])=>`<path d="M${x} ${y} L ${ME[0]+40} ${ME[1]-40}" stroke="#047857" stroke-width="${7/s}" stroke-dasharray="${20/s} ${14/s}"/><circle cx="${x}" cy="${y}" r="${30/s}" fill="#047857"/><circle cx="${x}" cy="${y}" r="${14/s}" fill="#fff"/>`).join('');
  /* s5 coin */
  const co=$('coin'),cp2=seg(t,W('s5','betale')-.1,W('s5','betale')+.3)*(1-seg(t,S('cta')-.5,S('cta')-.1)); co.style.opacity=cp2; co.style.transform=`scale(${lerp(.6,1,back(clamp(cp2)))})`;
  showLabel('buy',640,930,W('s5','betale')+.3,S('cta')-.4,()=>{const r=co.getBoundingClientRect();return{x:r.right-30,y:r.top+r.height*.7}});
  /* cta */
  const cc=$('ctaCard'),ccp=eo(seg(t,S('cta')-.1,S('cta')+.4)); cc.style.opacity=ccp; cc.style.transform=`translateY(${(1-ccp)*60}px)`;
  const tre=W('cta','tre'),sk2=W('cta','skriv'),tj=WE('cta','tjek');
  FROWS.forEach((r,i)=>{const el=$('fR'+i),p=eo(seg(t,S('cta')+.3+i*.25,S('cta')+.65+i*.25));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*24}px)`;pop($('fK'+i),tre+i*.25)});
  const cmt=$('fComment'),cp3=eo(seg(t,sk2-.3,sk2)); cmt.style.opacity=cp3; cmt.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,sk2+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent=t>tj+.35; $('fSend').style.background=sent?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent?ICON.V:ICON.arrow;
''' + tail
CTA_CSS_FROW = '''.frow{position:absolute;left:30px;width:800px;height:150px;border-radius:20px;background:#F7F5F1;display:flex;align-items:center;gap:24px;padding:0 26px}'''
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/google-maps-placering.html', 'w').write(html)
print('ok', len(html))
