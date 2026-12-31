"""Scene 'google-eller-facebook': 100 små figurer i et 10x10-felt (hver figur = 1 %), der farves efter, hvor de startede
deres søgning (et levende vaffeldiagram), tællende farvechips, et fiktivt Facebook-agtigt opslag i hooket, kort med
'3 af 4' og '2 af 5', en Google-profil med tjekliste, en mobilside med ring-knap og ydelsessider, og en vejviser,
hvor alle pile peger mod samme hjemmeside."""
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Vær der, hvor kunden <em>starter.</em></div><div class="e s">Vi kigger gratis på din hjemmeside og Google-profil og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)

GX, GY, C = 150, 432, 78           # grid origin and cell size (10x10 -> 780 x 780)
COL = dict(g='#047857', m='#34D399', s='#7C3AED', o='#57534E', idle='#D6D3D1')

CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden}
#world *{font-variant-numeric:lining-nums}
#grid{position:absolute;left:@GXpx;top:@GYpx;width:780px;height:780px}
.pc{position:absolute;width:78px;height:78px;display:flex;align-items:center;justify-content:center;color:#D6D3D1;opacity:0}
.pc svg{display:block}
#src{position:absolute;left:0;width:1080px;top:384px;text-align:center;font:600 25px/1 I;color:var(--muted);opacity:0}
#src b{color:var(--ink)}
.chip{position:absolute;width:450px;height:96px;border-radius:22px;background:#fff;box-shadow:0 16px 30px -22px rgba(0,0,0,.4);display:flex;align-items:center;gap:18px;padding:0 22px;opacity:0}
.chip .sw{width:40px;height:40px;border-radius:10px;flex:none}
.chip b{font:800 52px/1 ID;letter-spacing:-1px;min-width:118px;white-space:nowrap}
.chip span{font:700 27px/1.15 I;color:var(--ink)}
.chip span small{display:block;font:600 21px/1.2 I;color:var(--muted);margin-top:3px}
#post{position:absolute;left:140px;top:450px;width:800px;height:790px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.4);opacity:0;overflow:hidden}
#post .av{position:absolute;left:30px;top:30px;width:84px;height:84px;border-radius:50%;background:#064E3B;color:#fff;font:800 34px/84px ID;text-align:center}
#post .nm{position:absolute;left:134px;top:36px;font:700 38px/1 I}
#post .tm{position:absolute;left:134px;top:84px;font:500 25px/1 I;color:var(--muted)}
#post .tg{position:absolute;right:28px;top:34px;font:600 22px/1 I;color:#A8A29E;border:2px solid #EEE8E1;border-radius:8px;padding:6px 10px}
#post .tx{position:absolute;left:30px;top:146px;width:740px;font:500 32px/1.3 I}
#post .img{position:absolute;left:0;top:250px;width:800px;height:420px}
#post .rx{position:absolute;left:30px;top:696px;display:flex;gap:40px;font:700 32px/1 I;color:#57534E;align-items:center}
#post .rx i{font-style:normal;display:inline-flex;align-items:center;gap:10px}
.ovc{position:absolute;left:90px;width:900px;border-radius:30px;background:#fff;box-shadow:0 26px 50px -30px rgba(0,0,0,.45);opacity:0;z-index:6}
.ovc .big{position:absolute;left:40px;top:34px;font:800 96px/1 ID;letter-spacing:-2px;color:var(--ink)}
.ovc .t{position:absolute;left:300px;top:44px;width:560px;font:700 36px/1.2 PF}
.ovc .row{position:absolute;left:40px;display:flex;gap:26px}
.mp{width:70px;height:82px;position:relative;color:#7C3AED}
#gbox{position:absolute;left:640px;top:-64px;width:220px;height:160px;border-radius:22px;border:4px dashed #047857;background:#ECFDF5;font:800 36px/60px ID;color:#047857;text-align:center}
.arrs{position:absolute;left:-6px;top:-34px;font:800 24px/1 ID;color:#047857;opacity:0;white-space:nowrap}
.mv{position:absolute;top:0;z-index:2;width:70px;height:82px;color:#57534E}
#prof{position:absolute;left:90px;top:440px;width:900px;height:900px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.4);opacity:0;overflow:hidden;z-index:6}
#prof .mapb{position:absolute;left:0;top:0;width:900px;height:220px;background:#E7F0EA}
#prof .av{position:absolute;left:36px;top:170px;width:100px;height:100px;border-radius:26px;background:#064E3B;color:#fff;font:800 40px/100px ID;text-align:center;border:6px solid #fff}
#prof .nm{position:absolute;left:160px;top:236px;font:700 44px/1 PF}
#prof .tg{position:absolute;right:30px;top:240px;font:600 22px/1 I;color:#A8A29E;border:2px solid #EEE8E1;border-radius:8px;padding:6px 10px}
.prow{position:absolute;left:36px;width:828px;height:132px;border-radius:22px;background:#F7F5F1;display:flex;align-items:center;gap:24px;padding:0 26px}
.prow .ic{width:64px;height:64px;border-radius:18px;background:#E7E5E4;display:flex;align-items:center;justify-content:center;flex:none}
.prow b{display:block;font:700 38px/1.1 I}.prow small{display:block;font:500 26px/1.3 I;color:var(--muted);margin-top:6px}
.prow .ok{margin-left:auto;width:58px;height:58px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;opacity:0;flex:none}
.prow .no{margin-left:auto;width:58px;height:58px;border-radius:50%;border:4px dashed #D6D3D1;flex:none}
#phone{position:absolute;left:130px;top:430px;width:480px;height:930px;border-radius:60px;background:#1C1917;padding:18px;opacity:0;z-index:6;box-shadow:0 34px 60px -30px rgba(0,0,0,.6)}
#phone .scr{position:absolute;left:18px;top:18px;width:444px;height:894px;border-radius:44px;background:#fff;overflow:hidden}
#phone .url{position:absolute;left:24px;top:26px;width:396px;height:50px;border-radius:25px;background:#F1EDE7;font:600 22px/50px I;color:#78716C;text-align:center}
#phone .logo{position:absolute;left:28px;top:104px;font:700 34px/1 PF}
#ring{position:absolute;left:24px;top:160px;width:396px;height:96px;border-radius:24px;background:#047857;color:#fff;font:800 36px/96px I;text-align:center;transform-origin:50% 50%}
#phone .hero{position:absolute;left:24px;top:282px;width:396px;font:700 34px/1.2 PF}
.svc{position:absolute;left:24px;width:396px;height:92px;border-radius:20px;background:#F7F5F1;display:flex;align-items:center;padding:0 22px;font:700 30px/1 I;gap:14px}
.svc i{margin-left:auto;font-style:normal;color:#047857;font:800 30px/1 ID}
.pg{position:absolute;width:250px;height:170px;border-radius:20px;background:#fff;border:4px solid #047857;box-shadow:0 18px 30px -20px rgba(0,0,0,.4);opacity:0;z-index:7;padding:16px 18px}
.pg u{display:block;text-decoration:none;font:600 16px/1.15 I;word-break:break-all;color:#78716C}
.pg b{display:block;margin-top:14px;font:700 30px/1.1 PF}
.pg i{display:block;margin-top:16px;height:12px;width:170px;border-radius:6px;background:#EEE8E1}
#sign{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;z-index:6}
.arw{position:absolute;left:70px;width:400px;height:120px;border-radius:20px;color:#fff;font:800 38px/120px I;padding-left:30px;opacity:0}
.arw:after{content:'';position:absolute;right:-50px;top:0;border-left:50px solid currentColor;border-top:60px solid transparent;border-bottom:60px solid transparent}
#site{position:absolute;left:600px;top:700px;width:420px;height:360px;border-radius:30px;background:#fff;box-shadow:0 30px 60px -30px rgba(0,0,0,.45);opacity:0;overflow:hidden}
#site .bar{height:56px;background:#F1EDE7;display:flex;align-items:center;gap:8px;padding:0 18px}
#site .bar i{width:14px;height:14px;border-radius:50%;background:#D6D3D1}
#site .bar span{margin-left:10px;font:600 22px/1 I;color:#78716C}
#site .h{position:absolute;left:28px;top:84px;font:700 40px/1.1 PF}
#site .r{position:absolute;left:28px;top:170px;width:364px;height:76px;border-radius:18px;background:#047857;color:#fff;font:800 30px/76px I;text-align:center}
#site .f{position:absolute;left:28px;top:276px;font:600 21px/1 I;color:#A8A29E}
#lines{position:absolute;left:0;top:0;width:1080px;height:1920px}
#heart{position:absolute;left:0;top:0;width:60px;height:60px;opacity:0;z-index:7}
#sumc{position:absolute;left:150px;top:1222px;width:780px;height:200px;border-radius:28px;background:#064E3B;color:#fff;opacity:0;z-index:7;display:flex;align-items:center;gap:26px;padding:0 36px}
#sumc .ck{width:84px;height:84px;border-radius:50%;background:#34D399;display:flex;align-items:center;justify-content:center;flex:none}
#sumc b{font:700 42px/1.15 PF}#sumc small{display:block;margin-top:10px;font:600 24px/1.2 I;color:#A7F3D0}
#ctaCard{position:absolute;left:90px;top:430px;width:900px;height:700px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.35);opacity:0;z-index:8}
#ctaCard .hd{height:110px;display:flex;align-items:center;gap:16px;padding:0 36px;font:700 40px/1 PF;border-bottom:3px solid #F1ECE5}
.crow{position:absolute;left:36px;width:828px;height:150px;border-radius:22px;background:#F7F5F1;display:flex;align-items:center;gap:24px;padding:0 26px;opacity:0}
.crow .n{width:64px;height:64px;border-radius:50%;background:var(--dark);color:#fff;font:800 32px/1 ID;display:flex;align-items:center;justify-content:center;flex:none}
.crow b{display:block;font:700 40px/1.1 I}.crow small{display:block;font:500 28px/1.3 I;color:var(--muted);margin-top:8px}
.crow .ok{margin-left:auto;width:60px;height:60px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;opacity:0;flex:none}
.comment8{position:absolute;left:90px;top:1200px;width:900px;height:120px;border-radius:60px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0;box-shadow:0 20px 40px -26px rgba(0,0,0,.3);z-index:8}
'''
CSS = CSS.replace('@GXpx', f'{GX}px').replace('@GYpx', f'{GY}px')

CHK = lambda s=30: f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
PERSON = lambda w=54, h=66: f'<svg width="{w}" height="{h}" viewBox="0 0 32 40"><circle cx="16" cy="9" r="7.5" fill="currentColor"/><path d="M2 39c0-10 6-17 14-17s14 7 14 17z" fill="currentColor"/></svg>'
HEART = '<svg width="60" height="60" viewBox="0 0 24 24"><path d="M12 21s-8-5.2-8-11a4.5 4.5 0 018-2.8A4.5 4.5 0 0120 10c0 5.8-8 11-8 11z" fill="#C8321E"/></svg>'
THUMB = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#57534E" stroke-width="2.4" stroke-linejoin="round"><path d="M7 10v11H3V10zM7 10l4-7c1.7 0 2.6 1.2 2.3 2.8L12.6 9H19a2 2 0 012 2.3l-1.3 7.5A2 2 0 0117.7 21H7"/></svg>'
BUB = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#57534E" stroke-width="2.4" stroke-linejoin="round"><path d="M4 5h16v11H9l-5 4z"/></svg>'
BATH = ('<svg class="img" width="800" height="420" viewBox="0 0 800 420"><rect width="800" height="420" fill="#E0F2F1"/>'
        + ''.join(f'<rect x="{x*80+2}" y="{y*70+2}" width="76" height="66" fill="#F0FDFA" stroke="#CCE7E4" stroke-width="2"/>' for x in range(10) for y in range(6))
        + '<rect x="90" y="250" width="380" height="120" rx="40" fill="#fff" stroke="#94A3B8" stroke-width="6"/><rect x="560" y="120" width="140" height="190" rx="14" fill="#fff" stroke="#94A3B8" stroke-width="6"/>'
        + '<path d="M600 160h60" stroke="#CBD5E1" stroke-width="8" stroke-linecap="round"/><rect x="0" y="370" width="800" height="50" fill="#A8A29E"/>'
        + '<path d="M170 250v-90a40 40 0 0180 0" fill="none" stroke="#64748B" stroke-width="10" stroke-linecap="round"/></svg>')
PIN = '<svg width="34" height="40" viewBox="0 0 24 30"><path d="M12 29S2 17 2 11a10 10 0 0120 0c0 6-10 18-10 18z" fill="#78716C"/><circle cx="12" cy="11" r="4" fill="#fff"/></svg>'
ICO = {
 'kat': '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#57534E" stroke-width="2.4" stroke-linejoin="round"><path d="M3 12l9-9h8v8l-9 9z"/><circle cx="16" cy="8" r="1.6" fill="#57534E"/></svg>',
 'yd': '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#57534E" stroke-width="2.4" stroke-linecap="round"><path d="M8 6h12M8 12h12M8 18h12"/><circle cx="4" cy="6" r="1" fill="#57534E"/><circle cx="4" cy="12" r="1" fill="#57534E"/><circle cx="4" cy="18" r="1" fill="#57534E"/></svg>',
 'tid': '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#57534E" stroke-width="2.4" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'bil': '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#57534E" stroke-width="2.4" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 16l5-5 4 4 3-3 6 6"/><circle cx="16" cy="9" r="1.6" fill="#57534E"/></svg>',
}

cells = ''
for i in range(100):
    r, c = divmod(i, 10)
    cells += f'<div class="pc" id="c{i}" style="left:{c*C}px;top:{r*C}px">{PERSON()}</div>'

def chip(i, x, y, color, n, t, sub=''):
    sub = f'<small>{sub}</small>' if sub else ''
    return f'<div class="chip" id="ch{i}" style="left:{x}px;top:{y}px"><div class="sw" style="background:{color}"></div><b id="chN{i}" style="color:{color}">{n}</b><span>{t}{sub}</span></div>'

def prow(i, top, ic, t, s):
    return f'<div class="prow" id="pr{i}" style="top:{top}px"><div class="ic">{ICO[ic]}</div><div><b>{t}</b><small>{s}</small></div><div class="no" id="pn{i}"></div><div class="ok" id="pk{i}" style="position:absolute;right:26px">{CHK(30)}</div></div>'

SVCS = ['Køkken', 'Badeværelse', 'Gulve', 'Tag og vinduer']
PGX = [[650, 470], [650, 660], [650, 850], [650, 1040]]
ARWS = [['Google-søgning', COL['g'], 560], ['Google Maps', '#059669', 760], ['Facebook', COL['s'], 960]]

BODY = '''<div id="world">
<div id="src">Kilde: <b>BrightLocal 2026</b> · 1.227 forbrugere i <b>USA</b> · hver figur = 1 %</div>
<div id="grid">''' + cells + '''</div>
''' + chip(0, 80, 1232, COL['g'], '0', 'Google-søgning') + chip(1, 550, 1232, COL['m'], '0', 'Google Maps') \
    + chip(2, 80, 1342, COL['s'], '0', 'Sociale medier') + chip(3, 550, 1342, COL['o'], '0', 'Andre steder', 'fx AI, andre kort') + '''
<div id="post"><div class="av">HB</div><div class="nm">Hansen Byg</div><div class="tm">I går · Roskilde</div><div class="tg">Fiktivt eksempel</div>
<div class="tx">Nyt badeværelse færdigt i dag. Tak for et godt samarbejde!</div>''' + BATH + '''
<div class="rx"><i>''' + THUMB + '''<span id="likes">0</span></i><i>''' + BUB + '''<span>3</span></i></div></div>
<div id="heart">''' + HEART + '''</div>
<div class="ovc" id="m1" style="top:450px;height:330px"><div class="big">3 af 4</div><div class="t">brugte mere end ét sted, før de valgte</div>
<div class="row" style="top:190px">''' + ''.join(f'<div class="mp" id="m1p{k}" style="color:{"#047857" if k < 3 else "#A8A29E"}">{PERSON(70, 82)}<div class="arrs" id="m1a{k}">+1 sted</div></div>' for k in range(4)) + '''</div></div>
<div class="ovc" id="m2" style="top:820px;height:360px"><div class="big">2 af 5</div><div class="t">af dem, der startede et andet sted, gik videre til Google</div>
<div class="row" style="top:200px;width:820px;height:100px">''' + ''.join(f'<div class="mv" id="m2p{k}" style="left:{k*96}px;color:{"#7C3AED" if k % 2 == 0 else "#57534E"}">{PERSON(70, 82)}</div>' for k in range(5)) + '''<div id="gbox">Google</div></div><div style="position:absolute;left:300px;top:150px;font:600 22px/1 I;color:var(--muted)">ca. to ud af fem · BrightLocal 2026, USA</div></div>
<div id="prof"><div class="mapb"><svg width="900" height="220"><path d="M0 150C200 120 300 190 480 140S760 60 900 90" stroke="#fff" stroke-width="16" fill="none"/><path d="M300 0v220M650 0v220" stroke="#fff" stroke-width="10"/></svg></div>
<div class="av">HB</div><div class="nm">Hansen Byg</div><div class="tg">Fiktivt eksempel</div>
''' + prow(0, 320, 'kat', 'Kategori', 'Tømrer') + prow(1, 466, 'yd', 'Ydelser', 'Køkken, badeværelse, gulve …') + prow(2, 612, 'tid', 'Åbningstider', 'Man–fre 7–16') + prow(3, 758, 'bil', 'Billeder', 'Rigtige billeder af jeres arbejde') + '''</div>
<div id="phone"><div class="scr"><div class="url">hansenbyg.dk</div><div class="logo">Hansen Byg</div><div id="ring">Ring til os</div>
<div class="hero">Tømrer i Roskilde og omegn</div>''' + ''.join(f'<div class="svc" id="sv{k}" style="top:{400+k*108}px">{s}<i>→</i></div>' for k, s in enumerate(SVCS)) + '''
<div style="position:absolute;left:24px;top:850px;font:600 20px/1 I;color:#A8A29E">Fiktivt eksempel</div></div></div>
''' + ''.join(f'<div class="pg" id="pg{k}" style="left:{PGX[k][0]}px;top:{PGX[k][1]}px"><u>hansenbyg.dk/{s.lower().replace(" og ", "-").replace("æ", "ae").replace("ø", "oe")}</u><b>{s}</b><i></i><i style="width:120px"></i></div>' for k, s in enumerate(SVCS)) + '''
<div id="sign"><svg id="lines" width="1080" height="1920"></svg>
''' + ''.join(f'<div class="arw" id="ar{k}" style="top:{y}px;background:{c};color:{c}"><span style="color:#fff">{t}</span></div>' for k, (t, c, y) in enumerate(ARWS)) + '''
<div id="site"><div class="bar"><i></i><i></i><i></i><span>hansenbyg.dk</span></div><div class="h">Hansen Byg</div><div class="r">Ring til os</div><div class="f">Fiktivt eksempel</div></div></div>
<div id="sumc"><div class="ck">''' + CHK(44) + '''</div><div><b>Vær der, hvor kunden starter</b><small>Google-profil · hjemmeside · Facebook, der linker</small></div></div>
<div id="ctaCard"><div class="hd"><div style="width:54px;height:54px;border-radius:50%;border:3px solid #E7E2DA;display:flex;align-items:center;justify-content:center;font:800 30px/1 ID;color:#1D4ED8">G</div>Gratis tjek</div>
<div class="crow" id="cr0" style="top:140px"><div class="n">1</div><div><b>Google-profil</b><small>Kategori, åbningstider, billeder</small></div><div class="ok" id="ck0">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr1" style="top:320px"><div class="n">2</div><div><b>Hjemmeside</b><small>Telefon øverst, mobil</small></div><div class="ok" id="ck1">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr2" style="top:500px"><div class="n">3</div><div><b>Facebook</b><small>Linker den til din side?</small></div><div class="ok" id="ck2">''' + CHK(28) + '''</div></div></div>
<div class="comment8" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
</div>
'''

CONTENT = '''/* ================= scene content ================= */
label('notHere','red','De fleste starter ikke her'); label('gAll','green','Google i alt: 61 af 100');
label('here','red','Her starter de fleste'); label('you','red','Her er du');
label('ringL','green','Øverst, ét tryk'); label('own','green','Én side pr. ydelse');
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
const COL=''' + str(COL).replace("'", '"') + ''';
const ORD=i=>i<52?'g':i<61?'m':i<70?'s':'o';
const fade=(t,a,b,o=.4)=>eo(seg(t,a,a+o))*(1-eio(seg(t,b-o,b)));
const mix=(a,b,p)=>{const h=x=>[1,3,5].map(k=>parseInt(x.slice(k,k+2),16));const A=h(a),B=h(b);return 'rgb('+A.map((v,i)=>Math.round(lerp(v,B[i],clamp(p)))).join(',')+')'};
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; Object.values(LBL).forEach(d=>d.style.opacity=0);
  header(t); caption(t);
  const h=S('hook'),st=S('study'),go=S('google'),so=S('social'),to=S('total'),mu=S('multi'),wr=S('wrong'),tu=S('turn'),f1=S('f1'),f2=S('f2'),f3=S('f3'),sm=S('sum'),c=S('cta');
  /* hook: fictional social post */
  const po=fade(t,0,st+.2,.45); $('post').style.opacity=po; $('post').style.transform=`translateY(${(1-po)*40}px) scale(${lerp(1,.9,seg(t,W('hook','helt')-.2,st+.2))}) rotate(${-3*seg(t,W('hook','helt')-.2,st+.2)}deg)`;
  $('likes').textContent=Math.round(24*eo(seg(t,.3,W('hook','men'))));
  const hp=seg(t,.4,1.4); $('heart').style.opacity=Math.sin(hp*Math.PI); $('heart').style.left='560px'; $('heart').style.top=(800-hp*220)+'px';
  showLabel('notHere',250,1290,W('hook','andet')-.1,st,()=>{const r=$('post').getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom-20}});
  /* grid: appears in study, fills by start channel */
  const gIn=t<sm-.6?1:1, gHide=Math.max(fade(t,mu-.2,wr+.1,.4)*.82,fade(t,f1-.3,sm+.1,.45));
  const FILL={g:[W('google','halvdelen')-.3,1.5],m:[W('google','maps')-.2,.6],s:[W('social','ni')-.2,.6],o:[W('social','resten')-.1,1.1]};
  const IDX={g:0,m:52,s:61,o:70}, NUM={g:52,m:9,s:9,o:30};
  for(let i=0;i<100;i++){const el=$('c'+i),k=ORD(i),[a,d]=FILL[k],n=NUM[k],j=i-IDX[k];
    const ap=eo(seg(t,st-.2+i*.012,st+.2+i*.012));
    const fp=seg(t,a+d*j/n,a+d*j/n+.25);
    el.style.color=mix(COL.idle,COL[k],fp);
    let op=ap*(1-gHide);
    let sc=lerp(.4,1,back(clamp(ap)))*(1+.18*Math.sin(clamp(fp)*Math.PI));
    if(i<61) sc*=1+.12*Math.sin(clamp(seg(t,W('total','seks')-.1+(i%10)*.02,W('total','seks')+.5+(i%10)*.02))*Math.PI);
    /* wrong: only social lit */
    const wd=fade(t,wr-.1,tu+.1,.4); if(k!=='s') op*=1-.7*wd; else sc*=1+.1*wd;
    el.style.opacity=op; el.style.transform=`scale(${sc}) translateY(${Math.sin(t*2+i)*1.2}px)`}
  $('src').style.opacity=fade(t,st,to,.4);
  const NN=[52,9,9,30],KK=['g','m','s','o'];
  for(let i=0;i<4;i++){const [a,d]=FILL[KK[i]],el=$('ch'+i),p=fade(t,a-.3,mu+.1,.4)+(i===2?fade(t,wr-.1,tu+.1,.4):0)*(t>mu?1:0);
    el.style.opacity=clamp(p); el.style.transform=`translateY(${(1-eo(clamp(p)))*20}px)`;
    $('chN'+i).textContent=Math.round(NN[i]*eo(seg(t,a,a+d)))+' %'}
  showLabel('gAll',300,372,W('total','seks')-.1,mu-.1,()=>{const r=$('c45').getBoundingClientRect();return{x:r.left+r.width/2,y:r.top+10}});
  /* multi cards */
  const m1=fade(t,mu-.1,wr-.05,.4); $('m1').style.opacity=m1; $('m1').style.transform=`translateY(${(1-m1)*30}px)`;
  for(let k=0;k<3;k++){const p=seg(t,W('multi','ét')-.2+k*.15,W('multi','ét')+.2+k*.15);$('m1a'+k).style.opacity=clamp(p*2)*m1;$('m1a'+k).style.transform=`translateY(${(1-eo(p))*10}px)`}
  const m2=fade(t,W('multi','af')-.3,wr-.05,.4); $('m2').style.opacity=m2; $('m2').style.transform=`translateY(${(1-m2)*30}px)`;
  [0,1].forEach(k=>{const p=eio(seg(t,W('multi','videre')-.2+k*.25,W('multi','videre')+.7+k*.25)),el=$('m2p'+k);
    el.style.left=lerp(k*96,660+k*90,p)+'px'; el.style.top=(-Math.sin(p*Math.PI)*40)+'px'; el.style.color=p>.95?'#047857':(k%2===0?'#7C3AED':'#57534E')});
  /* wrong labels */
  showLabel('here',330,372,W('wrong','ikke')-.15,tu-.1,()=>{const r=$('c24').getBoundingClientRect();return{x:r.left+r.width/2,y:r.top+10}});
  showLabel('you',600,1250,W('wrong','facebook-side')-.1,tu-.1,()=>{const r=$('c65').getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom-6}});
  /* f1: profile */
  const pf=fade(t,f1-.2,f2-.05,.45); $('prof').style.opacity=pf; $('prof').style.transform=`translateY(${(1-pf)*40}px)`;
  const PW=[W('f1','kategori'),W('f1','ydelser'),W('f1','åbningstider'),W('f1','billeder')];
  PW.forEach((w,i)=>{pop($('pk'+i),w-.1);$('pn'+i).style.opacity=t<w?1:0; $('pr'+i).style.background=t>w?'#ECFDF5':'#F7F5F1'});
  /* turn: preview of the three tools */
  /* f2: phone */
  const ph=fade(t,f2-.2,f3-.05,.45); $('phone').style.opacity=ph; $('phone').style.transform=`translateY(${(1-ph)*40}px)`;
  $('ring').style.transform=`scale(${1+.1*Math.sin(clamp(seg(t,W('f2','øverst')-.2,W('f2','øverst')+.5))*Math.PI)})`;
  showLabel('ringL',640,620,W('f2','telefonnummeret')-.1,W('f2','ydelse')-.6,()=>{const r=$('ring').getBoundingClientRect();return{x:r.right-6,y:r.top+r.height/2}});
  for(let k=0;k<4;k++){const p=fade(t,W('f2','egen')-.3+k*.15,f3-.05,.35),el=$('pg'+k),sv=$('sv'+k).getBoundingClientRect();
    el.style.opacity=p*ph; el.style.transform=`translate(${(1-eo(p))*(sv.left-PGXX[k][0])}px,${(1-eo(p))*(sv.top-PGXX[k][1])}px) scale(${lerp(.5,1,eo(p))})`}
  showLabel('own',650,1240,W('f2','side')+.1,f3-.1,null);
  /* f3: signpost */
  const sg=fade(t,f3-.2,sm-.05,.45); $('sign').style.opacity=sg;
  const AW=[f3+.1,f3+.4,W('f3','facebook')];
  let L='';
  for(let k=0;k<3;k++){const p=eo(seg(t,AW[k]-.2,AW[k]+.2)),el=$('ar'+k);el.style.opacity=p;el.style.transform=`translateX(${(1-p)*-60}px)`;
    const lp=eio(seg(t,W('f3','link')-.2+k*.15,W('f3','veje')+.2+k*.15)), y0=ARWS[k][2]+60, x0=520, x1=600, y1=880;
    if(lp>0) L+=`<path d="M${x0} ${y0} C ${x0+50} ${y0}, ${x1-60} ${y1}, ${lerp(x0,x1,lp)} ${lerp(y0,y1,lp)}" stroke="#047857" stroke-width="8" fill="none" stroke-linecap="round" stroke-dasharray="4 16"/>`}
  $('lines').innerHTML=L;
  const si=eo(seg(t,W('f3','link')-.3,W('f3','link')+.2)); $('site').style.opacity=si; $('site').style.transform=`scale(${lerp(.8,1,back(clamp(si)))*(1+.05*Math.sin(clamp(seg(t,W('f3','sted'),W('f3','sted')+.5))*Math.PI))})`;
  /* sum */
  const su=fade(t,W('sum','klart')-.2,c-.05,.4); $('sumc').style.opacity=su; $('sumc').style.transform=`translateY(${(1-su)*30}px)`;
  if(t>f1){const back2=eo(seg(t,sm-.1,sm+.6))*(1-eio(seg(t,c-.45,c-.05)));for(let i=0;i<100;i++){const el=$('c'+i);el.style.opacity=back2*(t>W('sum','klart')-.2?1:.55);el.style.color=COL[ORD(i)]}
    for(let i=0;i<4;i++){$('ch'+i).style.opacity=0}
    $('src').style.opacity=back2*(1-su)}
  /* cta */
  const cc=eo(seg(t,c-.2,c+.3)); $('ctaCard').style.opacity=cc; $('ctaCard').style.transform=`translateY(${(1-cc)*40}px)`;
  [0,1,2].forEach(i=>{const el=$('cr'+i),p=eo(seg(t,c+.3+i*.25,c+.65+i*.25));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*24}px)`;pop($('ck'+i),W('cta','tre')+i*.25)});
  const ks=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,ks-.3,ks)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,ks+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent2=t>tj+.35; $('fSend').style.background=sent2?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent2?ICON.V:ICON.arrow;
'''.replace('PGXX', str(PGX)).replace('ARWS[k][2]', 'ARY[k]')
CONTENT = CONTENT.replace("const ORD=", "const ARY=" + str([a[2] for a in ARWS]) + ";\nconst ORD=")
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT + tail
open('video/scenes/google-eller-facebook.html', 'w').write(html)
print('ok', len(html))
