#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
X NEWS — مولّد الصفحات الثابتة
يقرأ data/articles.json ويكتب صفحات HTML كاملة (المحتوى مكتوب جوه الـHTML).
التشغيل:  python3 generate.py
"""
import json, os, re, html, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE_URL = "https://xnews-eg.github.io/xnews/"
DATA = json.load(open(os.path.join(ROOT, "data/articles.json"), encoding="utf-8"))
SITE = DATA["site"]
CATS = DATA["categories"]
ARTS = DATA["articles"]

_prices_path = os.path.join(ROOT, "data/prices.json")
PRICES = json.load(open(_prices_path, encoding="utf-8")) if os.path.exists(_prices_path) else None

_videos_path = os.path.join(ROOT, "data/videos.json")
VIDEOS = json.load(open(_videos_path, encoding="utf-8")) if os.path.exists(_videos_path) else {"items": []}
EXT_VIDEOS = VIDEOS.get("items", [])

AR_MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو",
             "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
AR_DAYS = ["الأحد", "الاثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة", "السبت"]

ICON = {
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "close": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    "chev": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 6l-6 6 6 6"/></svg>',
    "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5"/><path d="M5.5 9.5V20h13V9.5"/></svg>',
    "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M13 2 4.5 13.5H11L10 22l8.5-11.5H12z"/></svg>',
    "video": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><rect x="3" y="6" width="12.5" height="12" rx="2.5"/><path d="m15.5 11 5-2.8v7.6l-5-2.8z"/></svg>',
    "smile": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M8.5 14.5a4.5 4.5 0 0 0 7 0"/><path d="M9 9.5h.01M15 9.5h.01"/></svg>',
    "more": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M4 8h16M4 15h16"/></svg>',
    "play": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13l11-6.5z"/></svg>',
    "comment": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M21 12a8 8 0 0 1-8 8H8l-4 3v-5.4A8 8 0 0 1 13 4a8 8 0 0 1 8 8z"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7.5V12l3 1.8"/></svg>',
}


def esc(t):
    return html.escape(str(t), quote=True)


def plural(n, one, two, few, many):
    if n == 1: return one
    if n == 2: return two
    if 3 <= n <= 10: return "%d %s" % (n, few)
    return "%d %s" % (n, many)


def fmt_date(iso, with_time=False):
    d = datetime.datetime.fromisoformat(iso)
    out = "%s %d %s %d" % (AR_DAYS[(d.weekday() + 1) % 7], d.day, AR_MONTHS[d.month - 1], d.year)
    if with_time:
        h = d.hour % 12 or 12
        out += " — %d:%02d %s" % (h, d.minute, "ص" if d.hour < 12 else "م")
    return out


def time_ago(iso):
    diff = int((datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(iso)).total_seconds())
    if diff < 60: return "الآن"
    m = diff // 60
    if m < 60: return "منذ " + plural(m, "دقيقة", "دقيقتين", "دقائق", "دقيقة")
    h = m // 60
    if h < 24: return "منذ " + plural(h, "ساعة", "ساعتين", "ساعات", "ساعة")
    d = h // 24
    if d < 30: return "منذ " + plural(d, "يوم", "يومين", "أيام", "يوم")
    return fmt_date(iso)


def body_words(a):
    return len(re.sub(r"^[#>*]\s*", "", " ".join(a["body"]), flags=re.M).split())


def read_minutes(a):
    return max(1, round(body_words(a) / 180))


def read_label(a):
    m = read_minutes(a)
    if m == 1: return "دقيقة قراءة"
    if m == 2: return "دقيقتين قراءة"
    if m <= 10: return "%d دقائق قراءة" % m
    return "%d دقيقة قراءة" % m


def comments_label(n):
    if not n: return "بدون تعليقات"
    if n == 1: return "تعليق واحد"
    if n == 2: return "تعليقان"
    if n <= 10: return "%d تعليقات" % n
    return "%d تعليقًا" % n


def cat_of(key):
    for c in CATS:
        if c["key"] == key:
            return c
    return {"key": key, "label": key, "title": key, "desc": ""}


def art_url(a): return "article-%s.html" % a["id"]
def cat_url(k): return "category-%s.html" % k


def body_html(a):
    out, lst = [], []
    def flush():
        if lst:
            out.append("<ul>" + "".join(lst) + "</ul>")
            lst.clear()
    for block in a["body"]:
        b = block.strip()
        if b.startswith("* "):
            lst.append("<li>" + esc(b[2:]) + "</li>")
            continue
        flush()
        if b.startswith("## "):
            out.append("<h2>" + esc(b[3:]) + "</h2>")
        elif b.startswith("> "):
            out.append("<blockquote>" + esc(b[2:]) + "</blockquote>")
        else:
            out.append("<p>" + esc(b) + "</p>")
    flush()
    return "".join(out)


# ---------------------------------------------------------------- components
def card_html(a):
    c = cat_of(a["category"])
    return (
        '<article class="card">'
        '<a class="card__media" href="%s" aria-label="%s"><img src="%s" alt="%s" loading="lazy" decoding="async"></a>'
        '<div class="card__meta"><a class="card__cat" href="%s">%s</a><span class="card__time">%s</span></div>'
        '<h3 class="card__title"><a href="%s">%s</a></h3>'
        '<p class="card__ex">%s</p>'
        '<div class="card__foot">%s<span>%s</span></div>'
        "</article>"
    ) % (art_url(a), esc(a["title"]), a["image"], esc(a["title"]), cat_url(c["key"]), esc(c["label"]),
         time_ago(a["date"]), art_url(a), esc(a["title"]), esc(a["summary"]), ICON["comment"], esc(comments_label(a.get("comments"))))


def hero_html(a):
    c = cat_of(a["category"])
    return (
        '<a class="hero" href="%s">'
        '<img src="%s" alt="%s" fetchpriority="high">'
        '<span class="badge hero__badge">%s</span>'
        '<div class="hero__body"><h1 class="hero__title">%s</h1>'
        '<p class="hero__ex">%s</p>'
        '<div class="hero__meta"><span>%s</span><span class="sep">•</span><span>%s</span>'
        '<span class="sep">•</span><span>%s</span></div></div></a>'
    ) % (art_url(a), a["image"], esc(a["title"]), esc(c["label"]), esc(a["title"]),
         esc(a["summary"]), esc(a["author"]), time_ago(a["date"]), read_label(a))


def video_html(a):
    return (
        '<a class="vcard" href="%s"><img src="%s" alt="%s" loading="lazy" decoding="async">'
        '<span class="vcard__time">%s</span><span class="vcard__play">%s</span>'
        '<span class="vcard__title">%s</span></a>'
    ) % (art_url(a), a["image"], esc(a["title"]), esc(a.get("duration") or "فيديو"), ICON["play"], esc(a["title"]))


def ext_video_html(v):
    return (
        '<a class="vcard vcard--ext" href="%s" target="_blank" rel="noopener nofollow">'
        '<img src="%s" alt="%s" loading="lazy" decoding="async">'
        '<span class="vcard__src">%s</span><span class="vcard__play">%s</span>'
        '<span class="vcard__title">%s</span></a>'
    ) % (esc(v["url"]), esc(v["thumb"]), esc(v["title"]), esc(v["source"]), ICON["play"], esc(v["title"]))


def ranked_html(items):
    return "".join(
        '<li><span class="ranked__num">%d</span><div><a class="ranked__title" href="%s">%s</a>'
        '<span class="ranked__time">%s</span></div></li>'
        % (i + 1, art_url(a), esc(a["title"]), time_ago(a["date"]))
        for i, a in enumerate(items))


def trends_html():
    counts = {}
    for a in ARTS:
        for t in a.get("tags", []):
            counts[t] = counts.get(t, 0) + 1
    top = sorted(counts, key=lambda k: -counts[k])[:6]
    return "".join('<a href="search.html?q=%s">#%s</a>' % (esc(t.replace(" ", "_")), esc(t.replace(" ", "_"))) for t in top)


def breaking_inner():
    items = "".join('<a href="search.html?q=%s">%s</a>' % (esc(t), esc(t)) for t in DATA["breaking_ticker"])
    return items + items


SIDEBAR = """      <aside class="sidebar">
        <div class="panel">
          <h2 class="panel__title">الأكثر قراءة</h2>
          <ol class="ranked">%s</ol>
        </div>
        <div class="panel">
          <h2 class="panel__title">ترندات مصر الآن</h2>
          <div class="trends">%s</div>
        </div>
        <div class="newsletter" id="newsletter">
          <span class="newsletter__kicker">نشرة X NEWS</span>
          <h2 class="newsletter__title">الموجز الصباحي — قريبًا</h2>
          <p class="newsletter__text">بنجهّز نشرة صباحية مختصرة من تحرير X News. الاشتراك هيفتح أول ما نربط خدمة البريد، ومش بناخد أي بريد دلوقتي.</p>
          <p class="newsletter__msg" id="newsletter-msg">الاشتراك مش مفعّل لسه.</p>
        </div>
        <div class="ad"><span>مساحة إعلانية</span><span>300 × 250</span></div>
      </aside>"""


def nav_html(active_key):
    items = [("home", "الرئيسية", "index.html")] + [(c["key"], c["label"], cat_url(c["key"])) for c in CATS] + [("prices", "الأسعار", "prices.html")]
    return "".join(
        '<a href="%s" class="%s">%s</a>' % (href, "is-active" if k == active_key else "", label)
        for k, label, href in items)


def chips_html(active_key):
    items = [("home", "الرئيسية", "index.html")] + [(c["key"], c["label"], cat_url(c["key"])) for c in CATS] + [("prices", "الأسعار", "prices.html")]
    return "".join(
        '<a href="%s" class="%s">%s</a>' % (href, "is-active" if k == active_key else "", label)
        for k, label, href in items)


def shell(title, desc, canonical, og_image, og_type, body, active_key):
    today = fmt_date(datetime.datetime.now().isoformat())
    return """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="theme-color" content="#e01b2c">
