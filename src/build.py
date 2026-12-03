# -*- coding: utf-8 -*-
"""يبني الموقع الثابت:  python src/build.py
صور المنتج من assets/media/<product-id>/  (00.webp غلاف الكارت، والباقي معرض الصور)
والفيديوهات من assets/media/reels/ حسب خانة reel في data.py"""
import datetime, html, json, pathlib, sys
from urllib.parse import quote, urlparse

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from data import *          # noqa: F403
import art

ROOT = pathlib.Path(__file__).resolve().parent.parent
TODAY = datetime.date.today().isoformat()
E = html.escape
BY_ID = {p["id"]: p for p in PRODUCTS}


def wa(text):
    return f"https://wa.me/{PHONE_WA}?text={quote(text)}"


WA_GENERAL = wa(f"السلام عليكم، محتاج عرض سعر من {BRAND}.")

ICONS = {
    "wa": '<path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.1-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 2.9 2.9 0 0 0-.9 2.1 5 5 0 0 0 1.1 2.7 11.5 11.5 0 0 0 4.4 3.9c1.6.7 2.3.7 3.1.6.5-.1 1.5-.6 1.7-1.2s.2-1.1.1-1.2-.2-.2-.4-.3Z"/>',
    "fb": '<path d="M24 12a12 12 0 1 0-13.9 11.9v-8.4h-3V12h3V9.4c0-3 1.8-4.7 4.5-4.7 1.3 0 2.7.2 2.7.2v3h-1.5c-1.5 0-2 .9-2 1.9V12h3.4l-.5 3.5h-2.9v8.4A12 12 0 0 0 24 12Z"/>',
    "phone": '<path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1Z"/>',
    "plus": '<path d="M11 5h2v6h6v2h-6v6h-2v-6H5v-2h6z"/>',
    "search": '<path d="M10 3a7 7 0 0 1 5.6 11.2l5.1 5.1-1.4 1.4-5.1-5.1A7 7 0 1 1 10 3Zm0 2a5 5 0 1 0 0 10 5 5 0 0 0 0-10Z"/>',
    "play": '<path d="M8 5v14l11-7z"/>',
    "list": '<path d="M7 18a2 2 0 1 0 0 4 2 2 0 0 0 0-4Zm10 0a2 2 0 1 0 0 4 2 2 0 0 0 0-4ZM2 2v2h2l3.6 7.6-1.4 2.5C5.5 15.4 6.5 17 8 17h12v-2H8l1.1-2h7.5a2 2 0 0 0 1.7-1l3.6-6.5A1 1 0 0 0 21 4H5.2l-.9-2Z"/>',
}


def icon(n):
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg>'


def photos(pid):
    """(غلاف الكارت، صور المعرض)"""
    d = ROOT / "assets" / "media" / pid
    files = [p.relative_to(ROOT).as_posix() for p in sorted(d.glob("*.webp"))] if d.is_dir() else []
    if not files:
        raise SystemExit(f"مفيش صور للمنتج {pid}")
    return files[0], files[1:] or files[:1]


def reel_files(rid):
    return f"assets/media/reels/{rid}.mp4", f"assets/media/reels/{rid}.webp"


def img(src, alt, base="", eager=False, w=800, h=600):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="{base}{src}" alt="{E(alt)}" width="{w}" height="{h}" {load} decoding="async">'


