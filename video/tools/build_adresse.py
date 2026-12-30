"""Scene 'adresse-serviceomraade': et brætspil. En spilleplade med ni by-felter (postnumre) og veje imellem,
en stor nål-brik, der lander på tømrerens private hus, en legetøjs-varevogn som spillebrik, tre spillekort
(1 kunden kommer til dig, 2 du kører ud, 3 begge dele), felter der lyser grønt som serviceområde,
en cirkel der streges ud, en '20'-tæller med et ur, et lejet postkontor med stempel og en profilkort-strimmel øverst."""
import sys, re
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import parts
head, engine, tail = parts()
END = '<div id="end"><div class="e w">Copenhagen Web Studio</div><div class="e h">Kører du ud? Vis <em>området</em>, ikke dit hjem.</div><div class="e s">Vi kigger gratis på din hjemmeside og Google-profil og sender dig 3 konkrete forbedringer.</div><div class="e p">Skriv »TJEK« i en kommentar →</div><div class="e u">copenhagenwebstudio.dk</div></div>'
head = re.sub(r'<div id="end">.*?copenhagenwebstudio\.dk</div></div>', END, head, count=1, flags=re.S)

TW, TH, GX, GY, PAD = 276, 237, 28, 28, 20
BX, BY, BW, BH, BB = 60, 600, 960, 840, 16
IX, IY = BX + BB, BY + BB
NAMES = [['4300', 'Holbæk'], ['4040', 'Jyllinge'], ['2750', 'Ballerup'],
         ['4320', 'Lejre'], ['4000', 'Roskilde'], ['2670', 'Greve'],
         ['4100', 'Ringsted'], ['4600', 'Køge'], ['2680', 'Solrød']]
LIT = [1, 2, 3, 4, 5, 7, 8]  # 7 felter i serviceområdet (eksempel)
def tpos(i):
    r, c = divmod(i, 3)
    return PAD + c * (TW + GX), PAD + r * (TH + GY)