<link rel="canonical" href="%(canonical)s">
<meta property="og:site_name" content="X NEWS">
<meta property="og:locale" content="ar_EG">
<meta property="og:type" content="%(og_type)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:image" content="%(og_image)s">
<meta property="og:url" content="%(canonical)s">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/cairo-arabic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body data-page="static">
<a class="sr-only" href="#main">تخطَّ إلى المحتوى</a>

<div class="topbar">
  <div class="wrap">
    <div class="topbar__meta">
      <span>%(today)s</span><span class="sep">•</span>
      <span>%(city)s %(temp)s</span><span class="sep">•</span>
      <a class="topbar__live" href="category-breaking.html"><span class="live-dot"></span>عاجل مباشر</a>
    </div>
    <div class="topbar__socials">
      <a href="contact.html">تليجرام</a><a href="contact.html">فيسبوك</a><a href="contact.html">X</a>
      <a href="#newsletter">النشرة البريدية (قريبًا)</a>
    </div>
  </div>
</div>

<header class="header">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="X NEWS — الصفحة الرئيسية">
      <span class="logo__mark">X</span>
      <span class="logo__text"><span class="logo__name">NEWS</span><span class="logo__tag">أخبار على مدار الساعة</span></span>
    </a>
    <div class="header__search">
      <form class="searchbox" action="search.html" method="get" role="search">
        %(search_icon)s
        <input type="search" name="q" placeholder="ابحث في X News" aria-label="ابحث في X News">
      </form>
    </div>
    <div class="header__actions">
      <a class="btn btn--red" href="#newsletter">النشرة قريبًا</a>
    </div>
    <button class="iconbtn iconbtn--menu" type="button" data-drawer-toggle aria-label="القائمة">%(menu_icon)s</button>
    <a class="iconbtn iconbtn--search" href="search.html" aria-label="بحث">%(search_icon)s</a>
  </div>
</header>

<nav class="nav" aria-label="أقسام الموقع"><div class="wrap">%(nav)s</div></nav>
<div class="chips" aria-label="أقسام الموقع">%(chips)s</div>

<div class="breaking">
  <div class="wrap">
    <span class="breaking__label"><span class="live-dot"></span>عاجل</span>
    <div class="breaking__track"><div class="breaking__inner">%(ticker)s</div></div>
    <span class="breaking__stamp">آخر تحديث <span id="clock"></span></span>
  </div>
</div>

%(body)s

