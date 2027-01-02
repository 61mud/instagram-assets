"""Scene 'seo-tid': en bordkalender med spiral, der bladres fra dag til uge til måned, og ved siden af et kort for hver
station (dag 1, de første uger, bagefter). Under kalenderen: en tidslinje fra timer til måneder, et måleværktøj med
eksempeltal, et lille sidekort med links, en opslagstavle med huskesedler, søjler før/efter og til sidst et tilbud med
et løfte om førstepladsen, der får et stempel. Eksempeltal er mærket som eksempler."""
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Bliver <em>din</em> side fundet?</div><div class="e s">Vi kigger gratis på din hjemmeside og Google-profil og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)

CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden}
#world *{font-variant-numeric:lining-nums}
.fx{position:absolute;opacity:0}
.card{background:#fff;border-radius:34px;box-shadow:0 30px 60px -34px rgba(0,0,0,.4)}
/* calendar */
#cal{left:0;top:0;width:480px;height:480px;transform-origin:0 0;z-index:6}
#cal .body{position:absolute;left:0;top:30px;width:480px;height:450px;border-radius:36px;background:#fff;box-shadow:0 30px 60px -30px rgba(0,0,0,.5);overflow:hidden;perspective:1200px}
#cal .band{position:absolute;left:0;top:0;width:480px;height:110px;background:#064E3B}
#cal .ring{position:absolute;top:0;width:26px;height:70px;border-radius:13px;background:#1C1917;z-index:3;box-shadow:inset 0 0 0 7px #44403C}
#cal .pg{position:absolute;left:0;top:110px;width:480px;height:340px;background:#fff;transform-origin:50% 0;backface-visibility:hidden}
#cal .sm{position:absolute;left:0;top:40px;width:480px;text-align:center;font:800 46px/1 ID;letter-spacing:6px;color:#78716C}
#cal .bg{position:absolute;left:0;top:100px;width:480px;text-align:center;font:800 190px/1 ID;letter-spacing:-6px;color:#1C1917}
#cal .bg.q{color:#C8321E}
#calShade{position:absolute;left:0;top:110px;width:480px;height:340px;background:linear-gradient(#0000,#0001);pointer-events:none}
#stamp{position:absolute;left:250px;top:250px;padding:12px 26px;border:8px solid #C8321E;border-radius:18px;color:#C8321E;font:800 74px/1 ID;letter-spacing:2px;transform:rotate(-12deg);background:rgba(255,255,255,.9);opacity:0;z-index:7}
/* hook phone */
#phoneC{left:190px;top:1040px;width:700px;height:300px;z-index:5}
#phoneC .ic{position:absolute;left:44px;top:60px;width:120px;height:120px;border-radius:30px;background:#F1EDE7;display:flex;align-items:center;justify-content:center}
#phoneC b{position:absolute;left:200px;top:62px;font:700 44px/1.1 PF}
#phoneC small{position:absolute;left:200px;top:128px;font:600 28px/1.3 I;color:var(--muted)}
#phoneC svg.ln{position:absolute;left:44px;top:212px}
/* station card */
#st{left:430px;top:470px;width:560px;height:270px;z-index:5;overflow:hidden}
.stx{position:absolute;left:40px;top:36px;width:490px}
.stx .k{font:800 26px/1 ID;letter-spacing:3px;color:var(--green)}
.stx .t{margin-top:18px;font:700 56px/1.05 PF}
.stx .s{margin-top:16px;font:600 30px/1.25 I;color:var(--muted)}
/* svar */
#rulerC{left:90px;top:820px;width:900px;height:560px;z-index:5}
#rulerC .q{position:absolute;left:46px;top:44px;width:808px;font:700 42px/1.25 PF}
#rulerC .src,.src{position:absolute;left:46px;font:600 23px/1 I;color:var(--muted)}
#rl{position:absolute;left:110px;top:330px;width:680px;height:16px;border-radius:8px;background:#EEE8E1}
#rlF{position:absolute;left:0;top:0;height:16px;border-radius:8px;background:#047857;width:0}
.rt{position:absolute;top:306px;width:64px;height:64px;border-radius:50%;background:#fff;border:6px solid #E2DCD3;margin-left:-32px}
.rt.on{border-color:#047857;background:#047857}
.rn{position:absolute;top:396px;width:200px;margin-left:-100px;text-align:center;font:700 32px/1 I;color:#A8A29E}
.rn.on{color:#1C1917}
/* dag1: measuring tool */
#gsc{left:90px;top:800px;width:900px;height:580px;z-index:5;overflow:hidden}
#gsc .hd{height:104px;display:flex;align-items:center;gap:18px;padding:0 40px;font:700 38px/1 PF;border-bottom:3px solid #F1ECE5}
#gsc .il{position:absolute;right:30px;top:38px;font:600 20px/1 I;color:#A8A29E;border:2px solid #EEE8E1;border-radius:8px;padding:6px 10px}
.kp{position:absolute;top:140px;width:390px;height:190px;border-radius:24px;padding:26px 30px}
.kp small{display:block;font:700 28px/1 I;opacity:.9}
.kp b{display:block;margin-top:22px;font:800 96px/1 ID;letter-spacing:-2px}
#kpV{left:40px;background:#EFF6FF;color:#1D4ED8}#kpK{left:470px;background:#ECFDF5;color:#047857}
#gsc svg.ch{position:absolute;left:40px;top:360px}
#gsc .ex{position:absolute;left:40px;top:528px;font:600 23px/1 I;color:var(--muted)}
#saved{position:absolute;right:40px;top:360px;height:64px;border-radius:32px;background:#064E3B;color:#fff;font:700 28px/64px I;padding:0 28px;opacity:0}
/* link map */
#map{left:90px;top:800px;width:900px;height:580px;z-index:5}
.pgc{position:absolute;width:250px;height:150px;border-radius:22px;background:#F7F5F1;border:4px solid #E7E2DA;padding:20px 22px;font:700 32px/1.1 I}
.pgc i{display:block;margin-top:16px;height:12px;border-radius:6px;background:#E2DCD3}
.pgc small{display:block;margin-top:12px;font:600 22px/1.1 I;color:var(--muted)}
#pNew{border-style:dashed;border-color:#A8A29E;color:#78716C;background:#fff}
#map svg{position:absolute;left:0;top:0}
#bot{position:absolute;width:70px;height:70px;border-radius:50%;background:#fff;border:4px solid #1D4ED8;color:#1D4ED8;font:800 38px/62px ID;text-align:center;margin:-35px 0 0 -35px;box-shadow:0 10px 20px -10px rgba(0,0,0,.4);opacity:0}
#map .src{top:548px;left:0}
/* notes board */
#board{left:90px;top:800px;width:900px;height:580px;z-index:5;border-radius:34px;background:#D6C2A3;box-shadow:inset 0 0 0 14px #B08D5E,0 30px 60px -34px rgba(0,0,0,.4)}
.nt{position:absolute;width:250px;height:190px;padding:22px 20px;font:700 34px/1.15 I;color:#1C1917;box-shadow:0 14px 20px -12px rgba(0,0,0,.45);opacity:0}
.nt small{display:block;font:800 22px/1 ID;letter-spacing:1px;color:#92400E;margin-bottom:12px}
.nt.y{background:#FDE68A}
#ntG{left:220px;top:150px;width:460px;height:250px;background:#BBF7D0;font:700 42px/1.2 I}
#ntG small{color:#065F46;font-size:28px}
#boardX{position:absolute;left:190px;top:200px;padding:14px 26px;border:8px solid #C8321E;border-radius:18px;color:#C8321E;font:800 62px/1 ID;transform:rotate(-8deg);background:rgba(255,255,255,.92);opacity:0;white-space:nowrap}
#board .ex{position:absolute;left:40px;top:520px;font:600 23px/1 I;color:#57452F}
/* compare bars */
#cmp{left:90px;top:800px;width:900px;height:580px;z-index:5}
#cmp .hd{position:absolute;left:44px;top:38px;font:700 40px/1 PF}
.grp{position:absolute;top:130px;width:380px;height:340px}
.grp .nm{position:absolute;left:0;top:312px;width:380px;text-align:center;font:700 30px/1 I}
.bar{position:absolute;bottom:76px;width:140px;border-radius:18px 18px 6px 6px}
.bar span{position:absolute;left:0;top:-52px;width:140px;text-align:center;font:800 40px/1 ID}
.bar em{position:absolute;left:0;bottom:-40px;width:140px;text-align:center;font-style:normal;font:600 22px/1 I;color:var(--muted)}
#cmp .ex{position:absolute;left:44px;top:524px;font:600 23px/1 I;color:var(--muted)}
#slow{position:absolute;right:40px;top:30px;height:66px;border-radius:33px;background:#064E3B;color:#fff;display:flex;align-items:center;gap:12px;padding:0 26px;font:700 28px/1 I;opacity:0}
/* bureau */
#ask{left:90px;top:450px;width:900px;height:300px;z-index:5;background:#064E3B;color:#fff}
#ask .k{position:absolute;left:46px;top:42px;font:800 26px/1 ID;letter-spacing:3px;color:#6EE7B7}
#ask .t{position:absolute;left:46px;top:92px;width:808px;font:700 52px/1.15 PF}
#ask .s{position:absolute;left:46px;top:238px;font:600 24px/1 I;color:#A7F3D0}
#offer{left:150px;top:800px;width:780px;height:560px;z-index:5;background:#fff;border-radius:10px;box-shadow:0 30px 60px -30px rgba(0,0,0,.5);transform-origin:50% 50%}
#offer .k{position:absolute;left:50px;top:46px;font:800 26px/1 ID;letter-spacing:3px;color:#A8A29E}
#offer .t{position:absolute;left:50px;top:100px;width:680px;font:700 58px/1.1 PF}
#offer .t em{font-style:normal;color:#C8321E}
#offer i{position:absolute;left:50px;height:14px;border-radius:7px;background:#EEE8E1}
#offer .sig{position:absolute;left:50px;top:440px;font:italic 700 40px/1 PF;color:#78716C}
#offer .fk{position:absolute;right:40px;top:40px;font:600 20px/1 I;color:#A8A29E;border:2px solid #EEE8E1;border-radius:8px;padding:6px 10px}
#gStamp{position:absolute;left:110px;top:250px;padding:18px 30px;border:9px solid #C8321E;border-radius:20px;color:#C8321E;font:800 46px/1.1 ID;white-space:nowrap;text-align:center;transform:rotate(-9deg);background:rgba(255,255,255,.93);opacity:0}
#gStamp small{display:block;font:700 24px/1 I;margin-top:10px}
/* cta */
#ctaCard{left:90px;top:430px;width:900px;height:700px;z-index:8}
#ctaCard .hd{height:110px;display:flex;align-items:center;gap:16px;padding:0 36px;font:700 40px/1 PF;border-bottom:3px solid #F1ECE5}
.crow{position:absolute;left:36px;width:828px;height:150px;border-radius:22px;background:#F7F5F1;display:flex;align-items:center;gap:24px;padding:0 26px;opacity:0}
.crow .n{width:64px;height:64px;border-radius:50%;background:var(--dark);color:#fff;font:800 32px/1 ID;display:flex;align-items:center;justify-content:center;flex:none}
.crow b{display:block;font:700 40px/1.1 I}.crow small{display:block;font:500 28px/1.3 I;color:var(--muted);margin-top:8px}
.crow .ok{margin-left:auto;width:60px;height:60px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;opacity:0;flex:none}
.comment8{position:absolute;left:90px;top:1200px;width:900px;height:120px;border-radius:60px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0;box-shadow:0 20px 40px -26px rgba(0,0,0,.3);z-index:8}
'''

CHK = lambda s=30: f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
PHONE = '<svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="#78716C" stroke-width="2.2" stroke-linejoin="round"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>'
HOUR = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#6EE7B7" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h12M6 21h12M7 3c0 5 10 5 10 9s-10 4-10 9M17 3c0 5-10 5-10 9"/></svg>'

RINGS = ''.join(f'<div class="ring" style="left:{x}px"></div>' for x in (90, 160, 294, 364))
TICKS = [('Timer', 0), ('Dage', 1/3), ('Uger', 2/3), ('Måneder', 1)]
ticks = ''.join(f'<div class="rt" id="rt{i}" style="left:{110+680*p}px"></div><div class="rn" id="rn{i}" style="left:{110+680*p}px">{n}</div>' for i, (n, p) in enumerate(TICKS))

STATIONS = [('svar', 'DET ÆRLIGE SVAR', 'Ingen fast dato', 'Fra få timer til flere måneder'),
            ('dag1', 'DAG 1', 'Mål først', 'Før du ændrer noget'),
            ('link', 'DAG 1', 'Link til siden', 'Fra din forside'),
            ('uger', 'DE FØRSTE UGER', 'Vent og skriv ned', 'Ændr ikke det hele igen'),
            ('senere', 'BAGEFTER', 'Sammenlign', 'Med dine tal fra dag 1')]
stx = ''.join(f'<div class="stx" id="st_{k}"><div class="k">{a}</div><div class="t">{b}</div><div class="s">{c}</div></div>' for k, a, b, c in STATIONS)

NOTES = [('Ny titel', 40, 60, -6), ('Ny tekst', 330, 40, 5), ('Ny titel igen', 610, 70, -3), ('Nye billeder', 90, 290, 4), ('Ny tekst igen', 380, 300, -5), ('Alt om', 640, 290, 7)]
notes = ''.join(f'<div class="nt y" id="nt{i}" style="left:{x}px;top:{y}px;transform:rotate({r}deg)"><small>UGE {1 + i // 2}</small>{n}</div>' for i, (n, x, y, r) in enumerate(NOTES))

# link map boxes (left, top inside #map)
PG = {'home': (325, 30), 'a': (40, 300), 'b': (325, 300), 'new': (610, 300)}
pgs = (f'<div class="pgc" id="pHome" style="left:{PG["home"][0]}px;top:{PG["home"][1]}px;border-color:#064E3B">Forside<i style="width:160px"></i><i style="width:110px"></i></div>'
       f'<div class="pgc" style="left:{PG["a"][0]}px;top:{PG["a"][1]}px">Tag<i style="width:150px"></i><i style="width:100px"></i></div>'
       f'<div class="pgc" style="left:{PG["b"][0]}px;top:{PG["b"][1]}px">Kontakt<i style="width:150px"></i><i style="width:100px"></i></div>'
       f'<div class="pgc" id="pNew" style="left:{PG["new"][0]}px;top:{PG["new"][1]}px"><span id="pNewT">Ny side</span><small id="pNewS">Ingen links hertil</small></div>')

BODY = '''<div id="world">
<div class="fx" id="cal">''' + RINGS + '''<div class="body"><div class="band"></div><div class="pg" id="calPg"><div class="sm" id="calSm"></div><div class="bg" id="calBg"></div></div><div id="calShade"></div></div><div id="stamp">SPILDT?</div></div>
<div class="fx card" id="phoneC"><div class="ic">''' + PHONE + '''</div><b>Opkald i denne måned</b><small>Lige så mange som før</small>
<svg class="ln" width="612" height="60"><path d="M0 30 H612" stroke="#E2DCD3" stroke-width="6" stroke-dasharray="14 12" stroke-linecap="round"/><path id="flat" d="M0 30 H612" stroke="#C8321E" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg></div>
<div class="fx card" id="st">''' + stx + '''</div>
<div class="fx card" id="rulerC"><div class="q">»Nogle ændringer slår igennem på få timer, andre kan tage flere måneder.«</div>
<div id="rl"><div id="rlF"></div></div>''' + ticks + '''<div class="src" style="top:500px">Kilde: Google, SEO Starter Guide (oversat)</div></div>
<div class="fx card" id="gsc"><div class="hd"><div style="width:54px;height:54px;border-radius:50%;border:3px solid #E7E2DA;display:flex;align-items:center;justify-content:center;font:800 30px/1 ID;color:#1D4ED8">G</div>Search Console · gratis</div><div class="il">Illustration</div>
<div class="kp" id="kpV"><small>Vist i søgningen</small><b id="kvN">0</b></div><div class="kp" id="kpK"><small>Klik til siden</small><b id="kkN">0</b></div>
<svg class="ch" width="820" height="150"><path d="M0 120 H820" stroke="#EEE8E1" stroke-width="4"/><path id="chL" d="M0 100 C80 96 140 104 220 98 S380 102 460 96 S640 100 820 97" fill="none" stroke="#1D4ED8" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>
<div id="saved">Dag 1: tallene er gemt</div>
<div class="ex">Tallene er et eksempel · de sidste 28 dage</div></div>
<div class="fx" id="map"><svg width="900" height="580"><path id="lnA" d="M390 180 L165 300" stroke="#A8A29E" stroke-width="6"/><path id="lnB" d="M450 180 L450 300" stroke="#A8A29E" stroke-width="6"/>
<path id="lnN" d="M510 180 L735 300" stroke="#047857" stroke-width="8" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>''' + pgs + '''<div id="bot">G</div>
<div class="src">Kilde: Google, SEO Starter Guide · de fleste nye sider findes via links</div></div>
<div class="fx" id="board">''' + notes + '''<div id="boardX">Hvad virkede?</div>
<div class="nt" id="ntG"><small>4. JANUAR · EKSEMPEL</small>Ny sidetitel på forsiden. Vurder om et par uger.</div>
<div class="ex">Datoen er et eksempel</div></div>
<div class="fx card" id="cmp"><div class="hd">Dag 1 mod nu</div><div id="slow">''' + HOUR + '''Nogle ændringer: måneder</div>
<div class="grp" style="left:50px"><div class="bar" id="b0" style="left:40px;background:#CBD5E1"><span id="b0n">1.240</span><em>Dag 1</em></div><div class="bar" id="b1" style="left:200px;background:#1D4ED8"><span id="b1n">1.610</span><em>Nu</em></div><div class="nm">Vist i søgningen</div></div>
<div class="grp" style="left:470px"><div class="bar" id="b2" style="left:40px;background:#CBD5E1"><span id="b2n">38</span><em>Dag 1</em></div><div class="bar" id="b3" style="left:200px;background:#047857"><span id="b3n">52</span><em>Nu</em></div><div class="nm">Klik til siden</div></div>
<div class="ex">Tallene er et eksempel</div></div>
<div class="fx card" id="ask"><div class="k">SPØRG FØR DU SKRIVER UNDER</div><div class="t">»Hvilke resultater forventer I, og hvornår?«</div><div class="s">Et af de spørgsmål, Google selv anbefaler</div></div>
<div class="fx" id="offer"><div class="k">TILBUD</div><div class="fk">Fiktivt eksempel</div><div class="t">Vi garanterer dig <em>nr. 1 på Google</em> på 30 dage!</div>
<i style="top:300px;width:600px"></i><i style="top:336px;width:520px"></i><i style="top:372px;width:560px"></i><div class="sig">Bureauet</div>
<div id="gStamp">Ingen kan garantere det<small>Kilde: Google (oversat)</small></div></div>
<div class="fx card" id="ctaCard"><div class="hd"><div style="width:54px;height:54px;border-radius:50%;border:3px solid #E7E2DA;display:flex;align-items:center;justify-content:center;font:800 30px/1 ID;color:#047857">✓</div>Gratis tjek</div>
<div class="crow" id="cr0" style="top:140px"><div class="n">1</div><div><b>Synlighed på Google</b><small>Bliver du fundet på det, du laver?</small></div><div class="ok" id="ck0">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr1" style="top:320px"><div class="n">2</div><div><b>Sider og links</b><small>Kan Google finde alle dine sider?</small></div><div class="ok" id="ck1">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr2" style="top:500px"><div class="n">3</div><div><b>Google-profil</b><small>Kategori, åbningstider, billeder</small></div><div class="ok" id="ck2">''' + CHK(28) + '''</div></div></div>
<div class="comment8" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
</div>
'''

CONTENT = '''/* ================= scene content ================= */
label('same','red','Ingen forskel endnu');
label('noDate','red','Ingen fast dato');
label('measure','green','Så kan du sammenligne');
label('orphan','red','Svær at finde');
label('found','green','Fundet via link');
label('wait','green','Google: vent et par uger');
label('up','green','Flere ser dig');
label('ask','green','Anbefalet af Google');
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
const fade=(t,a,b,o=.4)=>eo(seg(t,a,a+o))*(1-eio(seg(t,b-o,b)));
const K=['hook','svar','dag1','link','uger','senere','bureau','cta'];
/* calendar pages */
const PAGES=[];
(()=>{const a=.35,b=W('hook','måned')+.2; for(let i=1;i<=30;i++) PAGES.push([lerp(a,b,Math.pow((i-1)/29,.8)),'DAG',String(i)]);
 PAGES.push([S('svar')-.2,'HVORNÅR','?']);
 PAGES.push([S('dag1')-.1,'DAG','1']);
 PAGES.push([S('uger')-.1,'UGE','1']); PAGES.push([W('uger','skriv')-.2,'UGE','2']); PAGES.push([W('uger','google')-.2,'UGE','3']);
 PAGES.push([S('senere')-.1,'UGE','4']); PAGES.push([W('senere','måneder')-.2,'MÅNED','2']); PAGES.push([W('senere','måneder')+.45,'MÅNED','3']);})();
let lastPg=-1;
function cal(t){let i=0; PAGES.forEach((p,j)=>{if(t>=p[0]) i=j});
  const p=PAGES[i]; if(lastPg!==i){$('calSm').textContent=p[1];$('calBg').textContent=p[2];$('calBg').className='bg'+(p[2]==='?'?' q':'');lastPg=i}
  const dur=i<29?.12:.4, f=eo(seg(t,p[0],p[0]+dur));
  $('calPg').style.transform=`rotateX(${(1-f)*-80}deg)`; $('calShade').style.opacity=1-f;
  /* position: big & centered in the hook, small at top-left afterwards */
  const m=eio(seg(t,S('svar')-.5,S('svar')+.2));
  const x=lerp(300,90,m), y=lerp(460,440,m), sc=lerp(1,.625,m);
  const C=$('cal'); C.style.opacity=fade(t,0,S('bureau')-.05,.4); C.style.transform=`translate(${x}px,${y}px) scale(${sc})`;}
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; Object.values(LBL).forEach(d=>d.style.opacity=0);
  header(t); caption(t); cal(t);
  const h=S('hook'),sv=S('svar'),d1=S('dag1'),lk=S('link'),ug=S('uger'),sn=S('senere'),bu=S('bureau'),c=S('cta');
  /* ---------- hook ---------- */
  const pc=fade(t,W('hook','telefonen')-.4,sv-.05,.4); $('phoneC').style.opacity=pc; $('phoneC').style.transform=`translateY(${(1-pc)*30}px)`;
  $('flat').style.strokeDashoffset=1-eio(seg(t,W('hook','telefonen'),W('hook','før')+.2));
  const sp=W('hook','spildt'); const stp=seg(t,sp-.15,sp+.15);
  $('stamp').style.opacity=clamp(stp*2)*(1-seg(t,sv-.5,sv-.2)); $('stamp').style.transform=`rotate(-12deg) scale(${lerp(1.6,1,eo(stp))})`;
  showLabel('same',560,1370,W('hook','før')-.2,sv-.2,()=>{const r=$('phoneC').getBoundingClientRect();return{x:r.left+480,y:r.top+242}});
  /* ---------- station card ---------- */
  const so=fade(t,sv-.1,bu-.05,.45); $('st').style.opacity=so; $('st').style.transform=`translateX(${(1-eo(seg(t,sv-.1,sv+.35)))*60}px)`;
  const SK=['svar','dag1','link','uger','senere'];
  SK.forEach((k,i)=>{const a=S(k)-.15,b=i<4?S(SK[i+1])-.15:1e9;const el=$('st_'+k);
    const pin=eo(seg(t,a,a+.35)),pout=eio(seg(t,b,b+.3)); el.style.opacity=pin*(1-pout); el.style.transform=`translateY(${(1-pin)*40-pout*40}px)`});
  /* ---------- svar: time line ---------- */
  const rc=fade(t,sv+.2,d1-.05,.45); $('rulerC').querySelector('.q').style.opacity=eo(seg(t,W('svar','google')-.3,W('svar','google')+.2)); $('rulerC').style.opacity=rc; $('rulerC').style.transform=`translateY(${(1-rc)*30}px)`;
  const ta=W('svar','timer'), tb=W('svar','måneder');
  const fp=eio(seg(t,ta-.1,tb+.3)); $('rlF').style.width=(680*fp)+'px';
  [0,1/3,2/3,1].forEach((p,i)=>{const on=fp>=p-.001&&t>ta-.15; $('rt'+i).className='rt'+(on?' on':''); $('rn'+i).className='rn'+(on?' on':'')});
  showLabel('noDate',500,770,W('svar','dato')-.2,W('svar','google')-.1,()=>{const r=$('cal').getBoundingClientRect();return{x:r.right-10,y:r.top+r.height*.6}});
  /* ---------- dag1: measuring tool ---------- */
  const gc=fade(t,d1+.4,lk-.05,.45); $('gsc').style.opacity=gc; $('gsc').style.transform=`translateY(${(1-gc)*30}px)`;
  const nv=Math.round(1240*eo(seg(t,W('dag1','vist')-.2,W('dag1','vist')+.8))), nk=Math.round(38*eo(seg(t,W('dag1','klikker')-.3,W('dag1','klikker')+.5)));
  $('kvN').textContent=nv.toLocaleString('da-DK'); $('kkN').textContent=nk;
  $('chL').style.strokeDashoffset=1-eio(seg(t,W('dag1','vist')-.2,W('dag1','klikker')+.4));
  const sv2=W('dag1','sammenligne'); $('saved').style.opacity=eo(seg(t,sv2-.3,sv2+.1)); $('saved').style.transform=`scale(${lerp(.8,1,back(seg(t,sv2-.3,sv2+.1)))})`;
  /* ---------- link map ---------- */
  const mp=fade(t,lk-.2,ug-.05,.45); $('map').style.opacity=mp; $('map').style.transform=`translateY(${(1-mp)*30}px)`;
  const fo=W('link','forside'), kn=W('link','kender');
  $('lnN').style.strokeDashoffset=1-eio(seg(t,fo-.1,fo+.6));
  const found=t>kn+.3; const PN=$('pNew');
  PN.style.borderStyle=found?'solid':'dashed'; PN.style.borderColor=found?'#047857':'#A8A29E'; PN.style.background=found?'#ECFDF5':'#fff'; PN.style.color=found?'#047857':'#78716C';
  $('pNewS').textContent=found?'Fundet':(t>fo+.4?'Link fra forsiden':'Ingen links hertil');
  const bt=$('bot'); const bp=eio(seg(t,W('link','finder')-.2,kn+.3));
  const route=[[450,105],[450,105],[735,375]]; /* from forside centre to new page */
  const bx=lerp(450,858,bp), by=lerp(105,302,bp);
  bt.style.left=bx+'px'; bt.style.top=by+'px'; bt.style.opacity=fade(t,W('link','finder')-.4,ug-.2,.3);
  showLabel('orphan',700,880,lk+.1,fo+.3,()=>{const r=PN.getBoundingClientRect();return{x:r.left+125,y:r.top}});
  showLabel('found',700,880,kn+.2,ug-.2,()=>{const r=PN.getBoundingClientRect();return{x:r.left+125,y:r.top}});
  /* ---------- uger: notes board ---------- */
  const bo=fade(t,ug-.2,sn-.05,.45); $('board').style.opacity=bo; $('board').style.transform=`translateY(${(1-bo)*30}px)`;
  const nA=W('uger','ændre'), nB=W('uger','sker'), dt=W('uger','datoen');
  for(let i=0;i<6;i++){const a=lerp(nA-.2,nB,i/5); const p=seg(t,a,a+.25), out=seg(t,dt-.6,dt-.2);
    const el=$('nt'+i); el.style.opacity=clamp(p*2)*(1-out); el.style.transform=`rotate(${NOTES_R[i]}deg) scale(${lerp(.7,1,back(p))})`}
  const bx2=seg(t,nB+.1,nB+.35); $('boardX').style.opacity=clamp(bx2*2)*(1-seg(t,dt-.6,dt-.2)); $('boardX').style.transform=`rotate(-8deg) scale(${lerp(1.5,1,eo(bx2))})`;
  const g=seg(t,dt-.1,dt+.3); $('ntG').style.opacity=clamp(g*2); $('ntG').style.transform=`rotate(-2deg) scale(${lerp(.7,1,back(g))})`;
  showLabel('wait',480,870,W('uger','uger',1)-.3,sn-.2,()=>{const r=$('ntG').getBoundingClientRect();return{x:r.left+300,y:r.top}});
  /* ---------- senere: compare bars ---------- */
  const cp=fade(t,sn-.2,bu-.05,.45); $('cmp').style.opacity=cp; $('cmp').style.transform=`translateY(${(1-cp)*30}px)`;
  const g0=eo(seg(t,W('senere','sammenlign')-.1,W('senere','sammenlign')+.5));
  const g1=eo(seg(t,W('senere','oftere')-.3,W('senere','oftere')+.4)), g2=eo(seg(t,W('senere','flere')-.3,W('senere','flere')+.4));
  const HB=[[150*g0,g0],[196*g1,g1],[140*g0,g0],[190*g2,g2]];
  HB.forEach((v,i)=>{const b=$('b'+i); b.style.height=Math.max(4,v[0])+'px'; b.querySelector('span').style.opacity=v[1]; b.querySelector('em').style.opacity=Math.max(g0,v[1])});
  const ms=W('senere','måneder'); $('slow').style.opacity=eo(seg(t,ms-.3,ms+.1)); $('slow').style.transform=`scale(${lerp(.8,1,back(seg(t,ms-.3,ms+.1)))})`;
  showLabel('up',620,1400,W('senere','oftere'),ms-.4,()=>{const r=$('b1').getBoundingClientRect();return{x:r.left+70,y:r.bottom+50}});
  /* ---------- bureau ---------- */
  const ak=fade(t,bu-.1,c-.05,.45); $('ask').style.opacity=ak; $('ask').style.top=lerp(640,450,eio(seg(t,W('bureau','lover')-.6,W('bureau','lover'))))+'px'; $('ask').querySelector('.t').style.opacity=eo(seg(t,W('bureau','hvilke')-.4,W('bureau','hvilke'))); $('ask').querySelector('.s').style.opacity=eo(seg(t,W('bureau','anbefaler')-.4,W('bureau','anbefaler'))); $('ask').style.transform=`translateY(${(1-ak)*30}px)`;
  const of=fade(t,W('bureau','lover')-.5,c-.05,.45); $('offer').style.opacity=of; $('offer').style.transform=`rotate(${lerp(4,-1.5,eo(of))}deg) translateY(${(1-of)*40}px)`;
  const ga=W('bureau','garantere'); const gs=seg(t,ga-.15,ga+.15);
  $('gStamp').style.opacity=clamp(gs*2); $('gStamp').style.transform=`rotate(-9deg) scale(${lerp(1.6,1,eo(gs))})`;
  showLabel('ask',540,970,W('bureau','anbefaler')-.2,W('bureau','lover')-.6,()=>{const r=$('ask').getBoundingClientRect();return{x:r.left+700,y:r.bottom}});
  /* ---------- cta ---------- */
  const cc=eo(seg(t,c-.2,c+.3)); $('ctaCard').style.opacity=cc; $('ctaCard').style.transform=`translateY(${(1-cc)*40}px)`;
  [0,1,2].forEach(i=>{const el=$('cr'+i),p=eo(seg(t,c+.3+i*.25,c+.65+i*.25));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*24}px)`;pop($('ck'+i),W('cta','tre')+i*.25)});
  const ks=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,ks-.3,ks)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,ks+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent2=t>tj+.35; $('fSend').style.background=sent2?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent2?ICON.V:ICON.arrow;
'''.replace('NOTES_R', 'NR')
CONTENT = CONTENT.replace("window.DURATION", "const NR=" + str([n[3] for n in NOTES]) + ";\nwindow.DURATION", 1)
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT + tail
open('video/scenes/seo-tid.html', 'w').write(html)
print('ok', len(html))