def card(p, base, i):
    cover, gallery = photos(p["id"])
    videos = []
    if p.get("reel"):
        v, poster = reel_files(p["reel"])
        videos.append({"src": base + v, "poster": base + poster})
    data = {"id": p["id"], "name": p["name"], "sizes": p["sizes"],
            "images": [base + x for x in gallery], "videos": videos}
    badge = f'<span class="badge">{E(p["badge"])}</span>' if p["badge"] else ""
    n = len(gallery)
    count = "صورة واحدة" if n == 1 else ("صورتين" if n == 2 else f"{n} {'صور' if n <= 10 else 'صورة'}")
    if videos:
        count += " وفيديو"
    brands = "".join(f"<li><bdi>{E(b)}</bdi></li>" for b in p["brands"])
    specs = "".join(f"<li>{E(s)}</li>" for s in p["specs"])
    search = " ".join([p["name"], p["en"], p["desc"], " ".join(p["brands"]), p["badge"]]).lower()
    ask = wa(f"السلام عليكم، محتاج سعر: {p['name']} ({p['en']}).")
    alt = f'{p["name"]} – {p["en"]} | {BRAND} القاهرة'
    return f'''<article class="card reveal" id="{p["id"]}" data-cat="{p["cat"]}" data-search="{E(search)}" data-product="{E(json.dumps(data, ensure_ascii=False))}" style="--d:{(i % 3) * 90}ms">
<button class="shot" type="button" data-open aria-label="صور وتفاصيل {E(p["name"])}">{img(cover, alt, base)}{badge}<span class="count">{count}</span></button>
<div class="body"><p class="en" dir="ltr">{E(p["en"])}</p><h3>{E(p["name"])}</h3><p class="desc">{E(p["desc"])}</p>
<ul class="brands">{brands}</ul>
<button type="button" class="more" data-open>المواصفات والمقاسات</button>
<div class="actions"><button type="button" class="btn ghost" data-add>{icon("plus")}<span>أضف للطلب</span></button><a class="btn wa" href="{ask}" target="_blank" rel="noopener">{icon("wa")}<span>اسأل عن السعر</span></a></div></div>
<div class="info" hidden><p>{E(p["desc"])}</p><ul class="specs">{specs}</ul></div></article>'''


def org_ld():
    d = {
        "@type": ["Organization", "LocalBusiness"], "@id": SITE_URL + "#business", "name": BRAND_FULL,
        "alternateName": [BRAND, BRAND_EN], "url": SITE_URL, "telephone": PHONE_E164,
        "image": SITE_URL + "assets/img/og.jpg", "logo": SITE_URL + "assets/img/icon-512.png",
        "address": {"@type": "PostalAddress", "addressLocality": "القاهرة", "addressCountry": "EG"},
        "areaServed": [{"@type": "Place", "name": a} for a in AREAS],
        "sameAs": [FACEBOOK],
        "contactPoint": {"@type": "ContactPoint", "telephone": PHONE_E164, "contactType": "sales", "areaServed": "EG", "availableLanguage": ["ar", "en"]},
        "knowsAbout": [p["name"] for p in PRODUCTS],
    }
    if ADDRESS:
        d["address"]["streetAddress"] = ADDRESS
    if MAP_LINK:
        d["hasMap"] = MAP_LINK
    return d


def catalog_ld(products, url):
    return {"@type": "ItemList", "name": "منتجات " + BRAND, "numberOfItems": len(products),
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f'{p["name"]} – {p["en"]}',
                                 "image": SITE_URL + photos(p["id"])[0], "url": f'{url}#{p["id"]}'} for i, p in enumerate(products)]}