<footer class="footer">
  <div class="wrap">
    <div class="footer__grid">
      <div>
        <a class="logo" href="index.html">
          <span class="logo__mark">X</span>
          <span class="logo__text"><span class="logo__name">NEWS</span><span class="logo__tag">أخبار على مدار الساعة</span></span>
        </a>
        <p class="footer__about">موقع إخباري عربي مستقل، يغطي أخبار مصر والعالم السياسية والاقتصادية وتغطيات رياضية، وطرايف.</p>
        <div class="footer__socials">
          <a href="contact.html" aria-label="فيسبوك"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.5 22v-8h2.8l.4-3.2h-3.2V8.6c0-.9.3-1.6 1.6-1.6h1.7V4.1c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.5-4 4.1v2.7H7.5V14h2.9v8z"/></svg></a>
          <a href="contact.html" aria-label="إكس"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.5 3h3l-6.6 7.6L21.8 21h-5.9l-4.6-6-5.3 6H3l7-8L2.6 3h6l4.2 5.5zm-1 16h1.7L7.4 4.7H5.6z"/></svg></a>
          <a href="contact.html" aria-label="تليجرام"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M21.7 4.3 2.9 11.5c-.9.3-.9 1.5.1 1.8l4.4 1.3 1.7 5.2c.2.7 1.1.9 1.6.3l2.4-2.6 4.5 3.3c.6.4 1.4.1 1.6-.6l3-14.6c.2-.9-.7-1.6-1.5-1.3z"/></svg></a>
          <a href="contact.html" aria-label="واتساب"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.5 15.2L2 22l4.9-1.4A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.2 1.2-1.7 1.2-.5.1-1 .1-1.6-.1a11 11 0 0 1-3.3-1.9 12 12 0 0 1-2.4-3c-.3-.5-.6-1.2-.6-1.8 0-.7.3-1.3.7-1.7.2-.2.4-.3.6-.3h.5c.2 0 .4 0 .6.4l.8 1.9c.1.2 0 .4-.1.6l-.4.5c-.1.2-.3.3-.1.6.2.4.8 1.3 1.6 2 1 .9 1.8 1.2 2.1 1.3.2.1.4 0 .5-.1l.7-.8c.2-.2.3-.2.5-.1l1.8.9c.2.1.3.2.4.3 0 .2 0 .9-.2 1.4z"/></svg></a>
        </div>
      </div>
      <div class="footer__col"><h4>الأقسام</h4>%(foot_cats)s</div>
      <div class="footer__col"><h4>المزيد</h4>
        <a href="category-trending.html">ترند</a><a href="category-odd.html">طرايف</a>
        <a href="prices.html">أسعار العملات والذهب</a>
        <a href="category-video.html">فيديو</a><a href="category.html">كل الأخبار</a>
      </div>
      <div class="footer__col"><h4>عن الموقع</h4>
        <a href="about.html">من نحن</a><a href="privacy.html">سياسة الخصوصية</a>
        <a href="contact.html">اتصل بنا</a><a href="contact.html">الإعلان معنا</a>
        <a dir="ltr" href="mailto:doma0150754@gmail.com">doma0150754@gmail.com</a>
      </div>
    </div>
    <div class="footer__bottom">
      <span>© 2026 X NEWS — جميع الحقوق محفوظة</span>
      <span><a href="privacy.html">سياسة الخصوصية</a> · <a href="about.html">شروط الاستخدام</a></span>
    </div>
  </div>
</footer>

<nav class="tabbar" aria-label="تنقل سريع">
  <div class="tabbar__inner">
    <a href="index.html" class="%(tab_home)s">%(home_icon)s<span>الرئيسية</span></a>
    <a href="category-breaking.html" class="%(tab_breaking)s">%(bolt_icon)s<span>عاجل</span></a>
    <a href="category-video.html" class="%(tab_video)s">%(video_icon)s<span>فيديو</span></a>
    <a href="category-odd.html" class="%(tab_odd)s">%(smile_icon)s<span>طرايف</span></a>
    <button type="button" data-drawer-toggle aria-label="المزيد">%(more_icon)s<span>المزيد</span></button>
  </div>
</nav>

<div class="drawer" id="drawer" role="dialog" aria-modal="true" aria-label="قائمة الأقسام">
  <div class="drawer__panel">
    <div class="drawer__head">
      <span class="drawer__title">الأقسام</span>
      <button class="drawer__close" type="button" data-drawer-toggle aria-label="إغلاق">%(close_icon)s</button>
    </div>
    <nav>%(nav)s</nav>
    <div class="drawer__actions">
      <a class="btn btn--red" href="#newsletter">النشرة قريبًا</a>
    </div>
  </div>
</div>

