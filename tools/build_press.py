#!/usr/bin/env python3
"""Builds the press kit pages: press/index.html (EN) and pl/press/index.html (PL).
Run from the repo root: python3 tools/build_press.py"""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://crashwoodgame.com"
STORE = "https://play.google.com/store/apps/details?id=com.crashwood.game"

T = {
 "en": dict(path="press", other="/pl/press/", other_lbl="PL", home="/", locale="en_US",
  title="Press kit – Crashwood", h1="Press kit",
  desc="Facts, description, screenshots, logos, trailer and contact for Crashwood: Survive the Night, a survival base-defense game for Android.",
  lead="Everything you need to write about Crashwood: facts, description, screenshots, logos and the trailer. All images may be used in articles and videos about the game.",
  facts="Factsheet", fact_rows=[
   ("Title", "Crashwood: Survive the Night"), ("Developer", "Kamil Pęcherski with his son Maks (7), Poland"),
   ("Platforms", "Android 7.0+ phones and tablets, Google TV / Android TV"), ("Release", "Coming soon to Google Play (closed beta completed in December 2026)"),
   ("Price", "Free to play, optional rewarded ads, no pay-to-win"), ("Engine", "Godot 4"),
   ("Languages", "English, Polish, German, Spanish, Brazilian Portuguese, Ukrainian"),
   ("Modes", "Expeditions, Endless, Hardcore, New Game+, 2-player Wi-Fi co-op; plays fully offline"),
   ("Website", '<a href="/">crashwoodgame.com</a>'), ("Google Play", f'<a href="{STORE}">com.crashwood.game</a>'),
   ("Press contact", '<a href="mailto:contact@crashwoodgame.com">contact@crashwoodgame.com</a>'),
   ("Social", '<a href="https://www.tiktok.com/@crashwoodgame">TikTok</a> &middot; <a href="https://www.youtube.com/@crashwoodgame">YouTube</a> &middot; <a href="https://www.facebook.com/profile.php?id=61597299127589">Facebook</a>')],
  about="Description", about_p=[
   "Your plane went down over a dark forest. Crashwood is a survival base-defense game: pitch your tent, find the other survivors and hold your camp against 100 waves of the undead.",
   "Between waves you have a few minutes to roam a randomly generated forest: chop trees, hunt, fish, open supply crates from the wreck and explore caves. Then night falls, the horde comes, and everything you built has to hold."],
  feat="Key features", feats=[
   "100 waves with runners, tanks, spitters, exploders, armored zombies, crows and a boss every 10 waves",
   "A tent that grows into a base with a workbench, kitchen and armory, plus barricades, moats, palisades, towers and turrets",
   "9 weapons from an axe to a flamethrower, each with upgrades",
   "A full day and night cycle every six waves, with truly dark nights, fog, rain and lightning storms",
   "Random maps with rivers, lakes and multi-room caves with story notes and hidden bosses",
   "8 survivors with their own quests, jobs in camp and unique gear",
   "Touch, gamepad, keyboard and mouse, TV remote; 25 achievements and leaderboards in Google Play Games, cloud saves"],
  dev="About the developer", dev_p=[
   "Crashwood is made by Kamil Pęcherski, a solo developer from Poland, together with his 7-year-old son Maks. Maks comes up with ideas, monsters and story, and tests every new version; Kamil builds the game in the open-source Godot engine.",
   "The game started in September 2026 as a project at home and grew with feedback from early testers in the closed beta."],
  video="Trailer", video_dl="Download the trailer (MP4, 1080p)",
  shots="Screenshots", shots_note="Click a screenshot for the full 1280×720 image. Full-size 1920×1080 PNGs (version 0.73, December 2026) are in the ZIP below.",
  caps=["The horde at night", "The Butcher boss", "Weapons and upgrades", "Survivors", "Inside the tent", "Night", "Storm", "A new forest every run"],
  art="Logo and art", dl="Download everything (ZIP: logo, icon, feature graphic, key art, screenshots EN and PL)",
  enemies="Enemies", back="Back to the game", ver_note="Last updated December 2026."),
 "pl": dict(path="pl/press", other="/press/", other_lbl="EN", home="/?lang=pl", locale="pl_PL",
  title="Dla prasy – Crashwood", h1="Materiały dla prasy",
  desc="Fakty, opis, zrzuty ekranu, logo, zwiastun i kontakt do gry Crashwood: Przetrwaj noc, survivalu z obroną obozu na Androida.",
  lead="Wszystko, czego potrzeba, żeby napisać o Crashwood: fakty, opis, zrzuty ekranu, logo i zwiastun. Wszystkie obrazy można używać w artykułach i filmach o grze.",
  facts="Najważniejsze fakty", fact_rows=[
   ("Tytuł", "Crashwood: Survive the Night"), ("Twórcy", "Kamil Pęcherski z synem Maksem (7 lat), Polska"),
   ("Platformy", "Android 7.0+ (telefony i tablety), Google TV / Android TV"), ("Premiera", "wkrótce w Google Play (zamknięte testy zakończone w grudniu 2026)"),
   ("Cena", "za darmo, opcjonalne reklamy za nagrodę, bez płacenia za przewagę"), ("Silnik", "Godot 4"),
   ("Języki", "polski, angielski, niemiecki, hiszpański, portugalski (Brazylia), ukraiński"),
   ("Tryby", "wyprawy, tryb bez końca, Hardcore, Nowa Gra+, kooperacja dla 2 graczy przez Wi-Fi; działa w pełni offline"),
   ("Strona", '<a href="/?lang=pl">crashwoodgame.com</a>'), ("Google Play", f'<a href="{STORE}">com.crashwood.game</a>'),
   ("Kontakt dla prasy", '<a href="mailto:contact@crashwoodgame.com">contact@crashwoodgame.com</a>'),
   ("Media społecznościowe", '<a href="https://www.tiktok.com/@crashwoodgame">TikTok</a> &middot; <a href="https://www.youtube.com/@crashwoodgame">YouTube</a> &middot; <a href="https://www.facebook.com/profile.php?id=61597299127589">Facebook</a>')],
  about="Opis", about_p=[
   "Twój samolot spadł nad ciemnym lasem. Crashwood to survival z obroną obozu: rozbij namiot, odnajdź innych rozbitków i obroń obóz przed 100 falami nieumarłych.",
   "Między falami masz kilka minut na wyprawę do losowo generowanego lasu: ścinasz drzewa, polujesz, łowisz ryby, otwierasz skrzynie z wraku i zwiedzasz jaskinie. Potem zapada noc, nadchodzi horda i wszystko, co zbudowałeś, musi wytrzymać."],
  feat="Najważniejsze cechy", feats=[
   "100 fal: biegacze, czołgi, plujący, wybuchający, opancerzeni, wrony i boss co 10 fal",
   "Namiot, który rośnie w bazę z warsztatem, kuchnią i zbrojownią, do tego barykady, fosy, palisady, wieże i działka",
   "9 broni od siekiery po miotacz ognia, każda z ulepszeniami",
   "Pełna doba co sześć fal: naprawdę ciemne noce, mgła, deszcz i burze z piorunami",
   "Losowe mapy z rzekami, jeziorami i wielokomorowymi jaskiniami z notatkami fabularnymi i ukrytymi bossami",
   "8 rozbitków z własnymi zadaniami, pracą w obozie i unikalnym sprzętem",
   "Ekran dotykowy, pad, klawiatura i mysz, pilot do TV; 25 osiągnięć i rankingi w Google Play Games, zapis w chmurze"],
  dev="O twórcy", dev_p=[
   "Crashwood tworzy Kamil Pęcherski, niezależny twórca z Polski, razem z 7-letnim synem Maksem. Maks wymyśla pomysły, potwory i fabułę oraz testuje każdą nową wersję, a Kamil buduje grę w otwartym silniku Godot.",
   "Gra powstaje od września 2026 jako domowy projekt i rośnie dzięki uwagom testerów z zamkniętej bety."],
  video="Zwiastun", video_dl="Pobierz zwiastun (MP4, 1080p)",
  shots="Zrzuty ekranu", shots_note="Kliknij zrzut, żeby otworzyć obraz 1280×720. Pełne pliki PNG 1920×1080 (wersja 0.73, grudzień 2026) są w paczce ZIP poniżej.",
  caps=["Horda nocą", "Boss Rzeźnik", "Bronie i ulepszenia", "Rozbitkowie", "Wnętrze namiotu", "Noc", "Burza", "Nowy las w każdej grze"],
  art="Logo i grafiki", dl="Pobierz wszystko (ZIP: logo, ikona, grafika promocyjna, key art, zrzuty EN i PL)",
  enemies="Przeciwnicy", back="Wróć do gry", ver_note="Ostatnia aktualizacja: grudzień 2026."),
}
SHOTS = ["01_horda", "02_boss", "03_bronie", "04_rozbitkowie", "05_namiot", "06_noc", "07_burza", "08_mapa"]
CSS = open(ROOT / "news/winter-update/index.html", encoding="utf-8").read().split("<style>")[1].split("</style>")[0]
CSS += """
.facts{width:100%;border-collapse:collapse;margin:8px 0 10px;font-size:.97rem}
.facts th,.facts td{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--line)}
.facts th{color:var(--muted);font-weight:600;width:34%}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin-top:12px}
.grid figure{margin:0}.grid figcaption{margin-top:4px}
.art{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin:12px 0}
.art img{background:var(--bg2);border:1px solid var(--line);border-radius:12px;padding:10px}
video{width:100%;border-radius:12px;border:1px solid var(--line);background:#000}
@media (max-width:640px){.grid{grid-template-columns:1fr}}
"""

