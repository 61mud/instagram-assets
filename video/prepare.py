"""Turn a video script into voice audio + word timing.

usage:
  python3 video/prepare.py video/scripts/<name>.json OUTDIR            # real voice (needs ELEVENLABS_API_KEY)
  python3 video/prepare.py video/scripts/<name>.json OUTDIR --fake     # estimated timing, no audio (local preview)

Writes OUTDIR/timing.json (and OUTDIR/voice.wav for real voice). Each segment is voiced on its own, joined with its pause_after.
Script syntax in "text": *word* = emphasised in captions; [SHOWN|spoken] = shown one way, read another.
"""
import base64, json, os, re, sys, urllib.request, urllib.error

API = "https://api.elevenlabs.io/v1"
MODEL = os.environ.get("ELEVENLABS_MODEL", "eleven_multilingual_v2")


def tokenize(script):
    """-> tokens {display, emph, seg, start_char, end_char (within its segment)}, spoken text per segment."""
    tokens, seg_texts = [], []
    for si, seg in enumerate(script["segments"]):
        parts, pos = [], 0
        for raw in re.findall(r"\[[^\]]+\]\S*|\S+", seg["text"]):
            m = re.match(r"\[([^|\]]+)\|([^\]]+)\](\S*)", raw)
            if m:
                shown, spoken = m.group(1) + m.group(3), m.group(2) + m.group(3)
            else:
                shown, spoken = raw, raw.replace("*", "")
            spoken = spoken.replace("»", "").replace("«", "")
            emph = "*" in shown
            display = shown.replace("*", "")
            if parts:
                pos += 1
            start = pos
            parts.append(spoken)
            pos += len(spoken)
            if not re.search(r"\w", display) and tokens and tokens[-1]["seg"] == si:
                tokens[-1]["display"] += " " + display
                tokens[-1]["end_char"] = pos - 1
                continue
            tokens.append({"display": display, "emph": emph, "seg": si, "start_char": start, "end_char": pos - 1})
        seg_texts.append(" ".join(parts))
    return tokens, seg_texts


def fake_timing(tokens, texts, script):
    t, prev_seg = 0.4, 0
    for tok in tokens:
        if tok["seg"] != prev_seg:
            t += 0.45 + script["segments"][prev_seg].get("pause_after", 0)
            prev_seg = tok["seg"]
        n = tok["end_char"] - tok["start_char"] + 1
        tok["s"] = round(t, 3)
        t += 0.12 + 0.058 * n
        tok["e"] = round(t, 3)
        if re.search(r"[.?!…]$", tok["display"]):
            t += 0.38
        elif tok["display"].endswith(","):
            t += 0.16
    return t + 0.3


def api(path, body=None):
    key = os.environ["ELEVENLABS_API_KEY"]
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body else None,
                                 headers={"xi-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs {path} failed: HTTP {e.code} {e.read()[:400]!r}")


def pick_voice():
    if os.environ.get("ELEVENLABS_VOICE_ID"):
        return os.environ["ELEVENLABS_VOICE_ID"], "(fra ELEVENLABS_VOICE_ID)"
    voices = api("/voices")["voices"]
    mine = [v for v in voices if v.get("category") != "premade"]
    print("Stemmer på kontoen:", [(v["name"], v.get("category")) for v in voices])
    if not mine:
        sys.exit("Fandt ingen stemme under 'My voices' (kun standardstemmer).")
    want = os.environ.get("ELEVENLABS_VOICE_NAME", "").lower()
    v = next((v for v in mine if want and want in v["name"].lower()), mine[0])
    return v["voice_id"], v["name"]


def tts(vid, text, prev, nxt):
    body = {"text": text, "model_id": MODEL}
    if MODEL.startswith("eleven_v3"):
        body.update(language_code="da", voice_settings={"stability": 0.5})
    else:
        body.update(previous_text=prev or None, next_text=nxt or None,
                    voice_settings={"stability": 0.55, "similarity_boost": 0.8, "style": 0.1,
                                    "use_speaker_boost": True, "speed": float(os.environ.get("VOICE_SPEED", "0.92"))})
        if MODEL.endswith("v2_5"):
            body["language_code"] = "da"
    return api(f"/text-to-speech/{vid}/with-timestamps?output_format=pcm_24000", body)


def real_timing(tokens, texts, script, outdir):
    import wave
    vid, name = pick_voice()
    print("Bruger stemme:", name, "model:", MODEL)
    rate, lead = 24000, 0.35
    pcm, offset = bytearray(b"\0\0" * int(rate * lead)), lead
    for si, text in enumerate(texts):
        res = tts(vid, text, texts[si - 1] if si else "", texts[si + 1] if si + 1 < len(texts) else "")
        audio = base64.b64decode(res["audio_base64"])
        al = res["alignment"]
        starts, ends = al["character_start_times_seconds"], al["character_end_times_seconds"]
        scale = len(starts) / max(1, len(text))
        for tok in (t for t in tokens if t["seg"] == si):
            a = min(len(starts) - 1, int(tok["start_char"] * scale))
            b = min(len(ends) - 1, int(tok["end_char"] * scale))
            tok["s"], tok["e"] = round(offset + starts[a], 3), round(offset + ends[b], 3)
        dur = len(audio) / 2 / rate
        pcm += audio
        offset += dur
        pause = script["segments"][si].get("pause_after", 0)
        pcm += b"\0\0" * int(rate * pause)
        offset += pause
        print(f"  {script['segments'][si]['key']}: {dur:.1f}s")
    wav = os.path.join(outdir, "voice.wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(bytes(pcm))
    return offset + 0.2, name


def main():
    script = json.load(open(sys.argv[1], encoding="utf-8"))
    outdir = sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    tokens, texts = tokenize(script)
    voice = None
    if "--fake" in sys.argv:
        speech_end = fake_timing(tokens, texts, script)
    else:
        speech_end, voice = real_timing(tokens, texts, script, outdir)
    segs = []
    for si, seg in enumerate(script["segments"]):
        ws = [t for t in tokens if t["seg"] == si]
        segs.append({"key": seg["key"], "header": seg["header"], "s": ws[0]["s"], "e": ws[-1]["e"]})
    for i in range(len(segs) - 1):  # each segment lasts until the next one starts
        segs[i]["e"] = segs[i + 1]["s"]
    segs[-1]["e"] = speech_end
    timing = {"title": script["title"], "scene": script["scene"], "voice": voice, "model": MODEL,
              "duration": round(speech_end + 1.6, 2), "segments": segs,
              "words": [{"d": t["display"], "s": t["s"], "e": t["e"], "seg": segs[t["seg"]]["key"], "emph": t["emph"]} for t in tokens]}
    json.dump(timing, open(os.path.join(outdir, "timing.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(tokens)} ord, {timing['duration']} sek. → {outdir}")


if __name__ == "__main__":
    main()