<script src="assets/js/app.js" defer></script>
</body>
</html>
""" % dict(
        title=esc(title), desc=esc(desc), canonical=SITE_URL + canonical, og_image=SITE_URL + og_image,
        og_type=og_type, today=today, city=SITE["city"], temp=SITE["temp"],
        search_icon=ICON["search"], menu_icon=ICON["menu"], close_icon=ICON["close"], more_icon=ICON["more"],
        home_icon=ICON["home"], bolt_icon=ICON["bolt"], video_icon=ICON["video"], smile_icon=ICON["smile"],
        nav=nav_html(active_key), chips=chips_html(active_key), ticker=breaking_inner(), body=body,
        foot_cats="".join('<a href="%s">%s</a>' % (cat_url(c["key"]), esc(c["label"])) for c in CATS[:5]),
        tab_home="is-active" if active_key == "home" else "",
        tab_breaking="is-active" if active_key == "breaking" else "",
        tab_video="is-active" if active_key == "video" else "",
        tab_odd="is-active" if active_key == "odd" else "",
    )


def most_read():
    return ranked_html(sorted(ARTS, key=lambda a: -(a.get("views") or 0))[:5])



# ---------------------------------------------------------------- prices
def _num(v):
    if v is None:
        return "—"
    if isinstance(v, (int, float)) and abs(float(v) - round(float(v))) < 1e-9:
        return "{:,}".format(int(round(float(v))))
    return "{:,.2f}".format(v)


def prices_ready():
    return bool(PRICES and (PRICES.get("currencies") or PRICES.get("gold_rates")))


def prices_stamp():
    if not PRICES:
        return "آخر تحديث غير متاح"
    return PRICES.get("updated_label") or "آخر تحديث غير متاح"


def _rate(v):
    if v is None:
        return "—"
    return "{:,.2f}".format(float(v))


def bank_usd():
    return (PRICES or {}).get("bank_usd") or {}


def _ar_time(t):
    try:
        h, m = [int(x) for x in str(t).split(":")[:2]]
    except Exception:
        return str(t or "")
    suffix = "ص" if h < 12 else "م"
    h12 = h % 12 or 12
    return "%d:%02d %s" % (h12, m, suffix)


def bank_usd_time():
    bu = bank_usd()
    if not bu:
        return ""
    return _ar_time(bu.get("updated_time"))


def other_currencies():
    return [c for c in (PRICES or {}).get("currencies", []) if c.get("code") != "USD"]


def prices_sources_line():
    parts = []
    bu = bank_usd()
    if bu:
        parts.append(esc(bu.get("source") or ""))
    if PRICES and PRICES.get("currency"):
        parts.append(esc(PRICES["currency"]["source"]))
    if PRICES and PRICES.get("gold"):
        parts.append(esc(PRICES["gold"]["source"]))
    return " و".join([p for p in parts if p])


def gold_unit(g):
    return "جنيه / قطعة" if g["label"] == "الجنيه الذهب" else "جنيه / جرام"


def prices_strip():
    if not prices_ready():
        return ""
    cards = []
    bu = bank_usd()
    if bu:
        cards.append(
            '<div class="pcard pcard--fx">'
            '<span class="pcard__name">الدولار في البنوك</span>'
            '<span class="pcard__row"><span class="pcard__k">شراء</span><span class="pcard__v">من %s إلى %s</span></span>'
            '<span class="pcard__row"><span class="pcard__k">بيع</span><span class="pcard__v">من %s إلى %s</span></span>'
            '<span class="pcard__unit">الأكثر شيوعًا %s / %s · %s</span>'
            '</div>' % (_rate(bu.get("buy_min")), _rate(bu.get("buy_max")),
                         _rate(bu.get("sell_min")), _rate(bu.get("sell_max")),
                         _rate((bu.get("typical") or {}).get("buy")), _rate((bu.get("typical") or {}).get("sell")),
                         esc(bank_usd_time())))
    cbe_date = esc(((PRICES.get("currency") or {}).get("data_date")) or "")
    for c in other_currencies():
        cards.append(
            '<div class="pcard">'
            '<span class="pcard__name">%s</span>'
            '<span class="pcard__row"><span class="pcard__k">شراء</span><span class="pcard__v">%s</span></span>'
            '<span class="pcard__row"><span class="pcard__k">بيع</span><span class="pcard__v">%s</span></span>'
            '<span class="pcard__unit">%s</span>'
            '</div>' % (esc(c["name"]), _num(c["buy"]), _num(c["sell"]), ("متوسط المركزي — " + cbe_date) if cbe_date else "متوسط المركزي"))
    cur = "".join(cards)
    gold = "".join(
        '<div class="pcard pcard--gold">'
        '<span class="pcard__name">%s</span>'
        '<span class="pcard__v pcard__v--big">%s</span>'
        '<span class="pcard__unit">%s</span>'
        '</div>' % (esc(g["label"]), _num(g["price"]), gold_unit(g))
        for g in PRICES["gold_rates"])
    note = "الدولار: أسعار شراء وبيع البنوك حتى %s. بقية العملات: متوسط البنك المركزي، بيانات %s." % (esc(bank_usd_time()), esc(cbe_date))
    return """<section class="prices" aria-label="أسعار العملات والذهب">
      <div class="prices__head">
        <h2 class="prices__title">أسعار العملات والذهب</h2>
        <a class="prices__more" href="prices.html">التفاصيل %(chev)s</a>
      </div>
      <div class="prices__grid">%(cur)s</div>
      <div class="prices__grid prices__grid--gold">%(gold)s</div>
      <p class="prices__note">المصدر: %(src)s | %(stamp)s. %(note)s <a href="prices.html">تفاصيل ومصادر</a></p>
    </section>""" % dict(chev=ICON["chev"], cur=cur, gold=gold, src=prices_sources_line(), stamp=esc(prices_stamp()), note=note)

# ---------------------------------------------------------------- pages
def build_home():
    arts = sorted(ARTS, key=lambda a: a["date"], reverse=True)
    hero = next((a for a in arts if a.get("featured")), arts[0])
    rest = [a for a in arts if a["id"] != hero["id"]]
    latest = rest[:6]
    videos = [a for a in arts if a.get("video")][:3]
    ext_videos = [] if videos else EXT_VIDEOS[:3]
    odds = [a for a in arts if a["category"] == "odd"]
    odd_big, odd_minis = odds[0], odds[1:3]

    body = """<main class="page" id="main">
  <div class="wrap">
    %(prices)s
    <div class="layout">
      <div class="main-col">
        %(hero)s

        <section class="section">
          <div class="section__head">
            <h2 class="section__title">أحدث الأخبار</h2>
            <a class="section__more" href="category.html">عرض الكل %(chev)s</a>
          </div>
          <div class="grid">%(latest)s</div>
        </section>

        <section class="section">
          <div class="section__head">
            <h2 class="section__title">فيديو</h2>
            <a class="section__more" href="category-video.html">كل الفيديوهات %(chev)s</a>
          </div>
          <div class="vgrid">%(videos)s</div>
          %(vnote)s
        </section>

        <section class="section">
          <div class="odd">
            <div class="section__head">
              <h2 class="section__title">طرايف</h2>
              <span class="section__sub">حاجات تخفف دم</span>
              <a class="section__more" href="category-odd.html">المزيد %(chev)s</a>
            </div>
            <div class="odd__grid">
              <div class="odd__list">%(minis)s</div>
              <div>
                <a class="bigcard" href="%(big_url)s">
                  <img src="%(big_img)s" alt="%(big_title)s" loading="lazy" decoding="async">
                  <div class="bigcard__body">
                    <span class="bigcard__pill">طرايف</span>
                    <h3 class="bigcard__title">%(big_title)s</h3>
                    <div class="bigcard__meta">%(big_meta)s</div>
                  </div>
                </a>
              </div>
            </div>
          </div>
        </section>
      </div>
%(sidebar)s
    </div>
  </div>