def page(lang):
    t = T[lang]
    url = f"{SITE}/{t['path']}/"
    rows = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in t["fact_rows"])
    shots = "".join(
        f'<figure><a href="/img/{lang}/{s}_v2.webp"><img src="/img/{lang}/{s}_v2.webp" width="1280" height="720" alt="{c}" loading="lazy" decoding="async"></a><figcaption>{c}</figcaption></figure>'
        for s, c in zip(SHOTS, t["caps"]))
    p = lambda xs: "".join(f"<p>{x}</p>" for x in xs)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}/press/">
<link rel="alternate" hreflang="pl" href="{SITE}/pl/press/">
<link rel="alternate" hreflang="x-default" href="{SITE}/press/">
<meta property="og:type" content="website">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Crashwood">
<meta property="og:locale" content="{t['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#120f0b">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/rubik-a.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="in">
<a class="logo" href="{t['home']}"><img src="/img/logo_300.webp" alt="Crashwood" width="174" height="26"></a>
<nav><a href="{t['home']}">{t['back']}</a><a class="lang" href="{t['other']}" hreflang="{'pl' if lang=='en' else 'en'}">{t['other_lbl']}</a></nav>
</div></header>
<main><article>
<h1>{t['h1']}</h1>
<p class="lead">{t['lead']}</p>
<div class="hero"><img src="/img/noc_horda_v2.webp" width="1600" height="781" alt="Crashwood" fetchpriority="high" decoding="async"></div>
<h2>{t['facts']}</h2>
<table class="facts">{rows}</table>
<h2>{t['about']}</h2>
{p(t['about_p'])}
<h2>{t['feat']}</h2>
<ul>{''.join(f'<li>{f}</li>' for f in t['feats'])}</ul>
<h2>{t['video']}</h2>
<video controls preload="none" poster="/img/zwiastun.jpg" src="/zwiastun.mp4"></video>
<p><a href="/zwiastun.mp4" download>{t['video_dl']}</a></p>
<h2>{t['shots']}</h2>
<p>{t['shots_note']}</p>
<div class="grid">{shots}</div>
<h2>{t['art']}</h2>
<div class="art"><img src="/img/logo_400.webp" width="400" height="60" alt="Crashwood logo" loading="lazy"><img src="/img/ikona.png" width="128" height="128" alt="Crashwood icon" loading="lazy"></div>
<p><a class="btn" href="/crashwood-presskit-2026-12.zip" download>{t['dl']}</a></p>
<h2>{t['dev']}</h2>
{p(t['dev_p'])}
<p>{t['ver_note']}</p>
</article></main>
<footer>&copy; 2026 Crashwood &middot; <a href="mailto:contact@crashwoodgame.com">contact@crashwoodgame.com</a> &middot; <a href="/privacy/index.html">Privacy</a></footer>
</body>
</html>
"""

for lang in T:
    out = ROOT / T[lang]["path"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(lang), encoding="utf-8")
    print("wrote", out)
