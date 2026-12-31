#!/usr/bin/env python3
"""Builds the news pages of crashwoodgame.com from src/news/*.txt.

Each post file:
    slug: some-slug
    date: YYYY-MM-DD
    image: img/news/name        (expects name_640.webp and name_1200.webp)
    version: 0.58               (optional)
    ---en
    title: ...
    summary: ...
    <body: paragraphs, "## heading", "- list", "![alt](img/news/name)", **bold**, [link](url)>
    ---pl
    title: ...
    summary: ...
    <body>

Run from the repo root:  python3 tools/build_news.py
It writes news/, pl/aktualnosci/, feed.xml, pl/feed.xml, sitemap.xml and the
news block on index.html (between <!-- NEWS:START --> and <!-- NEWS:END -->).
"""
import datetime as dt
import html
import pathlib
import re
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://crashwoodgame.com"
STORE = "https://play.google.com/store/apps/details?id=com.crashwood.game"
LANGS = {
    "en": {"dir": "news", "name": "News", "all": "All news", "home": "/", "join": STORE,
           "join_txt": "Get it on Google Play", "read": "Read more", "other": "pl", "other_lbl": "PL",
           "list_title": "Crashwood news", "list_desc": "News, devlogs and update notes from Crashwood, a survival game about holding a forest camp against waves of zombies.",
           "kicker": "News", "h2": "From the <em>camp</em>", "lead": "Devlogs and bigger updates, in more detail than the patch notes.",
           "back": "Back to the game", "ver": "Version", "locale": "en_US"},
    "pl": {"dir": "pl/aktualnosci", "name": "Aktualności", "all": "Wszystkie aktualności", "home": "/?lang=pl", "join": STORE,
           "join_txt": "Pobierz z Google Play", "read": "Czytaj dalej", "other": "en", "other_lbl": "EN",
           "list_title": "Aktualności Crashwood", "list_desc": "Aktualności, dzienniki twórcy i opisy aktualizacji gry Crashwood, survivalu o obronie obozu w lesie przed falami zombie.",
           "kicker": "Aktualności", "h2": "Wieści z <em>obozu</em>", "lead": "Dzienniki twórcy i większe aktualizacje, opisane dokładniej niż w dzienniku zmian.",
           "back": "Wróć do gry", "ver": "Wersja", "locale": "pl_PL"},
}
MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    "pl": ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca", "lipca", "sierpnia", "września", "października", "listopada", "grudnia"],
}


def fmt_date(d, lang):
    m = MONTHS[lang][d.month - 1]
    return f"{m} {d.day}, {d.year}" if lang == "en" else f"{d.day} {m} {d.year}"


def parse(path):
    text = path.read_text(encoding="utf-8")
    head, *parts = re.split(r"^---(en|pl)\s*$", text, flags=re.M)
    meta = dict(l.split(":", 1) for l in head.strip().splitlines() if ":" in l)
    meta = {k.strip(): v.strip() for k, v in meta.items()}
    post = {"slug": meta["slug"], "date": dt.date.fromisoformat(meta["date"]),
            "image": meta.get("image"), "version": meta.get("version")}
    for lang, body in zip(parts[0::2], parts[1::2]):
        lines = body.strip("\n").splitlines()
        fields = {}
        while lines and re.match(r"^(title|summary):", lines[0]):
            k, v = lines.pop(0).split(":", 1)
            fields[k] = v.strip()
        post[lang] = {"title": fields["title"], "summary": fields["summary"], "body": "\n".join(lines).strip()}
    return post


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)
    return t


def picture(base, alt, sizes, eager=False):
    b = "/" + base.lstrip("/")
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="{b}_1200.webp" srcset="{b}_640.webp 640w, {b}_1200.webp 1200w" sizes="{sizes}" '
            f'width="1200" height="{img_h(base)}" alt="{html.escape(alt)}" {load} decoding="async">')


def img_h(base):
    try:
        from PIL import Image
        return Image.open(ROOT / f"{base.lstrip('/')}_1200.webp").size[1]
    except Exception:
        return 554