</main>""" % dict(
        prices=prices_strip(), hero=hero_html(hero), latest="".join(card_html(a) for a in latest),
        videos=("".join(video_html(a) for a in videos) if videos else
                ("".join(ext_video_html(v) for v in ext_videos) if ext_videos else
                 '<div class="empty"><strong>قسم الفيديو هيفتح قريب</strong>بنجهّز أول دفعة فيديوهات من غرفة الأخبار.</div>')),
        vnote=('<p class="vnote">%s</p>' % esc(VIDEOS.get("note", ""))) if ext_videos else "", chev=ICON["chev"],
        minis="".join('<a class="mini" href="%s"><span class="mini__pill">طرايف</span>'
                      '<span class="mini__title">%s</span><span class="mini__time">%s</span></a>'
                      % (art_url(a), esc(a["title"]), time_ago(a["date"])) for a in odd_minis),
        big_url=art_url(odd_big), big_img=odd_big["image"], big_title=esc(odd_big["title"]),
        big_meta="%s • %s" % (time_ago(odd_big["date"]), read_label(odd_big)),
        sidebar=SIDEBAR % (most_read(), trends_html()),
    )
    return shell("X NEWS — أخبار على مدار الساعة", SITE["description"], "index.html",
                 hero["image"], "website", body, "home")


def build_category(cat):
    arts = sorted([a for a in ARTS if a["category"] == cat["key"]], key=lambda a: a["date"], reverse=True)
    others = [a for a in sorted(ARTS, key=lambda a: a["date"], reverse=True) if a["category"] != cat["key"]][:3]
    extra = ""
    if len(arts) < 3 and others:
        extra = ('<section class="section"><div class="section__head">'
                 '<h2 class="section__title">أخبار من أقسام تانية</h2>'
                 '<a class="section__more" href="category.html">كل الأخبار%s</a></div>'
                 '<div class="grid">%s</div></section>') % (ICON["chev"], "".join(card_html(a) for a in others))
    grid = "".join(card_html(a) for a in arts) if arts else \
        '<div class="empty"><strong>مفيش أخبار هنا لسه</strong>القسم ده فاضي حاليًا.</div>'
    count_txt = plural(len(arts), "خبر واحد", "خبران", "أخبار", "خبرًا")
    gridcls = "grid"
    if cat["key"] == "video" and EXT_VIDEOS:
        gridcls = "videopage"
        grid = '<div class="vgrid">%s</div><p class="vnote">%s</p>' % (
            "".join(ext_video_html(v) for v in EXT_VIDEOS), esc(VIDEOS.get("note", "")))
        count_txt = plural(len(EXT_VIDEOS), "فيديو واحد", "فيديوهان", "فيديوهات", "فيديو")
        extra = ""

    body = """<main class="page" id="main">
  <div class="wrap">
    <div class="pagehead">
      <div class="breadcrumb"><a href="index.html">الرئيسية</a>%(chev)s<span>%(title)s</span></div>
      <h1>%(title)s</h1>
      <p>%(desc)s</p>
      <div class="pagehead__count">%(count)s</div>
    </div>
    <div class="layout">
      <div class="main-col">
        <div class="%(gridcls)s">%(grid)s</div>
        %(extra)s
      </div>
%(sidebar)s
    </div>
  </div>
</main>""" % dict(chev=ICON["chev"], title=esc(cat["title"]), desc=esc(cat["desc"]),
                   count=count_txt,
                   grid=grid, gridcls=gridcls, extra=extra, sidebar=SIDEBAR % (most_read(), trends_html()))
    return shell(cat["title"] + " — X NEWS", cat["desc"], cat_url(cat["key"]),
                 (arts[0]["image"] if arts else (EXT_VIDEOS[0]["thumb"] if cat["key"] == "video" and EXT_VIDEOS else "assets/img/cairo.jpg")), "website", body, cat["key"])


def build_all_news():
    arts = sorted(ARTS, key=lambda a: a["date"], reverse=True)
    body = """<main class="page" id="main">
  <div class="wrap">
    <div class="pagehead">
      <div class="breadcrumb"><a href="index.html">الرئيسية</a>%(chev)s<span>كل الأخبار</span></div>
      <h1>كل الأخبار</h1>
      <p>كل ما نشره X News مرتبًا من الأحدث للأقدم.</p>
      <div class="pagehead__count">%(count)s</div>
    </div>
    <div class="layout">
      <div class="main-col"><div class="grid">%(grid)s</div></div>
      %(sidebar)s
    </div>
  </div>
</main>""" % dict(chev=ICON["chev"], count=plural(len(arts), "خبر واحد", "خبران", "أخبار", "خبرًا"),
                   grid="".join(card_html(a) for a in arts), sidebar=SIDEBAR % (most_read(), trends_html()))
    return shell("كل الأخبار — X NEWS", "كل ما نشره X News مرتبًا من الأحدث للأقدم.",
                 "category.html", "assets/img/cairo.jpg", "website", body, "all")


def build_article(a):
    c = cat_of(a["category"])
    related = [x for x in ARTS if x["id"] != a["id"] and x["category"] == a["category"]]
    if len(related) < 3:
        related += [x for x in ARTS if x["id"] != a["id"] and x not in related]
    related = related[:3]
    url = SITE_URL + art_url(a)
    share_txt = esc(a["title"])

    body = """<main class="page" id="main">
  <div class="wrap">
    <div class="layout">
      <div class="main-col">
        <div class="breadcrumb"><a href="index.html">الرئيسية</a>%(chev)s<a href="%(cat_url)s">%(cat)s</a>%(chev)s<span>الخبر</span></div>
        <div class="article">
          <a class="badge article__badge" href="%(cat_url)s">%(cat)s</a>
          <h1>%(title)s</h1>
          <p class="article__lead">%(summary)s</p>
          <div class="article__meta">
            <span class="article__author"><span class="article__avatar">%(initial)s</span>%(author)s</span>
            <span>%(date)s</span><span>•</span><span>%(read)s</span>
          </div>
          <figure class="article__figure">
            <img src="%(image)s" alt="%(title)s">
            <figcaption class="article__caption">صورة: %(credit)s</figcaption>
          </figure>
          <div class="article__body">%(body)s</div>
          %(source_block)s
          <div class="tags">%(tags)s</div>
          <div class="share">
            <span class="share__label">شارك الخبر</span>
            <a href="https://wa.me/?text=%(share)s%%20%(enc_url)s" target="_blank" rel="noopener" aria-label="واتساب"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.5 15.2L2 22l4.9-1.4A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.2 1.2-1.7 1.2-.5.1-1 .1-1.6-.1a11 11 0 0 1-3.3-1.9 12 12 0 0 1-2.4-3c-.3-.5-.6-1.2-.6-1.8 0-.7.3-1.3.7-1.7.2-.2.4-.3.6-.3h.5c.2 0 .4 0 .6.4l.8 1.9c.1.2 0 .4-.1.6l-.4.5c-.1.2-.3.3-.1.6.2.4.8 1.3 1.6 2 1 .9 1.8 1.2 2.1 1.3.2.1.4 0 .5-.1l.7-.8c.2-.2.3-.2.5-.1l1.8.9c.2.1.3.2.4.3 0 .2 0 .9-.2 1.4z"/></svg></a>
            <a href="https://www.facebook.com/sharer/sharer.php?u=%(enc_url)s" target="_blank" rel="noopener" aria-label="فيسبوك"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.5 22v-8h2.8l.4-3.2h-3.2V8.6c0-.9.3-1.6 1.6-1.6h1.7V4.1c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.5-4 4.1v2.7H7.5V14h2.9v8z"/></svg></a>
            <a href="https://twitter.com/intent/tweet?text=%(share)s&amp;url=%(enc_url)s" target="_blank" rel="noopener" aria-label="إكس"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.5 3h3l-6.6 7.6L21.8 21h-5.9l-4.6-6-5.3 6H3l7-8L2.6 3h6l4.2 5.5zm-1 16h1.7L7.4 4.7H5.6z"/></svg></a>
            <a href="https://t.me/share/url?url=%(enc_url)s&amp;text=%(share)s" target="_blank" rel="noopener" aria-label="تليجرام"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M21.7 4.3 2.9 11.5c-.9.3-.9 1.5.1 1.8l4.4 1.3 1.7 5.2c.2.7 1.1.9 1.6.3l2.4-2.6 4.5 3.3c.6.4 1.4.1 1.6-.6l3-14.6c.2-.9-.7-1.6-1.5-1.3z"/></svg></a>
          </div>
        </div>
        <section class="section">
          <div class="section__head"><h2 class="section__title">أخبار ذات صلة</h2>
            <a class="section__more" href="%(cat_url)s">كل %(cat)s%(chev)s</a></div>
          <div class="grid">%(related)s</div>
        </section>
      </div>
