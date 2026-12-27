"""Scene 'kategori': et stort indstillingspanel for Google-profilens kategori med en rullemenu, der ruller som et hjul,
kategorichips, der hober sig op og flyver over i en tjeneste-boks, to profilkort med knapper og en bekræftelsesdialog."""
import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Har <em>du</em> valgt den rigtige kategori?</div><div class="e s">Vi kigger gratis på din hjemmeside og Google-profil og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)

CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:#F6F3EE;
 background-image:radial-gradient(#E4DDD2 2.2px,transparent 2.4px);background-size:44px 44px}
#world *{font-variant-numeric:lining-nums}
#drift{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 900px}
#panel{position:absolute;left:70px;top:420px;width:940px;height:560px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(60,40,20,.4);opacity:0}
#panel .top{height:104px;border-bottom:3px solid #F1ECE5;display:flex;align-items:center;gap:20px;padding:0 34px}
.gl{width:58px;height:58px;border-radius:50%;background:#fff;border:3px solid #E7E2DA;display:flex;align-items:center;justify-content:center;font:800 34px/1 ID;color:#1D4ED8;flex:none}
#panel .top b{font:700 42px/1 PF}
#panel .tg,.tg{position:absolute;right:28px;top:34px;font:600 22px/1 I;color:#A8A29E;border:2px solid #EEE8E1;border-radius:8px;padding:6px 10px}
.fl{position:absolute;left:34px;font:800 22px/1 I;letter-spacing:2px;color:var(--muted)}
#field{position:absolute;left:34px;top:170px;width:872px;height:116px;border-radius:22px;border:4px solid #DDD5CB;background:#FBFAF8;display:flex;align-items:center;padding:0 30px;gap:18px}
#field .v{font:700 54px/1 I;flex:1;white-space:nowrap}
#field .v.ph{color:#A8A29E;font-weight:600}
#field .chev{width:56px;height:56px;flex:none}
#field .mk{width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none;opacity:0}
#chips{position:absolute;left:34px;top:368px;width:872px;height:170px;display:flex;flex-wrap:wrap;gap:14px;align-content:flex-start}
.kc{height:70px;border-radius:35px;padding:0 26px;display:flex;align-items:center;font:700 32px/1 I;background:#F3EFE9;border:3px solid #E2DBD1;white-space:nowrap;opacity:0}
.kc.bad{background:#FEF2F2;border:3px dashed var(--red);color:#991B1B}
.kc.good{position:absolute;left:0;top:0;background:#ECFDF5;border:3px solid var(--green);color:#065F46}
#add{position:absolute;left:34px;top:374px;font:700 32px/1 I;color:var(--blue)}
#dd{position:absolute;left:104px;top:722px;width:872px;height:490px;border-radius:26px;background:#fff;box-shadow:0 34px 70px -30px rgba(0,0,0,.45);border:3px solid #E7E2DA;overflow:hidden;opacity:0;z-index:3}
#ddl{position:absolute;left:0;top:0;width:100%}
.it{height:98px;display:flex;align-items:center;padding:0 40px;font:600 44px/1 I;color:#57534E;gap:20px}
#band{position:absolute;left:12px;right:12px;top:196px;height:98px;border-radius:18px;border:5px solid #DDD5CB;background:rgba(0,0,0,.02)}
#dd .fade1,#dd .fade2{position:absolute;left:0;right:0;height:120px;pointer-events:none}
#dd .fade1{top:0;background:linear-gradient(#fff,rgba(255,255,255,0))}#dd .fade2{bottom:0;background:linear-gradient(rgba(255,255,255,0),#fff)}
#dd .bm{position:absolute;right:34px;top:213px;width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;opacity:0}
.qcard{position:absolute;left:70px;top:1030px;width:940px;border-radius:30px;background:#fff;box-shadow:0 26px 50px -32px rgba(0,0,0,.35);padding:34px 40px 30px 40px;opacity:0;border-left:12px solid var(--dark)}
.qcard p{font:600 44px/1.25 PF;color:var(--ink)}
.qcard small{display:block;margin-top:18px;font:600 26px/1.3 I;color:var(--muted)}
#study{position:absolute;left:70px;top:1010px;width:940px;height:430px;border-radius:30px;background:#fff;box-shadow:0 26px 50px -32px rgba(0,0,0,.35);opacity:0}
#study .t{position:absolute;left:36px;top:32px;font:700 34px/1.2 I}
.brow{position:absolute;left:36px;width:868px}
.brow .nm{font:600 30px/1 I;color:#57534E}
.brow .tr{margin-top:14px;height:74px;border-radius:16px;background:#F3EFE9;position:relative;overflow:hidden}
.brow .fill{position:absolute;left:0;top:0;bottom:0;border-radius:16px;width:0}
.brow .val{position:absolute;top:12px;font:800 50px/1 ID;white-space:nowrap}
#study .src{position:absolute;left:36px;bottom:26px;font:500 24px/1.3 I;color:var(--muted)}
#svc{position:absolute;left:70px;top:1010px;width:940px;height:430px;border-radius:30px;background:#fff;box-shadow:0 26px 50px -32px rgba(0,0,0,.35);opacity:0}
#svc .t{position:absolute;left:36px;top:30px;font:700 38px/1 PF}
#svc .grid{position:absolute;left:36px;top:100px;width:868px;display:flex;flex-wrap:wrap;gap:16px 16px}
.srow{width:426px;height:84px;border-radius:18px;background:#F7F5F1;display:flex;justify-content:flex-start;position:relative;left:auto;top:auto;transform:none;align-items:center;gap:16px;padding:0 20px;font:700 32px/1 I;opacity:0}
.srow .ok{margin-left:0;width:46px;height:46px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;flex:none}
.fly{position:absolute;opacity:0;z-index:4}
.pcard{position:absolute;top:430px;width:455px;height:700px;border-radius:32px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.4);overflow:hidden;opacity:0}
.pcard .map{height:200px;background:linear-gradient(135deg,#DDEBD8,#CFE3E8);position:relative}
.pcard .map:before{content:"";position:absolute;left:-20px;right:-20px;top:110px;height:22px;background:#fff;transform:rotate(-8deg)}
.pcard .map:after{content:"";position:absolute;left:200px;top:-20px;width:22px;height:260px;background:#fff;transform:rotate(12deg)}
.pcard .pin{position:absolute;left:190px;top:46px;z-index:2}
.pcard .bd{padding:26px 30px}
.pcard .cat{display:inline-block;font:800 22px/1 I;letter-spacing:2px;color:var(--green);background:#ECFDF5;border-radius:10px;padding:10px 14px}
.pcard .nm{margin-top:20px;height:30px;width:300px;border-radius:15px;background:#E7E2DA}
.pcard .nm2{margin-top:16px;height:22px;width:220px;border-radius:11px;background:#EFEBE5}
.pcard .btns{position:absolute;left:24px;right:24px;top:440px;display:flex;flex-wrap:wrap;gap:16px}
.pb{width:192px;height:96px;border-radius:22px;border:3px solid #E2DBD1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;font:700 26px/1 I;color:#1D4ED8}
.pb.sp{border-color:var(--green);background:#ECFDF5;color:#065F46;opacity:0;width:403px;height:110px;flex-direction:row;gap:16px;font:800 36px/1 I}
#qr3{top:1170px}
#dlg{position:absolute;left:140px;top:600px;width:800px;height:520px;border-radius:34px;background:#fff;box-shadow:0 40px 90px -30px rgba(0,0,0,.55);opacity:0;z-index:5;text-align:center}
#dlg .sh{margin:56px auto 0;width:140px;height:140px;border-radius:50%;background:#FEF3C7;display:flex;align-items:center;justify-content:center}
#dlg b{display:block;margin-top:34px;font:700 52px/1.1 PF}
#dlg small{display:block;margin-top:16px;font:500 32px/1.3 I;color:var(--muted)}
#dlg .btn{margin:34px auto 0;width:300px;height:90px;border-radius:45px;background:var(--dark);color:#fff;font:700 36px/90px I}
#dim{position:absolute;inset:0;background:rgba(28,25,23,.35);opacity:0;z-index:4}
#sumc{position:absolute;left:90px;top:440px;width:900px;height:880px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.35);opacity:0}
#sumc .hd{height:110px;display:flex;align-items:center;gap:16px;padding:0 36px;font:700 40px/1 PF;border-bottom:3px solid #F1ECE5}
.crow{position:absolute;left:36px;width:828px;height:150px;border-radius:22px;background:#F7F5F1;display:flex;align-items:center;gap:24px;padding:0 26px;opacity:0}
.crow .n{width:64px;height:64px;border-radius:50%;background:var(--dark);color:#fff;font:800 32px/1 ID;display:flex;align-items:center;justify-content:center;flex:none}
.crow b{display:block;font:700 40px/1.1 I}.crow small{display:block;font:500 28px/1.3 I;color:var(--muted);margin-top:8px}
.crow .ok{margin-left:auto;width:60px;height:60px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;opacity:0;flex:none}
#ctaCard{position:absolute;left:90px;top:440px;width:900px;height:700px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.35);opacity:0}
#ctaCard .hd{height:110px;display:flex;align-items:center;gap:16px;padding:0 36px;font:700 38px/1 I;border-bottom:3px solid #F1ECE5}
.comment8{position:absolute;left:90px;top:1200px;width:900px;height:120px;border-radius:60px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0;box-shadow:0 20px 40px -26px rgba(0,0,0,.3)}
#tapc{position:absolute;left:0;top:0;width:70px;height:70px;opacity:0;z-index:6}
'''
CHK = lambda s=34: f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
XX = lambda s=30: f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
CHEV = '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="#78716C" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" id="chev"><path d="M6 9l6 6 6-6"/></svg>'
PIN = '<svg class="pin" width="70" height="90" viewBox="0 0 24 30"><path d="M12 1C6.5 1 2 5.3 2 10.8 2 18 12 29 12 29s10-11 10-18.2C22 5.3 17.5 1 12 1z" fill="#C8321E"/><circle cx="12" cy="10.8" r="4" fill="#fff"/></svg>'
CUR = '<svg width="70" height="70" viewBox="0 0 24 24"><path d="M5 3l14 8-6 1.6L9.6 19z" fill="#1C1917" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/></svg>'
SHIELD = '<svg width="80" height="80" viewBox="0 0 24 24" fill="none" stroke="#B45309" stroke-width="2.2" stroke-linejoin="round"><path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z"/><path d="M8.5 12l2.5 2.5 4.5-5" stroke-linecap="round"/></svg>'
ICO = {
 'route': '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#1D4ED8" stroke-width="2.4" stroke-linejoin="round"><path d="M12 2l10 10-10 10L2 12z"/><path d="M9 13v-2h5l-2-2m2 2l-2 2" stroke-linecap="round"/></svg>',
 'call': '<svg width="34" height="34" viewBox="0 0 24 24" fill="#1D4ED8"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/></svg>',
 'cal': '<svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#047857" stroke-width="2.4" stroke-linecap="round"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
 'menu': '<svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#047857" stroke-width="2.4" stroke-linecap="round"><path d="M6 3v8a2 2 0 002 2v8M6 3v5M10 3v5M8 3v5M17 21V3c-2 1-3 4-3 8h3"/></svg>',
}
ITEMS = ['Frisør', 'Kosmetolog', 'Massageklinik', 'Neglesalon', 'Salon', 'Skønhedssalon', 'Solcenter', 'Spa']
SVC = ['Manicure', 'Pedicure', 'Gelénegle', 'Negleforlængelse', 'Neglekunst', 'Gavekort']

def pcard(i, left, cat, sp_icon, sp_txt):
    return (f'<div class="pcard" id="pc{i}" style="left:{left}px"><div class="map">{PIN}</div><div class="bd"><span class="cat">{cat}</span><div class="nm"></div><div class="nm2"></div></div>'
            f'<div class="btns"><div class="pb">{ICO["route"]}Rute</div><div class="pb">{ICO["call"]}Ring</div><div class="pb sp" id="sp{i}">{sp_icon}{sp_txt}</div></div></div>')

BODY = '''<div id="world"><div id="drift">
<div id="panel"><div class="top"><div class="gl">G</div><b>Virksomhedskategori</b></div><div class="tg">Illustration</div>
<div class="fl" style="top:132px">HOVEDKATEGORI</div>
<div id="field"><span class="v ph" id="pv">Vælg en kategori</span><div class="mk" id="fmk"></div>''' + CHEV + '''</div>
<div class="fl" style="top:328px">ANDRE KATEGORIER</div><div id="add">+ Tilføj en anden kategori</div>
<div id="chips">''' + ''.join(f'<div class="kc bad" id="ch{i}">{s}</div>' for i, s in enumerate(SVC)) + '''<div class="kc good" id="chK">Kosmetolog</div></div>
</div>
<div id="dd"><div id="ddl">''' + ''.join(f'<div class="it" id="it{i}">{s}</div>' for i, s in enumerate(ITEMS)) + '''</div><div id="band"></div><div class="fade1"></div><div class="fade2"></div><div class="bm" id="bm"></div></div>
<div class="qcard" id="q0"><p>»De kategorier, du vælger, påvirker din lokale placering på Google.«</p><small>Google, hjælp til Business Profile (oversat)</small></div>
<div id="study"><div class="t">Andel blandt de 10 første i lokale resultater</div>
<div class="brow" style="top:110px"><div class="nm">Præcis hovedkategori</div><div class="tr"><div class="fill" id="bf0" style="background:var(--green)"></div><div class="val" id="bv0" style="color:var(--green)">12,5 %</div></div></div>
<div class="brow" style="top:236px"><div class="nm">Bred hovedkategori</div><div class="tr"><div class="fill" id="bf1" style="background:#A8A29E"></div><div class="val" id="bv1" style="color:#78716C">9,2 %</div></div></div>
<div class="src">Whitespark 2026 · 1,8 mio. profiler i USA · en sammenhæng, ikke et bevis</div></div>
<div class="qcard" id="q1"><p>»Vælg ikke en kategori for hvert produkt eller hver tjeneste.«</p><small>Google, hjælp til Business Profile (oversat)</small></div>
<div id="svc"><div class="t">Tjenester</div><div class="grid">''' + ''.join(f'<div class="srow" id="sr{i}"><div class="ok">{CHK(26)}</div>{s}</div>' for i, s in enumerate(SVC)) + '''</div></div>
''' + ''.join(f'<div class="kc bad fly" id="fy{i}">{s}</div>' for i, s in enumerate(SVC)) + '''
''' + pcard(0, 70, 'SKØNHEDSSALON', ICO['cal'], 'Book tid') + pcard(1, 555, 'RESTAURANT', ICO['menu'], 'Se menu') + '''
<div class="tg" id="exTag" style="top:392px;right:70px;opacity:0">Eksempel</div>
<div class="qcard" id="q3" style="top:1180px"><p>»Afhængigt af din kategori kan du se særlige funktioner.«</p><small>Google, hjælp til Business Profile (oversat)</small></div>
<div id="dim"></div>
<div id="dlg"><div class="sh">''' + SHIELD + '''</div><b>Bekræft din virksomhed</b><small>Du skal muligvis bekræfte igen,<br>når du ændrer kategorien.</small><div class="btn">Bekræft</div></div>
<div id="sumc"><div class="hd"><div class="gl" style="width:54px;height:54px;font-size:30px">G</div>Fire regler for kategorien</div>
<div class="crow" id="sr_0" style="top:140px"><div class="n">1</div><div><b>Præcis hovedkategori</b><small>Neglesalon, ikke salon</small></div><div class="ok" id="sk0">''' + CHK(30) + '''</div></div>
<div class="crow" id="sr_1" style="top:320px"><div class="n">2</div><div><b>Få ekstra kategorier</b><small>Resten under tjenester</small></div><div class="ok" id="sk1">''' + CHK(30) + '''</div></div>
<div class="crow" id="sr_2" style="top:500px"><div class="n">3</div><div><b>Tjek funktionerne</b><small>Fx booking eller menu</small></div><div class="ok" id="sk2">''' + CHK(30) + '''</div></div>
<div class="crow" id="sr_3" style="top:680px"><div class="n">4</div><div><b>Skift med omtanke</b><small>Kan kræve ny bekræftelse</small></div><div class="ok" id="sk3">''' + CHK(30) + '''</div></div></div>
<div id="ctaCard"><div class="hd"><div class="gl" style="width:54px;height:54px;font-size:30px">G</div>Gratis tjek</div>
<div class="crow" id="cr0" style="top:140px"><div class="n">1</div><div><b>Google-profil</b><small>Kategori, åbningstider, billeder</small></div><div class="ok" id="ck0">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr1" style="top:320px"><div class="n">2</div><div><b>Anmeldelser</b><small>Antal, svar og link</small></div><div class="ok" id="ck1">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr2" style="top:500px"><div class="n">3</div><div><b>Hjemmeside</b><small>Sidetitel og mobil</small></div><div class="ok" id="ck2">''' + CHK(28) + '''</div></div></div>
<div class="comment8" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
<div id="tapc">''' + CUR + '''</div>
</div></div>
'''
CONTENT = '''/* ================= scene content ================= */
label('broad','red','For bredt'); label('near','green','Findes den ikke? Tag den nærmeste bredere'); label('pile','red','Én pr. ydelse');
label('extra','green','Én særskilt del af forretningen'); label('verify','red','Kan kræve ny bekræftelse'); label('loop','red','Ikke for at teste');
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
const ITEMS=''' + str(ITEMS).replace("'", '"') + ''', NS=''' + str(len(SVC)) + ''';
const XX=`''' + XX(34) + '''`, CK=`''' + CHK(36) + '''`;
const fade=(t,a,b,o=.4)=>eo(seg(t,a,a+o))*(1-eio(seg(t,b-o,b)));
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; Object.values(LBL).forEach(d=>d.style.opacity=0);
  header(t); caption(t);
  $('drift').style.transform=`scale(${1+.008*Math.sin(t*.35)}) translateY(${Math.sin(t*.5)*4}px)`;
  const h=S('hook'),b1=S('b1'),f1=S('f1'),b2=S('b2'),f2=S('f2'),r3=S('r3'),r4=S('r4'),sm=S('sum'),c=S('cta');
  /* panel: visible hook..f2 end, again in r4 */
  const pin=eo(seg(t,h+.05,h+.5)), pout1=eio(seg(t,r3-.6,r3-.1)), pin2=eo(seg(t,r4-.3,r4+.2)), pout2=eio(seg(t,sm-.6,sm-.1));
  const pv=t<r4-.3?pin*(1-pout1):pin2*(1-pout2); const P=$('panel'); P.style.opacity=pv; P.style.transform=`translateY(${(1-(t<r4-.3?pin:pin2))*40 - (t<r4-.3?pout1:pout2)*30}px)`;
  /* field value + state */
  const fv=$('pv'), fd=$('field'), mk=$('fmk');
  const tSal=W('b1','salon')-.2, tNeg=f1+.1, tCh=W('r4','ændrer'), tBack=W('r4','frem');
  let val='Vælg en kategori', ph=true, bc='#DDD5CB', mkc=null;
  if(t>tSal+.6){val='Salon';ph=false;bc='var(--red)';mkc='r'}
  if(t>tNeg+.7){val='Neglesalon';bc='var(--green)';mkc='g'}
  if(t>r4-.3){val='Neglesalon';bc='#DDD5CB';mkc=null}
  if(t>tCh+.5){val='Skønhedssalon';bc='var(--red)';mkc=null}
  if(t>tBack){const k=Math.floor((t-tBack)*2.2)%2;val=k?'Neglesalon':'Skønhedssalon';bc='var(--red)';mkc='r'}
  if(t>W('r4','omtanke')-.3&&t>tBack+1.4){val='Neglesalon';bc='var(--green)';mkc='g'}
  fv.textContent=val; fv.className='v'+(ph?' ph':''); fd.style.borderColor=bc;
  if(mkc){mk.style.opacity=1;mk.style.background=mkc==='g'?'var(--green)':'var(--red)';mk.innerHTML=mkc==='g'?CK:XX}else mk.style.opacity=0;
  /* tap cursor on field at hook end and r4 */
  const tc=$('tapc'); let co=0,cx=880,cy=640;
  const tp1=seg(t,W('hook','fire')-.2,W('hook','fire')+.8), tp2=seg(t,tCh-.6,tCh+.4);
  [tp1,tp2].forEach(p=>{if(p>0&&p<1){co=Math.sin(p*Math.PI)*1.6;cx=lerp(940,820,eo(clamp(p*1.6)));cy=lerp(760,640,eo(clamp(p*1.6)))}});
  tc.style.opacity=clamp(co); tc.style.left=cx+'px'; tc.style.top=cy+'px';
  /* hook quote */
  const q0=fade(t,W('hook','google')-.4,b1-.1); $('q0').style.opacity=q0; $('q0').style.transform=`translateY(${(1-q0)*30}px)`;
  /* dropdown wheel b1..f1 */
  const dOpen=eo(seg(t,b1-.2,b1+.3))*(1-eio(seg(t,W('f1','amerikansk')-.5,W('f1','amerikansk')))); const dd=$('dd');
  dd.style.opacity=dOpen; dd.style.transform=`translateY(${(1-dOpen)*-20}px) scaleY(${lerp(.9,1,dOpen)})`; dd.style.transformOrigin='50% 0';
  $('chev').style.transform=`rotate(${dOpen*180}deg)`;
  /* scroll index: start at 0, roll to Salon(4) at tSal, then Neglesalon(3) at tNeg */
  let idx=lerp(0,5,eio(seg(t,b1+.3,b1+2.4)));
  idx=lerp(idx,4,eio(seg(t,tSal-1.2,tSal+.3)));
  idx=lerp(idx,3,eio(seg(t,tNeg-.2,tNeg+.6)));
  $('ddl').style.transform=`translateY(${196-idx*98}px)`;
  const sel=Math.round(idx), band=$('band'), bm=$('bm');
  const red=t>tSal+.2&&t<tNeg, grn=t>=tNeg+.5;
  band.style.borderColor=red?'var(--red)':(grn?'var(--green)':'#DDD5CB'); band.style.background=red?'rgba(200,50,30,.06)':(grn?'rgba(4,120,87,.07)':'rgba(0,0,0,.02)');
  ITEMS.forEach((s,i)=>{const el=$('it'+i);el.style.color=i===sel?(red?'#991B1B':(grn?'#065F46':'#1C1917')):'#57534E';el.style.fontWeight=i===sel?800:600});
  if(red||grn){bm.style.opacity=1;bm.style.background=red?'var(--red)':'var(--green)';bm.innerHTML=red?XX:CK}else bm.style.opacity=0;
  showLabel('broad',620,1240,tSal+.3,tNeg,()=>{const r=$('band').getBoundingClientRect();return{x:r.right-120,y:r.bottom}});
  showLabel('near',150,1240,W('f1','findes')-.1,W('f1','amerikansk')-.4,()=>{const r=$('band').getBoundingClientRect();return{x:r.left+200,y:r.bottom}});
  /* study bars */
  const st=fade(t,W('f1','amerikansk')-.2,b2-.1,.5); $('study').style.opacity=st; $('study').style.transform=`translateY(${(1-st)*40}px)`;
  const g0=eo(seg(t,W('f1','præcis')-.2,W('f1','præcis')+.8)), g1=eo(seg(t,W('f1','oftere')-.3,W('f1','oftere')+.7));
  [[0,12.5,g0],[1,9.2,g1]].forEach(([i,v,g])=>{const w=868*v/17*g;$('bf'+i).style.width=w+'px';const bv=$('bv'+i);bv.style.left=(w+18)+'px';bv.style.opacity=seg(g,.6,1)});
  /* b2: chips pile */
  const chipsOn=t>b2-.2&&t<r3;
  for(let i=0;i<NS;i++){const el=$('ch'+i),a=b2+.25+i*.32,p=eo(seg(t,a,a+.3));const fly=f2+.6+i*.18;
    el.style.opacity=chipsOn&&t<fly?p:0; el.style.transform=`scale(${lerp(.6,1,back(clamp(p)))})`;}
  $('add').style.opacity=t>b2-.2&&t<r3?0:1;
  showLabel('pile',600,820,W('b2','ydelse')-.1,f2+.4,()=>{const r=$('ch2').getBoundingClientRect();return{x:r.right-20,y:r.top+6}});
  const q1=fade(t,W('b2','skriver')-.3,f2+.3); $('q1').style.opacity=q1; $('q1').style.transform=`translateY(${(1-q1)*30}px)`;
  /* f2: chips fly to tjenester box, Kosmetolog stays green */
  const sv=fade(t,f2+.3,r3-.1,.5); $('svc').style.opacity=sv; $('svc').style.transform=`translateY(${(1-sv)*30}px)`;
  for(let i=0;i<NS;i++){const a=f2+.6+i*.18, p=seg(t,a,a+.6), el=$('fy'+i);
    const src=$('ch'+i), sr=$('sr'+i);
    if(p>0&&p<1){const r0=src.getBoundingClientRect(), r1=sr.getBoundingClientRect();const e=eio(p);
      el.style.opacity=1;el.style.left=lerp(r0.left,r1.left,e)+'px';el.style.top=(lerp(r0.top,r1.top,e)-Math.sin(e*Math.PI)*60)+'px';el.style.transform=`scale(${lerp(1,.85,e)})`}else el.style.opacity=0;
    sr.style.opacity=t>a+.55?Math.min(1,(t-a-.55)*4)*sv:0}
  const kk=$('chK'); const ka=Math.max(W('f2','særskilt')-.5,f2+2.2); const kp=eo(seg(t,ka,ka+.35)); kk.style.opacity=t<r3?kp:0; kk.style.transform=`scale(${lerp(.6,1,back(kp))})`;
  showLabel('extra',400,880,Math.max(W('f2','særskilt')-.5,f2+2.2)+.2,W('f2','tjenester')-.2,()=>{const r=$('chK').getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom}});
  /* r3: profile cards */
  [0,1].forEach(i=>{const el=$('pc'+i),p=fade(t,r3+.1+i*.25,r4-.1,.5);el.style.opacity=p;el.style.transform=`translateY(${(1-p)*50}px)`;
    const sp=$('sp'+i),a=i===0?W('r3','booking')-.3:W('r3','menu')-.3,pp=seg(t,a,a+.35);sp.style.opacity=pp;sp.style.transform=`scale(${lerp(.6,1,back(pp))})`});
  $('exTag').style.opacity=fade(t,r3+.1,r4-.1,.5);
  const q3=fade(t,W('r3','afhænger')-.5,r4-.1); $('q3').style.opacity=q3; $('q3').style.transform=`translateY(${(1-q3)*30}px)`;
  /* r4: verify dialog */
  const dl=fade(t,W('r4','bekræfte')-.4,W('r4','frem')-.3,.4); $('dlg').style.opacity=dl; $('dlg').style.transform=`scale(${lerp(.85,1,back(clamp(eo(seg(t,W('r4','bekræfte')-.4,W('r4','bekræfte')+.1)))))})`; $('dim').style.opacity=dl;
  showLabel('verify',300,1180,W('r4','bekræfte')+.1,W('r4','frem')-.3,()=>{const r=$('dlg').getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom}});
  showLabel('loop',560,1040,W('r4','frem')+.1,sm-.6,()=>{const r=$('field').getBoundingClientRect();return{x:r.right-160,y:r.bottom}});
  /* sum */
  const so=fade(t,sm-.1,c-.05,.4); $('sumc').style.opacity=so; $('sumc').style.transform=`translateY(${(1-so)*40}px)`;
  const SW=[W('sum','præcis'),W('sum','få'),W('sum','tjek'),W('sum','skift')];
  [0,1,2,3].forEach(i=>{const el=$('sr_'+i),p=eo(seg(t,SW[i]-.25,SW[i]+.1));el.style.opacity=p*so;el.style.transform=`translateY(${(1-p)*24}px)`;pop($('sk'+i),SW[i]+.4);$('sk'+i).style.opacity=+$('sk'+i).style.opacity*so});
  /* cta */
  const cc=eo(seg(t,c-.2,c+.3)); $('ctaCard').style.opacity=cc; $('ctaCard').style.transform=`translateY(${(1-cc)*40}px)`;
  [0,1,2].forEach(i=>{const el=$('cr'+i),p=eo(seg(t,c+.3+i*.25,c+.65+i*.25));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*24}px)`;pop($('ck'+i),W('cta','tre')+i*.25)});
  const sk=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,sk-.3,sk)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,sk+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent=t>tj+.35; $('fSend').style.background=sent?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent?ICON.V:ICON.arrow;
''' + tail
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/kategori.html', 'w').write(html)
print('ok', len(html))
