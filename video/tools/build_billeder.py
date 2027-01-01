"""Scene 'billeder-langsom': et billede fra kameraet, der er for stort til telefonen og krymper (lineal + vægt-mærke),
en tidslinje med Googles grænser, filkort der skifter til det nyere format, en lang mobilside der rulles med
pladsholdere, der venter, et stiliseret hastighedstest-kort og en tjekliste. Eksempeltal er mærket som eksempler."""
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Er <em>din</em> side hurtig nok?</div><div class="e s">Vi kigger gratis på din hjemmeside og Google-profil og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)


def photo(w, h, cls=''):
    """A simple illustrated photo: sky, sun, a house with a new roof, a tree, grass."""
    return (f'<svg class="{cls}" width="{w}" height="{h}" viewBox="0 0 300 200" preserveAspectRatio="xMidYMid slice">'
            '<rect width="300" height="200" fill="#BFDBEA"/><circle cx="238" cy="46" r="20" fill="#FDE68A"/>'
            '<path d="M0 140 C60 120 120 132 180 124 S270 112 300 120 V200 H0z" fill="#86B27A"/>'
            '<rect x="70" y="92" width="120" height="70" fill="#F5EFE6"/>'
            '<path d="M58 96 L130 48 L202 96z" fill="#9F3A2A"/><path d="M70 96 L130 56 L190 96" fill="none" stroke="#7F2D20" stroke-width="3"/>'
            '<rect x="118" y="120" width="24" height="42" fill="#064E3B"/><rect x="84" y="108" width="22" height="20" fill="#93C5FD"/><rect x="154" y="108" width="22" height="20" fill="#93C5FD"/>'
            '<rect x="232" y="120" width="8" height="40" fill="#7C5A3A"/><circle cx="236" cy="108" r="24" fill="#4D7C4A"/>'
            '<path d="M0 170 H300 V200 H0z" fill="#6B9A5F"/></svg>')


CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden}
#world *{font-variant-numeric:lining-nums}
.fx{position:absolute;opacity:0}
/* phone */
#phone{left:300px;top:420px;width:480px;height:960px;border-radius:62px;background:#1C1917;padding:18px;box-shadow:0 34px 60px -30px rgba(0,0,0,.6);z-index:3}
#phone .scr{position:absolute;left:18px;top:18px;width:444px;height:924px;border-radius:46px;background:#fff;overflow:hidden}
#phone .url{position:absolute;left:24px;top:24px;width:396px;height:52px;border-radius:26px;background:#F1EDE7;font:600 22px/52px I;color:#78716C;text-align:center;z-index:2}
#pageIn{position:absolute;left:0;top:96px;width:444px}
.slot{position:absolute;left:24px;width:396px;height:280px;border-radius:22px;overflow:hidden;background:#F1EDE7}
.slot svg{position:absolute;left:0;top:0}
.slot .cov{position:absolute;left:0;top:0;width:396px;height:280px;background:#E7E2DA}
.slot .ph{position:absolute;left:0;top:0;width:396px;height:280px;border-radius:22px;border:4px dashed #A8A29E;display:flex;align-items:center;justify-content:center;gap:10px;font:700 28px/1 I;color:#78716C;background:#F7F5F1}
.slot .ph.red{border-color:#C8321E;color:#C8321E;background:#FEF2F2}
.ldbar{position:absolute;left:24px;bottom:22px;width:348px;height:14px;border-radius:7px;background:rgba(255,255,255,.7);overflow:hidden}
.ldbar i{display:block;height:14px;width:0;background:#C8321E;border-radius:7px}
#phone .h1{position:absolute;left:24px;width:396px;font:700 36px/1.15 PF}
#phone .ln{position:absolute;left:24px;height:14px;border-radius:7px;background:#EEE8E1}
#phone .ring{position:absolute;left:24px;width:396px;height:86px;border-radius:22px;background:#047857;color:#fff;font:800 32px/86px I;text-align:center}
#phone .fk{position:absolute;left:142px;width:160px;text-align:center;bottom:14px;background:rgba(255,255,255,.85);border-radius:8px;padding:5px 0;font:600 18px/1 I;color:#A8A29E;z-index:2}
#scrollH{left:820px;top:860px;width:150px;text-align:center;font:700 26px/1.2 I;color:var(--muted);z-index:4}
#scrollH .ar{font:800 60px/1 ID;color:var(--ink)}
/* fact */
#factA{left:90px;top:440px;width:900px;height:430px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.4);z-index:5}
#factA .big{position:absolute;left:46px;top:50px;font:800 170px/1 ID;letter-spacing:-5px;color:var(--ink)}
#factA .big small{font-size:90px}
#factA .t{position:absolute;left:46px;top:240px;width:800px;font:700 42px/1.2 PF}
#factA .src{position:absolute;left:46px;top:362px;font:600 23px/1 I;color:var(--muted)}
#factA .mini{position:absolute;right:46px;top:56px;width:300px;height:170px;border-radius:20px;overflow:hidden;border:6px solid #1C1917}
#factB{left:90px;top:910px;width:900px;height:470px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.4);z-index:5}
#factB h4{position:absolute;left:46px;top:40px;font:700 40px/1.1 PF}
#tl{position:absolute;left:46px;top:160px;width:808px;height:60px;border-radius:30px;overflow:hidden;display:flex}
#tl i{display:block;height:60px}
.tick{position:absolute;top:240px;font:700 28px/1 ID;color:var(--muted);transform:translateX(-50%)}
.zone{position:absolute;top:300px;font:700 27px/1.2 I;text-align:center;transform:translateX(-50%);width:240px}
#mk{position:absolute;top:140px;width:10px;height:100px;border-radius:5px;background:#1C1917;margin-left:-5px}
#factB .src{position:absolute;left:46px;top:418px;font:600 23px/1 I;color:var(--muted)}
/* big photo */
#bigW{left:0;top:0;width:1080px;height:1920px;z-index:4}
#bigP{position:absolute;border-radius:16px;overflow:hidden;box-shadow:0 30px 60px -30px rgba(0,0,0,.5);transform-origin:50% 50%}
#bigP svg{display:block;width:100%;height:100%}
#frameS{position:absolute;border:8px solid #1C1917;border-radius:44px;box-shadow:0 0 0 2000px rgba(250,247,242,.0)}
#ruler{position:absolute;height:60px;display:flex;align-items:center;justify-content:center;font:800 34px/1 ID;color:var(--ink)}
#ruler:before,#ruler:after{content:'';position:absolute;top:28px;height:4px;background:#1C1917}
#ruler:before{left:0;right:calc(50% + 160px)}#ruler:after{right:0;left:calc(50% + 160px)}
#ruler b{position:absolute;top:10px;width:4px;height:40px;background:#1C1917}
#ruler.inv:before,#ruler.inv:after,#ruler.inv b{background:#fff}#ruler.inv span{background:rgba(28,25,23,.55);padding:8px 14px;border-radius:10px}
#wt{position:absolute;height:110px;border-radius:26px;background:#C8321E;color:#fff;display:flex;align-items:center;gap:16px;padding:0 30px;font:800 56px/1 ID;white-space:nowrap;z-index:6}
#wt small{font:700 24px/1.1 I;opacity:.9}
#exA{position:absolute;left:0;width:1080px;top:1408px;text-align:center;font:600 24px/1 I;color:var(--muted)}
/* files */
#files{left:90px;top:440px;width:900px;height:940px;z-index:5}
.fl{position:absolute;left:0;width:900px;height:200px;border-radius:30px;background:#fff;box-shadow:0 24px 44px -30px rgba(0,0,0,.45);display:flex;align-items:center;gap:30px;padding:0 34px}
.fl .th{width:150px;height:130px;border-radius:18px;overflow:hidden;flex:none}
.fl .nm{font:700 40px/1 I;white-space:nowrap}
.fl .nm em{font-style:normal;padding:4px 12px;border-radius:10px;margin-left:4px}
.fl .br{margin-top:22px;width:560px;height:28px;border-radius:14px;background:#F1EDE7;position:relative}
.fl .br i{position:absolute;left:0;top:0;height:28px;border-radius:14px}
.fl .fpc{position:absolute;right:30px;top:30px;font:800 34px/1 ID}
#fmt{left:90px;top:1130px;width:900px;height:250px;border-radius:30px;background:#064E3B;color:#fff;z-index:6;display:flex;align-items:center;gap:34px;padding:0 40px}
#fmt .b{font:800 86px/1 ID;letter-spacing:-2px;color:#6EE7B7}
#fmt .t{font:700 34px/1.25 I}#fmt .t small{display:block;margin-top:12px;font:600 23px/1.2 I;color:#A7F3D0}
/* test card */
#test{left:90px;top:440px;width:900px;height:940px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.4);z-index:5;overflow:hidden}
#test .hd{height:120px;display:flex;align-items:center;gap:18px;padding:0 40px;font:700 40px/1 PF;border-bottom:3px solid #F1ECE5}
#test .url2{position:absolute;left:40px;top:150px;width:820px;height:90px;border-radius:20px;border:3px solid #DDD5CB;font:600 32px/84px I;color:#57534E;padding-left:28px}
#tog{position:absolute;left:40px;top:270px;display:flex;gap:0;border-radius:20px;overflow:hidden;border:3px solid #DDD5CB}
#tog span{width:230px;height:80px;font:700 30px/80px I;text-align:center;color:#78716C}
#tog .on{background:#064E3B;color:#fff}
#test .fh{position:absolute;left:40px;top:400px;font:800 24px/1 I;letter-spacing:2px;color:var(--muted)}
.tr{position:absolute;left:40px;width:820px;height:110px;border-radius:20px;background:#F7F5F1;display:flex;align-items:center;gap:22px;padding:0 26px}
.tr .dot{width:30px;height:30px;border-radius:50%;flex:none}
.tr i{display:block;height:16px;border-radius:8px;background:#E2DCD3}
.tr b{font:700 36px/1 I}
#trImg{border:5px solid transparent}
#test .il{position:absolute;right:30px;top:44px;font:600 20px/1 I;color:#A8A29E;border:2px solid #EEE8E1;border-radius:8px;padding:6px 10px}
/* sum */
#sum{left:90px;top:440px;width:900px;height:940px;z-index:5}
.sr{position:absolute;left:0;width:900px;height:190px;border-radius:30px;background:#fff;box-shadow:0 24px 44px -30px rgba(0,0,0,.45);display:flex;align-items:center;gap:30px;padding:0 36px;opacity:0}
.sr .n{width:84px;height:84px;border-radius:50%;background:var(--dark);color:#fff;font:800 40px/1 ID;display:flex;align-items:center;justify-content:center;flex:none}
.sr b{display:block;font:700 44px/1.1 I}.sr small{display:block;font:500 29px/1.25 I;color:var(--muted);margin-top:8px}
.sr .ok{margin-left:auto;width:64px;height:64px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;opacity:0;flex:none}
#loop{position:absolute;left:0;top:700px;width:900px;height:200px;border-radius:30px;background:#064E3B;color:#fff;display:flex;align-items:center;gap:30px;padding:0 40px;opacity:0}
#loop b{font:700 38px/1.15 PF}#loop small{display:block;margin-top:10px;font:600 26px/1.2 I;color:#A7F3D0}
/* cta */
#ctaCard{left:90px;top:430px;width:900px;height:700px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.35);z-index:8}
#ctaCard .hd{height:110px;display:flex;align-items:center;gap:16px;padding:0 36px;font:700 40px/1 PF;border-bottom:3px solid #F1ECE5}
.crow{position:absolute;left:36px;width:828px;height:150px;border-radius:22px;background:#F7F5F1;display:flex;align-items:center;gap:24px;padding:0 26px;opacity:0}
.crow .n{width:64px;height:64px;border-radius:50%;background:var(--dark);color:#fff;font:800 32px/1 ID;display:flex;align-items:center;justify-content:center;flex:none}
.crow b{display:block;font:700 40px/1.1 I}.crow small{display:block;font:500 28px/1.3 I;color:var(--muted);margin-top:8px}
.crow .ok{margin-left:auto;width:60px;height:60px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;opacity:0;flex:none}
.comment8{position:absolute;left:90px;top:1200px;width:900px;height:120px;border-radius:60px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0;box-shadow:0 20px 40px -26px rgba(0,0,0,.3);z-index:8}
'''

CHK = lambda s=30: f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
CLOCK = lambda c='#78716C': f'<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
PHOTO_IC = '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 16l5-5 4 4 3-3 6 6"/></svg>'
SCALE = '<svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"><path d="M5 9h14l2 11H3z"/><circle cx="12" cy="6" r="3"/></svg>'

# slots on the long phone page (top relative to #pageIn)
SLOTS = [(0, 'hero'), (560, 'im1'), (880, 'im2')]
slots = ''
for top, sid in SLOTS:
    slots += (f'<div class="slot" id="s_{sid}" style="top:{top}px">{photo(396, 280)}<div class="cov" id="cv_{sid}"></div>'
              f'<div class="ph" id="ph_{sid}">{CLOCK()}<span id="pt_{sid}">Venter …</span></div>'
              + (f'<div class="ldbar" id="lb_{sid}"><i id="lbi_{sid}"></i></div>' if sid == 'hero' else '') + '</div>')

FILES = [('tag', '.jpg', 100, 66, 'JPEG'), ('koekken', '.jpg', 82, 54, 'JPEG'), ('logo', '.png', 46, 34, 'PNG')]
files = ''
for i, (n, ext, w0, w1, kind) in enumerate(FILES):
    files += (f'<div class="fl" id="fl{i}" style="top:{i*225}px;opacity:0"><div class="th">{photo(150, 130)}</div>'
              f'<div><div class="nm">{n}<em id="fe{i}">{ext}</em></div><div class="br"><i id="fb{i}"></i></div></div>'
              f'<div class="fpc" id="fp{i}"></div></div>')

TROWS = ['Billeder', 'Skrifttyper', 'Scripts', 'Server']
trows = ''.join(
    f'<div class="tr" id="{"trImg" if i == 0 else "tr" + str(i)}" style="top:{450+i*124}px"><div class="dot" style="background:{"#C8321E" if i == 0 else "#E2DCD3"}"></div>'
    + (f'<b>{TROWS[0]}</b><span style="margin-left:auto;font:600 24px/1 I;color:#C8321E">Kan gøres mindre</span>' if i == 0 else f'<i style="width:{[0,420,360,300][i]}px"></i>')
    + '</div>' for i in range(4))

SUMS = [('Mindre før du lægger op', 'Højst dobbelt så bredt, som det vises'), ('Det nyere format', 'En fjerdedel til en tredjedel lettere'), ('Topbilledet først', 'Kun billeder længere nede må vente')]

BODY = '''<div id="world">
<div class="fx" id="phone"><div class="scr"><div class="url">hansenbyg.dk</div><div class="fk">Fiktivt eksempel</div>
<div id="pageIn">''' + slots + '''
<div class="h1" style="top:304px">Nyt tag på en uge</div><div class="ln" style="top:364px;width:340px"></div><div class="ln" style="top:394px;width:260px"></div>
<div class="ring" style="top:440px">Ring til os</div>
<div class="ln" style="top:1190px;width:330px"></div><div class="ln" style="top:1220px;width:240px"></div></div></div></div>
<div class="fx" id="scrollH"><div class="ar">↑</div>ruller<br>ned</div>
<div class="fx" id="factA"><div class="big"><span id="pct">0</span><small> %</small></div><div class="mini">''' + photo(300, 170) + '''</div>
<div class="t">af mobilsider: Det største øverst på siden er et billede</div><div class="src">Kilde: HTTP Archive, Web Almanac 2025 · sider i hele verden</div></div>
<div class="fx" id="factB"><h4>Googles mål: vist på højst 2,5 sek.</h4>
<div id="tl"><i style="width:50%;background:#34D399"></i><i style="width:30%;background:#FCD34D"></i><i style="width:20%;background:#F87171"></i></div>
<div id="mk"></div>''' + ''.join(f'<div class="tick" style="left:{46+808*s/5}px">{str(s).replace(".", ",")} s</div>' for s in (0, 2.5, 4)) + '''
<div class="zone" style="left:248px;color:#047857">God</div><div class="zone" style="left:575px;color:#B45309">Kan forbedres</div><div class="zone" style="left:773px;color:#C8321E">Dårlig</div>
<div class="src">Kilde: Google, web.dev (Largest Contentful Paint)</div></div>
<div class="fx" id="bigW"><div id="bigP">''' + photo(300, 200) + '''</div><div id="frameS"></div>
<div id="ruler"><b style="left:0"></b><b style="right:0"></b><span id="rulT"></span></div>
<div id="wt">''' + SCALE + '''<span id="wtN"></span><small id="wtS"></small></div>
<div id="exA">Tallene er et eksempel · det afhænger af billedet</div></div>
<div class="fx" id="files">''' + files + '''</div>
<div class="fx" id="fmt"><div class="b">WebP</div><div class="t">25–34 % mindre end JPEG<br>og 26 % mindre end PNG<small>Samme kvalitet · Kilde: Google</small></div></div>
<div class="fx" id="test"><div class="hd"><div style="width:54px;height:54px;border-radius:50%;border:3px solid #E7E2DA;display:flex;align-items:center;justify-content:center;font:800 30px/1 ID;color:#1D4ED8">G</div>Googles hastighedstest</div>
<div class="il">Illustration</div><div class="url2" id="tUrl"></div><div id="tog"><span class="on" id="tM">Mobil</span><span id="tD">Computer</span></div>
<div class="fh">FORSLAG</div>''' + trows + '''</div>
<div class="fx" id="sum">''' + ''.join(f'<div class="sr" id="sr{i}" style="top:{i*220}px"><div class="n">{i+1}</div><div><b>{a}</b><small>{b}</small></div><div class="ok" id="sk{i}">{CHK(34)}</div></div>' for i, (a, b) in enumerate(SUMS)) + '''
<div id="loop"><div style="font:800 80px/1 ID;color:#6EE7B7">↻</div><div><b>Hver gang du lægger et nyt billede op</b><small>Ellers bliver siden tung igen</small></div></div></div>
<div class="fx" id="ctaCard"><div class="hd"><div style="width:54px;height:54px;border-radius:50%;border:3px solid #E7E2DA;display:flex;align-items:center;justify-content:center;font:800 30px/1 ID;color:#047857">✓</div>Gratis tjek</div>
<div class="crow" id="cr0" style="top:140px"><div class="n">1</div><div><b>Hastighed på mobil</b><small>Grøn, gul eller rød?</small></div><div class="ok" id="ck0">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr1" style="top:320px"><div class="n">2</div><div><b>Billederne</b><small>Størrelse, format, rækkefølge</small></div><div class="ok" id="ck1">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr2" style="top:500px"><div class="n">3</div><div><b>Google-profil</b><small>Kategori, åbningstider, billeder</small></div><div class="ok" id="ck2">''' + CHK(28) + '''</div></div></div>
<div class="comment8" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
</div>
'''

CONTENT = '''/* ================= scene content ================= */
label('loading','red','Billedet øverst hentes stadig');
label('tooBig','red','Skærmen viser kun det her');
label('same','green','Samme billede, langt lettere');
label('waitTop','red','Øverste billede venter');
label('nowTop','green','Hentes med det samme');
label('later','green','Venter, til man ruller');
label('img','red','Start her');
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
const fade=(t,a,b,o=.4)=>eo(seg(t,a,a+o))*(1-eio(seg(t,b-o,b)));
const FW=''' + str([[f[2], f[3]] for f in FILES]) + ''';
const PG=s=>$('pageIn').style.transform=`translateY(${-s*520}px)`;
function slot(id,shown,wait,waitRed,load){ /* shown 0..1 reveals photo; wait shows placeholder; load = progress of bar */
  $('cv_'+id).style.transform=`translateY(${shown*100}%)`; $('cv_'+id).style.opacity=shown>=1?0:1;
  const ph=$('ph_'+id); ph.style.opacity=wait; ph.className='ph'+(waitRed?' red':'');
  ph.querySelector('svg').setAttribute('stroke',waitRed?'#C8321E':'#78716C');
  const lb=$('lb_'+id); if(lb){lb.style.opacity=load>0&&load<1?1:0; $('lbi_'+id).style.width=(load*100)+'%'}}
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; Object.values(LBL).forEach(d=>d.style.opacity=0);
  header(t); caption(t);
  const h=S('hook'),fa=S('fact'),b1=S('f1_bad'),x1=S('f1_fix'),b2=S('f2_bad'),x2=S('f2_fix'),b3=S('f3_bad'),x3=S('f3_fix'),ch=S('check'),sm=S('sum'),c=S('cta');
  /* ---------- phone: hook + f3 ---------- */
  const phH=fade(t,0,fa+.1,.45), ph3=fade(t,b3-.2,ch-.05,.45), ph=Math.max(phH,ph3);
  const P=$('phone'); P.style.opacity=ph;
  P.style.transform=`translateY(${(1-eo(Math.min(1,ph*1.05)))*40}px)`;
  let scroll=0;
  if(t<fa+.2){ /* hook: hero loads painfully slowly */
    const lp=seg(t,.3,fa+.6); const shown=Math.pow(lp,2.2)*.55;
    slot('hero',shown,0,false,lp); slot('im1',0,1,false,0); slot('im2',0,1,false,0);
    showLabel('loading',560,1180,W('hook','grunden')-.3,fa,()=>{const r=$('s_hero').getBoundingClientRect();return{x:r.right-30,y:r.bottom-20}});
  } else if(t<x3-.3){ /* f3 bad: everything waits until scroll */
    const rd=W('f3_bad','ruller'), up=W('f3_bad','smart'), top=W('f3_bad','øverst'), late=WE('f3_bad','senere');
    scroll=eio(seg(t,rd-.1,rd+.8))*(1-eio(seg(t,up+.2,up+1)));
    const lowLoad=eo(seg(t,rd+.5,rd+1));
    PG(scroll); slot('hero',eo(seg(t,late,late+.6)),1-seg(t,late,late+.3),true,0);
    slot('im1',lowLoad,1-lowLoad,false,0); slot('im2',eo(seg(t,rd+.7,rd+1.2)),1-seg(t,rd+.7,rd+1),false,0);
    $('scrollH').style.opacity=fade(t,rd-.2,up+.5,.3);
    showLabel('waitTop',560,560,top-.2,x3-.1,()=>{const r=$('s_hero').getBoundingClientRect();return{x:r.right-20,y:r.top+r.height/2}});
  } else { /* f3 fix: hero instantly, rest waits */
    const hs=eo(seg(t,x3-.2,x3+.15)), rl=W('f3_fix','øverst');
    const sc2=W('f3_fix','skal');
    scroll=eio(seg(t,ch-1.4,ch-.5)); PG(scroll);
    slot('hero',hs,0,false,0);
    const l1=eo(seg(t,ch-1.1,ch-.7)); slot('im1',l1,1-l1,false,0); slot('im2',l1,1-l1,false,0);
    showLabel('later',60,1400,W('f3_fix','længere')-.2,ch-1.5,()=>{const r=$('s_im1').getBoundingClientRect();return{x:r.left+40,y:Math.min(r.bottom-6,1360)}});
    showLabel('nowTop',560,560,rl-.3,ch-1.5,()=>{const r=$('s_hero').getBoundingClientRect();return{x:r.right-20,y:r.top+r.height/2}});
    $('scrollH').style.opacity=0;
  }
  if(t<b3-.3) $('scrollH').style.opacity=0;
  PG(scroll);
  /* ---------- fact ---------- */
  const fA=fade(t,fa-.2,b1-.05,.45); $('factA').style.opacity=fade(t,W('fact','og')-.3,b1-.05,.45); $('factA').style.transform=`translateY(${(1-$('factA').style.opacity)*30}px)`;
  $('pct').textContent=Math.round(76*eo(seg(t,W('fact','tre')-.2,W('fact','billede')+.3)));
  const fB=fade(t,fa-.1,b1-.05,.45); $('factB').style.opacity=fB; $('factB').style.transform=`translateY(${(1-fB)*30}px)`;
  const mk=eio(seg(t,fa+.3,W('fact','målet')+.2))*.5; $('mk').style.left=(46+808*mk)+'px';
  $('factB').style.top=lerp(440,910,eio(seg(t,W('fact','og')-.4,W('fact','og')+.2)))+'px';
  /* ---------- big photo: f1 ---------- */
  const bw=fade(t,b1-.2,b2-.05,.45); $('bigW').style.opacity=bw;
  const sh=eio(seg(t,x1+.1,W('f1_fix','op')+.3));
  const pw=lerp(1400,760,sh), phh=pw*2/3, px=540-pw/2, py=930-phh/2;
  const BP=$('bigP'); BP.style.left=px+'px'; BP.style.top=py+'px'; BP.style.width=pw+'px'; BP.style.height=phh+'px';
  BP.style.transform=`scale(${lerp(.9,1,eo(seg(t,b1-.2,b1+.4)))})`;
  const FS=$('frameS'); const fw=lerp(380,760,sh), fh=lerp(500,phh,sh);
  FS.style.left=(540-fw/2)+'px'; FS.style.top=(930-fh/2)+'px'; FS.style.width=fw+'px'; FS.style.height=fh+'px';
  FS.style.borderColor=sh>.98?'#047857':'#1C1917'; FS.style.borderRadius=lerp(44,16,sh)+'px';
  FS.style.opacity=eo(seg(t,W('f1_bad','skærmen')-.3,W('f1_bad','skærmen')+.1));
  FS.style.boxShadow=`0 0 0 2000px rgba(250,247,242,${.55*(1-sh)*FS.style.opacity})`;
  const R=$('ruler'); R.style.left=Math.max(20,px)+'px'; R.style.width=Math.min(1040,pw)+'px'; R.style.top=(sh<.5?py+24:py-80)+'px'; R.style.color=sh<.5?'#fff':'var(--ink)'; R.classList.toggle('inv',sh<.5);
  $('rulT').textContent=sh<.5?'4.000 px bredt':'1.600 px bredt';
  $('rulT').style.opacity=Math.abs(sh-.5)*2;
  R.style.opacity=eo(seg(t,b1+.2,b1+.6));
  const WT=$('wt'); WT.style.left=(540-200)+'px'; WT.style.top=Math.min(py+phh+30,1270)+'px';
  WT.style.opacity=eo(seg(t,W('f1_bad','masse')-.4,W('f1_bad','masse')))*1; WT.style.background=sh>.5?'#047857':'#C8321E';
  const mb=lerp(4.8,0.4,eio(seg(t,W('f1_fix','op'),W('f1_fix','lettere')+.2)));
  $('wtN').textContent=mb.toFixed(1).replace('.',',')+' MB'; $('wtS').innerHTML=sh>.5?'eksempel<br>efter':'eksempel<br>fra mobilen';
  WT.style.transform=`scale(${1+.08*Math.sin(clamp(seg(t,W('f1_fix','lettere')-.2,W('f1_fix','lettere')+.5))*Math.PI)})`;
  $('exA').style.opacity=WT.style.opacity;
  showLabel('tooBig',560,1230,W('f1_bad','skærmen')-.1,x1,()=>{const r=FS.getBoundingClientRect();return{x:r.right-10,y:r.bottom-30}});
  showLabel('same',560,480,W('f1_fix','skarpt')-.2,b2-.1,()=>{const r=BP.getBoundingClientRect();return{x:r.right-40,y:r.top+6}});
  /* ---------- files: f2 ---------- */
  const fl=fade(t,b2-.2,ch-.05,.45); $('files').style.opacity=fl;
  const flip=eio(seg(t,W('f2_fix','nyere')-.2,W('f2_fix','nyere')+.4)), shrink=eio(seg(t,W('f2_fix','fjerdedel')-.2,W('f2_fix','kvalitet')));
  for(let i=0;i<3;i++){const el=$('fl'+i),p=eo(seg(t,b2+i*.2,b2+.4+i*.2));el.style.opacity=p;el.style.transform=`translateX(${(1-p)*-60}px)`;
    const e=$('fe'+i); e.textContent=flip>.5?'.webp':FW[i]&&['.jpg','.jpg','.png'][i]; e.style.background=flip>.5?'#ECFDF5':'#FEF2F2'; e.style.color=flip>.5?'#047857':'#C8321E';
    e.style.transform=`rotateX(${Math.abs(flip-.5)<.5?(1-Math.abs(flip-.5)*2)*90:0}deg)`;
    const w=lerp(FW[i][0],FW[i][1],shrink); const bi=$('fb'+i); bi.style.width=(w/100*560)+'px'; bi.style.background=shrink>0?'#047857':'#C8321E';
    $('fp'+i).textContent=shrink>.02?'−'+Math.round((1-FW[i][1]/FW[i][0])*100*shrink)+' %':''; $('fp'+i).style.color='#047857'}
  const fm=fade(t,W('f2_fix','google')-.3,b3-.05,.45); $('fmt').style.opacity=fm; $('fmt').style.transform=`translateY(${(1-fm)*30}px)`;
  $('files').style.opacity=t<b3?fl:0;
  /* ---------- test card: check ---------- */
  const tc=fade(t,ch-.2,sm-.05,.45); $('test').style.opacity=tc; $('test').style.transform=`translateY(${(1-tc)*40}px)`;
  $('tUrl').textContent=typed('hansenbyg.dk',seg(t,W('check','kør')-.1,W('check','hastighedstest')));
  const mob=t>W('check','mobil')-.1; $('tM').className=mob?'on':''; $('tD').className='';
  for(let i=0;i<4;i++){const el=$(i?'tr'+i:'trImg'),a=W('check','forslagene')-.3+i*.12;const p=eo(seg(t,a,a+.3));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*20}px)`}
  const bi2=W('check','billeder'); $('trImg').style.borderColor=t>bi2-.1?'#C8321E':'transparent';
  $('trImg').style.transform=`scale(${1+.04*Math.sin(clamp(seg(t,bi2-.1,bi2+.5))*Math.PI)})`;
  showLabel('img',600,1400,bi2,sm-.1,()=>{const r=$('trImg').getBoundingClientRect();return{x:r.right-120,y:r.bottom}});
  /* ---------- sum ---------- */
  const su=fade(t,sm-.2,c-.05,.45); $('sum').style.opacity=su;
  for(let i=0;i<3;i++){const el=$('sr'+i),p=eo(seg(t,sm+.1+i*.25,sm+.45+i*.25));el.style.opacity=p;el.style.transform=`translateX(${(1-p)*-60}px)`;pop($('sk'+i),W('sum','tre')+i*.22)}
  const lo=eo(seg(t,W('sum','hver')-.3,W('sum','hver')+.1)); $('loop').style.opacity=Math.max(lo,eo(seg(t,W('sum','nyt')-.2,W('sum','nyt')+.2)));
  $('loop').querySelector('div').style.transform=`rotate(${t*90}deg)`;
  /* ---------- cta ---------- */
  const cc=eo(seg(t,c-.2,c+.3)); $('ctaCard').style.opacity=cc; $('ctaCard').style.transform=`translateY(${(1-cc)*40}px)`;
  [0,1,2].forEach(i=>{const el=$('cr'+i),p=eo(seg(t,c+.3+i*.25,c+.65+i*.25));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*24}px)`;pop($('ck'+i),W('cta','tre')+i*.25)});
  const ks=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,ks-.3,ks)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,ks+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent2=t>tj+.35; $('fSend').style.background=sent2?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent2?ICON.V:ICON.arrow;
'''
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT + tail
open('video/scenes/billeder-langsom.html', 'w').write(html)
print('ok', len(html))