%(sidebar)s
    </div>
  </div>
</main>""" % dict(chev=ICON["chev"], cat_url=cat_url(c["key"]), cat=esc(c["label"]), title=esc(a["title"]),
                   summary=esc(a["summary"]), initial=esc(a["author"][:1]), author=esc(a["author"]),
                   date=fmt_date(a["date"], True), read=read_label(a), image=a["image"],
                   credit=esc(a.get("image_credit") or "X News"), body=body_html(a),
                   source_block=('<p class="article__source">المصدر: <a href="%s" target="_blank" rel="noopener nofollow">%s</a></p>'
                                 % (esc(a["source_url"]), esc(a.get("source") or "المصدر")) if a.get("source_url") else ""),
                   tags="".join('<a href="search.html?q=%s">#%s</a>' % (esc(t.replace(" ", "_")), esc(t.replace(" ", "_")))
                                for t in a.get("tags", [])),
                   share=share_txt, enc_url=esc(url), related="".join(card_html(x) for x in related),
                   sidebar=SIDEBAR % (most_read(), trends_html()))

    ld = {
        "@context": "https://schema.org", "@type": "NewsArticle", "headline": a["title"],
        "description": a["summary"], "image": [SITE_URL + a["image"]], "datePublished": a["date"],
        "dateModified": a["date"], "author": {"@type": "Person", "name": a["author"]},
        "publisher": {"@type": "Organization", "name": "X NEWS"}, "articleSection": c["label"],
        "mainEntityOfPage": url,
    }
    page = shell(a["title"] + " — X NEWS", a["summary"], art_url(a), a["image"], "article", body, c["key"])
    page = page.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>'
                        % json.dumps(ld, ensure_ascii=False))
    return page


SEARCH_BODY = """<main class="page" id="main">
  <div class="wrap">
    <div class="search-hero">
      <h1>ابحث في X News</h1>
      <form action="search.html" method="get" role="search">
        <input type="search" id="search-input" name="q" placeholder="اكتب كلمة… مثل: القاهرة، الذهب، الأهلي" aria-label="كلمة البحث">
        <button type="submit">ابحث</button>
      </form>
    </div>
    <div id="search-head" class="section__head" style="margin-bottom:6px"></div>
    <div id="search-results"><div class="empty"><strong>اكتب كلمة وابحث</strong>البحث بيشتغل بالجافاسكريبت، وباقي صفحات الموقع بتفتح عادي من غيره.</div></div>
  </div>
</main>"""

ABOUT_BODY = """<main class="page" id="main">
  <div class="wrap">
    <div class="pagehead">
      <div class="breadcrumb"><a href="index.html">الرئيسية</a>CHEV<span>من نحن</span></div>
      <h1>من نحن</h1>
      <p>X News موقع إخباري عربي مستقل، يغطي أخبار مصر والعالم السياسية والاقتصادية وتغطيات رياضية، وطرايف. هدفه يوصلك الخبر في جملة قصيرة، من غير ضجة ولا حشو.</p>
    </div>
    <div class="prose">
      <p>بدأنا X News لأن أغلب الأخبار اللي بنقراها كل يوم أطول مما تحتاج، وأصعب مما تستحق. إحنا بنشتغل على العكس: عنوان واضح، ملخص في سطرين، وتفاصيل كاملة لمن عايز يقرا أكتر.</p>
      <h2>إيه اللي بنغطيه؟</h2>
      <p>بنغطي أخبار مصر والخدمات اللي بتهم الناس كل يوم، الأخبار العربية والدولية، الرياضة، الاقتصاد وأسعار السوق، وكل اللي بيتكلم عنه الناس على السوشيال ميديا. وفي آخر اليوم بنفتح مساحة للطرايف.</p>
      <h2>إزاي بنشتغل؟</h2>
      <p>كل خبر بيخرج من فريق التحرير بمراجعة قبل النشر. لما يكون في رقم أو معلومة أساسية، بنحاول نرجع للمصدر الأصلي ونذكره في الخبر. ولو مش متأكدين من معلومة، بنقول إننا مش متأكدين بدل ما نخمن.</p>
      <h2>التصحيح</h2>
      <p>لو غلطنا في خبر، بنصححه في نفس الصفحة ونوضح إيه اللي اتغير. تقدر تبعتلنا أي تصحيح من صفحة <a href="contact.html">اتصل بنا</a>.</p>
      <h2>الإعلانات</h2>
      <p>الموقع بيتموّل من الإعلانات والرعاية. الإعلان بيظهر في مساحات محددة ومعلّم عليها، ومش بيدخل في صياغة أي خبر.</p>
    </div>
  </div>