VX = [IX + PAD + TW + GX // 2 + k * (TW + GX) for k in (0, 1)]   # vertical road centres (world)
HY = [IY + PAD + TH + GY // 2 + k * (TH + GY) for k in (0, 1)]   # horizontal road centres (world)

CSS = '''
#world{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:#EFE8DC}
#world *{font-variant-numeric:lining-nums}
#board{position:absolute;left:@BXpx;top:@BYpx;width:@BWpx;height:@BHpx;border-radius:40px;border:@BBpx solid #064E3B;background:#D9D0BF;box-shadow:0 40px 70px -40px rgba(40,30,10,.55);overflow:hidden}
#roads{position:absolute;left:0;top:0}
.tile{position:absolute;width:@TWpx;height:@THpx;border-radius:24px;background:#F6F1E4;overflow:hidden;box-shadow:inset 0 -6px 0 rgba(0,0,0,.06)}
.tile .lit{position:absolute;inset:0;border-radius:24px;background:#B7EFD2;border:5px solid #047857;opacity:0}
.tile .nm{position:absolute;left:18px;top:16px;font:800 30px/1 ID;color:#44403C;white-space:nowrap}
.tile .nm b{display:inline-block;font:800 26px/1 I;color:#fff;background:#78716C;border-radius:8px;padding:5px 8px;margin-right:8px;vertical-align:2px}
.tile svg.deco{position:absolute;left:0;top:0}
#bTag{position:absolute;right:22px;bottom:16px;font:700 22px/1 I;color:#78716C;background:rgba(255,255,255,.85);padding:7px 12px;border-radius:10px;z-index:2}
#house,#shop{position:absolute;left:470px;top:960px;width:140px;height:130px;z-index:2}
#shop{opacity:0}
#hours{position:absolute;left:452px;top:1092px;padding:8px 14px;border-radius:12px;background:#064E3B;color:#fff;font:700 24px/1 I;white-space:nowrap;opacity:0;z-index:3}
#staff{position:absolute;left:612px;top:1012px;width:56px;height:74px;opacity:0;z-index:3}
#lock{position:absolute;left:518px;top:1000px;width:46px;height:56px;opacity:0;z-index:3}
#pin{position:absolute;left:0;top:0;width:110px;height:140px;opacity:0;z-index:5;transform-origin:55px 136px}
#pinX{position:absolute;left:28px;top:22px;width:54px;height:54px;border-radius:50%;background:#fff;border:4px solid var(--red);display:flex;align-items:center;justify-content:center;opacity:0}
#atag{position:absolute;left:250px;top:660px;width:580px;padding:18px 22px;border-radius:20px;background:#fff;border:4px solid var(--red);box-shadow:0 20px 34px -20px rgba(0,0,0,.45);font:700 32px/1.25 I;opacity:0;z-index:6}
#atag small{display:block;font:800 22px/1 I;letter-spacing:2px;color:var(--red);margin-bottom:8px}
.pp{position:absolute;left:0;top:0;width:44px;height:58px;opacity:0;z-index:4}
#van{position:absolute;left:0;top:0;width:104px;height:62px;margin:-31px 0 0 -52px;z-index:4}
#prof{position:absolute;left:60px;top:395px;width:960px;height:180px;border-radius:30px;background:#fff;box-shadow:0 24px 44px -28px rgba(0,0,0,.35);opacity:0;overflow:hidden;z-index:6}
#prof .av{position:absolute;left:28px;top:28px;width:84px;height:84px;border-radius:22px;background:#064E3B;color:#fff;font:800 36px/84px ID;text-align:center}
#prof .nm{position:absolute;left:134px;top:28px;font:700 42px/1 PF}
#prof .ct{position:absolute;left:134px;top:82px;font:500 28px/1 I;color:var(--muted)}
#prof .tg{position:absolute;right:26px;top:26px;font:600 22px/1 I;color:#A8A29E;border:2px solid #EEE8E1;border-radius:8px;padding:6px 10px}
.prow{position:absolute;left:28px;top:128px;height:40px;display:flex;align-items:center;gap:12px;font:600 30px/1 I;white-space:nowrap}
#addrRow{color:#9F1239}#areaRow{color:#065F46;opacity:0}
#addrRow .st{position:absolute;left:44px;right:-8px;top:18px;height:6px;border-radius:3px;background:var(--red);transform-origin:0 50%;transform:scaleX(0)}
.pill2{display:inline-block;margin-left:12px;font:700 22px/1 I;color:#fff;background:#78716C;border-radius:8px;padding:6px 10px}
#susp{position:absolute;left:560px;top:84px;padding:10px 22px;border:6px solid var(--red);border-radius:12px;color:var(--red);font:800 40px/1 ID;letter-spacing:2px;background:rgba(255,255,255,.88);opacity:0;white-space:nowrap}
.gc{position:absolute;top:392px;width:300px;height:198px;border-radius:24px;background:#fff;border:4px solid #E7E2DA;box-shadow:0 20px 36px -24px rgba(0,0,0,.4);opacity:0;z-index:6;transform-origin:50% 0}
.gc .n{position:absolute;left:18px;top:18px;width:52px;height:52px;border-radius:50%;background:#064E3B;color:#fff;font:800 30px/52px ID;text-align:center}
.gc .ic{position:absolute;right:16px;top:14px;width:66px;height:60px}
.gc .t{position:absolute;left:20px;top:80px;width:270px;font:700 28px/1.12 I}
.gc .a{position:absolute;left:20px;top:152px;font:800 28px/1 I;color:#047857;opacity:0;white-space:nowrap}
.qcard{position:absolute;left:100px;top:1170px;width:880px;border-radius:28px;background:#fff;box-shadow:0 26px 50px -32px rgba(0,0,0,.45);padding:30px 38px 26px 38px;opacity:0;border-left:12px solid var(--dark);z-index:7}
.qcard p{font:600 42px/1.25 PF;color:var(--ink)}
.qcard small{display:block;margin-top:14px;font:600 25px/1.3 I;color:var(--muted)}
#circ{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:4;pointer-events:none}
#cnt{position:absolute;left:720px;top:618px;width:280px;height:120px;border-radius:24px;background:#064E3B;color:#fff;opacity:0;z-index:6;box-shadow:0 20px 34px -20px rgba(0,0,0,.5)}
#cnt b{position:absolute;left:24px;top:16px;font:800 72px/1 ID;letter-spacing:-2px}
#cnt small{position:absolute;left:24px;top:90px;font:600 22px/1 I;color:#A7F3D0}
#clock{position:absolute;left:100px;top:1190px;width:880px;height:230px;border-radius:28px;background:#fff;box-shadow:0 26px 50px -32px rgba(0,0,0,.45);opacity:0;z-index:7}
#clock svg{position:absolute;left:34px;top:25px}
#clock .t{position:absolute;left:250px;top:44px;font:800 64px/1 ID;color:#065F46;letter-spacing:-1px}
#clock .s{position:absolute;left:250px;top:124px;width:600px;font:600 28px/1.3 I;color:var(--muted)}
#dk{position:absolute;left:260px;top:760px;width:560px;height:110px;border-radius:55px;background:#fff;border:4px solid var(--red);display:flex;align-items:center;justify-content:center;gap:14px;font:800 46px/1 ID;color:var(--ink);opacity:0;z-index:7;box-shadow:0 20px 34px -20px rgba(0,0,0,.45)}
#dk .st{position:absolute;left:30px;right:30px;top:51px;height:9px;border-radius:5px;background:var(--red);transform-origin:0 50%;transform:scaleX(0)}
#virt{position:absolute;left:100px;top:1040px;width:880px;height:400px;border-radius:30px;background:#fff;box-shadow:0 26px 50px -32px rgba(0,0,0,.45);opacity:0;z-index:7;overflow:hidden}
#virt svg{position:absolute;left:40px;top:40px}
#virt .t{position:absolute;left:330px;top:60px;width:520px;font:700 40px/1.2 PF}
#virt .s{position:absolute;left:330px;top:250px;width:520px;font:600 25px/1.3 I;color:var(--muted)}
#vst{position:absolute;left:330px;top:160px;padding:10px 22px;border:6px solid var(--red);border-radius:12px;color:var(--red);font:800 40px/1 ID;letter-spacing:2px;opacity:0;white-space:nowrap}
#sumc{position:absolute;left:90px;top:430px;width:900px;height:720px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.35);opacity:0;z-index:8}
#sumc .hd,#ctaCard .hd{height:110px;display:flex;align-items:center;gap:16px;padding:0 36px;font:700 40px/1 PF;border-bottom:3px solid #F1ECE5}
.crow{position:absolute;left:36px;width:828px;height:150px;border-radius:22px;background:#F7F5F1;display:flex;align-items:center;gap:24px;padding:0 26px;opacity:0}
.crow .n{width:64px;height:64px;border-radius:50%;background:var(--dark);color:#fff;font:800 32px/1 ID;display:flex;align-items:center;justify-content:center;flex:none}
.crow b{display:block;font:700 40px/1.1 I}.crow small{display:block;font:500 28px/1.3 I;color:var(--muted);margin-top:8px}
.crow .ok{margin-left:auto;width:60px;height:60px;border-radius:50%;background:var(--green);display:flex;align-items:center;justify-content:center;opacity:0;flex:none}
#ctaCard{position:absolute;left:90px;top:430px;width:900px;height:700px;border-radius:34px;background:#fff;box-shadow:0 30px 60px -34px rgba(0,0,0,.35);opacity:0;z-index:8}
.comment8{position:absolute;left:90px;top:1200px;width:900px;height:120px;border-radius:60px;background:#fff;border:3px solid #DDD5CB;display:flex;align-items:center;padding:0 16px 0 36px;font:700 48px/1 I;gap:4px;opacity:0;box-shadow:0 20px 40px -26px rgba(0,0,0,.3);z-index:8}
'''
for k, v in dict(BX=BX, BY=BY, BW=BW, BH=BH, BB=BB, TW=TW, TH=TH).items():
    CSS = CSS.replace('@' + k + 'px', f'{v}px')

CHK = lambda s=34: f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
XS = lambda s=30, c='#C8321E': f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
PINSVG = '<svg width="110" height="140" viewBox="0 0 110 140"><ellipse cx="55" cy="134" rx="24" ry="6" fill="rgba(0,0,0,.18)"/><path id="pinP" d="M55 134C55 134 10 82 10 52a45 45 0 0190 0c0 30-45 82-45 82z" fill="#C8321E" stroke="#fff" stroke-width="5"/><circle cx="55" cy="51" r="17" fill="#fff"/></svg>'
HOUSE = '<svg width="140" height="130" viewBox="0 0 140 130"><rect x="22" y="58" width="96" height="66" rx="6" fill="#FDE7C7" stroke="#B45309" stroke-width="4"/><path d="M10 64L70 14l60 50" fill="#C2410C" stroke="#7C2D12" stroke-width="4" stroke-linejoin="round"/><rect x="58" y="86" width="26" height="38" rx="4" fill="#92400E"/><rect x="32" y="74" width="20" height="18" rx="3" fill="#BAE6FD" stroke="#B45309" stroke-width="3"/><rect x="90" y="74" width="20" height="18" rx="3" fill="#BAE6FD" stroke="#B45309" stroke-width="3"/></svg>'
SHOP = '<svg width="140" height="130" viewBox="0 0 140 130"><rect x="14" y="44" width="112" height="80" rx="6" fill="#ECFDF5" stroke="#065F46" stroke-width="4"/><rect x="8" y="10" width="124" height="36" rx="8" fill="#064E3B"/><text x="70" y="36" text-anchor="middle" font-family="I" font-weight="800" font-size="20" fill="#fff" letter-spacing="2">VÆRKSTED</text><path d="M14 46h112l-8 16H22z" fill="#10B981"/><rect x="30" y="74" width="40" height="50" rx="4" fill="#065F46"/><rect x="82" y="72" width="32" height="28" rx="3" fill="#BAE6FD" stroke="#065F46" stroke-width="3"/></svg>'
PERSON = lambda c='#78716C': f'<svg width="44" height="58" viewBox="0 0 32 42"><circle cx="16" cy="9" r="7.5" fill="{c}"/><path d="M2 41c0-10 6-17 14-17s14 7 14 17z" fill="{c}"/></svg>'
VAN = '<svg id="vanS" width="104" height="62" viewBox="0 0 104 62"><rect x="4" y="8" width="66" height="42" rx="8" fill="#fff" stroke="#064E3B" stroke-width="4"/><path d="M70 18h16l12 16v16H70z" fill="#047857" stroke="#064E3B" stroke-width="4" stroke-linejoin="round"/><rect x="76" y="22" width="12" height="10" rx="2" fill="#BAE6FD"/><text x="37" y="35" text-anchor="middle" font-family="I" font-weight="800" font-size="13" fill="#064E3B">HANSEN</text><circle cx="24" cy="52" r="8" fill="#1C1917"/><circle cx="82" cy="52" r="8" fill="#1C1917"/></svg>'
LOCK = '<svg width="46" height="56" viewBox="0 0 24 30"><rect x="2" y="12" width="20" height="16" rx="3" fill="#047857"/><path d="M6 12V8a6 6 0 0112 0v4" fill="none" stroke="#047857" stroke-width="3"/><circle cx="12" cy="20" r="2.4" fill="#fff"/></svg>'
PINI = lambda c: f'<svg width="20" height="26" viewBox="0 0 24 30"><path d="M12 29S2 17 2 11a10 10 0 0120 0c0 6-10 18-10 18z" fill="{c}"/><circle cx="12" cy="11" r="4" fill="#fff"/></svg>'
CLOCK = '<svg width="180" height="180" viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="#ECFDF5" stroke="#064E3B" stroke-width="5"/><path id="arc" d="" fill="#A7F3D0"/>' + ''.join(f'<line x1="50" y1="9" x2="50" y2="15" stroke="#064E3B" stroke-width="3" transform="rotate({k*30} 50 50)"/>' for k in range(12)) + '<line id="hand" x1="50" y1="50" x2="50" y2="18" stroke="#064E3B" stroke-width="5" stroke-linecap="round"/><circle cx="50" cy="50" r="5" fill="#064E3B"/></svg>'
OFFICE = '<svg width="250" height="320" viewBox="0 0 250 320"><rect x="30" y="40" width="190" height="270" rx="8" fill="#E7E5E4" stroke="#57534E" stroke-width="5"/>' + ''.join(f'<rect x="{55 + c*60}" y="{70 + r*60}" width="38" height="38" rx="4" fill="#D6D3D1"/>' for r in range(3) for c in range(3)) + '<rect x="100" y="250" width="50" height="60" rx="4" fill="#57534E"/><rect x="10" y="10" width="230" height="44" rx="8" fill="#fff" stroke="#A8A29E" stroke-width="4"/><text x="125" y="40" text-anchor="middle" font-family="I" font-weight="800" font-size="22" fill="#57534E">KONTOR TIL LEJE</text><rect x="168" y="232" width="48" height="36" rx="6" fill="#B91C1C"/><rect x="176" y="242" width="32" height="5" rx="2" fill="#fff"/></svg>'
ICARD = {
 1: SHOP.replace('width="140" height="130"', 'width="66" height="60"'),
 2: VAN.replace('id="vanS" width="104" height="62"', 'width="66" height="40"'),
 3: SHOP.replace('width="140" height="130"', 'width="40" height="40"') + VAN.replace('id="vanS" width="104" height="62"', 'width="40" height="26"'),
}

def deco(i):
    if i == 4:
        return ''
    import random
    rnd = random.Random(i * 7 + 3)
    out = []
    for k in range(3):
        x, y = 30 + k * 82 + rnd.randint(-8, 8), 110 + rnd.randint(-10, 40)
        roof = rnd.choice(['#C2410C', '#B45309', '#9F1239', '#1D4ED8'])
        out.append(f'<rect x="{x}" y="{y+22}" width="46" height="36" rx="3" fill="#FFF7ED" stroke="#A8A29E" stroke-width="3"/><path d="M{x-5} {y+26}L{x+23} {y}l28 26" fill="{roof}"/>')
    for k in range(2):
        x, y = 50 + rnd.randint(0, 180), 200 + rnd.randint(-6, 14)
        out.append(f'<circle cx="{x}" cy="{y}" r="13" fill="#86EFAC"/><circle cx="{x+20}" cy="{y+4}" r="10" fill="#4ADE80"/>')
    return f'<svg class="deco" width="{TW}" height="{TH}">' + ''.join(out) + '</svg>'

tiles = ''
for i, (pc, nm) in enumerate(NAMES):
    x, y = tpos(i)
    tiles += f'<div class="tile" id="t{i}" style="left:{x}px;top:{y}px"><div class="lit" id="tl{i}"></div>{deco(i)}<div class="nm" id="tn{i}"><b>{pc}</b>{nm}</div></div>'
IW, IH = BW - 2 * BB, BH - 2 * BB
roads = f'<svg id="roads" width="{IW}" height="{IH}">'
for k in (0, 1):
    vx = VX[k] - IX; hy = HY[k] - IY
    roads += f'<line x1="{vx}" y1="8" x2="{vx}" y2="{IH-8}" stroke="#fff" stroke-width="4" stroke-dasharray="18 16" opacity=".8"/>'
    roads += f'<line x1="8" y1="{hy}" x2="{IW-8}" y2="{hy}" stroke="#fff" stroke-width="4" stroke-dasharray="18 16" opacity=".8"/>'
roads += '</svg>'

def gcard(n, t, a):
    return (f'<div class="gc" id="gc{n}" style="left:{60 + (n-1)*330}px"><div class="n">{n}</div><div class="ic">{ICARD[n]}</div>'
            f'<div class="t">{t}</div><div class="a" id="ga{n}">→ {a}</div></div>')

BODY = '''<div id="world">
<div id="board">''' + roads + tiles + '''<div id="bTag">Eksempel</div></div>
<div id="house">''' + HOUSE + '''</div><div id="shop">''' + SHOP + '''</div>
<div id="hours">Åbent 7–16</div><div id="staff">''' + PERSON('#047857').replace('width="44" height="58"', 'width="56" height="74"') + '''</div>
<div id="lock">''' + LOCK + '''</div>
<div class="pp" id="pp0">''' + PERSON() + '''</div><div class="pp" id="pp1">''' + PERSON('#A8A29E') + '''</div><div class="pp" id="pp2">''' + PERSON('#57534E') + '''</div>
<div id="van">''' + VAN + '''</div>
<div id="pin">''' + PINSVG + '''<div id="pinX">''' + XS(30) + '''</div></div>
<div id="atag"><small>PRIVAT ADRESSE · SYNLIG FOR ALLE</small>Eksempelvej 12, 4000 Roskilde</div>
<svg id="circ"><circle id="ring" cx="538" cy="1020" r="300" fill="rgba(4,120,87,.08)" stroke="#047857" stroke-width="6" stroke-dasharray="20 14"/><g id="ringX" opacity="0"><line x1="438" y1="920" x2="638" y2="1120" stroke="#C8321E" stroke-width="14" stroke-linecap="round"/><line x1="638" y1="920" x2="438" y2="1120" stroke="#C8321E" stroke-width="14" stroke-linecap="round"/></g></svg>
<div id="cnt"><b id="cntN">0 / 20</b><small>områder i dit serviceområde</small></div>
<div id="clock">''' + CLOCK + '''<div class="t">ca. 2 timer i bil</div><div class="s">Googles grænse for hele serviceområdet, regnet fra hvor du holder til</div></div>
<div id="dk"><span>+ Hele Danmark</span><span class="st" id="dkS"></span></div>
<div id="virt">''' + OFFICE + '''<div class="t">Lejet postadresse, hvor du ikke arbejder</div><div id="vst">INGEN PROFIL</div><div class="s">Et virtuelt kontor kan ikke få en profil. Google, retningslinjer (oversat)</div></div>
<div id="prof"><div class="av">HB</div><div class="nm">Hansen Byg</div><div class="ct">Tømrer</div><div class="tg">Fiktivt eksempel</div>
<div class="prow" id="addrRow">''' + PINI('#C8321E') + '''<span>Eksempelvej 12, 4000 Roskilde</span><span class="st" id="addrS"></span></div>
<div class="prow" id="areaRow">''' + PINI('#047857') + '''<span>Serviceområde: Roskilde, Greve, Køge + 4 mere</span><span class="pill2">Adresse skjult</span></div>
<div id="susp">KAN SUSPENDERES</div></div>
''' + gcard(1, 'Kunden kommer til dig', 'Adresse') + gcard(2, 'Du kører ud til kunden', 'Serviceområde') + gcard(3, 'Begge dele', 'Begge') + '''
<div class="qcard" id="q1"><p>»Adressen på din profil er offentlig.«</p><small>Google Business Profile Hjælp (oversat)</small></div>
<div class="qcard" id="q2"><p>»Tager du ikke imod kunder på adressen, så fjern adressen fra profilen.«</p><small>Google Business Profile Hjælp (oversat)</small></div>
<div id="sumc"><div class="hd">''' + PINI('#047857').replace('width="20" height="26"', 'width="38" height="48"') + '''Hvor møder du kunden?</div>
<div class="crow" id="sr0" style="top:140px"><div class="n">1</div><div><b>Kunden kommer til dig</b><small>Vis adressen</small></div><div class="ok" id="sk0">''' + CHK(30) + '''</div></div>
<div class="crow" id="sr1" style="top:330px"><div class="n">2</div><div><b>Du kører ud</b><small>Skjul adressen, vælg serviceområde</small></div><div class="ok" id="sk1">''' + CHK(30) + '''</div></div>
<div class="crow" id="sr2" style="top:520px"><div class="n">3</div><div><b>Begge dele</b><small>Begge, hvis der er folk på adressen</small></div><div class="ok" id="sk2">''' + CHK(30) + '''</div></div></div>
<div id="ctaCard"><div class="hd"><div style="width:54px;height:54px;border-radius:50%;border:3px solid #E7E2DA;display:flex;align-items:center;justify-content:center;font:800 30px/1 ID;color:#1D4ED8">G</div>Gratis tjek</div>
<div class="crow" id="cr0" style="top:140px"><div class="n">1</div><div><b>Google-profil</b><small>Adresse, område, kategori</small></div><div class="ok" id="ck0">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr1" style="top:320px"><div class="n">2</div><div><b>Anmeldelser</b><small>Antal, svar og link</small></div><div class="ok" id="ck1">''' + CHK(28) + '''</div></div>
<div class="crow" id="cr2" style="top:500px"><div class="n">3</div><div><b>Hjemmeside</b><small>Sidetitel og mobil</small></div><div class="ok" id="ck2">''' + CHK(28) + '''</div></div></div>
<div class="comment8" id="fComment"><span id="fTxt"></span><span class="caret" id="fCaret" style="height:52px"></span><div class="send" id="fSend"></div></div>
</div>
'''
V1, V2 = VX; H1, H2 = HY
PARK = [V2, 1080]
LOOP = [[V2, H2], [V2, H1], [V1, H1], [V1, H2], [V2, H2]]
CONTENT = '''/* ================= scene content ================= */
label('pub','red','Alle kan se den'); label('home','red','Ingen kunder her'); label('open','green','Skilt og åbent');
label('staffL','green','Folk på adressen'); label('noR','red','Ikke en radius'); label('real','green','Kun hvor du kører');
label('find','green','Hjælper folk med at finde dig'); label('codes','green','Byer og postnumre');
addHeader(W('cta','skriv')-0.1,['red','bubble','Skriv »TJEK« i en kommentar']);
window.DURATION=T.duration+2.2; const END_AT=T.duration-0.5;
const LIT=''' + str(LIT) + ''', PARK=''' + str(PARK) + ''', LOOP=''' + str(LOOP) + ''';
const OUT=[[''' + str(V2) + ''',1080],[''' + str(V2) + ''',''' + str(H1) + '''],[1000,''' + str(H1) + ''']];
const fade=(t,a,b,o=.4)=>eo(seg(t,a,a+o))*(1-eio(seg(t,b-o,b)));
function path(pts,p){const L=[];let tot=0;for(let i=1;i<pts.length;i++){const d=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);L.push(d);tot+=d}
  let r=clamp(p)*tot;for(let i=0;i<L.length;i++){if(r<=L[i]||i===L.length-1){const q=L[i]?Math.min(1,r/L[i]):0,a=pts[i],b=pts[i+1];return{x:lerp(a[0],b[0],q),y:lerp(a[1],b[1],q),dx:b[0]-a[0],dy:b[1]-a[1]}}r-=L[i]}}
function van(x,y,dx,dy){const v=$('van');v.style.left=x+'px';v.style.top=y+'px';let tr='';
  if(Math.abs(dx)>=Math.abs(dy))tr=dx<0?'scaleX(-1)':'';else tr=dy<0?'rotate(-90deg)':'rotate(90deg)';v.style.transform=tr+` translateY(${Math.sin(t_*14)*1.2}px)`}
window.render=function(t){
  t_=t; WIRES=''; TAGS=''; Object.values(LBL).forEach(d=>d.style.opacity=0);
  header(t); caption(t);
  const h=S('hook'),pr=S('problem'),ru=S('rule'),q=S('q'),a1=S('a1'),a2=S('a2'),a3=S('a3'),hw=S('how'),li=S('limit'),ho=S('honest'),vi=S('virt'),ri=S('risk'),ga=S('gain'),sm=S('sum'),c=S('cta');
  /* board */
  const bIn=eo(seg(t,0,.6)), bOut=1-eio(seg(t,sm-.5,sm));
  const dim=1-.55*fade(t,ri-.1,ga+.1,.4);
  $('board').style.opacity=bIn*bOut*dim; $('board').style.transform=`translateY(${(1-bIn)*50}px)`;
  /* service area tiles */
  const sa=W('a2','serviceområde');
  for(let i=0;i<9;i++){const k=LIT.indexOf(i);let l=0;
    if(k>=0){l=eo(seg(t,sa-1.2+k*.22,sa-.9+k*.22));}
    if(t>ri-.2&&t<ga)l*=.35;
    $('tl'+i).style.opacity=l;
    const nmP=k>=0?Math.sin(clamp(seg(t,W('how','postnumre')-.2+k*.08,W('how','postnumre')+.4+k*.08))*Math.PI):0;
    $('tn'+i).style.transform=`scale(${1+.14*nmP})`; $('tn'+i).style.transformOrigin='0 50%'}
  /* house / shop */
  const shopOn=Math.max(fade(t,W('a1','butik')-.2,a2+.4,.4),fade(t,a3+.2,hw+.2,.4));
  $('house').style.opacity=bIn*bOut*dim*(1-shopOn); $('shop').style.opacity=bIn*bOut*dim*shopOn;
  $('shop').style.transform=`scale(${lerp(.8,1,back(clamp(shopOn)))})`;
  $('hours').style.opacity=Math.min(shopOn,fade(t,W('a1','skilt')-.2,hw+.2,.3));
  const stf=fade(t,W('a3','nogen')-.3,hw+.2,.3); $('staff').style.opacity=stf; $('staff').style.transform=`translateY(${Math.sin(t*3)*3}px)`;
  showLabel('open',700,800,W('a1','skilt'),a2-.1,()=>{const r=$('shop').getBoundingClientRect();return{x:r.right-8,y:r.top+30}});
  showLabel('staffL',660,800,W('a3','nogen'),hw-.1,()=>{const r=$('staff').getBoundingClientRect();return{x:r.left+r.width/2,y:r.top}});
  const lk=fade(t,W('gain','skjult')-.3,sm,.35); $('lock').style.opacity=lk*bOut; $('lock').style.transform=`scale(${lerp(.5,1,back(clamp(lk)))})`;
  /* pin: hook drop on house, lifted in rule; green on shop in a1/a3 */
  const pd=seg(t,W('hook','google-profil')-.3,W('hook','google-profil')+.3);
  const pinA=fade(t,W('hook','google-profil')-.3,W('rule','fjernes')+.9,.3);
  const pinB=fade(t,W('a1','adressen')-.4,W('a2','skjul')+.5,.3);
  const pinC=fade(t,W('a3','begge',1)-.4,hw+.2,.3);
  const P=$('pin'); const pv=Math.max(pinA,pinB,pinC);
  const lift=t<q?eio(seg(t,W('rule','fjernes')+.3,W('rule','fjernes')+.9)):(t>W('a2','skjul')&&t<a3?eio(seg(t,W('a2','skjul'),W('a2','skjul')+.5)):0);
  const drop=t<pr?(1-eo(pd))*-260:0;
  P.style.opacity=pv*bOut; P.style.left='485px'; P.style.top=(830+drop-lift*220)+'px';
  P.style.transform=`scale(${1+.08*Math.sin(clamp(seg(t,W('hook','google-profil')+.3,W('hook','google-profil')+.6))*Math.PI)})`;
  $('pinP').setAttribute('fill',t>q?'#047857':'#C8321E');
  $('pinX').style.opacity=t<q?eo(seg(t,W('rule','fjernes')-.2,W('rule','fjernes')+.1)):0;
  const at=fade(t,W('hook','private')-.2,ru-.1,.35); $('atag').style.opacity=at; $('atag').style.transform=`translateY(${(1-at)*20}px)`;
  showLabel('pub',640,1190,W('hook','alle')-.1,pr+.6,()=>{const r=$('atag').getBoundingClientRect();return{x:r.right-60,y:r.bottom}});
  /* strangers walking to the house (hook) and customers to the shop (a1) */
  const ST=[[150,''' + str(H1) + '''],[960,''' + str(H2) + '''],[''' + str(V1) + ''',1400]];
  for(let i=0;i<3;i++){const p1=fade(t,W('hook','alle')-.4+i*.15,pr+1.2,.3), p2=fade(t,W('a1','kommer')-.3+i*.2,W('a1','adressen')+.8,.3);
    const pp=$('pp'+i), on=Math.max(p1,p2); pp.style.opacity=on*bOut;
    const w=p1>0?seg(t,W('hook','alle')-.4+i*.15,pr+.6):seg(t,W('a1','kommer')-.3+i*.2,W('a1','adressen'));
    const tx=[470,560,610][i], ty=[1090,1100,1080][i];
    pp.style.left=lerp(ST[i][0],tx,eio(w))-22+'px'; pp.style.top=lerp(ST[i][1],ty,eio(w))-50+Math.abs(Math.sin(t*9+i))*-6+'px'}
  /* van: parked, drives out in problem ('hjem'), loops in a2, parked after */
  {let v;
   const o=seg(t,W('problem','hjem')-.6,W('problem','hjem')+1.4), lp=seg(t,W('a2','kører')-.2,a3-.2);
   if(t<a2-.2){v=o>0?path(OUT,eio(o)):{x:PARK[0],y:PARK[1],dx:0,dy:-1};
     if(o>=1){const back2=seg(t,ru+.2,q);v=path([OUT[2],OUT[1],[PARK[0],PARK[1]]],eio(back2));}}
   else{v=path(LOOP,eio(lp));if(lp>=1)v={x:LOOP[0][0],y:LOOP[0][1],dx:0,dy:-1};}
   van(v.x,v.y,v.dx,v.dy); $('van').style.opacity=bIn*bOut*dim*(t>ri-.2&&t<ga?.5:1)}
  showLabel('home',120,1240,W('problem','hjem')-.1,ru,()=>{const r=$('house').getBoundingClientRect();return{x:r.left+20,y:r.bottom-10}});
  /* profile strip */
  const pf=Math.max(fade(t,.3,q,.4),fade(t,ri-.3,sm,.4)); $('prof').style.opacity=pf; $('prof').style.transform=`translateY(${(1-pf)*-30}px)`;
  $('addrS').style.transform=`scaleX(${t<q?eio(seg(t,W('rule','fjernes'),W('rule','fjernes')+.5)):0})`;
  const swap=eo(seg(t,ga-.2,ga+.3)); $('addrRow').style.opacity=1-swap; $('areaRow').style.opacity=swap;
  $('addrRow').style.transform=`translateY(${-swap*20}px)`; $('areaRow').style.transform=`translateY(${(1-swap)*20}px)`;
  const su=seg(t,W('risk','suspendere')-.15,W('risk','suspendere')+.25); $('susp').style.opacity=clamp(su*3)*(1-seg(t,ga-.3,ga));
  $('susp').style.transform=`rotate(-8deg) scale(${lerp(1.8,1,eo(su))})`;
  showLabel('find',360,1250,W('gain','finde')-.1,sm-.2,()=>{const r=$('tl5').getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom-30}});
  /* game cards */
  const cardsOn=fade(t,q-.1,ri-.1,.4);
  const AW=[W('a1','adressen'),W('a2','serviceområde'),W('a3','begge',1)];
  for(let n=1;n<=3;n++){const el=$('gc'+n), p=eo(seg(t,W('q','møder')-.3+(n-1)*.18,W('q','møder')+.1+(n-1)*.18));
    const act=(n===1&&t>a1-.3&&t<a2-.3)||(n===2&&t>a2-.3&&t<a3-.3)||(n===3&&t>a3-.3&&t<hw-.3);
    const anyAct=t>a1-.3&&t<hw-.3;
    el.style.opacity=p*(1-eio(seg(t,ri-.5,ri-.1)))*(anyAct&&!act?.5:1);
    el.style.transform=`translateY(${(1-p)*-30}px) rotateY(${(1-p)*80}deg) scale(${act?1.05:1})`;
    el.style.borderColor=act?'#047857':'#E7E2DA'; $('ga'+n).style.opacity=eo(seg(t,AW[n-1]-.2,AW[n-1]+.2))}
  /* quotes */
  const q1=fade(t,W('problem','offentlig')-.4,ru+.1,.4); $('q1').style.opacity=q1; $('q1').style.transform=`translateY(${(1-q1)*30}px)`;
  const q2=fade(t,ru+.2,q,.4); $('q2').style.opacity=q2; $('q2').style.transform=`translateY(${(1-q2)*30}px)`;
  /* how: codes + circle */
  showLabel('codes',600,1250,W('how','byer')-.1,W('how','cirkel')-.2,()=>{const r=$('tn7').getBoundingClientRect();return{x:r.right,y:r.top+r.height/2}});
  const rg=$('ring'), cr=seg(t,W('how','cirkel')-.3,W('how','cirkel')+.6), co=1-eio(seg(t,li-.4,li));
  rg.setAttribute('stroke-dashoffset',0); rg.style.opacity=clamp(cr*3)*co*(t>hw?1:0); rg.setAttribute('r',lerp(120,330,eo(cr)));
  const rx=seg(t,WE('how','cirkel')+.1,WE('how','cirkel')+.4); $('ringX').setAttribute('opacity',clamp(rx*2)*co*(t>hw?1:0));
  showLabel('noR',620,770,WE('how','cirkel')+.1,li-.2,()=>({x:700,y:900}));
  /* limit: counter + clock */
  const cn=fade(t,li-.2,vi,.4); $('cnt').style.opacity=cn; $('cnt').style.transform=`scale(${lerp(.8,1,back(clamp(cn)))})`;
  $('cntN').textContent=(t>W('limit','20')?7:Math.round(7*seg(t,li,W('limit','20'))))+' / 20';
  const ck=fade(t,W('limit','google')-.3,ho+.1,.4); $('clock').style.opacity=ck; $('clock').style.transform=`translateY(${(1-ck)*30}px)`;
  const hp=eio(seg(t,W('limit','to')-.2,WE('limit','timer')+.6)), ang=hp*2*Math.PI*1.999;
  $('hand').setAttribute('transform',`rotate(${hp*720} 50 50)`);
  const ex=50+40*Math.sin(Math.min(ang,6.28)),ey=50-40*Math.cos(Math.min(ang,6.28));
  $('arc').setAttribute('d',hp<=0?'':hp>=.999?'M50 50m-40 0a40 40 0 1080 0a40 40 0 10-80 0':`M50 50L50 10A40 40 0 ${Math.min(ang,6.28)>Math.PI?1:0} 1 ${ex} ${ey}Z`);
  /* honest: whole country chip struck */
  const dk=fade(t,ho-.1,vi,.4); $('dk').style.opacity=dk; $('dk').style.transform=`translateY(${(1-dk)*-40}px) rotate(-2deg)`;
  $('dkS').style.transform=`scaleX(${eio(seg(t,W('honest','faktisk')-.1,W('honest','faktisk')+.4))})`;
  showLabel('real',600,1250,W('honest','faktisk')+.2,vi-.1,()=>{const r=$('tl8').getBoundingClientRect();return{x:r.left+r.width/2,y:r.bottom-30}});
  /* virtual office */
  const vo=fade(t,vi-.1,ri,.4); $('virt').style.opacity=vo; $('virt').style.transform=`translateY(${(1-vo)*40}px)`;
  const vs=seg(t,W('virt','virtuelt')-.1,W('virt','virtuelt')+.25); $('vst').style.opacity=clamp(vs*3); $('vst').style.transform=`rotate(-8deg) scale(${lerp(1.8,1,eo(vs))})`;
  /* sum */
  const so2=fade(t,sm-.1,c-.05,.4); $('sumc').style.opacity=so2; $('sumc').style.transform=`translateY(${(1-so2)*40}px)`;
  const SW=[W('sum','kommer'),W('sum','kører'),WE('sum','serviceområde')+.3];
  [0,1,2].forEach(i=>{const el=$('sr'+i),p=eo(seg(t,SW[i]-.25,SW[i]+.1));el.style.opacity=p*so2;el.style.transform=`translateY(${(1-p)*24}px)`;pop($('sk'+i),SW[i]+.5);$('sk'+i).style.opacity=+$('sk'+i).style.opacity*so2});
  /* cta */
  const cc=eo(seg(t,c-.2,c+.3)); $('ctaCard').style.opacity=cc; $('ctaCard').style.transform=`translateY(${(1-cc)*40}px)`;
  [0,1,2].forEach(i=>{const el=$('cr'+i),p=eo(seg(t,c+.3+i*.25,c+.65+i*.25));el.style.opacity=p;el.style.transform=`translateY(${(1-p)*24}px)`;pop($('ck'+i),W('cta','tre')+i*.25)});
  const ks=W('cta','skriv'),tj=WE('cta','tjek');
  const cm=$('fComment'),cp3=eo(seg(t,ks-.3,ks)); cm.style.opacity=cp3; cm.style.transform=`translateY(${(1-cp3)*30}px)`;
  $('fTxt').textContent=typed('TJEK',seg(t,ks+.1,tj)); $('fCaret').style.opacity=t<tj+.3&&Math.floor(t*3)%2===0?1:0;
  const sent2=t>tj+.35; $('fSend').style.background=sent2?'var(--green)':'var(--red)'; $('fSend').innerHTML=sent2?ICON.V:ICON.arrow;
''' + tail
html = head.replace('/* caption */', CSS + '/* caption */').replace('<body>\n', '<body>\n' + BODY) + engine + CONTENT
open('video/scenes/adresse-serviceomraade.html', 'w').write(html)
print('ok', len(html))