def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def layout(*, title, desc, path, base, body, graph, robots=None):
    url = SITE_URL + path
    robots = robots or ("index,follow,max-image-preview:large" if INDEXABLE else "noindex,nofollow")
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    home = base or "./"
    nav = "".join(f'<a href="{base}{c["id"]}/">{E(c["short"])}</a>' for c in CATEGORIES)
    foot = "".join(f'<li><a href="{base}{c["id"]}/">{E(c["name"])}</a></li>' for c in CATEGORIES)
    return f'''<!doctype html>
<html lang="ar-EG" dir="rtl">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="ar-EG" href="{url}">
<meta name="geo.region" content="EG-C"><meta name="geo.placename" content="Cairo">
<meta property="og:type" content="website"><meta property="og:locale" content="ar_EG"><meta property="og:site_name" content="{E(BRAND)}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}assets/img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0a0d13">
<link rel="icon" href="{base}assets/img/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{base}assets/img/icon-512.png">
<link rel="manifest" href="{base}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alexandria:wght@400;600;800&display=swap">
<link rel="stylesheet" href="{base}assets/css/style.css">
<script type="application/ld+json">{ld}</script>
</head>
<body data-wa="{PHONE_WA}">
{art.defs()}
<a class="skip" href="#main">تخطَّ إلى المحتوى</a>
<div class="progress" aria-hidden="true"></div>
<header class="top"><div class="wrap">
<a class="logo" href="{home}"><img src="{base}assets/img/favicon.svg" alt="" width="42" height="42"><span><b>{E(PERSON)}</b><small>للتجارة والتوريدات</small></span></a>
<nav id="nav" aria-label="القائمة الرئيسية">{nav}<a href="{home}#videos">فيديوهات</a><a href="{home}#faq">أسئلة</a><a href="{home}#contact">تواصل معنا</a></nav>
<a class="btn wa head-cta" href="{WA_GENERAL}" target="_blank" rel="noopener">{icon("wa")}<span dir="ltr">{PHONE_SHOW}</span></a>
<button class="burger" type="button" aria-label="القائمة" aria-expanded="false" aria-controls="nav"><i></i><i></i><i></i></button>
</div></header>
<main id="main">{body}</main>
<footer><div class="wrap cols">
<div><h2>{E(BRAND_FULL)}</h2><p dir="ltr" class="en">{E(BRAND_EN)}</p><p>توريد مهمات مكافحة الحريق والمحابس والمواسير والوصلات وأجهزة القياس من القاهرة.</p></div>
<div><h3>الأقسام</h3><ul>{foot}</ul></div>
<div><h3>تواصل</h3><ul><li>{E(PERSON)}</li><li><a href="tel:{PHONE_E164}" dir="ltr">{PHONE_SHOW}</a></li><li><a href="{WA_GENERAL}" target="_blank" rel="noopener">واتساب</a></li><li><a href="{FACEBOOK}" target="_blank" rel="noopener">فيسبوك</a></li></ul></div>
</div><div class="wrap fine"><p>© {TODAY[:4]} {E(BRAND)}. العلامات التجارية ملك لأصحابها. المواصفات استرشادية ويتم تأكيدها مع عرض السعر.</p></div></footer>

<div class="dock">
<button type="button" class="fab cart" aria-label="قائمة طلب عرض السعر">{icon("list")}<b id="count" hidden>0</b></button>
<a class="fab fb" href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="صفحة {E(PERSON)} على فيسبوك">{icon("fb")}</a>
<a class="fab wa" href="{WA_GENERAL}" target="_blank" rel="noopener" aria-label="تواصل واتساب">{icon("wa")}</a>
</div>

<dialog id="drawer" aria-labelledby="dt"><div class="dh"><h2 id="dt">طلب عرض سعر</h2><button type="button" class="x" data-close aria-label="إغلاق">×</button></div>
<ul id="items"></ul><p class="empty">القائمة فاضية. اضغط «أضف للطلب» على أي منتج.</p>
<label>اسمك أو اسم الشركة<input id="cname" autocomplete="name"></label>
<label>مكان المشروع<input id="cplace" placeholder="مثال: العبور"></label>
<label>ملاحظات<textarea id="cnote" rows="2" placeholder="الضغط، المنشأ، ميعاد التوريد…"></textarea></label>
<button type="button" class="btn wa big" id="send">{icon("wa")}<span>إرسال الطلب على واتساب</span></button></dialog>

<dialog id="modal" aria-labelledby="mt"><div class="mhead"><h2 id="mt"></h2><button type="button" class="x" data-close aria-label="إغلاق">×</button></div>
<div class="mgrid"><div class="gallery"><div id="stage"></div><div id="thumbs"></div></div>
<div class="mbody"><div id="mdesc"></div><p class="label">اختار المقاس</p><div class="chips" id="msizes"></div>
<button type="button" class="btn wa big" id="madd">{icon("plus")}<span>أضف للطلب</span></button></div></div></dialog>
<div id="toast" role="status" aria-live="polite"></div>
<script src="{base}assets/js/app.js" defer></script>
</body></html>
'''


