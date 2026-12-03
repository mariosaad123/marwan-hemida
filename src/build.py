# -*- coding: utf-8 -*-
"""يبني الموقع الثابت:  python src/build.py
أي صورة داخل assets/media/<product-id>/ تظهر تلقائياً بدل الرسم التوضيحي،
وأي فيديو mp4 داخل نفس المجلد يظهر داخل نافذة المنتج."""
import datetime, html, json, pathlib, sys
from urllib.parse import quote

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from data import *          # noqa: F403
import art

ROOT = pathlib.Path(__file__).resolve().parent.parent
TODAY = datetime.date.today().isoformat()
E = html.escape
CATMAP = {c["id"]: c for c in CATEGORIES}


def wa(text):
    return f"https://wa.me/{PHONE_WA}?text={quote(text)}"


WA_GENERAL = wa("السلام عليكم، محتاج عرض سعر من علاء حميدة للتجارة والتوريدات.")

ICONS = {
    "wa": '<path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.1-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.200Zm4.5-6.100c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.300-2.9c-.3-.4.2-.4.7-1.300.1-.2 0-.3 0-.5l-.8-1.800c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 2.900 2.900 0 0 0-.9 2.100 5 5 0 0 0 1.100 2.700 11.500 11.500 0 0 0 4.400 3.900c1.600.7 2.300.7 3.100.6.5-.1 1.500-.6 1.700-1.200s.2-1.100.1-1.200-.2-.2-.4-.3Z"/>',
    "phone": '<path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.100.4 2.300.6 3.600.6a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.3.2 2.500.6 3.600.1.3 0 .7-.2 1Z"/>',
    "plus": '<path d="M11 5h2v6h6v2h-6v6h-2v-6H5v-2h6z"/>',
    "search": '<path d="M10 3a7 7 0 0 1 5.6 11.2l5.100 5.100-1.400 1.400-5.100-5.100A7 7 0 1 1 10 3Zm0 2a5 5 0 1 0 0 10 5 5 0 0 0 0-10Z"/>',
    "play": '<path d="M8 5v14l11-7z"/>',
    "list": '<path d="M7 18a2 2 0 1 0 0 4 2 2 0 0 0 0-4Zm10 0a2 2 0 1 0 0 4 2 2 0 0 0 0-4ZM2 2v2h2l3.6 7.6-1.4 2.500C5.500 15.4 6.500 17 8 17h12v-2H8l1.100-2h7.500a2 2 0 0 0 1.700-1l3.600-6.500A1 1 0 0 0 21 4H5.2l-.9-2Z"/>',
}


def icon(n):
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg>'


def media(pid):
    d = ROOT / "assets" / "media" / pid
    if not d.is_dir():
        return [], []
    files = sorted(p for p in d.iterdir() if p.is_file())
    rel = lambda p: p.relative_to(ROOT).as_posix()
    return ([rel(p) for p in files if p.suffix.lower() in (".webp", ".jpg", ".jpeg", ".png", ".avif")],
            [rel(p) for p in files if p.suffix.lower() == ".mp4"])


def card(p, base, i):
    imgs, vids = media(p["id"])
    if imgs:
        pic = f'<img src="{base}{imgs[0]}" alt="{E(p["name"])} – {E(p["en"])} | {E(BRAND)} القاهرة" loading="lazy" decoding="async" width="600" height="580">'
    else:
        pic = art.svg(p["art"], p["name"])
    badge = f'<span class="badge">{E(p["badge"])}</span>' if p["badge"] else ""
    brands = "".join(f"<li>{E(b)}</li>" for b in p["brands"])
    data = {"id": p["id"], "name": p["name"], "sizes": p["sizes"],
            "images": [base + x for x in imgs], "videos": [base + x for x in vids]}
    specs = "".join(f"<li>{E(s)}</li>" for s in p["specs"])
    search = " ".join([p["name"], p["en"], p["desc"], " ".join(p["brands"]), p["badge"]]).lower()
    ask = wa(f"السلام عليكم، محتاج سعر: {p['name']} ({p['en']}).")
    return f'''<article class="card reveal" id="{p["id"]}" data-cat="{p["cat"]}" data-search="{E(search)}" data-product="{E(json.dumps(data, ensure_ascii=False))}" style="--d:{(i % 3) * 90}ms">
<button class="shot{" photo" if imgs else ""}" type="button" data-open aria-label="تفاصيل {E(p["name"])}">{pic}{badge}</button>
<div class="body"><p class="en" dir="ltr">{E(p["en"])}</p><h3>{E(p["name"])}</h3><p>{E(p["desc"])}</p>
{f'<ul class="brands">{brands}</ul>' if brands else ""}
<details><summary>المواصفات والمقاسات</summary><ul class="specs">{specs}</ul><p class="sizes" dir="ltr">{" · ".join(E(s) for s in p["sizes"])}</p></details>
<div class="actions"><button type="button" class="btn ghost" data-add>{icon("plus")}<span>أضف للطلب</span></button><a class="btn wa" href="{ask}" target="_blank" rel="noopener">{icon("wa")}<span>اسأل عن السعر</span></a></div></div></article>'''


