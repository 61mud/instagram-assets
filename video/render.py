"""Render a scene with its timing to MP4 (and mux the voice if present).

usage: python3 video/render.py BUILD_DIR OUT.mp4 [--stills 1.5,9,20]
BUILD_DIR holds timing.json (+ voice.mp3) from prepare.py; the scene is video/scenes/<timing.scene>.html
"""
import json, os, pathlib, subprocess, sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
build, out = pathlib.Path(sys.argv[1]), sys.argv[2]
timing = json.load(open(build / "timing.json", encoding="utf-8"))
scene = ROOT / "scenes" / f"{timing['scene']}.html"
stills = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")] if "--stills" in sys.argv else None
FPS = 30

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    pg.add_init_script(f"window.TIMING={json.dumps(timing, ensure_ascii=False)};")
    errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(scene.as_uri())
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(400)
    if errors:
        sys.exit("Scene error: " + "; ".join(errors))
    if stills:
        for t in stills:
            pg.evaluate(f"render({t})")
            pg.screenshot(path=f"{out}_{t:06.2f}.png")
        sys.exit(0)
    n = int(pg.evaluate("window.DURATION || TIMING.duration") * FPS)
    silent = out + ".silent.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", silent],
                          stdin=subprocess.PIPE)
    for i in range(n):
        pg.evaluate(f"render({i / FPS})")
        ff.stdin.write(pg.screenshot(type="png"))
    ff.stdin.close(); ff.wait()
    b.close()
    if errors:
        sys.exit("Scene error: " + "; ".join(errors))

voice = build / "voice.wav"
if voice.exists():
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", silent, "-i", str(voice), "-filter_complex",
                    "[1:a]apad[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "160k", "-shortest", "-movflags", "+faststart", out], check=True)
    os.remove(silent)
else:
    os.replace(silent, out)
print("→", out)