def body_html(md):
    out = []
    for block in re.split(r"\n\s*\n", md.strip()):
        block = block.strip()
        if block.startswith("## "):
            out.append(f"<h2>{inline(block[3:])}</h2>")
        elif m := re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", block):
            out.append(f'<figure>{picture(m.group(2), m.group(1), "(max-width:760px) 100vw, 728px")}'
                       f"<figcaption>{inline(m.group(1))}</figcaption></figure>")
        elif all(l.startswith("- ") for l in block.splitlines()):
            out.append("<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in block.splitlines()) + "</ul>")
        else:
            out.append(f"<p>{inline(' '.join(block.splitlines()))}</p>")
    return "\n".join(out)


CSS = """@font-face{font-family:Rubik;font-style:normal;font-weight:400 800;font-display:swap;src:url(/fonts/rubik-a.woff2) format("woff2");unicode-range:U+0020-007E,U+00A0-00FF,U+2013-2014,U+2018-201E,U+2026,U+2022,U+2192}
@font-face{font-family:Rubik;font-style:normal;font-weight:400 800;font-display:swap;src:url(/fonts/rubik-pl.woff2) format("woff2");unicode-range:U+0104-0107,U+0118-0119,U+0141-0144,U+015A-015B,U+0179-017C}
:root{--bg:#15110c;--bg2:#1c1710;--line:#3b2f20;--fg:#f4ecdc;--muted:#bcae94;--acc:#f6a33a;--acc2:#ffcf6b}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:18px/1.65 Rubik,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--acc2)}
img{max-width:100%;height:auto;display:block}
.top{position:sticky;top:0;z-index:5;background:rgba(14,12,9,.94);border-bottom:1px solid var(--line)}
.top .in{max-width:1000px;margin:0 auto;padding:0 16px;height:58px;display:flex;align-items:center;gap:14px}
.top .logo img{height:24px;width:auto}
.top nav{margin-left:auto;display:flex;gap:6px;align-items:center}
.top nav a{color:var(--fg);text-decoration:none;font-weight:500;font-size:.92rem;padding:6px 10px;border-radius:8px}
.top nav a:hover{background:rgba(255,255,255,.07)}
.top nav .lang{border:1px solid var(--line);font-weight:700}
main{max-width:760px;margin:0 auto;padding:28px 16px 40px}
.meta{display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center;color:var(--muted);font-size:.9rem}
.badge{font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;background:var(--acc);color:#1d1206;border-radius:6px;padding:2px 8px}
h1{font-size:clamp(1.8rem,5vw,2.6rem);line-height:1.15;margin:.3em 0 .4em;font-weight:800}
.lead{font-size:1.12rem;color:#e3d6bd;margin:0 0 22px}
.hero{border-radius:14px;overflow:hidden;border:1px solid var(--line);margin:0 0 26px;background:var(--bg2)}
article h2{font-size:1.4rem;line-height:1.25;margin:1.8em 0 .5em;color:var(--acc2);font-weight:800}
article p,article li{color:#e2d6c0}
figure{margin:26px 0}
figure img{border-radius:12px;border:1px solid var(--line)}
figcaption{color:var(--muted);font-size:.88rem;margin-top:8px;text-align:center}
.cta{margin:40px 0 0;padding:22px;border:1px solid var(--line);border-radius:14px;background:var(--bg2);display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.cta b{font-size:1.1rem}
.btn{display:inline-block;background:#4a7a25;color:#fff;font-weight:800;text-decoration:none;padding:10px 18px;border-radius:10px;box-shadow:inset 0 -3px 0 rgba(0,0,0,.25)}
.list{display:grid;gap:22px;margin-top:24px}
.card{display:grid;grid-template-columns:240px 1fr;gap:18px;text-decoration:none;color:inherit;background:var(--bg2);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.card:hover{border-color:#5a4730}
.card img{width:100%;height:100%;object-fit:cover;aspect-ratio:16/9}
.card .tx{padding:14px 16px 16px 0}
.card h2{margin:.2em 0 .3em;font-size:1.25rem;line-height:1.25;color:var(--acc2)}
.card p{margin:0;color:#d9ccb3;font-size:.97rem}
@media (max-width:640px){.card{grid-template-columns:1fr}.card .tx{padding:0 16px 16px}.top nav .all{display:none}}
footer{max-width:760px;margin:0 auto;padding:0 16px 40px;color:var(--muted);font-size:.88rem}
"""


def page(lang, title, desc, canon, alt_url, body, og_img=None, ld=None, og_type="website"):
    L = LANGS[lang]
    other = LANGS[L["other"]]
    og_img = og_img or f"{SITE}/img/og.jpg"
    alts = (f'<link rel="alternate" hreflang="{lang}" href="{canon}">\n'
            f'<link rel="alternate" hreflang="{L["other"]}" href="{alt_url}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{canon if lang == "en" else alt_url}">')
    feed = f'{SITE}/feed.xml' if lang == "en" else f'{SITE}/pl/feed.xml'
    ld_html = f'<script type="application/ld+json">{ld}</script>\n' if ld else ""
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
{alts}
<link rel="alternate" type="application/rss+xml" title="{L['list_title']}" href="{feed}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{og_img}">
<meta property="og:url" content="{canon}">
<meta property="og:site_name" content="Crashwood">
<meta property="og:locale" content="{L['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#120f0b">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/rubik-a.woff2" as="font" type="font/woff2" crossorigin>
{ld_html}<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="in">
<a class="logo" href="{L['home']}"><img src="/img/logo_300.webp" alt="Crashwood" width="174" height="26"></a>
<nav><a class="all" href="/{L['dir']}/">{L['all']}</a><a href="{L['home']}">{L['back']}</a><a class="lang" href="{alt_url.replace(SITE, '')}" hreflang="{L['other']}" lang="{L['other']}">{L['other_lbl']}</a></nav>
</div></header>
{body}
<footer>&copy; {dt.date.today().year} Crashwood &middot; <a href="mailto:contact@crashwoodgame.com">contact@crashwoodgame.com</a> &middot; <a href="/privacy/index.html">{'Privacy' if lang == 'en' else 'Prywatność'}</a></footer>
</body>
</html>
"""


def post_url(post, lang):
    return f"{SITE}/{LANGS[lang]['dir']}/{post['slug']}/"


def write(rel, content):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


def build_post(post, lang):
    import json
    L, P = LANGS[lang], post[lang]
    canon, alt = post_url(post, lang), post_url(post, L["other"])
    img = post["image"]
    badge = f'<span class="badge">{L["ver"]} {post["version"]}</span>' if post.get("version") else ""
    hero = f'<div class="hero">{picture(img, P["title"], "(max-width:760px) 100vw, 728px", eager=True)}</div>' if img else ""
    ld = json.dumps({"@context": "https://schema.org", "@type": "BlogPosting", "headline": P["title"],
                     "description": P["summary"], "datePublished": post["date"].isoformat() + "T12:00:00+01:00",
                     "inLanguage": lang, "mainEntityOfPage": canon,
                     "image": f"{SITE}/{img}_1200.webp" if img else f"{SITE}/img/og.jpg",
                     "author": {"@type": "Organization", "name": "Crashwood"},
                     "publisher": {"@type": "Organization", "name": "Crashwood", "logo": {"@type": "ImageObject", "url": f"{SITE}/img/ikona.png"}},
                     "about": {"@type": "VideoGame", "name": "Crashwood", "url": SITE + "/"}}, ensure_ascii=False)
    body = f"""<main><article>
<div class="meta"><time datetime="{post['date'].isoformat()}">{fmt_date(post['date'], lang)}</time>{badge}</div>
<h1>{inline(P['title'])}</h1>
<p class="lead">{inline(P['summary'])}</p>
{hero}
{body_html(P['body'])}
</article>
<div class="cta"><b>{'Crashwood is out now, for free' if lang == 'en' else 'Crashwood jest już dostępny, za darmo'}</b><a class="btn" href="{L['join']}">{L['join_txt']}</a></div>
</main>"""
    og = f"{SITE}/{img}_1200.webp" if img else None
    write(f"{L['dir']}/{post['slug']}/index.html",
          page(lang, f"{P['title']} – Crashwood", P["summary"], canon, alt, body, og, ld, "article"))


def card(post, lang, sizes="(max-width:640px) 100vw, 240px"):
    P = post[lang]
    img = picture(post["image"], "", sizes) if post["image"] else ""
    return (f'<a class="card" href="/{LANGS[lang]["dir"]}/{post["slug"]}/">{img}<div class="tx">'
            f'<div class="meta"><time datetime="{post["date"].isoformat()}">{fmt_date(post["date"], lang)}</time></div>'
            f'<h2>{inline(P["title"])}</h2><p>{inline(P["summary"])}</p></div></a>')


def build_list(posts, lang):
    L = LANGS[lang]
    canon = f"{SITE}/{L['dir']}/"
    alt = f"{SITE}/{LANGS[L['other']]['dir']}/"
    body = (f'<main><h1>{L["list_title"]}</h1><p class="lead">{L["list_desc"]}</p>'
            f'<div class="list">{"".join(card(p, lang) for p in posts)}</div></main>')
    write(f"{L['dir']}/index.html", page(lang, f"{L['list_title']}", L["list_desc"], canon, alt, body))


def build_feed(posts, lang):
    L = LANGS[lang]
    items = "".join(
        f"<item><title>{html.escape(p[lang]['title'])}</title><link>{post_url(p, lang)}</link>"
        f"<guid>{post_url(p, lang)}</guid><pubDate>{dt.datetime.combine(p['date'], dt.time(12)).strftime('%a, %d %b %Y %H:%M:%S +0000')}</pubDate>"
        f"<description>{html.escape(p[lang]['summary'])}</description></item>" for p in posts)
    rel = "feed.xml" if lang == "en" else "pl/feed.xml"
    write(rel, f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>{L["list_title"]}</title>'
               f'<link>{SITE}/{L["dir"]}/</link><description>{html.escape(L["list_desc"])}</description><language>{lang}</language>{items}</channel></rss>\n')


def build_home(posts):
    def block(lang):
        L = LANGS[lang]
        cards = "".join(card(p, lang, "(max-width:700px) 100vw, 360px") for p in posts[:3])
        return (f'<div class="{lang}"><div class="news-grid">{cards}</div>'
                f'<p class="center news-all"><a class="btn brown" href="/{L["dir"]}/">{L["all"]}</a></p></div>')
    sec = f"""<!-- NEWS:START -->
<section id="news">
  <div class="wrap">
    <div class="center rv">
      <span class="kicker"><span class="en">{LANGS['en']['kicker']}</span><span class="pl">{LANGS['pl']['kicker']}</span></span>
      <h2><span class="en">{LANGS['en']['h2']}</span><span class="pl">{LANGS['pl']['h2']}</span></h2>
      <p class="lead"><span class="en">{LANGS['en']['lead']}</span><span class="pl">{LANGS['pl']['lead']}</span></p>
    </div>
    {block('en')}
    {block('pl')}
  </div>
</section>
<!-- NEWS:END -->"""
    p = ROOT / "index.html"
    s = p.read_text(encoding="utf-8")
    if "<!-- NEWS:START -->" in s:
        s = re.sub(r"<!-- NEWS:START -->.*?<!-- NEWS:END -->", lambda m: sec, s, flags=re.S)
    else:
        s = s.replace("<!-- CHANGELOG -->", sec + "\n\n<!-- CHANGELOG -->", 1)
    p.write_text(s, encoding="utf-8")


def build_sitemap(posts):
    today = dt.date.today().isoformat()
    def u(loc, lastmod, alts=None):
        a = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{l}"/>' for h, l in (alts or []))
        return f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod>{a}</url>\n"
    last = posts[0]["date"].isoformat() if posts else today
    home_alts = [("en", f"{SITE}/?lang=en"), ("pl", f"{SITE}/?lang=pl"), ("x-default", f"{SITE}/")]
    out = u(f"{SITE}/", today, home_alts)
    la = [("en", f"{SITE}/news/"), ("pl", f"{SITE}/pl/aktualnosci/"), ("x-default", f"{SITE}/news/")]
    out += u(f"{SITE}/news/", last, la) + u(f"{SITE}/pl/aktualnosci/", last, la)
    for p in posts:
        pa = [("en", post_url(p, "en")), ("pl", post_url(p, "pl")), ("x-default", post_url(p, "en"))]
        out += u(post_url(p, "en"), p["date"].isoformat(), pa) + u(post_url(p, "pl"), p["date"].isoformat(), pa)
    pr = [("en", f"{SITE}/press/"), ("pl", f"{SITE}/pl/press/"), ("x-default", f"{SITE}/press/")]
    out += u(f"{SITE}/press/", "2026-12-11", pr) + u(f"{SITE}/pl/press/", "2026-12-11", pr)
    out += u(f"{SITE}/privacy/", "2026-12-04")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                         'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + out + "</urlset>\n")


def main():
    posts = sorted((parse(f) for f in (ROOT / "src/news").glob("*.txt")), key=lambda p: p["date"], reverse=True)
    for lang in LANGS:
        d = ROOT / LANGS[lang]["dir"]
        if d.exists():
            shutil.rmtree(d)
        for p in posts:
            build_post(p, lang)
        build_list(posts, lang)
        build_feed(posts, lang)
    build_home(posts)
    build_sitemap(posts)
    print(f"{len(posts)} posts built")


if __name__ == "__main__":
    main()