</main>"""

CONTACT_BODY = """<main class="page" id="main">
  <div class="wrap">
    <div class="pagehead">
      <div class="breadcrumb"><a href="index.html">الرئيسية</a>CHEV<span>اتصل بنا</span></div>
      <h1>اتصل بنا</h1>
      <p>عندك خبر، تصحيح، أو عايز تعلن معانا؟ البريد الرسمي هو وسيلة التواصل الوحيدة مع تحرير X News.</p>
    </div>
    <div class="contact-grid">
      <div class="contact-card"><span>البريد الإلكتروني</span><strong><a dir="ltr" href="mailto:doma0150754@gmail.com">doma0150754@gmail.com</a></strong></div>
      <div class="contact-card"><span>الإعلان والرعاية</span><strong><a dir="ltr" href="mailto:doma0150754@gmail.com">نفس البريد الرسمي</a></strong></div>
    </div>
    <div class="form-card">
      <h2>راسلنا على الإيميل</h2>
      <p>كل الرسائل بتيجي على البريد الرسمي: <a dir="ltr" href="mailto:doma0150754@gmail.com">doma0150754@gmail.com</a> نموذج إرسال جوه الموقع هيتضاف بعدين، لكن الإيميل شغّال من دلوقتي.</p>
      <p class="form-note">لو عندك خبر عاجل أو تصحيح، اكتب نوع الرسالة في عنوان الإيميل (خبر / تصحيح / إعلان).</p>
    </div>
  </div>
</main>"""

PRIVACY_BODY = """<main class="page" id="main">
  <div class="wrap">
    <div class="pagehead">
      <div class="breadcrumb"><a href="index.html">الرئيسية</a>CHEV<span>سياسة الخصوصية</span></div>
      <h1>سياسة الخصوصية</h1>
      <p>آخر تحديث: ديسمبر 2026</p>
    </div>
    <div class="prose">
      <p>الصفحة دي بتوضح إيه البيانات اللي بنجمعها لما تستخدم X News، وإزاي بنستخدمها.</p>
      <h2>إيه اللي بنجمعه؟</h2>
      <p>في النسخة الحالية، الموقع ثابت ومش بيسجل حساب ولا بيطلب بيانات شخصية للقراءة. النشرة البريدية مش مفعّلة حاليًا، والموقع مش بياخد أي بريد إلكتروني. لما تتفتح، هنوضح هنا إيه البيانات اللي بتتجمع وإزاي توقف الاشتراك.</p>
      <h2>الكوكيز</h2>
      <p>الموقع نفسه مش بيحط كوكيز للتتبع. لو أضفنا إعلانات أو أدوات تحليل بعدين، هنحدّث الصفحة دي وهنوضح إيه اللي بيتجمع.</p>
      <h2>روابط لمواقع تانية</h2>
      <p>بعض الأخبار بتحتوي روابط لمواقع خارجية. إحنا مش مسؤولين عن سياسة الخصوصية في المواقع دي.</p>
      <h2>حقوقك</h2>
      <p>لو عايز تعرف إيه البيانات المسجلة عنك أو تطلب حذف بريدك، ابعتلنا على البريد الرسمي <a dir="ltr" href="mailto:doma0150754@gmail.com">doma0150754@gmail.com</a></p>
      <h2>التواصل</h2>
      <p>لأي سؤال عن الخصوصية أو البيانات في الموقع، وسيلة التواصل الرسمية هي الإيميل: <a dir="ltr" href="mailto:doma0150754@gmail.com">doma0150754@gmail.com</a> صفحة <a href="contact.html">اتصل بنا</a> فيها نفس البيانات.</p>
      <h2>الصور</h2>
      <p>الصور المستخدمة صور حرة من Wikimedia Commons وPexels، ومكتوب مصدر وترخيص كل صورة تحت الخبر.</p>
    </div>
  </div>
</main>"""


def build_prices():
    if not prices_ready():
        body = """<main class="page" id="main"><div class="wrap">
  <div class="pagehead"><div class="breadcrumb"><a href="index.html">الرئيسية</a>%s<span>الأسعار</span></div>
  <h1>أسعار العملات والذهب</h1><p>آخر تحديث غير متاح حاليًا.</p></div></div></main>""" % ICON["chev"]
        return shell("الأسعار — X NEWS", "أسعار العملات والذهب في مصر.", "prices.html",
                     "assets/img/cairo.jpg", "website", body, "prices")

    bu = bank_usd()
    bank_rows = "".join(
        '<tr><td class="pt-name">%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
        % (esc(b.get("name")), _rate(b.get("buy")), _rate(b.get("sell")), esc(_ar_time(b.get("time"))))
        for b in (bu.get("banks") or []))
    bank_panel = ""
    if bu:
        bank_panel = """        <section class="panel prices-page">
          <h2 class="panel__title">الدولار في البنوك</h2>
          <p class="prices-text">شراء من %(bmin)s إلى %(bmax)s، وبيع من %(smin)s إلى %(smax)s. السعر الأكثر شيوعًا بين البنوك %(tb)s للشراء و%(ts)s للبيع، في %(n)s بنكًا. آخر تحديث %(time)s.</p>
          <table class="ptable">
            <thead><tr><th>البنك</th><th>شراء</th><th>بيع</th><th>آخر تحديث</th></tr></thead>
            <tbody>%(rows)s</tbody>
          </table>
          <p class="prices__note">المصدر: <a href="%(url)s" target="_blank" rel="noopener nofollow">%(src)s</a> — %(note)s</p>
        </section>