def faq_html():
    qs = "".join(f'<details class="reveal"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
    return f'<section id="faq" class="sec"><div class="wrap narrow"><p class="kicker">أسئلة متكررة</p><h2>قبل ما تطلب عرض السعر</h2><div class="faq">{qs}</div></div></section>'


def contact():
    rows = [("الهاتف", f'<a href="tel:{PHONE_E164}" dir="ltr">{PHONE_SHOW}</a>'),
            ("واتساب", f'<a href="{WA_GENERAL}" target="_blank" rel="noopener" dir="ltr">{PHONE_SHOW}</a>'),
            ("فيسبوك", f'<a href="{FACEBOOK}" target="_blank" rel="noopener">صفحة مروان حميدة</a>'),
            ("المسؤول", E(PERSON))]
    if ADDRESS:
        rows.append(("العنوان", E(ADDRESS)))
    else:
        rows.append(("المقر", "القاهرة – مصر"))
    if HOURS:
        rows.append(("المواعيد", E(HOURS)))
    dl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows)
    link = f'<a class="btn ghost big" href="{E(MAP_LINK)}" target="_blank" rel="noopener">افتح الموقع على الخريطة</a>' if MAP_LINK else ""
    side = (f'<div class="map"><iframe src="{E(MAP_EMBED)}" title="موقع {E(BRAND)} على الخريطة" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>'
            if MAP_EMBED else
            f'<div class="box reveal"><h3>عندك مقايسة؟ ابعتها دلوقتي</h3><p>ابعت صورة أو PDF للبنود على واتساب، ونرد عليك بعرض السعر.</p><a class="btn wa big" href="{wa("السلام عليكم، هبعت مقايسة محتاج لها عرض سعر.")}" target="_blank" rel="noopener">{icon("wa")}<span>إرسال المقايسة</span></a></div>')
    return f'''<section id="contact" class="sec alt"><div class="wrap"><p class="kicker">تواصل</p><h2>تواصل معنا</h2><div class="contact">
<div><dl>{dl}</dl><div class="row"><a class="btn wa big" href="{WA_GENERAL}" target="_blank" rel="noopener">{icon("wa")}<span>كلمنا واتساب</span></a><a class="btn ghost big" href="tel:{PHONE_E164}">{icon("phone")}<span>اتصل بينا</span></a>{link}</div></div>
{side}</div></div></section>'''


def hero():
    drops = "".join(f'<i style="--x:{(i*37)%100}%;--t:{1.1+(i%7)*.17:.2f}s;--w:-{(i%11)*.23:.2f}s"></i>' for i in range(34))
    floats = "".join(f'<a class="float {cls}" href="#{pid}">{img(photos(pid)[0], BY_ID[pid]["name"], eager=True)}</a>'
                     for cls, pid in [("f1", "relief-valve"), ("f2", "wafer-check"), ("f3", "gauge")])
    return f'''<section class="hero"><div class="grid-bg" aria-hidden="true"></div><div class="wrap">
<div class="copy">
<h1>مهمات <em class="fire">الحريق</em><br>والمحابس <em class="water">والمواسير</em><br>من مكان واحد</h1>
<p class="sub">{E(BRAND_FULL)}: رشاشات ومحابس حريق، محابس مياه وغاز، مواسير سيملس ووصلات، وأجهزة قياس. ابعت المقاس والكمية وخد عرض السعر على واتساب.</p>
<div class="row"><a class="btn wa big" href="{WA_GENERAL}" target="_blank" rel="noopener">{icon("wa")}<span>اطلب عرض سعر</span></a><a class="btn ghost big" href="#products">تصفّح المنتجات</a></div>
<ul class="stats"><li><b>{len(PRODUCTS)}</b><span>مجموعة منتجات</span></li><li><b>{len(CATEGORIES)}</b><span>أقسام متكاملة</span></li><li><b dir="ltr">½"–24"</b><span>مدى مقاسات واسع</span></li></ul>
</div>
<div class="stage"><div class="halo" aria-hidden="true"></div><div class="pipe" aria-hidden="true"></div><div class="head" aria-hidden="true">{art.svg("sprinkler")}</div><div class="rain" aria-hidden="true">{drops}</div>
{floats}</div>
</div></section>'''


def reel(rid, title):
    v, poster = reel_files(rid)
    return f'<figure class="reel reveal"><video src="{v}" poster="{poster}" preload="none" controls playsinline aria-label="{E(title)}"></video><figcaption>{E(title)}</figcaption></figure>'


