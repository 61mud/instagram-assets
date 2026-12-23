"""Shared CTA ('Skriv TJEK') pieces; patch(html) swaps the old UDKAST CTA for the TJEK report card."""
CTA_HTML = ''' <div class="scene" id="sF">
  <div class="site" id="fSite" style="height:640px"><div class="bar"><i></i><i></i><i></i><span>Gratis tjek · hansenbyg.dk</span></div><div id="fRows"></div></div>
  <div class="comment" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
 </div>'''
CTA_CSS = '''.frow{position:absolute;left:30px;width:800px;height:150px;border-radius:20px;background:#F7F5F1;display:flex;align-items:center;gap:24px;padding:0 26px}
.frow .n{width:64px;height:64px;border-radius:50%;background:var(--dark);color:#fff;font:800 32px/1 ID;display:flex;align-items:center;justify-content:center;flex:none}
.frow b{display:block;font:700 40px/1.1 I}.frow small{display:block;font:500 28px/1.3 I;color:var(--muted);margin-top:8px}
.frow .ok{width:56px;height:56px}'''
CTA_SETUP = '''label('free','green','Gratis tjek');
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
const FROWS=[['Sidetitel','Står der, hvad du laver og hvor?'],['Hastighed på mobil','Grøn, gul eller rød?'],['Google-profil','Kategori, åbningstider, billeder']];
$('fRows').innerHTML=FROWS.map((r,i)=>`<div class="frow" id="fR${i}" style="top:${90+i*175}px"><div class="n">${i+1}</div><div><b>${r[0]}</b><small>${r[1]}</small></div><div class="ok" id="fK${i}">${ICON.V26}</div></div>`).join('');
'''
CTA_RENDER = '''  if(scene('sF',S('cta'),1e9)){
    const g=W('cta','gratis'), tre=W('cta','tre'), sk=W('cta','skriv'), tj=WE('cta','tjek');
    FROWS.forEach((r,i)=>{const el=$('fR'+i),p=eo(seg(t,S('cta')+.2+i*.25,S('cta')+.55+i*.25));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*24}px)`;pop($('fK'+i),tre+i*.25)});
    const cm=$('fComment'),cp=eo(seg(t,sk-.3,sk)); cm.style.opacity=cp; cm.style.transform=`translateY(${(1-cp)*30}px)`;
    $('fTxt').textContent=typed('TJEK',seg(t,sk+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
    const sent=t>tj+.35; $('fSend').style.background=sent?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent?ICON.V:ICON.arrow;
    $('fSend').style.transform=`scale(${1+Math.sin(seg(t,tj+.2,tj+.5)*Math.PI)*.15})`;

  }
'''
CTA_TEXT = "Er du i tvivl om, hvordan din egen side klarer sig? Skriv [*TJEK*|tjek] i *kommentarfeltet,* så kigger vi *gratis* på din hjemmeside og Google-profil og sender dig *tre* konkrete forbedringer."
CTA_HEADER = ["green", "✓", "Gratis tjek af din side"]
END_HTML = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Hvordan klarer <em>din</em> side sig?</div><div class="e s">Vi tjekker din hjemmeside og Google-profil gratis og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'

import re
def patch(s):
    s = re.sub(r' <div class="scene" id="sF">.*?\n </div>', CTA_HTML.replace('\\', '\\\\'), s, count=1, flags=re.S)
    s = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END_HTML, s, count=1, flags=re.S)
    s = re.sub(r"label\('free'.*?\n.*?addHeader\(W\('cta','skriv'\).*?\n", lambda m: CTA_SETUP, s, count=1)
    s = re.sub(r"const SITEPARTS=\[.*?\];\n\$\('fParts'\).*?\n", "", s, count=1, flags=re.S)
    s = re.sub(r"  if\(scene\('sF',S\('cta'\),1e9\)\)\{.*?\n  \}\n", lambda m: CTA_RENDER, s, count=1, flags=re.S)
    s = s.replace("c.g=/_fix$|^cta$/.test(c.seg)", "c.g=SEG[c.seg].header[0]==='green'")
    if CTA_CSS not in s:
        s = s.replace("/* caption */", CTA_CSS + "\n/* caption */")
    return s
