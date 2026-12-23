"""Extract the shared head (brand, header, end card CSS) and engine (captions, headers, labels) from video 1."""
def parts():
    v1 = open('video/scenes/google-5-fejl.html').read()
    head = v1[:v1.index('<div id="panel" class="abs">')]
    engine = v1[v1.index('<svg id="wires"></svg>'):v1.index('/* ================= scene content ================= */')]
    tail = v1[v1.index("  $('wires').innerHTML=WIRES;"):]
    return head, engine, tail