def org_ld():
    return {
        "@type": ["Organization", "LocalBusiness"], "@id": SITE_URL + "#business", "name": BRAND_FULL,
        "alternateName": [BRAND, BRAND_EN], "url": SITE_URL, "telephone": PHONE_E164,
        "image": SITE_URL + "assets/img/og.jpg", "logo": SITE_URL + "assets/img/icon-512.png",
        "address": {"@type": "PostalAddress", "addressLocality": "القاهرة", "addressCountry": "EG"},
        "areaServed": [{"@type": "Place", "name": a} for a in AREAS],
        "sameAs": [FACEBOOK],
        "contactPoint": {"@type": "ContactPoint", "telephone": PHONE_E164, "contactType": "sales", "areaServed": "EG", "availableLanguage": ["ar", "en"]},
        "knowsAbout": [p["name"] for p in PRODUCTS],
    }


def catalog_ld(products, url):
    return {"@type": "ItemList", "name": "منتجات " + BRAND, "numberOfItems": len(products),
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f'{p["name"]} – {p["en"]}',
                                 "url": f'{url}#{p["id"]}'} for i, p in enumerate(products)]}


def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def layout(*, title, desc, path, base, body, graph):
    url = SITE_URL + path
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    nav = "".join(f'<a href="{base}{c["id"]}/">{E(c["short"])}</a>' for c in CATEGORIES)
    foot = "".join(f'<li><a href="{base}{c["id"]}/">{E(c["name"])}</a></li>' for c in CATEGORIES)
    return f'''<!doctype html>
<html lang="ar-EG" dir="rtl">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large">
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
<a class="logo" href="{base or "./"}"><img src="{base}assets/img/favicon.svg" alt="" width="42" height="42"><span><b>علاء حميدة</b><small>للتجارة والتوريدات</small></span></a>
<nav id="nav" aria-label="القائمة الرئيسية">{nav}<a href="{base}#videos">فيديوهات</a><a href="{base}#faq">أسئلة</a></nav>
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
<button type="button" class="fab cart" data-cart aria-label="قائمة طلب عرض السعر">{icon("list")}<b id="count">0</b></button>
<a class="fab call" href="tel:{PHONE_E164}" aria-label="اتصال">{icon("phone")}</a>
<a class="fab wa" href="{WA_GENERAL}" target="_blank" rel="noopener" aria-label="تواصل واتساب">{icon("wa")}</a>
</div>

<dialog id="drawer" aria-labelledby="dt"><div class="dh"><h2 id="dt">طلب عرض سعر</h2><button type="button" class="x" data-close aria-label="إغلاق">×</button></div>
<ul id="items"></ul><p class="empty">القائمة فاضية. اضغط «أضف للطلب» على أي منتج.</p>
<label>اسمك أو اسم الشركة<input id="cname" autocomplete="name"></label>
<label>مكان المشروع<input id="cplace" placeholder="مثال: العبور"></label>
<label>ملاحظات<textarea id="cnote" rows="2" placeholder="الضغط، المنشأ، ميعاد التوريد…"></textarea></label>
<button type="button" class="btn wa big" id="send">{icon("wa")}<span>إرسال الطلب على واتساب</span></button></dialog>

<dialog id="modal" aria-labelledby="mt"><button type="button" class="x" data-close aria-label="إغلاق">×</button><div id="gallery"></div>
<div class="mbody"><h2 id="mt"></h2><div id="mdesc"></div><div class="chips" id="msizes"></div>
<button type="button" class="btn wa big" id="madd">{icon("plus")}<span>أضف المقاس للطلب</span></button></div></dialog>
<div id="toast" role="status" aria-live="polite"></div>
<script src="{base}assets/js/app.js" defer></script>
</body></html>'''