def home():
    tape = "".join(f"<span>{E(t)}</span>" for t in ["GLOBEL", "UL-FM", "RASCO", "Giacomini", "SIRAY تركي", "مواسير سيملس", "PN16", "POTTER", "عدادات مياه"])
    cats = "".join(
        f'<a class="cat reveal c-{c["id"]}" href="{c["id"]}/" style="--d:{i*80}ms"><span class="ph">{img(photos(c["cover"])[0], c["name"])}</span>'
        f'<span class="en" dir="ltr">{c["en"]}</span><h3>{E(c["name"])}</h3><p>{E(c["lead"])}</p><b>{sum(p["cat"] == c["id"] for p in PRODUCTS)} منتجات ←</b></a>'
        for i, c in enumerate(CATEGORIES))
    filters = '<button type="button" class="on" data-filter="all" aria-pressed="true">الكل</button>' + "".join(
        f'<button type="button" data-filter="{c["id"]}" aria-pressed="false">{E(c["name"])}</button>' for c in CATEGORIES)
    cards = "".join(card(p, "", i) for i, p in enumerate(PRODUCTS))
    reels = "".join(reel(*r) for r in REELS)
    steps = "".join(f'<li class="reveal" style="--d:{i*100}ms"><b>{i+1}</b><h3>{h}</h3><p>{t}</p></li>' for i, (h, t) in enumerate([
        ("اختار المنتجات", "أضف اللي محتاجه لقائمة الطلب وحدد المقاس والكمية."),
        ("ابعت على واتساب", "القائمة بتتحول لرسالة جاهزة بضغطة واحدة."),
        ("استلم عرض السعر", "بنراجع التوافر والمنشأ ونرد عليك بالتفاصيل."),
        ("أكّد التوريد", "اتفق على ميعاد وطريقة الاستلام أو الشحن.")]))
    areas = "".join(f"<li>{E(a)}</li>" for a in AREAS)
    body = f'''{hero()}
<div class="tape" aria-hidden="true"><div>{tape}{tape}</div></div>
<section class="sec" id="cats"><div class="wrap"><p class="kicker">الأقسام</p><h2>كل اللي شبكتك محتاجاه</h2><div class="cats">{cats}</div></div></section>
<section class="sec alt" id="products"><div class="wrap"><p class="kicker">المنتجات</p><h2>الكتالوج الكامل</h2>
<div class="tools"><label class="search">{icon("search")}<input id="q" type="search" placeholder="ابحث: رشاش، سكينة، سيملس، UL…" aria-label="بحث في المنتجات"></label><div class="filters">{filters}</div></div>
<div class="products">{cards}</div><p id="none" hidden>مفيش نتيجة. <a href="{WA_GENERAL}" target="_blank" rel="noopener">اسألنا على واتساب</a> عن المنتج.</p></div></section>
<section class="sec" id="videos"><div class="wrap"><p class="kicker">فيديوهات</p><h2>المنتجات بالحركة</h2><div class="reels">{reels}</div>
<p class="center"><a class="btn ghost" href="{FACEBOOK}" target="_blank" rel="noopener">{icon("fb")}<span>كل الصور والفيديوهات على فيسبوك</span></a></p></div></section>
<section class="sec alt"><div class="wrap"><p class="kicker">دليل سريع</p><h2>ألوان رشاشات الحريق ودرجات حرارتها</h2><p class="lead">القيم الشائعة للرشاشات ذات الانتفاخ الزجاجي. الاختيار النهائي حسب تصميم المشروع.</p>
<ul class="temps"><li style="--c:#ff8a1f"><b>57°م</b><span>برتقالي</span></li><li style="--c:#ee2b2b"><b>68°م</b><span>أحمر</span></li><li style="--c:#ffd21f"><b>79°م</b><span>أصفر</span></li><li style="--c:#25c26e"><b>93°م</b><span>أخضر</span></li><li style="--c:#2f80ff"><b>141°م</b><span>أزرق</span></li></ul></div></section>
<section class="sec"><div class="wrap"><p class="kicker">إزاي تطلب</p><h2>أربع خطوات وبس</h2><ol class="steps">{steps}</ol></div></section>
<section class="sec alt" id="areas"><div class="wrap"><p class="kicker">القاهرة الكبرى</p><h2>توريد مهمات الحريق والمواسير في القاهرة والجيزة</h2>
<p class="lead">لو مشروعك في أي منطقة من دول أو غيرها، ابعت لنا الموقع مع الطلب لتأكيد طريقة وتكلفة التوصيل.</p><ul class="areas">{areas}</ul></div></section>
{faq_html()}{contact()}'''
    graph = [org_ld(), {"@type": "WebSite", "@id": SITE_URL + "#site", "url": SITE_URL, "name": BRAND, "inLanguage": "ar-EG"},
             catalog_ld(PRODUCTS, SITE_URL), faq_ld(FAQ)]
    return layout(title="مهمات حريق ومحابس ومواسير في القاهرة | مروان حميدة",
                  desc="توريد رشاشات ومحابس حريق UL-FM، محابس مياه وغاز، مواسير سيملس ووصلات وعدادات ضغط في القاهرة ومصر. اطلب عرض سعر واتساب 01202762223.",
                  path="", base="", body=body, graph=graph)