""" % dict(bmin=_rate(bu.get("buy_min")), bmax=_rate(bu.get("buy_max")), smin=_rate(bu.get("sell_min")),
           smax=_rate(bu.get("sell_max")), tb=_rate((bu.get("typical") or {}).get("buy")),
           ts=_rate((bu.get("typical") or {}).get("sell")), n=esc(str(bu.get("banks_count") or len(bu.get("banks") or []))),
           time=esc(bank_usd_time()), rows=bank_rows, url=esc(bu.get("url") or "#"),
           src=esc(bu.get("source") or "—"), note=esc(bu.get("note") or ""))

    cur_rows = "".join(
        '<tr><td class="pt-name">%s</td><td class="pt-code">%s</td><td>%s</td><td>%s</td></tr>'
        % (esc(c["name"]), esc(c["code"]), _num(c["buy"]), _num(c["sell"]))
        for c in other_currencies())
    gold_rows = "".join(
        '<tr><td class="pt-name">%s</td><td>%s</td><td>%s</td></tr>' % (esc(g["label"]), _num(g["price"]), gold_unit(g))
        for g in PRICES["gold_rates"])
    c = PRICES.get("currency") or {}
    g = PRICES.get("gold") or {}
    body = """<main class="page" id="main">
  <div class="wrap">
    <div class="pagehead">
      <div class="breadcrumb"><a href="index.html">الرئيسية</a>%(chev)s<span>الأسعار</span></div>
      <h1>أسعار العملات والذهب</h1>
      <p>الدولار بأسعار البنوك لحظيًا، وبقية العملات بمتوسط البنك المركزي، وأسعار جرام الذهب في مصر.</p>
      <div class="pagehead__count">%(stamp)s</div>
    </div>
    <div class="layout">
      <div class="main-col">
%(bank_panel)s        <section class="panel prices-page">
          <h2 class="panel__title">بقية العملات مقابل الجنيه المصري</h2>
          <p class="prices-text">متوسط البنك المركزي المصري — بيانات %(cdate)s.</p>
          <table class="ptable">
            <thead><tr><th>العملة</th><th>الكود</th><th>شراء</th><th>بيع</th></tr></thead>
            <tbody>%(cur_rows)s</tbody>
          </table>
          <p class="prices__note">المصدر: <a href="%(cur_url)s" target="_blank" rel="noopener nofollow">%(cur_src)s</a> — %(cur_note)s</p>
        </section>
        <section class="panel prices-page">
          <h2 class="panel__title">أسعار الذهب في مصر</h2>
          <table class="ptable">
            <thead><tr><th>الذهب</th><th>السعر</th><th>الوحدة</th></tr></thead>
            <tbody>%(gold_rows)s</tbody>
          </table>
          <p class="prices__note">المصدر: <a href="%(gold_url)s" target="_blank" rel="noopener nofollow">%(gold_src)s</a> — %(gold_note)s</p>
        </section>
        <section class="panel prices-page">
          <h2 class="panel__title">ملاحظة مهمة</h2>
          <p class="prices-text">سعر الدولار المعروض هو أسعار شراء وبيع البنوك المصرية وقت آخر تحديث، ويختلف من بنك لآخر، أما بقية العملات فهي متوسط البنك المركزي المصري الذي يصدر بياناته بتأخير. أسعار الذهب استرشادية وتختلف من محل صاغة لآخر، وتُحسب على أساس سعر الأونصة العالمية وسعر الدولار قبل إضافة مصنعية أو رسوم.</p>
          <p class="prices-text">يتم تحديث الأسعار مع كل دفعة أخبار، أي أربع مرات في اليوم. وقت آخر تحديث مكتوب أعلى الصفحة وفي بلوك الرئيسية.</p>
        </section>
      </div>
%(sidebar)s
    </div>
  </div>
</main>""" % dict(chev=ICON["chev"], stamp=esc(prices_stamp()), bank_panel=bank_panel, cur_rows=cur_rows, gold_rows=gold_rows,
                   cdate=esc(c.get("data_date") or ""), cur_url=esc(c.get("url") or "#"), cur_src=esc(c.get("source") or "—"),
                   cur_note=esc(c.get("note") or ""), gold_url=esc(g.get("url") or "#"),
                   gold_src=esc(g.get("source") or "—"), gold_note=esc(g.get("note") or ""),
                   sidebar=SIDEBAR % (most_read(), trends_html()))
    return shell("أسعار العملات والذهب اليوم — X NEWS",
                 "أسعار الدولار في البنوك لحظيًا، ومتوسط البنك المركزي لبقية العملات، وأسعار الذهب في مصر، محدثة مع كل دفعة أخبار.",
                 "prices.html", "assets/img/cairo.jpg", "website", body, "prices")


def main():
    out = {}
    out["index.html"] = build_home()
    out["category.html"] = build_all_news()
    out["prices.html"] = build_prices()
    for c in CATS:
        out[cat_url(c["key"])] = build_category(c)
    for a in ARTS:
        out[art_url(a)] = build_article(a)
    out["search.html"] = shell("بحث — X NEWS", "ابحث في كل أخبار X News بالكلمة أو القسم.",
                               "search.html", "assets/img/cairo.jpg", "website", SEARCH_BODY, "search")
    out["about.html"] = shell("من نحن — X NEWS", "مين إحنا وإزاي بنشتغل في X News.",
                              "about.html", "assets/img/cairo.jpg", "website", ABOUT_BODY.replace("CHEV", ICON["chev"]), "static")
    out["contact.html"] = shell("اتصل بنا — X NEWS", "تواصل مع تحرير X News: أخبار، تصحيحات، أو إعلان.",
                                "contact.html", "assets/img/cairo.jpg", "website", CONTACT_BODY.replace("CHEV", ICON["chev"]), "static")
    out["privacy.html"] = shell("سياسة الخصوصية — X NEWS", "سياسة الخصوصية في موقع X News.",
                                "privacy.html", "assets/img/cairo.jpg", "website", PRIVACY_BODY.replace("CHEV", ICON["chev"]), "static")

    for name, content in out.items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(content)

    # sitemap + robots
    urls = ["index.html", "category.html", "prices.html", "search.html", "about.html", "contact.html", "privacy.html"]
    urls += [cat_url(c["key"]) for c in CATS]
    urls += [art_url(a) for a in ARTS]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for a in ARTS:
        sm.append("  <url><loc>%s</loc><lastmod>%s</lastmod></url>"
                  % (SITE_URL + art_url(a), a["date"][:10]))
    for u in urls:
        if u.startswith("article-"):
            continue
        sm.append("  <url><loc>%s</loc></url>" % (SITE_URL + u))
    sm.append("</urlset>")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % SITE_URL)

    # remove old JS-driven pages if any
    for stale in ("article.html", "category-sports-old.html"):
        p = os.path.join(ROOT, stale)
        if os.path.exists(p):
            os.remove(p)

    print("generated %d pages" % len(out))
    print("articles:", len(ARTS), "| categories:", len(CATS))


if __name__ == "__main__":
    main()
