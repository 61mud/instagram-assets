# Videomaskinen – arbejdsgang for de planlagte kørsler

Copenhagen Web Studio laver hjemmesider, SEO, lokal SEO/Google-profil og AI-receptionist til små danske virksomheder.
Videoerne er korte forklaringsvideoer (9:16, 60–100 sek.) på dansk med AI-stemme. Formålet er reel værdi for seeren, så de husker os og skriver TJEK.

Alt arbejde foregår på grenen `video-maskine`. Færdige mp4-filer ligger på grenen `posts` under `videos/explainer/`.

## Ejerens faste regler (brud = videoen er ikke god nok)
1. **Eget univers og egen struktur for hver video.** Kun brandingen går igen. Sammenlign med de seneste tre videoer i `queue.json` – ligner den en af dem, er den afvist.
2. **Reel værdi.** Konkrete råd, forkert/rigtigt med eksempler, og hvad det betyder at gøre det eller lade være (også på sigt). Ingen fyld.
3. **Ingen opfundne fakta eller tal.** Find en kilde for alle påstande. Amerikanske tal skal siges som amerikanske. Eksempeltal skal kaldes eksempler. Hansen Byg er fiktiv og skal præsenteres som eksempel.
4. **Stemme:** kun `eleven_v3`. Hele, rolige sætninger. Undgå ord, stemmen udtaler forkert: "halvtreds", "tagrenovering", engelske fagudtryk (skriv dem om eller brug [VIST|udtalt]).
5. **Afslutning (CTA):** "Skriv TJEK i kommentarfeltet, så kigger vi gratis på din hjemmeside/Google-profil og sender dig tre konkrete forbedringer." Aldrig "gem videoen", "tag telefonen frem" eller "UDKAST".
6. **Brand:** "Copenhagen Web Studio" i Playfair øverst, @copenhagenwebstudio nederst, grøn fremdriftslinje, mørkegrønt slutkort. Farver #064E3B, #047857, creme.
7. **Kvalitet frem for mængde.** Én rigtig god video er bedre end to middelmådige.

## Den daglige kørsel: én video
1. `git fetch && git checkout video-maskine && git pull`. Læs denne fil, `video/ideas.md`, `video/queue.json` og projektdokumentet `claude/video-maskine.md`.
2. **Idé:** tag øverste idé med status `ny` i `ideas.md`. Skriv en kort pitch (hook, hvad seeren lærer, univers, struktur scene for scene).
3. **Test idéen kritisk:** Giver den reel værdi? Er fakta til at bevise (søg på nettet, find kilder)? Er universet forskelligt fra de seneste tre? Ville en travl håndværker se den færdig? Hvis nej: sæt status `afvist` med grund og tag den næste. Genovervej pitchen én gang og gør den skarpere, før du bygger.
4. **Manuskript:** `video/scripts/<navn>.json` (se et eksisterende, fx `5-tjek.json`). `*ord*` = fremhævet, `[VIST|udtalt]` = vis én ting, sig en anden.
5. **Scene:** skriv `video/tools/build_<navn>.py` (studér `build_tjek.py`, `build_ads.py`, `build_myte.py`). Den bruger motoren fra `common.parts()` og skriver `video/scenes/<navn>.html`. Kør den fra repo-roden.
6. **Lokalt tjek uden credits:** `python video/prepare.py video/scripts/<navn>.json build/<navn> --fake` og `python video/render.py build/<navn> build/<navn>.mp4 --stills 2,8,15,...`. Se stillbillederne med Read. Ret overlap, tekst uden for skærm, tomme felter, for lille tekst.
7. **Rigtig stemme:** commit og push manuskript + scene + builder. GitHub-workflowen `explainer.yml` laver stemmen og videoen og lægger `<navn>.mp4` og `<navn>.timing.json` på `posts`. Følg kørslen med `gh api repos/61mud/instagram-assets/actions/runs?branch=video-maskine&per_page=1`.
8. **Se videoen igen med kritiske øjne:** hent mp4 fra `posts`, træk billeder ud hvert 3. sekund med ffmpeg og se dem. Tjek timing.json for ord, der kan være udtalt forkert. Ret fejl i scenen og render lokalt med den rigtige lyd (hent timing.json, `ffmpeg -i video.mp4 -ac 1 -ar 24000 build/<navn>/voice.wav`, render, læg mp4 på `posts` via `git worktree`). Kræver selve teksten ændring, push manuskriptet igen (koster credits – kun når det er nødvendigt).
9. **Spørg dig selv:** Er den god content til kanalen, på niveau med `5-tjek` og `ads-eller-seo`? Hvis nej og den ikke kan reddes: sæt `afvist` i `queue.json` med grund.
10. **Læg den i køen:** tilføj et element i `video/queue.json` med status `klar` (felter: navn, titel, mp4-url, caption til Instagram/Facebook/LinkedIn, youtube_titel, tiktok_titel, hashtags, lavet-dato, noter om kilder). Sæt idéen til `lavet` i `ideas.md`. Commit og push.
11. **Ingen besked til ejeren** når alt går godt. Send kun en notifikation, hvis kørslen fejler (fx ElevenLabs-credits slut, workflow fejler, push afvist).

Hvis der er færre end 7 idéer med status `ny`: lav 15 nye idéer inden for emnerne, vær kritisk over for hver, og tilføj dem, du selv godkender, med status `forslag`. De bygges først, når ejeren har sagt ja i den ugentlige gennemgang.

## Den ugentlige gennemgang
Send én samlet notifikation med alle videoer med status `klar` (titel + link til mp4) og eventuelle idéer med status `forslag`. Ejeren svarer i sessionen, fx "alle ok", "drop 2" eller med rettelser.
Når ejeren har svaret: ret det, der skal rettes, og planlæg de godkendte videoer:
- **TikTok + YouTube Shorts** via Metricool (brand-id 9198411), én om dagen kl. 19.00 (Europe/Copenhagen). YouTube: type `short`, category `EDUCATION`, madeForKids false. Gratisplanen tillader 20 opslag om måneden – tæl med getScheduledPosts og stop ved grænsen.
- **Instagram (reel) + Facebook** via Buffer, ca. tre om ugen kl. 19.30. Højst 10 planlagte pr. kanal. Videoer over 90 sek. går til Facebook som type post.
- **LinkedIn** via Buffer, højst én video om ugen.
- Billed-chatten lægger karruseller og billeder i Buffer på morgenpladserne og må højst bruge 6 af 10 pladser pr. kanal. Videoer har førsteprioritet. Er køen alligevel fuld, så sig det til ejeren i stedet for at slette andres opslag.
- **Pinterest** først når ejeren har oplyst en board.
Sæt status `planlagt` i `queue.json` med datoer. Planlæg aldrig noget, ejeren ikke har godkendt.