def faq_html():
    qs = "".join(f'<details class="reveal"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
    return f'<section id="faq" class="sec"><div class="wrap narrow"><p class="kicker">أسئلة متكررة</p><h2>قبل ما تطلب عرض السعر</h2><div class="faq">{qs}</div></div></section>'


def cta():
    return f'''<section class="sec cta"><div class="wrap"><div class="box reveal"><h2>عندك مقايسة؟ ابعتها دلوقتي</h2>
<p>صورة أو PDF للبنود على واتساب، ونرد عليك بعرض السعر.</p><div class="row">
<a class="btn wa big" href="{wa("السلام عليكم، هبعت مقايسة محتاج لها عرض سعر.")}" target="_blank" rel="noopener">{icon("wa")}<span>إرسال المقايسة</span></a>
<a class="btn ghost big" href="tel:{PHONE_E164}">{icon("phone")}<span dir="ltr">{PHONE_SHOW}</span></a></div></div></div></section>'''


def hero():
    drops = "".join(f'<i style="--x:{(i*37)%100}%;--t:{1.1+(i%7)*.17:.2f}s;--w:-{(i%11)*.23:.2f}s"></i>' for i in range(34))
    return f'''<section class="hero"><div class="grid-bg" aria-hidden="true"></div><div class="wrap">
<div class="copy">
<p class="pill"><span></span> توريدات من القاهرة لكل مشروعك</p>
<h1>مهمات <em class="fire">الحريق</em><br>والمحابس <em class="water">والمواسير</em><br>من مكان واحد</h1>
<p class="sub">{E(BRAND_FULL)}: رشاشات ومحابس حريق، محابس مياه وغاز، مواسير سيملس ووصلات، وأجهزة قياس. ابعت المقاس والكمية وخد عرض السعر على واتساب.</p>
<div class="row"><a class="btn wa big" href="{WA_GENERAL}" target="_blank" rel="noopener">{icon("wa")}<span>اطلب عرض سعر</span></a><a class="btn ghost big" href="#products">تصفّح المنتجات</a></div>
<ul class="stats"><li><b data-n="{len(PRODUCTS)}">{len(PRODUCTS)}</b><span>مجموعة منتجات</span></li><li><b data-n="{len(CATEGORIES)}">{len(CATEGORIES)}</b><span>أقسام متكاملة</span></li><li><b dir="ltr">½"–12"</b><span>مدى مقاسات واسع</span></li></ul>
</div>
<div class="stage" aria-hidden="true"><div class="halo"></div><div class="pipe"></div><div class="head">{art.svg("sprinkler")}</div><div class="rain">{drops}</div>
<div class="float f1">{art.svg("gate_red")}</div><div class="float f2">{art.svg("wafer")}</div><div class="float f3">{art.svg("gauge")}</div></div>
</div></section>'''


def reel(rid, title, a):
    """لو الملف assets/media/reels/<id>.mp4 موجود يتعرض داخل الصفحة، وإلا يفتح على فيسبوك."""
    video = ROOT / "assets" / "media" / "reels" / f"{rid}.mp4"
    if video.is_file():
        poster = video.with_suffix(".webp")
        extra = f'poster="assets/media/reels/{poster.name}" preload="none"' if poster.is_file() else 'preload="metadata"'
        inner = f'<video src="assets/media/reels/{video.name}" {extra} controls playsinline aria-label="{E(title)}"></video>'
    else:
        inner = f'<a href="https://www.facebook.com/reel/{rid}" target="_blank" rel="noopener" aria-label="مشاهدة فيديو {E(title)} على فيسبوك">{art.svg(a)}<span class="pl">{icon("play")}</span></a>'
    return f'<figure class="reel reveal">{inner}<figcaption>{E(title)}</figcaption></figure>'


def home():
    tape = "".join(f"<span>{E(t)}</span>" for t in ["GLOBEL", "UL-FM", "RASCO", "INFIT", "SIRAY تركي", "مواسير سيملس", "PN16", "محابس إيطالي", "عدادات مياه"])
    cats = "".join(
        f'<a class="cat reveal c-{c["id"]}" href="{c["id"]}/" style="--d:{i*80}ms">{art.svg(next(p["art"] for p in PRODUCTS if p["cat"] == c["id"]))}'
        f'<span class="en" dir="ltr">{c["en"]}</span><h3>{E(c["name"])}</h3><p>{E(c["lead"])}</p><b>{sum(p["cat"] == c["id"] for p in PRODUCTS)} مجموعات ←</b></a>'
        for i, c in enumerate(CATEGORIES))
    filters = '<button type="button" class="on" data-filter="all">الكل</button>' + "".join(
        f'<button type="button" data-filter="{c["id"]}">{E(c["name"])}</button>' for c in CATEGORIES)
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
<section class="sec" id="videos"><div class="wrap"><p class="kicker">فيديوهات</p><h2>المنتجات بالحركة</h2><p class="lead">من ريلز {E(PERSON)} على فيسبوك. اضغط لمشاهدة الفيديو.</p><div class="reels">{reels}</div>
<p class="center"><a class="btn ghost" href="{FACEBOOK}" target="_blank" rel="noopener">كل الصور والفيديوهات على فيسبوك</a></p></div></section>
<section class="sec alt"><div class="wrap"><p class="kicker">دليل سريع</p><h2>ألوان رشاشات الحريق ودرجات حرارتها</h2><p class="lead">القيم الشائعة للرشاشات ذات الانتفاخ الزجاجي. الاختيار النهائي حسب تصميم المشروع.</p>
<ul class="temps"><li style="--c:#ff8a1f"><b>57°م</b><span>برتقالي</span></li><li style="--c:#ee2b2b"><b>68°م</b><span>أحمر</span></li><li style="--c:#ffd21f"><b>79°م</b><span>أصفر</span></li><li style="--c:#25c26e"><b>93°م</b><span>أخضر</span></li><li style="--c:#2f80ff"><b>141°م</b><span>أزرق</span></li></ul></div></section>
<section class="sec"><div class="wrap"><p class="kicker">إزاي تطلب</p><h2>أربع خطوات وبس</h2><ol class="steps">{steps}</ol></div></section>
<section class="sec alt" id="areas"><div class="wrap"><p class="kicker">القاهرة الكبرى</p><h2>توريد مهمات الحريق والمواسير في القاهرة والجيزة</h2>
<p class="lead">لو مشروعك في أي منطقة من دول أو غيرها، ابعت لنا الموقع مع الطلب لتأكيد طريقة وتكلفة التوصيل.</p><ul class="areas">{areas}</ul></div></section>
{faq_html()}{cta()}'''
    graph = [org_ld(), {"@type": "WebSite", "@id": SITE_URL + "#site", "url": SITE_URL, "name": BRAND, "inLanguage": "ar-EG"},
             catalog_ld(PRODUCTS, SITE_URL), faq_ld(FAQ)]
    return layout(title="مهمات حريق ومحابس ومواسير في القاهرة | علاء حميدة للتوريدات",
                  desc="توريد رشاشات ومحابس حريق UL-FM، محابس مياه وغاز، مواسير سيملس ووصلات وعدادات ضغط في القاهرة ومصر. اطلب عرض سعر واتساب 01202762223.",
                  path="", base="", body=body, graph=graph)


def category(c):
    ps = [p for p in PRODUCTS if p["cat"] == c["id"]]
    others = "".join(f'<a class="btn ghost" href="../{o["id"]}/">{E(o["name"])}</a>' for o in CATEGORIES if o["id"] != c["id"])
    body = f'''<section class="page-head c-{c["id"]}"><div class="grid-bg" aria-hidden="true"></div><div class="wrap"><nav class="crumbs" aria-label="مسار الصفحة"><a href="../">الرئيسية</a> / <span>{E(c["name"])}</span></nav>
<h1>{E(c["name"])} في القاهرة</h1><p class="sub">{E(c["desc"]).replace("UL-FM", "<bdi class=nw>UL-FM</bdi>")}</p><div class="row"><a class="btn wa big" href="{wa("السلام عليكم، محتاج عرض سعر من قسم " + c["name"])}" target="_blank" rel="noopener">{icon("wa")}<span>اطلب عرض سعر</span></a></div></div></section>
<section class="sec alt"><div class="wrap"><h2>{E(c["lead"])}</h2><div class="products">{"".join(card(p, "../", i) for i, p in enumerate(ps))}</div></div></section>
<section class="sec"><div class="wrap center"><h2>أقسام أخرى</h2><div class="row mid">{others}</div></div></section>{cta()}'''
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
    write("site.webmanifest", json.dumps({"name": BRAND, "short_name": "علاء حميدة", "lang": "ar", "dir": "rtl", "start_url": "./", "display": "standalone",
          "background_color": "#0a0d13", "theme_color": "#0a0d13", "icons": [{"src": "assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, ensure_ascii=False, indent=1))
    write("404.html", layout(title="الصفحة غير موجودة | " + BRAND, desc="الصفحة غير موجودة", path="404.html", base="/marwan-hemida/",
          body='<section class="page-head"><div class="wrap center"><h1>404</h1><p class="sub">الصفحة دي مش موجودة.</p><a class="btn wa big" href="/marwan-hemida/">ارجع للرئيسية</a></div></section>', graph=[org_ld()])
          .replace('content="index,follow,max-image-preview:large"', 'content="noindex"'))
    write(".nojekyll", "")
    print("built", len(urls), "pages,", len(PRODUCTS), "products")


if __name__ == "__main__":
    main()
