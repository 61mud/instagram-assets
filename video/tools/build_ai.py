"""Scene: Er SEO død, nu hvor Google svarer med AI?  Univers: søgeside -> AI-svar, sider gennem 'fundet af Google'-port, eksempelside der bygges op."""
import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Er <em>din</em> side klar til AI-søgning?</div><div class="e s">Vi kigger gratis på din hjemmeside og Google-profil og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)

CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:#FAFAF8}
#world *{font-variant-numeric:lining-nums}
#dots{position:absolute;inset:0;background-image:radial-gradient(#E4DDD3 2px,transparent 2.5px);background-size:40px 40px;opacity:.7}
#drift{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 900px}
.ph{position:absolute;opacity:0}
/* search */
#srch{left:60px;top:400px;width:960px;height:104px;border-radius:52px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;gap:22px;padding:0 36px;font:500 44px/1 I;box-shadow:0 18px 40px -28px rgba(0,0,0,.3)}
.res{left:60px;width:960px;height:132px;border-radius:24px;background:#fff;padding:20px 30px;box-shadow:0 14px 30px -24px rgba(0,0,0,.3)}
.res .u{font:500 24px/1 I;color:var(--muted)}
.res .t{font:600 38px/1.2 I;color:var(--blue);margin-top:12px;white-space:nowrap}
.res .l{height:14px;border-radius:7px;background:#EEE8E1;margin-top:14px;width:70%}
/* AI box */
#ai{left:60px;top:540px;width:960px;border-radius:32px;background:linear-gradient(#fff,#fff) padding-box,linear-gradient(120deg,#7C3AED,#2563EB,#059669) border-box;border:5px solid transparent;padding:28px 34px;overflow:hidden;box-shadow:0 30px 60px -36px rgba(37,99,235,.55)}
#ai .hd{display:flex;align-items:center;gap:14px;font:800 30px/1 I;letter-spacing:1px;background:linear-gradient(90deg,#7C3AED,#2563EB);-webkit-background-clip:text;color:transparent}
#ai .ln{height:22px;border-radius:11px;margin-top:22px;background:linear-gradient(90deg,#E9E3FB,#DCE7FB);transform-origin:0 50%}
#chips{display:flex;gap:14px;margin-top:28px}
.chip2{display:flex;align-items:center;gap:10px;padding:12px 20px;border-radius:30px;background:#F1F5F9;font:700 28px/1 I;color:#334155;opacity:0;white-space:nowrap}
.chip2.me{background:#ECFDF5;color:var(--green);border:3px solid #6EE7B7}
.chip2 i{width:26px;height:26px;border-radius:50%;background:#CBD5E1;display:block}
.chip2.me i{background:var(--green)}
#tagD{left:290px;top:1000px;padding:18px 34px;border-radius:20px;background:var(--red);color:#fff;font:800 64px/1 ID;letter-spacing:2px;box-shadow:0 20px 40px -20px rgba(200,50,30,.6)}
/* sites */
.st{top:1010px;width:290px;height:340px;border-radius:24px;background:#fff;border:3px solid #E7DFD5;overflow:hidden;box-shadow:0 20px 40px -30px rgba(0,0,0,.35)}
.st .b{height:44px;background:#F3EEE8;display:flex;align-items:center;gap:8px;padding:0 16px}
.st .b i{width:12px;height:12px;border-radius:50%;background:#D6CEC4}
.st .d{font:700 26px/1 I;padding:20px 20px 0;white-space:nowrap}
.st .l{height:14px;border-radius:7px;background:#EEE8E1;margin:16px 20px 0}
.st .img{height:110px;border-radius:14px;margin:18px 20px 0;background:linear-gradient(160deg,#D9E6DF,#BFD3C6)}
.st.me{border-color:#6EE7B7}
.ex{position:absolute;padding:8px 14px;border-radius:10px;background:#FEF3C7;color:#92400E;font:800 20px/1 I;letter-spacing:1.5px}
svg#flow{position:absolute;left:0;top:0;width:1080px;height:1920px;pointer-events:none;overflow:visible}
/* quote */
#qt{left:60px;top:440px;width:960px;height:500px;border-radius:36px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.35);padding:50px 56px}
#qt .src{display:flex;align-items:center;gap:14px;font:700 28px/1 I;color:var(--muted)}
#qt .q{font:700 86px/1.08 PF;margin-top:40px;position:relative}
#qt .q em{font-style:normal;position:relative;z-index:1}
#qhl{position:absolute;height:26px;background:#A7F3D0;border-radius:6px;z-index:0;transform-origin:0 50%}
#qt .n{position:absolute;left:56px;bottom:46px;font:500 26px/1.3 I;color:var(--muted)}
#rel{left:60px;top:1010px;width:960px;height:150px;display:flex;align-items:center;justify-content:center;gap:30px}
#rel .p{height:120px;padding:0 36px;border-radius:60px;display:flex;align-items:center;gap:14px;font:700 40px/1 I;background:#fff;border:3px solid #DDD5CB;white-space:nowrap}
#rel .p.ai2{border-color:#A5B4FC;color:#4338CA}
#rel .ar{font:800 70px/1 ID;color:var(--green)}
/* gate */
#gate{left:60px;top:880px;width:960px;height:110px;border-radius:24px;background:var(--dark);color:#fff;display:flex;align-items:center;justify-content:center;gap:18px;font:700 42px/1 I}
.gp{top:500px;width:340px;height:300px}
#mini{left:240px;top:1100px;width:600px;height:260px;border-radius:28px;background:linear-gradient(#fff,#fff) padding-box,linear-gradient(120deg,#7C3AED,#2563EB,#059669) border-box;border:5px solid transparent;padding:24px 30px}
#mini .hd{font:800 26px/1 I;letter-spacing:1px;color:#4F46E5}
#mini .ln{height:18px;border-radius:9px;margin-top:18px;background:linear-gradient(90deg,#E9E3FB,#DCE7FB)}
.stop{position:absolute;width:84px;height:84px;border-radius:50%;background:var(--red);display:flex;align-items:center;justify-content:center;opacity:0}
/* big example page */
#bp{left:60px;top:410px;width:960px;height:1030px;border-radius:32px;background:#fff;border:3px solid #E7DFD5;overflow:hidden;box-shadow:0 30px 60px -34px rgba(0,0,0,.35)}
#bp .b{height:70px;background:#F3EEE8;display:flex;align-items:center;gap:12px;padding:0 28px;font:500 28px/1 I;color:var(--muted)}
#bp .b i{width:18px;height:18px;border-radius:50%;background:#D6CEC4}
#bp .hero{padding:30px 40px 0}
#bp .hero h3{font:700 64px/1.05 PF}
#bp .hero p{font:600 30px/1.3 I;color:#57534E;margin-top:12px}
.blk{position:absolute;left:40px;width:880px;border-radius:24px;background:#F7F5F1;padding:24px 28px;opacity:0;border:4px solid transparent}
.blk.on{border-color:#6EE7B7;background:#F0FDF7}
.blk .k{display:inline-flex;align-items:center;gap:10px;padding:8px 14px;border-radius:12px;background:var(--green);color:#fff;font:800 22px/1 I;letter-spacing:1.5px;position:absolute;right:22px;top:-22px}
.blk b{display:block;font:700 38px/1.15 I}
.blk small{display:block;font:500 28px/1.35 I;color:#57534E;margin-top:10px}
.blk .l{height:14px;border-radius:7px;background:#E5DED4;margin-top:14px}
/* split */
.half{top:470px;width:465px;height:720px;border-radius:30px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.35);padding:28px 24px;overflow:hidden}
.half h5{font:800 26px/1 I;letter-spacing:1.5px;color:var(--muted);margin-bottom:22px}
.half.r{border:5px solid transparent;background:linear-gradient(#fff,#fff) padding-box,linear-gradient(120deg,#7C3AED,#2563EB,#059669) border-box}
.mr{height:118px;border-radius:18px;background:#F7F5F1;margin-bottom:16px;padding:18px 20px}
.mr .t{font:600 28px/1.1 I;color:var(--blue);white-space:nowrap}
.mr .l{height:12px;border-radius:6px;background:#E5DED4;margin-top:16px;width:80%}
.mr.me{background:#ECFDF5;border:4px solid #6EE7B7}
.mr.me .t{color:var(--green)}
.half.r .ln{height:18px;border-radius:9px;margin-top:18px;background:linear-gradient(90deg,#E9E3FB,#DCE7FB)}
.star{position:absolute;width:96px;height:96px;z-index:3;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;opacity:0;box-shadow:0 16px 30px -14px rgba(4,120,87,.7)}
/* cta */
.crow{left:60px;width:960px;height:130px;border-radius:26px;background:#fff;display:flex;align-items:center;gap:24px;padding:0 30px;font:700 40px/1 I;box-shadow:0 16px 34px -24px rgba(0,0,0,.3)}
.crow .n{width:66px;height:66px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;flex:none}
.comment7{position:absolute;left:60px;top:1200px;width:960px;height:120px;border-radius:60px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0;box-shadow:0 20px 40px -26px rgba(0,0,0,.3)}
'''
MAG = '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#78716C" stroke-width="2.6" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="7"/><path d="M16 16l5 5"/></svg>'
MAGW = MAG.replace('#78716C', '#6EE7B7')
SPARK = '<svg width="38" height="38" viewBox="0 0 24 24"><defs><linearGradient id="sg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7C3AED"/><stop offset="1" stop-color="#2563EB"/></linearGradient></defs><path fill="url(#sg)" d="M12 2l2.2 6.3L20.5 10.5 14.2 12.7 12 19l-2.2-6.3L3.5 10.5l6.3-2.2zM19 15l1 2.6 2.5 1-2.5 1L19 22l-1-2.4-2.5-1 2.5-1z"/></svg>'
CHK = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
CHK60 = CHK.replace('width="34" height="34"', 'width="52" height="52"')
CHK20 = CHK.replace('width="34" height="34"', 'width="22" height="22"')
XX = '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
GDOC = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#78716C" stroke-width="2.4" stroke-linejoin="round"><path d="M6 2h9l4 4v16H6z"/><path d="M9 11h7M9 15h7M9 19h4"/></svg>'

def site(i, dom, me=False, left=0, top=None, cls='st', extra=''):
    t = f'top:{top}px;' if top is not None else ''
    return (f'<div class="ph {cls}{" me" if me else ""}" id="{extra}{i}" style="left:{left}px;{t}"><div class="b"><i></i><i></i><i></i></div>'
            f'<div class="d" style="color:{"var(--green)" if me else "#A8A29E"}">{dom}</div><div class="l"></div><div class="l" style="width:60%"></div><div class="img"></div>'
            + ('<div class="ex" style="left:30px;top:190px">EKSEMPEL</div>' if me else '') + '</div>')

RES = [('hansenbyg.dk', 'Nyt tag – fast pris på tilbud'), ('eksempel-a.dk', 'Hvad koster et nyt tag?'), ('eksempel-b.dk', 'Tagpriser – sådan regner du'), ('eksempel-c.dk', 'Tag: guide og priser')]
BODY = '<div id="world"><div id="dots"></div><div id="drift"><svg id="flow"></svg>'
BODY += f'<div class="ph" id="srch">{MAG}<span id="sq"></span><span class="caret" id="sc"></span></div>'
BODY += ''.join(f'<div class="ph res" id="r{i}"><div class="u">{u}</div><div class="t">{t}</div><div class="l"></div></div>' for i, (u, t) in enumerate(RES))
BODY += f'<div class="ph" id="ai"><div class="hd">{SPARK}AI-SVAR</div>' + ''.join(f'<div class="ln" id="al{i}" style="width:{w}%"></div>' for i, w in enumerate([96, 88, 92, 60])) + \
        f'<div id="chips"><div class="chip2 me" id="ch0"><i></i>hansenbyg.dk</div><div class="chip2" id="ch1"><i></i>kilde 2</div><div class="chip2" id="ch2"><i></i>kilde 3</div></div></div>'
BODY += '<div class="ph" id="tagD">SEO DØD?</div>'
BODY += site(0, 'hansenbyg.dk', True, 60) + site(1, 'kilde 2', False, 395) + site(2, 'kilde 3', False, 730)
BODY += f'''<div class="ph" id="qt"><div class="src">{GDOC}Google Search Central · vejledning</div>
<div class="q" id="qq">»SEO-rådene er <em id="qem">stadig</em> relevante.«<div id="qhl"></div></div>
<div class="n">Oversat fra Googles vejledning om AI-funktioner i søgningen</div></div>
<div class="ph" id="rel"><div class="p">{MAG}Almindelig søgning</div><div class="ar">→</div><div class="p ai2">{SPARK}AI-svar</div></div>'''
BODY += f'<div class="ph" id="gate">{MAGW}Fundet af Google</div>'
BODY += site('A', 'hansenbyg.dk', True, 130, 500, 'st gp', 'g').replace('class="ph st gp me"', 'class="ph st gp me"')
BODY += site('B', 'ikke fundet', False, 610, 500, 'st gp', 'g')
BODY += f'<div class="stop" id="stopB">{XX}</div>'
BODY += f'<div class="ph" id="mini"><div class="hd">AI-SVAR</div><div class="ln" style="width:94%"></div><div class="ln" style="width:70%"></div><div class="chip2 me" id="mch" style="margin-top:22px;display:inline-flex"><i></i>hansenbyg.dk</div></div>'
BODY += f'''<div class="ph" id="bp"><div class="b"><i></i><i></i><i></i><span style="margin-left:14px">hansenbyg.dk</span><span class="ex" style="position:static;margin-left:auto">EKSEMPEL</span></div>
<div class="hero"><h3>Tømrer i Valby</h3><p>Tag, vinduer og køkkener · fast pris på tilbud</p></div>
<div class="blk" id="b0" style="top:330px"><div class="k">{CHK20}SVAR KLART</div><b>Hvad koster et nyt tag?</b><small>Prisen afhænger af tagets størrelse og materiale. Vi kommer gratis ud og giver en fast pris.</small></div>
<div class="blk" id="b1" style="top:590px"><div class="k">{CHK20}OPDATERET</div><b>Priser · Ydelser · Åbningstider</b><small>Åbent mandag til fredag 7–16</small><div class="l" style="width:70%"></div></div>
<div class="blk" id="b2" style="top:800px"><div class="k">{CHK20}GOOGLE-PROFIL</div><b>Hansen Byg</b><small><span style="color:#E5A50A">★★★★★</span> · Tømrer · Valby · Ring op</small></div>
</div>'''
BODY += '<div class="ph half" id="hl" style="left:60px"><h5>LISTE MED LINKS</h5>' + \
        ''.join(f'<div class="mr{" me" if i == 0 else ""}"><div class="t">{t}</div><div class="l"></div></div>' for i, t in enumerate(['hansenbyg.dk', 'kilde 2', 'kilde 3', 'kilde 4', 'kilde 5'])) + '</div>'
BODY += f'<div class="ph half r" id="hr" style="left:555px"><h5 style="color:#4F46E5">AI-SVAR</h5>' + ''.join(f'<div class="ln" style="width:{w}%"></div>' for w in [95, 85, 92, 70, 88, 60]) + \
        '<div class="chip2 me" style="opacity:1;margin-top:34px;display:inline-flex"><i></i>hansenbyg.dk</div><div class="chip2" style="opacity:1;margin-top:14px;display:inline-flex"><i></i>kilde 2</div></div>'
BODY += f'<div class="star" id="starL">{CHK60}</div><div class="star" id="starR">{CHK60}</div>'
BODY += ''.join(f'<div class="ph crow" id="cr{i}" style="top:{470 + i * 160}px"><div class="n">{CHK}</div>{t}</div>' for i, t in enumerate(['Svar klart på kundernes spørgsmål', 'Hold oplysningerne opdaterede', 'Sæt Google-profilen rigtigt op']))
BODY += '<div class="comment7" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>'
BODY += '</div></div>\n'

CONTENT = '''/* ================= scene content ================= */
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
const op=(id,v,ty=0,sc=1)=>{const el=$(id);el.style.opacity=v;el.style.transform=`translateY(${ty}px) scale(${sc})`;return el};
const fade=(t,a,b)=>eo(seg(t,a-.45,a+.05))*(1-eio(seg(t,b-.55,b-.1)));
const cen=(id)=>{const r=$(id).getBoundingClientRect();return{x:r.left+r.width/2,y:r.top,b:r.bottom}};
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; let FLOW='';
  header(t); caption(t);
  $('drift').style.transform=`scale(${1+.01*Math.sin(t*.35)}) translateY(${Math.sin(t*.5)*4}px)`;
  const h=S('hook'),s1=S('s1'),s2=S('s2'),s3=S('s3'),s4=S('s4'),s5=S('s5'),c=S('cta');
  /* ---------- hook + s1: search page -> AI answer ---------- */
  const fA=fade(t,h+.3,s2);
  op('srch',fA*eo(seg(t,h,h+.4)),(1-eo(seg(t,h,h+.4)))*-20);
  $('sq').textContent=typed('hvad koster et nyt tag',seg(t,h+.2,h+1.4)); $('sc').style.opacity=t<h+1.8&&Math.floor(t*3)%2===0?1:0;
  const ai=W('hook','ai'), grow=eio(seg(t,ai-.2,ai+.6));
  const aiH=lerp(0,430,grow);
  const resOut=1-seg(t,s1-.3,s1+.3);
  for(let i=0;i<4;i++){const p=eo(seg(t,h+1.3+i*.12,h+1.6+i*.12));
    const y=540+i*150+aiH;const el=op('r'+i,p*fA*resOut*(1-seg(y,1180,1300)),(1-p)*30+aiH);el.style.top=(540+i*150)+'px';
    el.style.filter=t>W('hook','død')-.1?'grayscale(1)':'none'; if(t>W('hook','død')-.1) el.style.opacity=+el.style.opacity*.55}
  const aiEl=$('ai'); aiEl.style.opacity=clamp(grow*2)*fA; aiEl.style.height=lerp(20,400,grow)+'px';
  aiEl.style.transform=`scale(${lerp(.92,1,grow)})`;
  for(let i=0;i<4;i++){const p=seg(t,ai+.3+i*.25,ai+.7+i*.25);$('al'+i).style.transform=`scaleX(${p})`;$('al'+i).style.opacity=p>0?1:0}
  const dd=W('hook','død'),pd=seg(t,dd-.05,dd+.25),dOut=1-seg(t,s1-.4,s1);
  const tg=$('tagD');tg.style.opacity=pd*dOut;tg.style.transform=`rotate(-7deg) scale(${lerp(2,1,eo(pd))})`;
  /* sites feeding the answer */
  const hj=W('s1','hjemmesider'),he=W('s1','hentet');
  for(let i=0;i<3;i++){const p=eo(seg(t,hj-.3+i*.15,hj+.1+i*.15));op(String(i),p*fA,(1-p)*50);}
  if(t>hj&&t<s2){for(let i=0;i<3;i++){const sEl=$(String(i));if(+sEl.style.opacity<.05)continue;const a=cen(String(i)),b=$('ai').getBoundingClientRect();
    const x2=b.left+b.width*(.25+i*.25),y2=b.bottom; const p=seg(t,hj+.2+i*.15,hj+.8+i*.15);
    const ye=lerp(a.y,y2,p); const col=i===0?'#047857':'#A5B4FC';
    FLOW+=`<g opacity="${fA}"><line x1="${a.x}" y1="${a.y}" x2="${lerp(a.x,x2,p)}" y2="${ye}" stroke="${col}" stroke-width="5" stroke-dasharray="14 12" stroke-dashoffset="${-t*60}"/>`;
    const k=((t*.8+i*.33)%1); if(p>=1) FLOW+=`<circle cx="${lerp(a.x,x2,k)}" cy="${lerp(a.y,y2,k)}" r="10" fill="${col}"/>`; FLOW+='</g>'}}
  for(let i=0;i<3;i++){pop($('ch'+i),he-.1+i*.18)}
  /* ---------- s2: Google quote ---------- */
  const fQ=fade(t,s2,s3);
  op('qt',fQ,(1-eo(seg(t,s2-.45,s2+.05)))*40);
  const st=W('s2','stadig'),hlp=eio(seg(t,st-.1,st+.4));const qe=$('qem'),qq=$('qq');
  if(fQ>0){const r=qe.getBoundingClientRect(),rq=qq.getBoundingClientRect();const hl=$('qhl');hl.style.left=(r.left-rq.left-6)+'px';hl.style.top=(r.bottom-rq.top-30)+'px';hl.style.width=(r.width+12)+'px';hl.style.transform=`scaleX(${hlp})`}
  const sg=W('s2','søgning'); op('rel',fQ*eo(seg(t,sg-.6,sg-.1)),(1-eo(seg(t,sg-.6,sg-.1)))*30);
  /* ---------- s3: gate ---------- */
  const fG=fade(t,s3,s4);
  op('gate',fG); op('mini',fG*eo(seg(t,s3,s3+.4)));
  const fu=W('s3','fundet'),sv=W('s3','svaret');
  const pa=eio(seg(t,fu-.1,fu+1.1));
  const gA=$('gA'); gA.style.opacity=fG*eo(seg(t,s3-.3,s3+.1))*(1-seg(t,sv+.1,sv+.4)); gA.style.zIndex=3;gA.style.transform=`translate(${pa*240}px,${pa*640}px) scale(${lerp(1,.3,pa)})`;
  const pb=eio(seg(t,fu-.1,fu+.45)), sh=t>fu+.45?Math.sin((t-fu)*40)*12*(1-seg(t,fu+.45,fu+.9)):0;
  const gB=$('gB'); gB.style.opacity=fG*eo(seg(t,s3-.3,s3+.1))*(t>fu+.45?.45:1); gB.style.transform=`translate(${sh}px,${pb*70}px)`; gB.style.filter=t>fu+.45?'grayscale(1)':'none';
  const sb=$('stopB'); sb.style.left='738px'; sb.style.top='700px'; sb.style.opacity=fG*seg(t,fu+.4,fu+.6); sb.style.transform=`scale(${lerp(.4,1,back(seg(t,fu+.4,fu+.7)))})`;
  const mc=$('mch'); mc.style.opacity=seg(t,sv,sv+.3); mc.style.transform=`scale(${lerp(.6,1,back(seg(t,sv,sv+.3)))})`;
  /* ---------- s4: example page builds ---------- */
  const fB=fade(t,s4,s5);
  op('bp',fB,(1-eo(seg(t,s4-.45,s4+.05)))*40);
  [['b0','kunder'],['b1','opdaterede'],['b2','google-profil']].forEach(([id,w])=>{const a=W('s4',w),p=eo(seg(t,a-.3,a+.15));const el=$(id);el.style.opacity=p;el.style.transform=`translateX(${(1-p)*-60}px)`;el.classList.toggle('on',t>a+.1)});
  /* ---------- s5: links vs AI ---------- */
  const fS=fade(t,s5,c);
  const lk=W('s5','links'),as=W('s5','ai-svar');
  op('hl',fS*eo(seg(t,s5-.3,s5+.2)),(1-eo(seg(t,s5-.3,s5+.2)))*40); op('hr',fS*eo(seg(t,s5-.1,s5+.4)),(1-eo(seg(t,s5-.1,s5+.4)))*40);
  const sL=$('starL'),sR=$('starR'); sL.style.left='400px';sL.style.top='540px';sR.style.left='905px';sR.style.top='790px';
  sL.style.opacity=fS*seg(t,lk-.1,lk+.15); sL.style.transform=`scale(${lerp(.4,1,back(seg(t,lk-.1,lk+.25)))})`;
  sR.style.opacity=fS*seg(t,as-.1,as+.15); sR.style.transform=`scale(${lerp(.4,1,back(seg(t,as-.1,as+.25)))})`;
  /* ---------- cta ---------- */
  for(let i=0;i<3;i++){const p=eo(seg(t,c-.3+i*.2,c+.1+i*.2));op('cr'+i,p,(1-p)*30)}
  const sk=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,sk-.3,sk)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,sk+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent=t>tj+.35; $('fSend').style.background=sent?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent?ICON.V:ICON.arrow;
  $('flow').innerHTML=FLOW;
''' + tail
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/seo-doed-ai.html', 'w').write(html)
print('ok', len(html))
