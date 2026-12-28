"""Scene 'side-pr-ydelse': et mørkegrønt skærebræt med papirark. En rangliste med en papirflap over nummer ét,
én lang 'Ydelser'-side, der klippes i fire med en saks, en kopimaskine, der spytter næsten ens bysider ud, og et rødt stempel."""
import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Har <em>hver</em> ydelse sin egen side?</div><div class="e s">Vi kigger gratis på din hjemmeside og Google-profil og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)

CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:#F4EEE4}
#world *{font-variant-numeric:lining-nums}
#mat{position:absolute;left:36px;top:378px;width:1008px;height:1086px;border-radius:30px;background:#0B5641;
 background-image:linear-gradient(rgba(255,255,255,.07) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.07) 2px,transparent 2px),
 linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);
 background-size:120px 120px,120px 120px,24px 24px,24px 24px;background-position:24px 24px;box-shadow:inset 0 0 0 6px #094634,0 24px 50px -30px rgba(0,0,0,.5)}
#mat:after{content:"";position:absolute;left:24px;right:24px;top:10px;height:14px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.35) 0 2px,transparent 2px 24px)}
#drift{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 920px}
.paper{position:absolute;background:#fff;border-radius:10px;box-shadow:0 26px 40px -24px rgba(0,0,0,.55),0 2px 0 rgba(0,0,0,.05);opacity:0;overflow:hidden}
.ftag{position:absolute;right:22px;top:20px;font:700 20px/1 I;letter-spacing:1.5px;color:#A8A29E;border:2px solid #EEE8E1;border-radius:8px;padding:7px 10px;background:#fff;z-index:2}
/* ranking */
#rank{left:100px;top:432px;width:880px;height:980px}
#rank .t{position:absolute;left:44px;top:46px;font:700 52px/1 PF}
#rank .st{position:absolute;left:44px;top:118px;font:600 28px/1.3 I;color:var(--muted)}
.rr{position:absolute;left:44px;width:792px;height:118px;border-radius:18px;background:#F6F2EC;display:flex;align-items:center;gap:26px;padding:0 26px;opacity:0}
.rr .n{width:70px;height:70px;border-radius:50%;background:#D6CEC4;color:#fff;font:800 36px/1 ID;display:flex;align-items:center;justify-content:center;flex:none}
.rr b{font:700 40px/1.1 I}
.rr i{display:block;height:20px;border-radius:10px;background:#E4DDD3}
#rr0{background:#ECFDF5;box-shadow:inset 0 0 0 4px var(--green)} #rr0 .n{background:var(--green)} #rr0 b{color:#065F46;font-size:44px}
#flap{position:absolute;left:44px;width:792px;height:118px;border-radius:18px;background:#E7DCC8;display:flex;align-items:center;justify-content:center;font:800 64px/1 ID;color:#8A7A60;
 box-shadow:0 10px 20px -10px rgba(0,0,0,.35);transform-origin:50% 0;opacity:0;z-index:2;background-image:repeating-linear-gradient(135deg,rgba(255,255,255,.18) 0 10px,transparent 10px 20px)}
#rank .src{position:absolute;left:44px;bottom:40px;font:500 25px/1.35 I;color:var(--muted);width:800px}
/* one long page */
#one{left:170px;top:430px;width:740px;height:1000px;transform-origin:50% 0}
.url{height:66px;background:#F3EEE8;display:flex;align-items:center;gap:10px;padding:0 24px;font:600 26px/1 I;color:var(--muted);white-space:nowrap}
.url i{width:14px;height:14px;border-radius:50%;background:#D6CEC4;flex:none}
.url span{margin-left:10px}
#one h1{position:absolute;left:44px;top:104px;font:700 66px/1 PF}
.sec{position:absolute;left:44px;width:652px;height:160px;opacity:0}
.sec b{display:block;font:700 30px/1 I;padding:14px 16px 0;position:relative;z-index:1}
.sec i{display:block;height:13px;border-radius:7px;background:#ECE6DD;margin:14px 16px 0}
.sec .mark{position:absolute;left:4px;top:4px;height:48px;width:0;border-radius:8px;background:rgba(250,204,21,.55)}
.cut{position:absolute;left:10px;width:720px;height:0;border-top:4px dashed #A8A29E;opacity:0}
#sc{position:absolute;left:0;top:0;opacity:0;z-index:6}
/* search strip */
#q{position:absolute;left:80px;top:418px;width:920px;height:116px;border-radius:58px;background:#fff;display:flex;align-items:center;gap:22px;padding:0 34px;font:600 46px/1 I;opacity:0;box-shadow:0 20px 34px -22px rgba(0,0,0,.5);z-index:3}
.gl{width:60px;height:60px;border-radius:50%;border:3px solid #E7E2DA;display:flex;align-items:center;justify-content:center;font:800 34px/1 ID;color:#1D4ED8;flex:none}
.qcard{position:absolute;left:80px;top:1176px;width:920px;border-radius:26px;background:#FFFDF8;box-shadow:0 26px 50px -24px rgba(0,0,0,.55);padding:32px 40px 28px 40px;opacity:0;border-left:12px solid #FACC15;z-index:3}
.qcard p{font:600 42px/1.25 PF;color:var(--ink)}
.qcard small{display:block;margin-top:16px;font:600 25px/1.3 I;color:var(--muted)}
/* four service cards */
.card{width:450px;height:500px}
.card .url{height:58px;font-size:22px;padding:0 18px;transition:none}
.card .url.on{background:#D1FAE5;color:#065F46}
.card h2{position:absolute;left:28px;top:84px;font:700 44px/1 PF;white-space:nowrap}
.card .ul{position:absolute;left:28px;top:140px;height:7px;border-radius:4px;background:var(--green);width:0}
.card .ph{position:absolute;left:28px;top:166px;width:394px;height:196px;border-radius:14px;overflow:hidden;background:#EEE9E2}
.card .ph svg{position:absolute;inset:0;opacity:0}
.card .ln{position:absolute;left:28px;height:13px;border-radius:7px;background:#ECE6DD}
.card .th{position:absolute;top:384px;width:86px;height:86px;border-radius:12px;opacity:0;box-shadow:0 6px 12px -6px rgba(0,0,0,.4)}
.plus{position:absolute;font:800 30px/1 I;color:#fff;background:var(--green);border-radius:12px;padding:10px 14px;opacity:0;z-index:4;white-space:nowrap}
/* detail page */
#det{left:100px;top:430px;width:880px;height:1000px;transform-origin:50% 50%}
#det h1{position:absolute;left:44px;top:104px;font:700 64px/1 PF}
.drow{position:absolute;left:44px;width:792px;height:150px;border-radius:20px;background:#F7F4EF;display:flex;align-items:center;gap:24px;padding:0 26px;opacity:0}
.drow .ok{margin-left:auto;width:58px;height:58px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;flex:none;opacity:0}
.drow b{display:block;font:700 36px/1.1 I}.drow small{display:block;font:500 29px/1.3 I;color:var(--muted);margin-top:8px;white-space:nowrap}
.drow .ic{width:70px;height:70px;border-radius:16px;background:#E7F3EE;display:flex;align-items:center;justify-content:center;flex:none}
.pics{display:flex;gap:12px}.pics span{width:96px;height:70px;border-radius:10px;display:block}
.callb{display:inline-flex;align-items:center;gap:14px;background:var(--dark);color:#fff;font:700 32px/1 I;padding:18px 26px;border-radius:40px;margin-top:6px}
/* copies */
.cp{width:440px;height:560px}
.cp h3{position:absolute;left:30px;top:86px;font:700 38px/1.1 PF}
.cp .city{position:absolute;left:30px;top:138px;font:800 38px/1 I;color:var(--red);background:#FEE2E2;border-radius:8px;padding:6px 10px}
.cp .ln{position:absolute;left:30px;height:13px;border-radius:7px;background:#ECE6DD}
.cp .pp{position:absolute;left:30px;top:206px;width:380px;height:150px;border-radius:12px;background:#EEE9E2}
#cnt{position:absolute;left:860px;top:410px;width:150px;height:150px;border-radius:50%;background:var(--red);color:#fff;font:800 60px/150px ID;text-align:center;opacity:0;z-index:5;box-shadow:0 14px 26px -12px rgba(0,0,0,.5)}
#stamp{position:absolute;left:250px;top:700px;width:580px;height:200px;border:12px solid var(--red);border-radius:26px;color:var(--red);font:800 96px/176px ID;text-align:center;letter-spacing:4px;opacity:0;z-index:5;background:rgba(255,255,255,.82)}
/* summary + cta */
#sumc{left:90px;top:440px;width:900px;height:880px}
#sumc .hd,#ctaCard .hd{height:110px;display:flex;align-items:center;gap:16px;padding:0 36px;font:700 40px/1 PF;border-bottom:3px solid #F1ECE5}
.crow{position:absolute;left:36px;width:828px;height:150px;border-radius:22px;background:#F7F5F1;display:flex;align-items:center;gap:24px;padding:0 26px;opacity:0}
.crow .n{width:64px;height:64px;border-radius:50%;background:var(--dark);color:#fff;font:800 32px/1 ID;display:flex;align-items:center;justify-content:center;flex:none}
.crow b{display:block;font:700 40px/1.1 I}.crow small{display:block;font:500 28px/1.3 I;color:var(--muted);margin-top:8px}
.crow .ok{margin-left:auto;width:60px;height:60px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;opacity:0;flex:none}
#ctaCard{left:90px;top:440px;width:900px;height:700px}
.comment8{position:absolute;left:90px;top:1200px;width:900px;height:120px;border-radius:60px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0;box-shadow:0 20px 40px -26px rgba(0,0,0,.3);z-index:3}
'''
CHK = lambda s=34: f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
SCISSORS = '<svg width="110" height="110" viewBox="0 0 64 64"><g fill="none" stroke="#1C1917" stroke-width="4"><circle cx="14" cy="20" r="9" fill="#C8321E"/><circle cx="14" cy="44" r="9" fill="#C8321E"/></g><path d="M21 25L60 40M21 39L60 24" stroke="#57534E" stroke-width="5" stroke-linecap="round"/><circle cx="34" cy="32" r="3" fill="#1C1917"/></svg>'
ART = {
 'bad': '<svg viewBox="0 0 394 196"><rect width="394" height="196" fill="#DCEBF2"/>' + ''.join(f'<rect x="{x}" y="{y}" width="44" height="44" fill="#fff" stroke="#C5DBE6" stroke-width="3"/>' for x in range(4, 394, 48) for y in range(4, 110, 48)) + '<rect x="90" y="110" width="210" height="70" rx="30" fill="#fff" stroke="#9DB8C7" stroke-width="5"/><rect x="0" y="180" width="394" height="16" fill="#B9A58A"/></svg>',
 'tag': '<svg viewBox="0 0 394 196"><rect width="394" height="196" fill="#DCEAF7"/><path d="M40 120L197 30L354 120Z" fill="#9A3412"/>' + ''.join(f'<path d="M{40+i*13} {120-i*7.4}L{354-i*13} {120-i*7.4}" stroke="#7C2D12" stroke-width="3"/>' for i in range(1, 11)) + '<rect x="70" y="120" width="254" height="76" fill="#F5EBDD"/></svg>',
 'vin': '<svg viewBox="0 0 394 196"><rect width="394" height="196" fill="#F1E6D6"/><rect x="117" y="18" width="160" height="160" fill="#BFE0F2" stroke="#fff" stroke-width="14"/><path d="M197 18v160M117 98h160" stroke="#fff" stroke-width="12"/><rect x="100" y="176" width="194" height="14" fill="#D6C2A3"/></svg>',
 'til': '<svg viewBox="0 0 394 196"><rect width="394" height="196" fill="#E1EFDC"/><path d="M40 196V96L130 40L220 96V196Z" fill="#E7D9C3"/><rect x="220" y="110" width="140" height="86" fill="#fff" stroke="#047857" stroke-width="5" stroke-dasharray="12 8"/><rect x="250" y="134" width="40" height="40" fill="#BFE0F2"/><rect x="88" y="120" width="40" height="40" fill="#BFE0F2"/><rect x="0" y="186" width="394" height="10" fill="#9DBF8A"/></svg>',
}
SVC = [('bad', 'Badeværelse', 'badevaerelse'), ('tag', 'Nyt tag', 'tag'), ('vin', 'Vinduer', 'vinduer'), ('til', 'Tilbygning', 'tilbygning')]
POS = [(58, 420), (572, 420), (58, 946), (572, 946)]
CITIES = ['Roskilde', 'Køge', 'Greve', 'Solrød', 'Ishøj', 'Taastrup']
THC = ['#DCEBF2', '#E7D9C3', '#D1FAE5', '#FDE68A', '#E0E7FF', '#FBCFE8']

def card(i):
    k, name, slug = SVC[i]
    x, y = POS[i]
    ths = ''.join(f'<div class="th" id="th{i}_{j}" style="left:{28+j*100}px;background:{THC[(i+j)%6]}"></div>' for j in range(4))
    return (f'<div class="paper card" id="c{i}" style="left:{x}px;top:{y}px"><div class="url" id="cu{i}"><i></i><i></i><span>hansenbyg.dk/{slug}</span></div>'
            f'<h2>{name}</h2><div class="ul" id="cl{i}"></div><div class="ph" id="cp{i}">{ART[k].replace("<svg ", f"<svg id=cs{i} ")}</div>'
            f'<div class="ln" id="cln{i}a" style="top:396px;width:360px"></div><div class="ln" id="cln{i}b" style="top:426px;width:290px"></div><div class="ln" id="cln{i}c" style="top:456px;width:330px"></div>{ths}</div>')

def copy(i):
    return (f'<div class="paper cp" id="k{i}" style="left:{110+i*84}px;top:{466+i*62}px"><div class="url"><i></i><i></i><span>…/badevaerelse-{CITIES[i].lower().replace("ø","oe")}</span></div>'
            f'<h3>Nyt badeværelse</h3><div class="city">i {CITIES[i]}</div><div class="pp"></div>'
            '<div class="ln" style="top:380px;width:360px"></div><div class="ln" style="top:410px;width:300px"></div><div class="ln" style="top:440px;width:340px"></div><div class="ln" style="top:470px;width:250px"></div></div>')

SECS = ''.join(f'<div class="sec" id="s{i}" style="top:{214+i*176}px"><div class="mark" id="mk{i}"></div><b>{n}</b><i style="width:600px"></i><i style="width:520px"></i><i style="width:560px"></i></div>'
               for i, n in enumerate(['Badeværelser', 'Tag', 'Vinduer', 'Tilbygninger']))
CUTS = ''.join(f'<div class="cut" id="cut{i}" style="top:{214+176*(i+1)-10}px"></div>' for i in range(3))
ICN = lambda p: f'<div class="ic"><svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#047857" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{p}</svg></div>'
PHONE = '<svg width="30" height="30" viewBox="0 0 24 24" fill="#fff"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/></svg>'

BODY = '''<div id="world"><div id="mat"></div><div id="drift">
<div class="paper" id="rank"><div class="t">Lokale faktorer</div><div class="st">Almindelige søgeresultater · 47 eksperter · 187 faktorer</div>
<div class="rr" id="rr0" style="top:200px"><div class="n">1</div><b>Én side for hver ydelse</b></div>
<div id="flap" style="top:200px">?</div>
<div class="rr" id="rr1" style="top:340px"><div class="n">2</div><b>Bynavn og område i teksten</b></div>
<div class="rr" id="rr2" style="top:480px"><div class="n">3</div><i style="width:470px"></i></div>
<div class="rr" id="rr3" style="top:620px"><div class="n">4</div><i style="width:400px"></i></div>
<div class="rr" id="rr4" style="top:760px"><div class="n">5</div><i style="width:520px"></i></div>
<div class="src">Kilde: Whitespark, Local Search Ranking Factors 2026. En undersøgelse af eksperters vurdering.</div></div>
<div class="paper" id="one"><div class="url"><i></i><i></i><i></i><span>hansenbyg.dk/ydelser</span></div><div class="ftag">FIKTIVT EKSEMPEL</div><h1>Ydelser</h1>''' + SECS + CUTS + '''</div>
<div id="q"><div class="gl">G</div><span id="qt"></span><span class="caret" id="qc" style="height:50px"></span></div>
<div class="qcard" id="gq"><p>»Tænk over de ord, en bruger kan søge på for at finde dit indhold.«</p><small>Google, SEO-startguide (oversat)</small></div>
<div id="sc">''' + SCISSORS + '''</div>
''' + ''.join(card(i) for i in range(4)) + '''
<div class="plus" id="plus">+ nye billeder</div>
<div class="paper" id="det"><div class="url"><i></i><i></i><i></i><span>hansenbyg.dk/badevaerelse</span></div><div class="ftag">FIKTIVT EKSEMPEL</div><h1>Nyt badeværelse</h1>
<div class="drow" id="d0" style="top:210px">''' + ICN('<path d="M14 4l6 6-9 9H5v-6z"/>') + '''<div><b>Hvad du laver</b><small>Totalrenovering af badeværelser</small></div><div class="ok" id="dk0">''' + CHK(30) + '''</div></div>
<div class="drow" id="d1" style="top:384px">''' + ICN('<path d="M12 21s7-6.5 7-12a7 7 0 10-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>') + '''<div><b>Hvor du kører ud</b><small id="cityT">Roskilde og omegn</small></div><div class="ok" id="dk1">''' + CHK(30) + '''</div></div>
<div class="drow" id="d2" style="top:558px">''' + ICN('<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 16l-5-5-8 8"/>') + '''<div><b>Rigtige billeder</b><div class="pics" style="margin-top:10px"><span style="background:#DCEBF2"></span><span style="background:#E7D9C3"></span><span style="background:#D1FAE5"></span><span style="background:#FDE68A"></span></div></div><div class="ok" id="dk2">''' + CHK(30) + '''</div></div>
<div class="drow" id="d3" style="top:732px">''' + ICN('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/>') + '''<div><b>Sådan kontakter man dig</b><div class="callb">''' + PHONE + '''Ring til Hansen Byg</div></div><div class="ok" id="dk3">''' + CHK(30) + '''</div></div></div>
''' + ''.join(copy(i) for i in range(6)) + '''
<div id="cnt">×20</div><div id="stamp">SPAM?</div>
<div class="qcard" id="sq"><p>»Sider rettet mod bestemte byer eller områder …«</p><small>Google, regler mod spam: et af eksemplerne (oversat)</small></div>
<div class="paper" id="sumc"><div class="hd">Huskeliste</div>
<div class="crow" id="sr_0" style="top:140px"><div class="n">1</div><div><b>Én side pr. ydelse</b><small>Egen overskrift og adresse</small></div><div class="ok" id="sk0">''' + CHK(30) + '''</div></div>
<div class="crow" id="sr_1" style="top:320px"><div class="n">2</div><div><b>Hvad og hvor</b><small>Ydelsen og byerne du kører ud til</small></div><div class="ok" id="sk1">''' + CHK(30) + '''</div></div>
<div class="crow" id="sr_2" style="top:500px"><div class="n">3</div><div><b>Rigtige billeder</b><small>Fra dine egne opgaver</small></div><div class="ok" id="sk2">''' + CHK(30) + '''</div></div>
<div class="crow" id="sr_3" style="top:680px"><div class="n">4</div><div><b>Ingen bykopier</b><small>Samme side, nyt bynavn = risiko</small></div><div class="ok" id="sk3">''' + CHK(30) + '''</div></div></div>
<div class="paper" id="ctaCard"><div class="hd">Gratis tjek</div>
<div class="crow" id="cr0" style="top:140px"><div class="n">1</div><div><b>Hjemmeside</b><small>Én side pr. ydelse? Sidetitler?</small></div><div class="ok" id="ck0">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr1" style="top:320px"><div class="n">2</div><div><b>Google-profil</b><small>Kategori, åbningstider, billeder</small></div><div class="ok" id="ck1">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr2" style="top:500px"><div class="n">3</div><div><b>Tre forbedringer</b><small>Konkrete og gratis</small></div><div class="ok" id="ck2">''' + CHK(28) + '''</div></div></div>
<div class="comment8" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
</div></div>
'''
CONTENT = '''/* ================= scene content ================= */
label('opin','green','Eksperternes vurdering'); label('nomap','green','Søgeresultaterne, ikke kortet');
label('all','red','Én side om alt'); label('lost','red','Kunden skal selv lede');
label('city','green','Byerne står på siden'); label('all2','red','Én side kæmper om alt');
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
const POS=''' + str(POS) + ''';
const fade=(t,a,b,o=.4)=>eo(seg(t,a,a+o))*(1-eio(seg(t,b-o,b)));
const show=(id,v,dy=30,sc=0)=>{const el=$(id);el.style.opacity=v;el.style.transform=`translateY(${(1-v)*dy}px)`+(sc?` scale(${lerp(sc,1,v)})`:'');};
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; Object.values(LBL).forEach(d=>d.style.opacity=0);
  header(t); caption(t);
  $('drift').style.transform=`scale(${1+.006*Math.sin(t*.33)}) translateY(${Math.sin(t*.47)*4}px)`;
  const h=S('hook'),tp=S('top'),bd=S('bad'),wy=S('why'),fx=S('fix'),ins=S('inside'),tr=S('trap'),tf=S('trapfix'),lg=S('long'),sm=S('sum'),c=S('cta');
  /* ---- ranking ---- */
  const rk=fade(t,h+.05,bd-.2,.5); const R=$('rank'); R.style.opacity=rk; R.style.transform=`translateY(${(1-rk)*50}px) rotate(-1deg)`;
  const rw=[W('hook','47')-.3,W('hook','point')-.1,W('hook','to'),W('hook','hundrede'),W('hook','ting')];
  const dim=1-.65*eo(seg(t,W('top','almindelige')-.4,W('top','almindelige')));
  for(let i=0;i<5;i++){const p=eo(seg(t,rw[i],rw[i]+.35));const el=$('rr'+i);el.style.opacity=i===0?(t>tp-.2?1:0):p*(i>0?dim:1);el.style.transform=`translateX(${(1-p)*-40}px)`}
  const fl=$('flap'); const fIn=eo(seg(t,h+.4,h+.8)); const wig=t>W('hook','nummer')-.2&&t<tp-.2?Math.sin((t-W('hook','nummer'))*14)*2.5*(1-seg(t,W('hook','enkelt'),tp)):0;
  const rip=eio(seg(t,tp-.25,tp+.45)); fl.style.opacity=fIn*(1-seg(rip,.6,1));
  fl.style.transform=`translateY(${-rip*260}px) rotate(${wig+rip*-14}deg) scale(${1+rip*.06})`;
  showLabel('opin',330,1010,W('top','eksperternes')-.2,bd-.4,()=>{const r=$('rr0').getBoundingClientRect();return{x:r.left+r.width*.62,y:r.bottom}});
  showLabel('nomap',250,1010,W('top','almindelige')-.2,W('top','eksperternes')-.3,()=>{const r=$('rr0').getBoundingClientRect();return{x:r.left+r.width*.5,y:r.bottom}});
  /* ---- one page ---- */
  const oIn=eo(seg(t,bd-.1,bd+.45)), oOut=eio(seg(t,W('fix','én')-.1,W('fix','én')+.5)), oBack=fade(t,W('long','ellers')-.3,sm-.1,.45);
  const O=$('one'); const wyS=eio(seg(t,wy-.2,wy+.5));
  const ov=t<lg?oIn*(1-oOut):oBack; O.style.opacity=ov;
  const sc1=t<lg?lerp(1,.86,wyS):.8, oy=t<lg?lerp(0,150,wyS):lerp(80,40,oBack);
  O.style.transform=`translateY(${oy+(1-(t<lg?oIn:oBack))*40}px) scale(${sc1}) rotate(${t<lg?lerp(.6,0,wyS):-1.2}deg)`;
  const sw=[W('bad','badeværelser'),W('bad','tag'),W('bad','vinduer'),W('bad','tilbygninger')];
  for(let i=0;i<4;i++){const el=$('s'+i);const p=t>=lg?1:eo(seg(t,sw[i]-.2,sw[i]+.2));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*16}px)`}
  showLabel('all',560,640,W('bad','ydelser')-.3,wy+.2,()=>{const r=$('one').getBoundingClientRect();return{x:r.right-40,y:r.top+150}});
  showLabel('all2',330,1290,W('long','ellers')+.1,sm-.3,()=>{const r=$('one').getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom-10}});
  /* search strip + marker */
  const qv=fade(t,wy+.1,W('fix','én')+.2,.45); show('q',qv,-30);
  const s1=W('why','søger',1), b1=WE('why','badeværelse');
  $('qt').textContent=typed('nyt badeværelse',seg(t,s1,b1+.3)); $('qc').style.opacity=t<b1+.8&&Math.floor(t*3)%2===0?1:0;
  $('mk0').style.width=(eo(seg(t,W('why','badeværelser')-.2,W('why','badeværelser')+.4))*(t<fx?240:0))+'px';
  showLabel('lost',380,1030,W('why','liste')-.2,fx-.1,()=>{const r=$('s2').getBoundingClientRect();return{x:r.left+r.width*.5,y:r.top+30}});
  const gq=fade(t,W('why','google')-.3,W('why','badeværelser')-.1,.4); show('gq',gq,30);
  /* scissors cuts */
  const cs=fx+.1, ce=W('fix','én')-.1, cd=(ce-cs)/3;
  for(let i=0;i<3;i++){$('cut'+i).style.opacity=t>fx-.2&&t<W('fix','én')+.3?1:0}
  const SC=$('sc'); let scv=0;
  if(t>cs-.2&&t<ce+.2){const k=Math.min(2,Math.floor(Math.max(0,t-cs)/cd)),p=clamp((t-cs-k*cd)/cd);const r=$('cut'+k).getBoundingClientRect();
    scv=1;SC.style.left=lerp(r.left-60,r.right-40,eio(p))+'px';SC.style.top=(r.top-55)+'px';SC.style.transform=`rotate(${Math.sin(t*30)*6}deg)`}
  SC.style.opacity=scv;
  /* ---- four cards ---- */
  const fly=W('fix','én'), cOut=W('inside','på')-.3;
  for(let i=0;i<4;i++){const el=$('c'+i);const a=fly+i*.12,p=eio(seg(t,a,a+.7));
    let v=0,x=POS[i][0],y=POS[i][1],rot=0,scl=1;
    if(t<lg){ if(p>0){const r0=$('s'+i).getBoundingClientRect();x=lerp(r0.left,POS[i][0],p);y=lerp(r0.top,POS[i][1],p);scl=lerp(.5,1,p);rot=lerp(-6,i%2?1.5:-1.5,p);v=clamp(p*3)*(1-eio(seg(t,cOut,cOut+.4)))} }
    else {const q=fade(t,lg-.1,W('long','ellers')-.1,.45);v=q;rot=i%2?1.5:-1.5;y+= (1-q)*40}
    el.style.opacity=v;el.style.left=x+'px';el.style.top=y+'px';el.style.transform=`scale(${scl}) rotate(${rot}deg)`;el.style.transformOrigin='0 0';
    const on=t>=lg;
    $('cl'+i).style.width=(on?300:eo(seg(t,W('fix','overskrift')-.1,W('fix','overskrift')+.4))*300)+'px';
    $('cu'+i).className='url'+(on||t>W('fix','adresse')-.1?' on':'');
    $('cs'+i).style.opacity=on?1:eo(seg(t,W('fix','billeder')-.2+i*.1,W('fix','billeder')+.3+i*.1));
    for(let j=0;j<4;j++){const a2=W('long','billeder')-.2+(i*4+j)*.09,pp=on?seg(t,a2,a2+.3):0;const th=$('th'+i+'_'+j);th.style.opacity=pp;th.style.transform=`scale(${lerp(.4,1,back(pp))})`}
    ['a','b','c'].forEach(k=>$('cln'+i+k).style.opacity=on?1-seg(t,W('long','billeder')-.3,W('long','billeder')):1);
  }
  const pl=$('plus'); const pv=fade(t,W('long','billeder')+.2,W('long','ellers')-.2,.3); pl.style.opacity=pv; pl.style.left='420px'; pl.style.top=(912-pv*14)+'px';
  /* ---- detail page ---- */
  const dIn=eo(seg(t,cOut+.1,cOut+.6)), dOut=eio(seg(t,W('trap','kopierer')-.3,W('trap','kopierer')+.3)), dBack=fade(t,tf-.1,lg-.1,.45);
  const D=$('det'); const dv=t<tf-.15?dIn*(1-dOut):dBack; D.style.opacity=dv;
  D.style.transform=t<tf-.15?`translateY(${(1-dIn)*40}px) scale(${lerp(1,.6,dOut)}) translateX(${-dOut*300}px)`:`translateY(${(1-dBack)*40}px)`;
  const dw=[W('inside','laver'),W('inside','kører'),W('inside','billeder'),W('inside','kontakter')];
  for(let i=0;i<4;i++){const el=$('d'+i),p=t>=tf-.15?1:eo(seg(t,dw[i]-.3,dw[i]+.1));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*20}px)`;pop($('dk'+i),dw[i]+.25);if(t>=tf-.15)$('dk'+i).style.opacity=1}
  const ctT=t>W('trapfix','byer')-.1?'Roskilde, Køge, Greve og Solrød':'Roskilde og omegn'; $('cityT').textContent=ctT;
  const hiC=t>W('trapfix','byer')-.1&&t<lg; $('d1').style.boxShadow=hiC?'inset 0 0 0 4px var(--green)':'none'; $('d1').style.background=hiC?'#ECFDF5':'#F7F4EF';
  showLabel('city',470,1250,W('trapfix','byer')+.1,lg-.2,()=>{const r=$('d1').getBoundingClientRect();return{x:r.left+r.width*.62,y:r.bottom}});
  /* ---- copies ---- */
  const k0=W('trap','kopierer'), k1=W('trap','bynavnet'), kOut=tf;
  for(let i=0;i<6;i++){const el=$('k'+i),a=k0+(k1-k0)*i/6,p=eo(seg(t,a,a+.35)),o=eio(seg(t,kOut-.2+i*.04,kOut+.35+i*.04));
    el.style.opacity=p*(1-o);el.style.transform=`translate(${(1-p)*-120+o*700}px,${(1-p)*-60+o*-120}px) rotate(${lerp(-8,(i%2?2:-2),p)+o*30}deg)`}
  const cn=$('cnt'); const cnp=seg(t,W('trap','tyve')-.1,W('trap','tyve')+.25); cn.style.opacity=clamp(cnp*2)*(1-seg(t,kOut-.3,kOut)); cn.style.transform=`scale(${lerp(.4,1,back(cnp))})`;
  const st=$('stamp'); const sp=seg(t,W('trap','spam')-.15,W('trap','spam')+.15); st.style.opacity=(sp>0?1:0)*(1-seg(t,kOut-.3,kOut)); st.style.transform=`rotate(-12deg) scale(${lerp(2.2,1,eo(sp))})`;
  const sq=fade(t,W('trap','står')-.3,tf-.1,.4); show('sq',sq,30);
  /* ---- sum ---- */
  const so=fade(t,sm-.1,c-.05,.4); $('sumc').style.opacity=so; $('sumc').style.transform=`translateY(${(1-so)*40}px) rotate(-.6deg)`;
  const SW=[W('sum','én'),W('sum','hvad'),W('sum','rigtige'),W('sum','ingen')];
  [0,1,2,3].forEach(i=>{const el=$('sr_'+i),p=eo(seg(t,SW[i]-.25,SW[i]+.1));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*24}px)`;pop($('sk'+i),SW[i]+.4)});
  /* ---- cta ---- */
  const cc=eo(seg(t,c-.2,c+.3)); $('ctaCard').style.opacity=cc; $('ctaCard').style.transform=`translateY(${(1-cc)*40}px)`;
  [0,1,2].forEach(i=>{const el=$('cr'+i),p=eo(seg(t,c+.3+i*.25,c+.65+i*.25));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*24}px)`;pop($('ck'+i),W('cta','tre')+i*.25)});
  const sk=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,sk-.3,sk)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,sk+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent=t>tj+.35; $('fSend').style.background=sent?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent?ICON.V:ICON.arrow;
''' + tail
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/side-pr-ydelse.html', 'w').write(html)
print('ok', len(html))