def category(c):
    ps = [p for p in PRODUCTS if p["cat"] == c["id"]]
    others = "".join(f'<a class="btn ghost" href="../{o["id"]}/">{E(o["name"])}</a>' for o in CATEGORIES if o["id"] != c["id"])
    body = f'''<section class="page-head c-{c["id"]}"><div class="grid-bg" aria-hidden="true"></div><div class="wrap"><nav class="crumbs" aria-label="مسار الصفحة"><a href="../">الرئيسية</a> / <span>{E(c["name"])}</span></nav>
<h1>{E(c["name"])} في القاهرة</h1><p class="sub">{E(c["desc"]).replace("UL-FM", "<bdi class=nw>UL-FM</bdi>")}</p><div class="row"><a class="btn wa big" href="{wa("السلام عليكم، محتاج عرض سعر من قسم " + c["name"])}" target="_blank" rel="noopener">{icon("wa")}<span>اطلب عرض سعر</span></a></div></div></section>
<section class="sec alt"><div class="wrap"><h2>{E(c["lead"])}</h2><div class="products">{"".join(card(p, "../", i) for i, p in enumerate(ps))}</div></div></section>
<section class="sec"><div class="wrap center"><h2>أقسام أخرى</h2><div class="row mid">{others}</div></div></section>'''
    url = SITE_URL + c["id"] + "/"
    graph = [org_ld(), catalog_ld(ps, url), {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": SITE_URL},
        {"@type": "ListItem", "position": 2, "name": c["name"], "item": url}]}]
    return layout(title=c["title"], desc=c["desc"], path=c["id"] + "/", base="../", body=body, graph=graph)


def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")


def main():
    write("index.html", home())
    for c in CATEGORIES:
        write(f'{c["id"]}/index.html', category(c))
    urls = [""] + [c["id"] + "/" for c in CATEGORIES]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"<url><loc>{SITE_URL}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")
    write("site.webmanifest", json.dumps({"name": BRAND, "short_name": PERSON, "lang": "ar", "dir": "rtl", "start_url": "./", "display": "standalone",
          "background_color": "#0a0d13", "theme_color": "#0a0d13", "icons": [{"src": "assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, ensure_ascii=False, indent=1))
    root = urlparse(SITE_URL).path or "/"
    write("404.html", layout(title="الصفحة غير موجودة | " + BRAND, desc="الصفحة غير موجودة", path="404.html", base=root, robots="noindex",
          body=f'<section class="page-head"><div class="wrap center"><h1>404</h1><p class="sub">الصفحة دي مش موجودة.</p><a class="btn wa big" href="{root}">ارجع للرئيسية</a></div></section>', graph=[org_ld()]))
    write(".nojekyll", "")
    print("built", len(urls), "pages,", len(PRODUCTS), "products")


if __name__ == "__main__":
    main()
