import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Er din profil sat <em>rigtigt</em> op?</div><div class="e s">Vi kigger gratis på din Google-profil og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)
CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:#FAFAF8}
#world *{font-variant-numeric:lining-nums}
#rays{position:absolute;left:-460px;top:-300px;width:2000px;height:2000px;background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(200,50,30,.045) 0deg 9deg,transparent 9deg 18deg);opacity:.9}
#drift{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 900px}
#nf{position:absolute;left:60px;top:430px;width:960px;height:150px;border-radius:28px;background:#fff;box-shadow:0 24px 50px -30px rgba(0,0,0,.35);padding:22px 34px;opacity:0}
#nf .lb{font:700 24px/1 I;letter-spacing:2px;color:var(--muted)}
#nf .val{margin-top:18px;font:700 52px/1 I;white-space:nowrap;display:flex;align-items:center;gap:14px}
#nf .ok{width:50px;height:50px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;opacity:0}
.kwd{border-radius:10px;padding:0 8px;margin-left:-8px}
#bn{position:absolute;left:60px;top:620px;width:960px;height:170px;perspective:1600px;opacity:0}
#bn .in{position:absolute;inset:0;transform-style:preserve-3d}
#bn .fc{position:absolute;inset:0;backface-visibility:hidden;border-radius:30px;display:flex;align-items:center;justify-content:center;gap:24px}
#bn .front{background:transparent}
#bn .front div{width:460px;height:170px;border-radius:30px;display:flex;align-items:center;justify-content:center;font:800 70px/1 ID;letter-spacing:4px;color:#fff;box-shadow:0 20px 40px -20px rgba(0,0,0,.45)}
#bn .back{transform:rotateX(180deg);background:var(--dark);color:#fff;font:700 62px/1.05 PF;text-align:center;padding:0 30px;box-shadow:0 20px 40px -20px rgba(0,0,0,.45)}
#bn .back em{font-style:normal;color:#FCA5A5}
#rk{position:absolute;left:60px;top:830px;width:960px;height:520px;border-radius:30px;background:#fff;box-shadow:0 24px 50px -30px rgba(0,0,0,.35);overflow:hidden;opacity:0}
#rk .hd{height:80px;display:flex;align-items:center;gap:14px;padding:0 30px;font:600 30px/1 I;color:var(--muted);border-bottom:2px solid #F1ECE5}
.rr{position:absolute;left:0;width:960px;height:108px;display:flex;align-items:center;gap:22px;padding:0 30px;border-bottom:2px solid #F1ECE5;background:#fff}
.rr .pn{width:56px;height:56px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:#78716C;flex:none;display:flex;align-items:center;justify-content:center}
.rr .pn span{transform:rotate(45deg);color:#fff;font:800 24px/1 ID}
.rr b{display:block;font:700 36px/1.1 I}.rr small{display:block;font:500 26px/1.2 I;color:var(--muted);margin-top:6px}
.rr.me{background:#ECFDF5}.rr.me .pn{background:var(--green)}
.stamp2{position:absolute;right:40px;top:22px;padding:10px 18px;border:6px solid var(--red);border-radius:14px;color:var(--red);font:800 40px/1 ID;letter-spacing:3px;opacity:0;background:rgba(255,255,255,.9)}
.gone{position:absolute;left:0;width:960px;height:108px;display:flex;align-items:center;justify-content:center;font:700 32px/1 I;color:var(--red);border:4px dashed #F3B7B0;border-radius:0;opacity:0}
.lg{position:absolute;left:60px;width:960px;height:124px;border-radius:26px;background:#fff;border:4px solid var(--green);display:flex;align-items:center;gap:24px;padding:0 30px;opacity:0;box-shadow:0 20px 40px -28px rgba(0,0,0,.3)}
.lg .n{width:64px;height:64px;border-radius:50%;background:var(--green);color:#fff;display:flex;align-items:center;justify-content:center;flex:none}
.lg b{font:800 24px/1 I;letter-spacing:1.5px;color:var(--green);width:200px;flex:none}
.lg span{font:600 36px/1.15 I}
.comment7{position:absolute;left:60px;top:1180px;width:960px;height:120px;border-radius:60px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0;box-shadow:0 20px 40px -26px rgba(0,0,0,.3)}
'''
CHK = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
RR = [('me','Hansen Byg – billig tømrer Valby','★ 4,9 · Tømrer'),('a','Tømrer Jensen','★ 4,7 · Tømrer'),('b','Nordvest Byg','★ 4,8 · Tømrer'),('c','Valby Træ & Tag','★ 4,6 · Tømrer')]
BODY = '''<div id="world"><div id="rays"></div><div id="drift">
<div id="nf"><div class="lb">FIRMANAVN PÅ GOOGLE</div><div class="val"><span id="nfv"></span><span class="caret" id="nfc"></span><div class="ok" id="nfok">''' + CHK + '''</div></div></div>
<div id="bn"><div class="in" id="bnin"><div class="fc front"><div id="bM" style="background:#1C1917">MYTE</div><div id="bS" style="background:var(--green)">SANDHED</div></div><div class="fc back" id="bnb">Det kan virke …</div></div></div>
<div id="rk"><div class="hd"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#78716C" stroke-width="2.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/></svg>tømrer valby · Google Maps</div>''' + ''.join(f'<div class="rr{" me" if k=="me" else ""}" id="rr{k}"><div class="pn"><span id="pn{k}"></span></div><div><b>{n}</b><small>{s}</small></div>{"<div class=stamp2 id=stp>SPÆRRET</div>" if k=="me" else ""}</div>' for k,n,s in RR) + '''<div class="gone" id="gone">Forsvundet fra kortet</div></div>
<div class="lg" id="lg0" style="top:700px"><div class="n">''' + CHK + '''</div><b>KATEGORI</b><span>Tømrer</span></div>
<div class="lg" id="lg1" style="top:850px"><div class="n">''' + CHK + '''</div><b>YDELSER</b><span>Tag · Vinduer · Køkken</span></div>
<div class="lg" id="lg2" style="top:1000px"><div class="n">''' + CHK + '''</div><b>SIDETITEL</b><span>Tømrer i Valby – Hansen Byg</span></div>
<div class="comment7" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
</div></div>
'''
CONTENT = '''/* ================= scene content ================= */
label('rule','red','Navnet skal stå som på skiltet'); label('exp','green','Eksperternes vurdering');
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
const ORDER0=['a','b','c','me'], ORDER1=['me','a','b','c'];
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; Object.values(LBL).forEach(d=>d.style.opacity=0);
  header(t); caption(t);
  $('drift').style.transform=`scale(${1+.01*Math.sin(t*.35)}) translateY(${Math.sin(t*.5)*4}px)`;
  $('rays').style.transform=`rotate(${t*3}deg)`;
  const h=S('hook'),s1=S('s1'),s2=S('s2'),s3=S('s3'),s4=S('s4'),c=S('cta');
  /* name field */
  const nf=$('nf'),np=eo(seg(t,h+.1,h+.5)); nf.style.opacity=np; nf.style.transform=`translateY(${(1-np)*-30}px)`;
  const full='Hansen Byg – billig tømrer Valby'; const fixed=t>s4;
  if(!fixed){const tx=typed(full,seg(t,h+.4,h+2.2));const base=tx.slice(0,10),rest=tx.slice(10);
    const red=t>W('s2','skilt');$('nfv').innerHTML=`${base}<span class="kwd" style="background:${red?'rgba(200,50,30,.12)':t>s1+.2?'rgba(16,185,129,.15)':'transparent'};color:${red?'var(--red)':''};text-decoration:${red?'line-through':'none'}">${rest}</span>`}
  else $('nfv').textContent='Hansen Byg';
  $('nfc').style.opacity=t<h+2.6&&Math.floor(t*3)%2===0?1:0; $('nfok').style.opacity=seg(t,s4,s4+.3); $('nfok').style.transform=`scale(${lerp(.5,1,back(seg(t,s4,s4+.3)))})`;
  showLabel('rule',500,590,W('s2','skilt'),s3-.3,()=>{const r=$('nfv').getBoundingClientRect();return{x:r.right-120,y:r.bottom+4}});
  /* banner */
  const bn=$('bn'),bp=eo(seg(t,h+2.4,h+2.9))*(1-seg(t,s4-.5,s4-.1)); bn.style.opacity=bp; bn.style.transform=`scale(${lerp(.85,1,back(clamp(bp)))})`;
  const pulse=t<s1?1+.04*Math.sin(t*10):1; $('bM').style.transform=`scale(${pulse})`; $('bS').style.transform=`scale(${2-pulse})`;
  const fl=eio(seg(t,W('s1','kan')-.2,W('s1','kan')+.3)); $('bnin').style.transform=`rotateX(${fl*180}deg)`;
  $('bnb').innerHTML=t<W('s2','imod')?'Det <em style="color:#6EE7B7">kan</em> virke …':'… men det er <em>imod reglerne</em>';
  $('bnb').style.background=t<W('s2','imod')?'var(--dark)':'#7F1D1D';
  /* ranking */
  const rk=$('rk'),rp=eo(seg(t,h+1.2,h+1.7))*(1-seg(t,s4-.5,s4-.1)); rk.style.opacity=rp; rk.style.transform=`translateY(${(1-rp)*40}px)`;
  const up=eio(seg(t,W('s1','kortet')-.3,W('s1','kortet')+.6)), out=eio(seg(t,W('s3','helt')-.1,W('s3','helt')+.6));
  ['me','a','b','c'].forEach(k=>{const i0=ORDER0.indexOf(k),i1=ORDER1.indexOf(k);let pos=lerp(i0,i1,up);
    if(k!=='me'&&out>0){pos=lerp(i1,i1-1,out)}const el=$('rr'+k);el.style.top=(80+pos*108)+'px';
    if(k==='me'){el.style.opacity=1-out;el.style.transform=`translateX(${out*120}px)`;el.style.filter=t>W('s3','nede')?'grayscale(1)':'none';}
    $('pn'+k).textContent=Math.round(pos)+1});
  const gn=$('gone'); gn.style.top=(80+3*108)+'px'; gn.style.opacity=seg(t,W('s3','helt')+.4,W('s3','helt')+.8);
  const sp=$('stp'),spp=seg(t,W('s2','spærre')-.05,W('s2','spærre')+.25); sp.style.opacity=spp; sp.style.transform=`rotate(-8deg) scale(${lerp(2.2,1,eo(spp))})`;
  showLabel('exp',560,1380,W('s1','~eksperter'),s2-.3,null);
  /* legit cards */
  [['lg0','kategori'],['lg1','ydelser'],['lg2','sidetitlen']].forEach(([id,w])=>{const a=W('s4',w),el=$(id),p=eo(seg(t,a-.25,a+.2));el.style.opacity=p;el.style.transform=`translateX(${(1-p)*-80}px)`});
  /* cta */
  const sk=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,sk-.3,sk)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,sk+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent=t>tj+.35; $('fSend').style.background=sent?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent?ICON.V:ICON.arrow;
''' + tail
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/myte-firmanavn.html', 'w').write(html)
print('ok', len(html))
