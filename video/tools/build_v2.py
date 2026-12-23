import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import cta
v1 = open('video/scenes/google-5-fejl.html').read()
head = v1[:v1.index('<div id="panel" class="abs">')]
engine = v1[v1.index('<svg id="wires"></svg>'):v1.index('/* ================= scene content ================= */')]
tail_fn = v1[v1.index("  $('wires').innerHTML=WIRES;"):]

CSS = '''
.map{position:absolute;left:0;top:0;width:880px;height:260px;border-radius:20px;overflow:hidden;background:#E5ECE2}
.prow{position:absolute;left:0;width:880px;height:100px;display:flex;align-items:center;gap:20px;padding:0 10px;border-bottom:2px solid #F0EBE4}
.prow .pin{width:46px;height:46px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:var(--red);display:flex;align-items:center;justify-content:center;flex:none}
.prow .pin span{transform:rotate(45deg);color:#fff;font:800 22px/1 ID}
.prow b{display:block;font:700 40px/1.1 I}
.prow small{display:block;font:500 29px/1.3 I;color:var(--muted);margin-top:6px}
.prow .st{color:#E5A50A;letter-spacing:1px}
.prow .th{margin-left:auto;width:84px;height:72px;border-radius:12px;overflow:hidden;flex:none}
.org{position:absolute;left:0;width:880px}
.org .u{font:500 29px/1.2 I;color:var(--muted)}
.org .t{font:650 43px/1.25 I;color:var(--blue);margin-top:6px;display:inline-block}
.org .d{font:400 31px/1.4 I;color:#57534E;margin-top:6px}
.hbox{position:absolute;border:6px solid var(--green);border-radius:26px;opacity:0}
.htag{position:absolute;left:18px;top:-30px;background:var(--dark);color:#fff;font:700 30px/1 I;padding:12px 20px;border-radius:14px;white-space:nowrap}
.ad{position:absolute;left:40px;top:150px;width:880px;height:76px;border-radius:16px;border:3px dashed #C9BFB3;display:flex;align-items:center;gap:16px;padding:0 22px;font:600 28px/1 I;color:#57534E;opacity:0;background:#FFFDF8}
.ad i{font-style:normal;font:800 24px/1 I;color:#1C1917;border:2px solid #1C1917;border-radius:8px;padding:6px 10px}
.coin{position:absolute;left:380px;top:250px;width:200px;height:200px;border-radius:50%;background:#F4D27A;border:10px solid #E2B850;display:flex;align-items:center;justify-content:center;font:800 70px/1 ID;color:#8A6A12;opacity:0}
.coin svg{position:absolute;left:-30px;top:-30px}
.lpill{position:absolute;display:flex;align-items:center;gap:10px;padding:14px 20px;border-radius:16px;background:#F3F0EA;border:3px solid #E2DBD1;font:600 28px/1 I;white-space:nowrap;opacity:0}
.call{position:absolute;display:inline-flex;align-items:center;gap:12px;background:var(--green);color:#fff;font:700 32px/1 I;padding:18px 26px;border-radius:16px;opacity:0}
'''
PANEL = '''<div id="panel" class="abs">
 <div class="scene" id="sA">
  <div id="pg" class="abs" style="left:0;top:0;width:960px;height:960px;transform-origin:0 0">
   <div class="search" id="aSearch" style="top:40px;height:90px"><svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#78716C" stroke-width="2.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/></svg><span id="aQ"></span><span class="caret" id="aCaret"></span></div>
   <div class="ad" id="aAd"><i>Annonce</i> Tømrer-tilbud i hele København</div>
   <div id="gMap" class="abs" style="left:40px;top:160px;width:880px;height:570px">
    <div class="map" id="aMapBox"><svg width="880" height="260" viewBox="0 0 880 230" preserveAspectRatio="xMidYMid slice">
      <path d="M0 160 C 200 140, 300 60, 520 80 S 800 30, 880 40" stroke="#fff" stroke-width="18" fill="none"/>
      <path d="M140 0 L 260 230" stroke="#fff" stroke-width="14"/><path d="M600 0 C 580 90, 640 160, 610 230" stroke="#fff" stroke-width="14" fill="none"/>
      <path d="M0 60 L 880 120" stroke="#fff" stroke-width="8" opacity=".8"/>
      <ellipse cx="760" cy="190" rx="130" ry="60" fill="#CFE0EE"/><rect x="300" y="150" width="150" height="70" rx="16" fill="#D3E4C8"/>
      <circle id="aMe" cx="430" cy="128" r="12" fill="#2563EB" stroke="#fff" stroke-width="5" opacity="0"/>
      <g id="aRings" opacity="0"><circle cx="430" cy="128" r="60" fill="none" stroke="#2563EB" stroke-width="3" opacity=".5"/><circle cx="430" cy="128" r="120" fill="none" stroke="#2563EB" stroke-width="3" opacity=".3"/></g>
     </svg>
     <div id="mpins"></div></div>
    <div id="prows"></div>
   </div>
   <div id="gOrg" class="abs" style="left:40px;top:760px;width:880px;height:190px">
    <div class="org" id="o0" style="top:0"><div class="u">hansenbyg.dk<span id="oPath">/vinduer</span></div><div class="t" id="oTitle">Nye vinduer i <span id="oCity">Valby</span> – Hansen Byg</div><div class="d">Vi skifter vinduer i Valby og omegn.</div></div>
   </div>
   <div class="hbox" id="hMap" style="left:24px;top:144px;width:912px;height:602px"><div class="htag">Lokal SEO · Google-profil</div></div>
   <div class="hbox" id="hOrg" style="left:24px;top:744px;width:912px;height:190px"><div class="htag">Klassisk SEO · hjemmeside</div></div>
   <div class="coin" id="aCoin">kr<svg width="260" height="260" viewBox="0 0 260 260"><circle cx="130" cy="130" r="118" fill="none" stroke="#C8321E" stroke-width="16"/><path d="M48 212L212 48" stroke="#C8321E" stroke-width="16"/></svg></div>
   <div id="lpills"></div>
   <div class="call" id="aCall"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/></svg>Ring nu</div>
  </div>
 </div>
''' + cta.CTA_HTML + '''
</div>
'''
CONTENT = '''/* ================= scene content ================= */
label('gp','green','Google-profil'); label('hj','green','Hjemmeside');
label('kat','green','Kategori: Tømrer'); label('afs','green','Afstand til kunden'); label('anm','green','Anmeldelser');
label('side','green','Egen side pr. ydelse'); label('by','green','Bynavn'); label('lnk','green','Links fra andre sider');
label('buy','red','Kan ikke købes'); label('src','green','Kilde: Google');
''' + cta.CTA_SETUP + '''
const BIZ=[['A','Hansen Byg','4,9','38',PHOTO_A()],['B','Tømrer Jensen','4,6','21',PHOTO_B()],['C','Nordvest Byg','4,8','12',PHOTO_C()]];
function PHOTO_A(){return '<svg width="100%" height="100%" viewBox="0 0 100 80" preserveAspectRatio="xMidYMid slice"><rect width="100" height="80" fill="#CFE0EE"/><path d="M15 50L50 22l35 28z" fill="#A0522D"/><rect x="24" y="48" width="52" height="32" fill="#F1E3CF"/></svg>'}
function PHOTO_B(){return '<svg width="100%" height="100%" viewBox="0 0 100 80" preserveAspectRatio="xMidYMid slice"><rect width="100" height="80" fill="#EFE6DA"/><rect x="28" y="14" width="44" height="52" fill="#fff" stroke="#8C7B6B" stroke-width="5"/></svg>'}
function PHOTO_C(){return '<svg width="100%" height="100%" viewBox="0 0 100 80" preserveAspectRatio="xMidYMid slice"><rect width="100" height="80" fill="#E8EEE3"/><rect x="10" y="44" width="80" height="36" fill="#B08968"/></svg>'}
$('prows').innerHTML=BIZ.map((b,i)=>`<div class="prow" id="pr${i}" style="top:${272+i*100}px"><div class="pin"><span>${b[0]}</span></div><div><b>${b[1]}</b><small><span id="pst${i}">${b[2]} <span class="st">★★★★★</span> (${b[3]})</span> · <span id="pcat${i}">Tømrer</span> · Valby</small></div><div class="th">${b[4]}</div></div>`).join('');
const PINXY=[[200,70],[520,150],[700,62]];
$('mpins').innerHTML=PINXY.map((p,i)=>`<div class="abs" id="mp${i}" style="left:${p[0]-20}px;top:${p[1]-46}px"><div class="pin" style="width:40px;height:40px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:#C8321E;display:flex;align-items:center;justify-content:center"><span style="transform:rotate(45deg);color:#fff;font:800 20px/1 ID">${BIZ[i][0]}</span></div></div>`).join('');
const LP=[['Lokalavisen',60],['Leverandøren',330],['Brancheforeningen',600]];
$('lpills').innerHTML=LP.map((l,i)=>`<div class="lpill" id="lp${i}" style="left:${l[1]}px;top:560px"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#57534E" stroke-width="2.4" stroke-linecap="round"><path d="M10 14a4 4 0 005.7 0l3-3a4 4 0 00-5.7-5.7l-1 1M14 10a4 4 0 00-5.7 0l-3 3a4 4 0 005.7 5.7l1-1"/></svg>${l[0]}</div>`).join('');
const cen=el=>()=>{const r=$(el).getBoundingClientRect();return{x:r.left+r.width/2,y:r.top+r.height/2}};
const bot=(el,fx=.5)=>()=>{const r=$(el).getBoundingClientRect();return{x:r.left+r.width*fx,y:r.bottom+4}};

window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; Object.values(LBL).forEach(d=>d.style.opacity=0);
  header(t); caption(t);
  const pp=eo(seg(t,0,.45)); $('panel').style.opacity=pp; $('panel').style.transform=`translateY(${(1-pp)*40}px)`;
  if(scene('sA',0,S('cta'))){
    const h=S('hook');
    $('aQ').textContent=typed('tømrer valby',seg(t,h+.2,h+1.2)); $('aCaret').style.opacity=t<h+1.7&&Math.floor(t*3)%2===0?1:0;
    /* group visibility per phase */
    const s3=S('s3'), s4=S('s4'), s5=S('s5'), s6=S('s6');
    const mapIn=eo(seg(t,h+1.3,h+1.7));
    const mapDim = t<S('s2')-.3?1 : t<s3-.4? lerp(1,.3,seg(t,S('s2')-.3,S('s2'))) : t<s4-.4? lerp(.3,1,seg(t,s3-.6,s3-.2)) : t<s5-.4? lerp(1,0,seg(t,s4-.6,s4-.2)) : lerp(0,1,seg(t,s5-.6,s5-.2));
    $('gMap').style.opacity=mapIn*mapDim;
    const orgIn=eo(seg(t,h+2.2,h+2.6));
    const orgDim = t<W('s1','kort')? 1 : t<S('s2')-.4? lerp(1,.3,seg(t,W('s1','kort'),W('s1','kort')+.4)) : t<s3-.4? lerp(.3,1,seg(t,S('s2')-.6,S('s2')-.2)) : t<s4-.4? lerp(1,0,seg(t,s3-.6,s3-.2)) : t<s5-.4? 1 : t<s6-.4? lerp(1,0,seg(t,s5-.6,s5-.2)) : lerp(0,1,seg(t,s6-.6,s6-.2));
    $('gOrg').style.opacity=orgIn*orgDim;
    BIZ.forEach((b,i)=>{const p=eo(seg(t,h+1.5+i*.15,h+1.85+i*.15));$('pr'+i).style.opacity=p;$('pr'+i).style.transform=`translateX(${(1-p)*30}px)`;
      const pm=seg(t,h+1.5+i*.15,h+1.8+i*.15);$('mp'+i).style.opacity=pm;$('mp'+i).style.transform=`translateY(${(1-back(pm))*-20}px)`});
    /* org position: moves up in s4 */
    const up=eio(seg(t,s4-.6,s4-.1))*(1-eio(seg(t,s5-.6,s5-.1)));
    $('gOrg').style.top=lerp(760,190,up)+'px'; $('gOrg').style.transform=`scale(${lerp(1,1.04,up)})`;
    /* map shift for ad in s5 */
    const adp=eo(seg(t,W('s5','over')-.2,W('s5','over')+.2))*(1-seg(t,s6-.5,s6-.1));
    $('aAd').style.opacity=adp; $('gMap').style.top=lerp(160,250,adp)+'px';
    /* highlight boxes */
    const hm = t<W('s1','kort')?0 : t<S('s2')-.4? seg(t,W('s1','kort'),W('s1','kort')+.3) : t<s6-.4? 1-seg(t,S('s2')-.6,S('s2')-.3) : seg(t,W('s6','kortet')-.1,W('s6','kortet')+.2);
    $('hMap').style.opacity=hm; $('hMap').style.transform=`scale(${lerp(.97,1,eo(clamp(hm)))})`;
    const ho = t<W('s2','almindelige')?0 : t<s3-.4? seg(t,W('s2','almindelige'),W('s2','almindelige')+.3) : t<s6-.4? 1-seg(t,s3-.6,s3-.3) : seg(t,W('s6','ringe')-.1,W('s6','ringe')+.2);
    $('hOrg').style.opacity=ho; $('hOrg').style.transform=`scale(${lerp(.97,1,eo(clamp(ho)))})`;
    $('hOrg').style.top=lerp(744,174,up)+'px';
    /* s1/s2 labels */
    showLabel('gp',580,1250,W('s1','~google-profil'),S('s2')-.4,()=>{const r=$('pr0').getBoundingClientRect();return{x:r.left+280,y:r.bottom-6}});
    showLabel('hj',600,1360,W('s2','hjemmeside'),s3-.4,()=>{const r=$('oTitle').getBoundingClientRect();return{x:r.right-60,y:r.bottom+6}});
    /* s3: category, distance, reviews */
    const me=seg(t,W('s3','tæt')-.1,W('s3','tæt')+.3)*(1-seg(t,s4-.6,s4-.3));
    $('aMe').setAttribute('opacity',me); $('aRings').setAttribute('opacity',me); $('aRings').style.transformOrigin='430px 128px'; $('aRings').style.transform=`scale(${.6+.4*((t*0.8)%1)})`;
    showLabel('kat',80,1160,W('s3','kategori'),s4-.4,bot('pcat0'));
    showLabel('afs',380,1240,W('s3','tæt'),s4-.4,()=>{const r=$('aMe').getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom+4}});
    showLabel('anm',560,1320,W('s3','anmeldelser'),s4-.4,bot('pst1',.6));
    const gl=seg(t,W('s3','anmeldelser'),W('s3','anmeldelser')+.3)*(1-seg(t,s4-.6,s4-.3));
    BIZ.forEach((b,i)=>{$('pst'+i).style.background=gl>0?`rgba(229,165,10,${.18*gl})`:'transparent';$('pst'+i).style.borderRadius='8px'});
    /* s4: page, city, links */
    showLabel('side',560,540,W('s4','side'),s5-.4,()=>{const r=$('oPath').getBoundingClientRect();return{x:r.right+8,y:r.top+r.height/2}});
    showLabel('by',420,830,W('s4','byen'),s5-.4,bot('oCity'));
    LP.forEach((l,i)=>{const a=W('s4','linker')+i*.15,el=$('lp'+i);const p=seg(t,a,a+.3)*(1-seg(t,s5-.6,s5-.3));el.style.opacity=p;el.style.transform=`translateY(${(1-eo(p))*30}px)`;
      if(p>.05){const r=el.getBoundingClientRect(),o=$('o0').getBoundingClientRect();WIRES+=`<g opacity="${p}"><path d="M${r.left+r.width/2} ${r.top} L ${o.left+220+i*200} ${o.bottom+6}" stroke="#047857" stroke-width="3" stroke-dasharray="8 8" fill="none"/><circle cx="${o.left+220+i*200}" cy="${o.bottom+6}" r="7" fill="#fff" stroke="#047857" stroke-width="3"/></g>`}});
    showLabel('lnk',280,1130,W('s4','linker')+.5,s5-.4,null);
    /* s5: ad, coin, source */
    const co=$('aCoin'),cp2=seg(t,W('s5','ikke')-.1,W('s5','ikke')+.3)*(1-seg(t,s6-.6,s6-.3)); co.style.opacity=cp2; co.style.transform=`scale(${lerp(.6,1,back(clamp(cp2)))})`; co.style.top=lerp(270,350,adp)+'px';
    showLabel('buy',600,820,W('s5','ikke')+.2,s6-.4,()=>{const r=co.getBoundingClientRect();return{x:r.right,y:r.top+r.height/2}});
    showLabel('src',330,1270,W('s5','selv'),s6-.4,null);
    /* s6: call button */
    const cl=$('aCall'),cpp=seg(t,W('s6','ringe'),W('s6','ringe')+.3); cl.style.opacity=cpp; cl.style.left='660px'; cl.style.top='856px'; cl.style.transform=`scale(${lerp(.6,1,back(clamp(cpp)))})`;
  }
''' + cta.CTA_RENDER + tail_fn

html = head.replace('/* caption */', CSS + '/* caption */') + PANEL + engine + CONTENT
html = html.replace('<title>', '<title>')
open('video/scenes/seo-vs-lokal-seo.html', 'w').write(html)
print('written', len(html))
