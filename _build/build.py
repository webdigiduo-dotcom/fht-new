# -*- coding: utf-8 -*-
"""Static site generator for Forest Hills at Tala (v3).

Usage (from the v3 folder or anywhere):  python _build/build.py
Writes index.html, the inner pages and stays/<slug>.html next to the assets folder.
"""
import html
import json
import os

from data import *  # noqa: F401,F403  (content lives in data.py)
import pages_home
import pages_inner
import pages_seo
import seo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def esc(s):
    return html.escape(s, quote=True)


BOOK_H = esc(BOOK)

# ---------------------------------------------------------------- icons
ICONS = {
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "arrow-l": '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    "chev": '<path d="M6 9l6 6 6-6"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "check": '<path d="M5 12.5 10 17l9-10"/>',
    "play": '<path class="solid" d="M8 5.5v13l11-6.5Z"/>',
    "guests": '<circle cx="9" cy="8" r="3.2"/><path d="M3 19.5c0-3.2 2.7-5.3 6-5.3s6 2.1 6 5.3"/><circle cx="17" cy="9" r="2.4"/><path d="M16.2 14.3c2.8 0 4.8 1.7 4.8 4.7"/>',
    "bed": '<path d="M3 6v12M21 18v-5a3 3 0 0 0-3-3h-8v5M3 15h18"/><circle cx="6.5" cy="11.5" r="1.6"/>',
    "area": '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M4 10h6v10M14 4v6h6"/>',
    "eye": '<path d="M2.5 12s3.5-6.5 9.5-6.5S21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="2.8"/>',
    "bath": '<path d="M3 12h18v2a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5v-2ZM6 12V6a2 2 0 0 1 4 0M7 19l-1 2M17 19l1 2"/>',
    "pool": '<path d="M2.5 16c2 0 2-1.4 4-1.4s2 1.4 4 1.4 2-1.4 4-1.4 2 1.4 4 1.4 2-1.4 3-1.4M2.5 20c2 0 2-1.4 4-1.4s2 1.4 4 1.4 2-1.4 4-1.4 2 1.4 4 1.4 2-1.4 3-1.4M8 13V5.5a2 2 0 0 1 4 0M15 13V5.5a2 2 0 0 1 4 0M8 9h7"/>',
    "leaf": '<path d="M5 19c0-8.3 6-14 15-14 0 9-5.7 15-15 14Z"/><path d="M5 19 13 11"/>',
    "spa": '<path d="M12 20c-4.4 0-8-2.8-8-7 3.3 0 6.3 2 8 5 1.7-3 4.7-5 8-5 0 4.2-3.6 7-8 7Z"/><path d="M12 18c-2-3-2.2-7.6 0-12 2.2 4.4 2 9 0 12Z"/>',
    "mountain": '<path d="M2.5 19.5 9 9l4 6 2.5-3.5 6 8Z"/><circle cx="17" cy="6" r="2"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.4"/>',
    "scope": '<circle cx="12" cy="12" r="7.5"/><path d="M12 2v5M12 17v5M2 12h5M17 12h5"/>',
    "cave": '<path d="M3 20V12a9 9 0 0 1 18 0v8Z"/><path d="M8.5 20v-5a3.5 3.5 0 0 1 7 0v5"/>',
    "atv": '<circle cx="6" cy="17" r="3.5"/><circle cx="6" cy="17" r=".9"/><circle cx="18" cy="17" r="3.5"/><circle cx="18" cy="17" r=".9"/><path d="M2 13.5c1-2 2.5-3 4-3h12c1.5 0 3 1 4 3M9.5 13.5h5M8.5 10.5l1-2.5h4.5l1.5 2.5M16.5 8.5 18 5.5h2.5"/>',
    "bike": '<circle cx="5.5" cy="16" r="3.5"/><circle cx="18.5" cy="16" r="3.5"/><path d="M5.5 16 9 8h5.5l4 8M9 8l3.5 8h-7M13 5h3"/>',
    "star": '<path d="m12 3 2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.9 6.7 19.4l1.2-6-4.5-4.1 6-.7Z"/>',
    "bird": '<path d="M3 12c3 0 5 1.5 6.5 3.5C11 12 14 8.5 21 7.5c-1 5-4.5 9.5-10.5 10.5C7 18.5 4 16 3 12Z"/><circle cx="16.5" cy="9.6" r=".6"/>',
    "paw": '<circle cx="6.5" cy="10" r="1.8"/><circle cx="10" cy="6" r="1.8"/><circle cx="14" cy="6" r="1.8"/><circle cx="17.5" cy="10" r="1.8"/><path d="M12 11.5c-3 0-5.5 3.5-5.5 5.8 0 1.6 1.4 2.2 2.8 2.2 1.1 0 1.7-.6 2.7-.6s1.6.6 2.7.6c1.4 0 2.8-.6 2.8-2.2 0-2.3-2.5-5.8-5.5-5.8Z"/>',
    "dish": '<path d="M4 15.5a8 8 0 0 1 16 0ZM2.5 18.5h19M12 7.5V5.5M10.5 5.5h3"/>',
    "fire": '<path d="M12 21c-3.9 0-6.5-2.6-6.5-6 0-4.4 4-6.4 4.5-11 3 2 5 4.5 5 7.5 1-.8 1.5-2 1.6-3 1.4 1.5 1.9 3.6 1.9 5.6 0 4-2.6 6.9-6.5 6.9Z"/><path d="M12 21c-1.7 0-2.8-1.2-2.8-2.8 0-2 1.7-2.8 2.8-4.7 1.1 1.9 2.8 2.7 2.8 4.7 0 1.6-1.1 2.8-2.8 2.8Z"/>',
    "cup": '<path d="M4 9h13v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5V9ZM17 10.5h1.5a2.5 2.5 0 0 1 0 5H17M8 3.5c0 1.5 1 1.5 1 3M12 3.5c0 1.5 1 1.5 1 3"/>',
    "sunset": '<path d="M3 18h18M6 21h12M12 3v5M7.8 8.8l1.1 1.1M16.2 8.8l-1.1 1.1M3.5 13.5H5M19 13.5h1.5M7 18a5 5 0 0 1 10 0"/>',
    "moon": '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5Z"/>',
    "wifi": '<path d="M2.5 9a14 14 0 0 1 19 0M5.5 12.3a9.5 9.5 0 0 1 13 0M8.6 15.6a5 5 0 0 1 6.8 0"/><circle class="solid" cx="12" cy="19" r="1.2"/>',
    "bell": '<path d="M3 18h18M5 18a7 7 0 0 1 14 0M12 9V7M10 7h4"/>',
    "parking": '<rect x="3.5" y="3.5" width="17" height="17" rx="3"/><path d="M9.5 17V7h3.5a3 3 0 0 1 0 6H9.5"/>',
    "noplastic": '<path d="M10 2.5h4M10.5 2.5v3L8.5 8v12.5h7V8l-2-2.5v-3M4 4l16 16"/>',
    "home": '<path d="M3 11 12 4l9 7M5 9.5V20h14V9.5M10 20v-5h4v5"/>',
    "school": '<path d="M2.5 9 12 4.5 21.5 9 12 13.5ZM6 11v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5M21.5 9v5"/>',
    "route": '<circle cx="6" cy="18.5" r="2.2"/><circle cx="18" cy="5.5" r="2.2"/><path d="M8.2 18.5H16a3.5 3.5 0 0 0 0-7H8a3.5 3.5 0 0 1 0-7h7.8"/>',
    "rings": '<circle cx="9" cy="14.5" r="5.5"/><circle cx="15" cy="14.5" r="5.5"/><path d="M10 5.5 12 3l2 2.5-2 2Z"/>',
    "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 12.5h18"/>',
    "tent": '<path d="M2.5 20h19M4.5 20 12 6l7.5 14M10 20l2-5 2 5M10.5 3.5 12 6l1.5-2.5"/>',
    "music": '<path d="M9 18V6l11-2v12"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="17.5" cy="16" r="2.5"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
    "camera": '<rect x="3" y="7" width="18" height="13" rx="2"/><circle cx="12" cy="13.5" r="3.5"/><path d="M8 7l1.5-3h5L16 7"/>',
    "sparkle": '<path d="M12 3c.8 4.2 2.8 6.2 7 7-4.2.8-6.2 2.8-7 7-.8-4.2-2.8-6.2-7-7 4.2-.8 6.2-2.8 7-7ZM19 15c.3 1.6 1 2.3 2.5 2.5-1.5.3-2.2 1-2.5 2.5-.3-1.5-1-2.2-2.5-2.5 1.5-.2 2.2-.9 2.5-2.5Z"/>',
    "clay": '<path d="M8 4h8M9 4c0 2-3 3-3 7a6 6 0 0 0 12 0c0-4-3-5-3-7M6.5 13h11"/>',
    "sprout": '<path d="M12 21v-9M12 12c0-4-3-6-7-6 0 4 3 6 7 6ZM12 14c0-3.5 2.5-6 6.5-6 0 3.5-2.5 6-6.5 6Z"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "car": '<path d="M4 16v-4l2-5h12l2 5v4M4 16h16v2.5h-3V16M7 16v2.5H4V16M4 12h16"/>',
    "wa": '<path class="solid" d="M20.5 3.5A11 11 0 0 0 3.6 17.2L2.5 21.5l4.4-1.1A11 11 0 0 0 20.5 3.5ZM12 20a8 8 0 0 1-4.2-1.2l-.3-.2-2.6.7.7-2.5-.2-.3A8 8 0 1 1 12 20Zm4.4-6c-.2-.1-1.4-.7-1.6-.8-.2-.1-.4-.1-.5.1l-.7.9c-.1.2-.3.2-.5.1a6.5 6.5 0 0 1-3.2-2.8c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.7-1.7c-.2-.4-.4-.4-.5-.4h-.5a.9.9 0 0 0-.6.3 2.7 2.7 0 0 0-.8 2c0 1.2.9 2.3 1 2.5.1.1 1.7 2.6 4.1 3.6 1.5.7 2.1.7 2.9.6.5-.1 1.4-.6 1.6-1.1.2-.5.2-1 .1-1.1l-.5-.2Z"/>',
    "insta": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" class="solid"/>',
    "fb": '<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8Z"/>',
    "yt": '<rect x="2" y="5" width="20" height="14" rx="4"/><path d="M10 9v6l5-3Z" class="solid"/>',
    "in": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10.5V17M8 7v.01M12 17v-3.8a2.2 2.2 0 0 1 4.4 0V17M12 10.5V17"/>',
}


def sprite():
    out = ['<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">']
    for k, v in ICONS.items():
        out.append('<symbol id="i-%s" viewBox="0 0 24 24">%s</symbol>' % (k, v))
    out.append("</svg>")
    return "\n".join(out)


def ico(name, cls=""):
    c = "ico" + (" " + cls if cls else "")
    return '<svg class="%s" aria-hidden="true"><use href="#i-%s"/></svg>' % (c, name)


ORNAMENT = ('<div class="ornament" aria-hidden="true"><svg viewBox="0 0 120 18" fill="none" stroke="currentColor" stroke-width="1">'
            '<path d="M0 9h44M76 9h44"/><path d="M60 2.5c-3.6 2.6-3.6 10.4 0 13 3.6-2.6 3.6-10.4 0-13Z"/>'
            '<path d="M51 9c2.6-2.2 5.4-2.2 8 0-2.6 2.2-5.4 2.2-8 0ZM69 9c-2.6-2.2-5.4-2.2-8 0 2.6 2.2 5.4 2.2 8 0Z"/></svg></div>')


# ---------------------------------------------------------------- images
def src(name, w=1024):
    if "://" in name:  # a full address, e.g. a room photo on the live site
        return name
    ws = SIZES[name]
    pick = next((x for x in ws if x >= w), ws[-1])
    return "%s%s-%d.webp" % (IMG, name, pick)


def pic(name, alt=None, sizes="100vw", w=1024, eager=False, cls="", attrs=""):
    if alt is None:
        alt = PHOTOS.get(name, ("", ""))[0]
    if "://" in name:
        return '<img src="%s" alt="%s" loading="lazy" decoding="async">' % (esc(name), esc(alt))
    ws = SIZES[name]
    srcset = ", ".join("%s%s-%d.webp %dw" % (IMG, name, x, x) for x in ws)
    load = ' fetchpriority="high"' if eager else ' loading="lazy"'
    c = ' class="%s"' % cls if cls else ""
    return '<img src="%s" srcset="%s" sizes="%s" alt="%s"%s decoding="async"%s%s>' % (
        src(name, w), srcset, sizes, esc(alt), load, c, (" " + attrs if attrs else ""))


def stay_by_slug(slug):
    return next(s for s in STAYS if s["slug"] == slug)


def stay_facts(s, limit=6):
    f = [("guests", "Sleeps", s["sleeps"]), ("bed", "Beds", s["beds"])]
    if s["size"]:
        f.append(("area", "Size", s["size"]))
    f.append(("eye", "View", s["view"]))
    f.append(("bath", "Bathroom", s["bath"]))
    if s["pool"]:
        f.append(("pool", "Pool", s["pool"]))
    fill = [("clock", "Check-in", "1:00 pm"), ("clock", "Check-out", "11:00 am")]
    while len(f) < limit and fill:
        f.append(fill.pop(0))
    return f[:limit]


def mini(s, r, sizes="(max-width: 1024px) 100vw, 58vw", tag=True):
    imgs = []
    for i, n in enumerate(s["imgs"]):
        alt = PHOTOS.get(n, (s["name"], ""))[0] if i == 0 else "%s, photo %d" % (s["name"], i + 1)
        imgs.append(pic(n, alt, sizes, 1600, cls="is-active" if i == 0 else ""))
    t = '<span class="mini__tag">%s</span>' % esc(s["type"]) if tag else ""
    return ('<div class="mini" data-mini>%s%s<div class="mini__ui"><span class="mini__count">01 / %02d</span>'
            '<div class="mini__btns"><button type="button" class="round round--light" data-mini-prev aria-label="Previous photo of %s">%s</button>'
            '<button type="button" class="round round--light" data-mini-next aria-label="Next photo of %s">%s</button></div></div></div>') % (
        "".join(imgs), t, len(s["imgs"]), esc(s["name"]), ico("arrow-l"), esc(s["name"]), ico("arrow"))


def stay_info(s, r, heading="h3", link_title=False):
    facts = "".join('<li>%s<span><small>%s</small>%s</span></li>' % (ico(i), l, esc(v)) for i, l, v in stay_facts(s))
    name = esc(s["name"])
    if link_title:
        name = '<a href="%sstays/%s.html">%s</a>' % (r, s["slug"], name)
    return ('<div class="show__info"><p class="eyebrow">%s &middot; %s</p><%s>%s</%s><p class="sub">%s</p><p>%s</p>'
            '<ul class="facts">%s</ul><div class="btn-row"><a class="btn" href="%s" target="_blank" rel="noopener">Book now</a>'
            '<a class="btn btn--line" href="%sstays/%s.html">View details</a></div></div>') % (
        esc(s["type"]), esc(s["sleeps"].replace("adults", "guests")), heading, name, heading, esc(s["tagline"]),
        esc(s["summary"]), facts, BOOK_H, r, s["slug"])


def stay_card(s, r):
    meta = '<span>%s%s</span>' % (ico("guests"), esc(s["sleeps"]))
    if s["size"]:
        meta += '<span>%s%s</span>' % (ico("area"), esc(s["size"]))
    return ('<a class="pcard" href="%sstays/%s.html"><div class="pcard__img">%s</div><div class="pcard__body">'
            '<small>%s</small><h3>%s</h3><p>%s</p><div class="meta">%s</div></div></a>') % (
        r, s["slug"], pic(s["imgs"][0], PHOTOS.get(s["imgs"][0], (s["name"], ""))[0], "(max-width: 720px) 84vw, (max-width: 1024px) 45vw, 30vw", 640),
        esc(s["type"]), esc(s["name"]), esc(s["tagline"]), meta)


def phero(r, img, eyebrow, title, sub, crumbs, w=1920, long=False):
    cr = '<a href="%sindex.html">Home</a>' % r
    for label, href in crumbs:
        cr += '<span aria-hidden="true">/</span>'
        cr += ('<a href="%s">%s</a>' % (href, label)) if href else '<span aria-current="page">%s</span>' % label
    return ('<section class="phero"><div class="phero__img">%s</div><div class="wrap phero__copy">'
            '<nav class="crumbs" aria-label="Breadcrumb">%s</nav><p class="eyebrow eyebrow--line">%s</p>'
            '<h1 class="phero__title%s">%s</h1>%s</div><span class="phero__scroll" aria-hidden="true">Scroll</span></section>') % (
        pic(img, None, "100vw", w, eager=True), cr, eyebrow, " phero__title--long" if long else "", title,
        ('<p class="phero__sub">%s</p>' % sub) if sub else "")


def car_ui(light=False, label="items"):
    rc = "round round--light" if light else "round"
    return ('<div class="car__ui"><div class="car__dots"></div><div class="car__btns">'
            '<button type="button" class="%s" data-car-prev aria-label="Previous %s">%s</button>'
            '<button type="button" class="%s" data-car-next aria-label="Next %s">%s</button></div></div>') % (
        rc, label, ico("arrow-l"), rc, label, ico("arrow"))


def film_card(f):
    vid, kind, dur, title, thumb = f
    cls = ' style="transform:scale(1.2)"' if thumb == "sddefault" else ""
    return ('<button type="button" class="vcard" data-video="%s"><span class="vcard__img"><img src="https://i.ytimg.com/vi/%s/%s.jpg" alt="" loading="lazy"%s>'
            '<span class="vcard__play">%s</span><span class="vcard__dur">%s</span></span>'
            '<span class="vcard__body"><small>%s</small><h3>%s</h3></span></button>') % (
        vid, vid, thumb, cls, ico("play"), dur, kind, esc(title))


def day_track(links=None):
    links = links or {}
    steps = "".join(('<li class="day__step" data-reveal style="--d:%.2fs"><span class="day__dot">%s</span>'
                     '<span class="day__time">%s</span><h3>%s</h3><p>%s</p></li>') % (
        i * 0.06, ico(icon), t, esc(h), links.get(i, esc(p))) for i, (t, h, icon, p) in enumerate(DAY))
    return '<ol class="day__track">%s</ol>' % steps


def _ampm(t):
    if ":" not in t:
        return t
    h, m = [int(x) for x in t.split(":")]
    return "%d:%02d %s" % ((h - 1) % 12 + 1, m, "am" if h < 12 else "pm")


def day_timeline(links=None):
    """A day at the estate as a vertical timeline in three parts: morning, daytime, evening."""
    links = links or {}
    parts = [("Morning", "Dawn to breakfast", range(0, 3)), ("Daytime", "Range, lunch and the pool", range(3, 6)),
             ("Evening", "Sunset to starlight", range(6, len(DAY)))]
    out = []
    for label, sub, idx in parts:
        steps = "".join(('<li class="day2__step" data-reveal style="--d:%.2fs"><span class="day2__time">%s</span>'
                         '<span class="day2__dot">%s</span><div class="day2__txt"><h3>%s</h3><p>%s</p></div></li>') % (
            (k % 3) * .06, _ampm(DAY[i][0]), ico(DAY[i][2]), esc(DAY[i][1]), links.get(i, esc(DAY[i][3])))
            for k, i in enumerate(idx))
        out.append('<div class="day2__part"><p class="day2__phase"><b>%s</b><span>%s</span></p><ol class="day2__list">%s</ol></div>' % (label, sub, steps))
    return '<div class="day2__track">%s</div>' % "".join(out)


def values_block():
    vals = [
        ("paw", "Pets are family", "Bring your dog along. Our pet-friendly stays mean no one gets left at home."),
        ("noplastic", "Plastic-free estate", "We've said no to single-use plastic across the resort. Refill, reuse, and leave the forest as you found it."),
        ("home", "Rooted in Tala", "From building houses to organic farming, the work of the estate is carried out by the people of Tala."),
        ("moon", "Dark-sky nights", "With almost no light pollution, clear nights bring the galaxy out over the hills."),
    ]
    return '<div class="values">%s</div>' % "".join(
        '<div class="value" data-reveal style="--d:%.2fs">%s<h3>%s</h3><p>%s</p></div>' % (i * .08, ico(ic), h, esc(p))
        for i, (ic, h, p) in enumerate(vals))


def visit_block(r, eyebrow="Getting here", title="Closer <em>than it feels</em>"):
    return ('<div class="wrap visit"><div class="visit__map" data-reveal="fade"><iframe src="%s" loading="lazy" title="Map showing Forest Hills at Tala" referrerpolicy="no-referrer-when-downgrade"></iframe></div>'
            '<div data-reveal><p class="eyebrow eyebrow--line">%s</p><h2 class="h2">%s</h2>'
            '<p class="muted" style="margin-top:20px">Tucked into the Sahyadri hills at Taraste Village near Tala, in Raigad district, about 15 km off the Mumbai&ndash;Goa highway at Indapur and roughly 150 km from both Mumbai and Pune.</p>'
            '<ul class="drive"><li><small>From Mumbai</small><b>3&ndash;4 hours</b></li><li><small>From Pune</small><b>3&ndash;4 hours</b></li></ul>'
            '<ul class="clist">'
            '<li>%s<span><b>%s</b><a href="%s" target="_blank" rel="noopener">Get directions</a></span></li>'
            '<li>%s<span><b>Check-in 1 pm &middot; Check-out 11 am</b>Please carry a valid Aadhaar card or passport.</span></li>'
            '<li>%s<span><b><a href="tel:%s">%s</a> &middot; <a href="tel:%s">%s</a></b><a href="mailto:%s">%s</a></span></li>'
            '<li>%s<span><b>Complimentary parking</b>Transfers on request. Drivers are welcome at a nominal charge.</span></li></ul>'
            '<div class="btn-row"><a class="btn" href="%s" target="_blank" rel="noopener">%sGet directions</a>'
            '<button type="button" class="btn btn--line" data-drawer-open>Send an enquiry</button></div></div></div>') % (
        esc(MAP_EMBED), eyebrow, title, ico("pin"), ADDRESS, MAPS, ico("clock"), ico("phone"), TEL1, PHONE1, TEL2, PHONE2, EMAIL, EMAIL,
        ico("car"), MAPS, ico("route"))


def enquiry_fields(prefix, stay_select=True, occasion=False, preset_stay="", event=False):
    opts = "".join('<option%s>%s</option>' % (' selected' if s["name"] == preset_stay else "", esc(s["name"])) for s in STAYS)
    occ = ""
    if occasion:
        occ = ('<label class="field"><span>Occasion</span><select name="occasion" data-label="Occasion">'
               '%s<option>Destination wedding</option><option>Corporate event</option>'
               '<option>Private party</option><option>Campground</option><option>Something else</option></select></label>') % (
                   "" if event else "<option>A stay</option>")
    if event:
        guests = ('<option>Up to 25 guests</option><option>25 to 50 guests</option><option>50 to 100 guests</option>'
                  '<option>100 to 200 guests</option><option>More than 200 guests</option>')
        d1, d2 = "From", "To"
    else:
        guests = ('<option>2 adults</option><option>1 adult</option><option>2 adults, 1 child</option><option>2 adults, 2 children</option>'
                  '<option>3 adults</option><option>4 adults</option><option>A group of 5 to 10</option><option>A group of more than 10</option>')
        d1, d2 = "Check-in", "Check-out"
    stay = ""
    if stay_select:
        stay = ('<label class="field"><span>Stay</span><select name="stay" data-label="Stay"><option value="">Help me choose</option>%s'
                '<option>An event or celebration</option></select></label>') % opts
    return ('<div class="form__row"><label class="field"><span>Your name</span><input name="name" data-label="Name" autocomplete="name" required></label>'
            '<label class="field"><span>Phone</span><input name="phone" type="tel" data-label="Phone" autocomplete="tel" required></label></div>'
            '<div class="form__row"><label class="field"><span>%s</span><input type="date" name="checkin" data-label="%s"></label>'
            '<label class="field"><span>%s</span><input type="date" name="checkout" data-label="%s"></label></div>'
            '<div class="form__row"><label class="field"><span>Guests</span><select name="guests" data-label="Guests">'
            '%s</select></label>%s</div>'
            '%s<label class="field"><span>Anything else?</span><textarea name="message" data-label="Message" rows="3"></textarea></label>') % (
                d1, d1, d2, d2, guests, stay, occ)


# ---------------------------------------------------------------- layout
NAV_L = [("stays", "Stays", "stays.html"), ("experiences", "Experiences", "experiences.html"),
         ("dining", "Dining", "dining.html"), ("spa", "Spa", "spa.html")]
NAV_R = [("events", "Events", "events.html"), ("about", "About", "about.html"),
         ("gallery", "Gallery", "gallery.html"), ("contact", "Contact", "contact.html")]


def dd_stays(r):
    cols = ""
    for key, label, _, _, _ in CATS:
        items = [s for s in STAYS if key in s["cat"].split()]
        lis = "".join('<li><a href="%sstays/%s.html">%s</a></li>' % (r, s["slug"], esc(s["name"])) for s in items)
        cols += '<div class="dd__col"><h4>%s</h4><ul>%s</ul></div>' % (esc(label), lis)
    feat = ('<a class="dd__feature" href="%sstays.html">%s<span><small>All 14 stays</small><b>Compare every stay</b></span></a>') % (
        r, pic("hero-glass-house-night", "", "320px", 640))
    return '<div class="dd" id="dd-stays"><div class="dd__in">%s%s</div></div>' % (cols, feat)


def dd_exp(r):
    return ('<div class="dd" id="dd-exp"><div class="dd__in dd__in--3">'
            '<div class="dd__col"><h4>Adventure</h4><ul><li><a href="{r}experiences.html#adventure">Archery &amp; rifle range</a></li><li><a href="/star-gazing-night-forest-hills-at-tala/">Stargazing nights</a></li><li><a href="{r}experiences.html#adventure">ATV rides &amp; cycling</a></li><li><a href="/kuda-caves-tala/">Kuda Caves guide</a></li></ul></div>'
            '<div class="dd__col"><h4>Unwind</h4><ul><li><a href="{r}spa.html#pools">Infinity pool</a></li><li><a href="{r}spa.html#treatments">Spa treatments</a></li><li><a href="{r}dining.html">Cafe Valley</a></li><li><a href="{r}dining.html#high-tea">Sunset high tea</a></li></ul></div>'
            '<div class="dd__col"><h4>Plan</h4><ul><li><a href="{r}experiences.html#day">A day at Forest Hills</a></li><li><a href="{r}experiences.html#families">Families &amp; children</a></li><li><a href="{r}experiences.html#views">Views &amp; sunset point</a></li><li><a href="/offers/">Offers &amp; packages</a></li></ul></div>'
            '<a class="dd__feature" href="{r}experiences.html">{img}<span><small>Experiences</small><b>Days shaped by the forest</b></span></a>'
            '</div></div>').replace("{r}", r).replace("{img}", pic("archery", "", "320px", 640))


def dd_events(r):
    return ('<div class="dd" id="dd-ev"><div class="dd__in dd__in--3">'
            '<div class="dd__col"><h4>Celebrate</h4><ul><li><a href="{r}events.html#weddings">Destination weddings</a></li><li><a href="{r}events.html#parties">Private parties</a></li></ul><p style="margin-top:14px">Vows atop a hill, and a banquet under the stars.</p></div>'
            '<div class="dd__col"><h4>Work &amp; play</h4><ul><li><a href="{r}events.html#corporate">Corporate offsites</a></li><li><a href="{r}events.html#campground">The campground</a></li></ul><p style="margin-top:14px">A conference room for 100 and 110 acres to think in.</p></div>'
            '<div class="dd__col"><h4>Talk to us</h4><ul><li><a href="{r}events.html#enquire">Send an event enquiry</a></li><li><a href="tel:{tel}">Events: {ph}</a></li></ul></div>'
            '<a class="dd__feature" href="{r}events.html">{img}<span><small>Weddings &amp; events</small><b>A forest for a venue</b></span></a>'
            '</div></div>').replace("{r}", r).replace("{tel}", TEL_EV).replace("{ph}", PHONE_EV).replace("{img}", pic("full-moon-party", "", "320px", 640))


def nav_items(items, r, active):
    out = []
    dds = {"stays": dd_stays, "experiences": dd_exp, "events": dd_events}
    for key, label, href in items:
        cls = ' class="is-active"' if key == active else ""
        cur = ' aria-current="page"' if key == active else ""
        if key in dds:
            out.append('<li class="has-dd"><a%s href="%s%s"%s>%s</a><button type="button" class="dd-tog" aria-expanded="false" aria-label="Show %s menu">%s</button>%s</li>' % (
                cls, r, href, cur, label, label, ico("chev", "ico-chev"), dds[key](r)))
        else:
            out.append('<li><a%s href="%s%s"%s>%s</a></li>' % (cls, r, href, cur, label))
    return "".join(out)


def header(r, active):
    social = "".join('<a href="%s" target="_blank" rel="noopener" aria-label="%s">%s</a>' % (u, n, ico(i)) for i, n, u in SOCIAL[:3])
    top = ('<div class="topbar"><div class="wrap"><div class="topbar__l"><a href="tel:%s">%s%s</a><a href="mailto:%s">%s%s</a>'
           '<a href="%s" target="_blank" rel="noopener">%sTala, Raigad &middot; 3&ndash;4 hrs from Mumbai &amp; Pune</a></div>'
           '<div class="topbar__r"><a href="%sevents.html">Weddings &amp; events</a><a href="%scontact.html#faq">FAQs</a><a href="/blog/">Blog</a><span class="topbar__social">%s</span></div></div></div>') % (
        TEL1, ico("phone"), PHONE1, EMAIL, ico("mail"), EMAIL, MAPS, ico("pin"), r, r, social)
    logo = ('<a class="hdr__logo" href="%sindex.html" aria-label="Forest Hills at Tala, home">'
            '<img class="logo-light" src="%slogo-white.png" alt="Forest Hills at Tala" width="703" height="453">'
            '<img class="logo-dark" src="%slogo.png" alt="" width="703" height="453"></a>') % (r, BRAND, BRAND)
    hdr = ('<header class="hdr" id="top"><div class="wrap hdr__in">'
           '<nav class="hdr__start" aria-label="Main navigation, part 1"><ul class="nav nav--l">%s</ul></nav>%s'
           '<div class="hdr__end"><nav aria-label="Main navigation, part 2"><ul class="nav nav--r">%s</ul></nav>'
           '<a class="btn btn--book" href="%s" target="_blank" rel="noopener">Book now</a>'
           '<a class="btn btn--sm hdr__mbook" href="%s" target="_blank" rel="noopener">Book</a>'
           '<button type="button" class="hdr__burger" data-menu-open aria-controls="mnav" aria-expanded="false"><i></i><span>Menu</span></button></div>'
           '</div></header>') % (nav_items(NAV_L, r, active), logo, nav_items(NAV_R, r, active), BOOK_H, BOOK_H)
    return top + hdr + mobile_nav(r)


def mobile_nav(r):
    def sub(label, links):
        lis = "".join('<li><a href="%s">%s</a></li>' % (h, t) for t, h in links)
        return ('<li><button type="button" aria-expanded="false">%s%s</button><div class="mnav__sub"><ul>%s</ul></div></li>') % (
            label, ico("plus", "ico-plus"), lis)
    stays = [("All 14 stays", r + "stays.html")] + [(esc(s["name"]), "%sstays/%s.html" % (r, s["slug"])) for s in STAYS]
    exp = [("All experiences", r + "experiences.html"), ("Adventure", r + "experiences.html#adventure"),
           ("Views &amp; sunset point", r + "experiences.html#views"), ("Families &amp; children", r + "experiences.html#families"),
           ("Offers &amp; packages", "/offers/")]
    ev = [("All events", r + "events.html"), ("Destination weddings", r + "events.html#weddings"),
          ("Corporate offsites", r + "events.html#corporate"), ("The campground", r + "events.html#campground"),
          ("Private parties", r + "events.html#parties")]
    items = (sub("Stays", stays) + sub("Experiences", exp) +
             '<li><a href="%sdining.html">Dining</a></li><li><a href="%sspa.html">Spa &amp; pools</a></li>' % (r, r) +
             sub("Events", ev) +
             '<li><a href="%sabout.html">About</a></li><li><a href="%sgallery.html">Gallery</a></li><li><a href="/blog/">Blog</a></li>'
             '<li><a href="%scontact.html#faq">FAQs</a></li><li><a href="%scontact.html">Contact</a></li>' % (r, r, r, r))
    return ('<div class="mnav" id="mnav" aria-hidden="true"><div class="mnav__top"><img src="%slogo-white.png" alt="Forest Hills at Tala" width="703" height="453">'
            '<button type="button" class="round round--light" data-menu-close aria-label="Close menu">%s</button></div>'
            '<nav aria-label="Mobile navigation"><ul class="mnav__list">%s</ul></nav>'
            '<div class="mnav__foot"><a class="btn btn--block" href="%s" target="_blank" rel="noopener">Book your stay</a>'
            '<p><a href="tel:%s">%s</a><a href="mailto:%s">%s</a></p></div></div>') % (
        BRAND, ico("close"), items, BOOK_H, TEL1, PHONE1, EMAIL, EMAIL)


def footer(r, cta=True):
    out = ""
    if cta:
        out += ('<section class="fcta"><div class="fcta__bg" data-parallax>%s</div><div class="wrap">'
                '<p class="eyebrow eyebrow--lines eyebrow--light">Reservations</p><h2 class="h2">Begin your journey <em>into the wild</em></h2>'
                '<p>Share your dates and we&rsquo;ll help you choose the right stay, or see live rates and book instantly.</p>'
                '<div class="btn-row center"><a class="btn" href="%s" target="_blank" rel="noopener">Book your stay</a>'
                '<button type="button" class="btn btn--light" data-drawer-open>Send an enquiry</button></div></div></section>') % (
            pic("road-to-resort", "", "100vw", 1600), BOOK_H)
    stays = "".join('<li><a href="%sstays/%s.html">%s</a></li>' % (r, s, esc(stay_by_slug(s)["name"])) for s in SIGNATURE) + \
        '<li><a href="%sstays.html">All 14 stays</a></li>' % r
    social = "".join('<a href="%s" target="_blank" rel="noopener" aria-label="%s">%s</a>' % (u, n, ico(i)) for i, n, u in SOCIAL)
    out += ('<footer class="foot"><div class="wrap"><div class="foot__top">'
            '<div class="foot__brand"><img src="%slogo-white.png" alt="Forest Hills at Tala" width="703" height="453" loading="lazy">'
            '<p class="foot__tag">Where nature and luxury meet.</p><p>A luxury adventure resort on a 110-acre forest estate in Tala, Raigad. Close enough for an easy escape, far enough to forget the city.</p>'
            '<div class="social">%s</div></div>'
            '<div><h4>Stays</h4><ul>%s</ul></div>'
            '<div><h4>Explore</h4><ul><li><a href="{r}experiences.html">Experiences</a></li><li><a href="{r}experiences.html#adventure">Adventure</a></li><li><a href="{r}dining.html">Dining</a></li><li><a href="{r}spa.html">Spa &amp; pools</a></li><li><a href="{r}gallery.html">Gallery</a></li><li><a href="{r}about.html">Our story</a></li><li><a href="/offers/">Offers</a></li><li><a href="/blog/">Blog</a></li></ul></div>'
            '<div><h4>Gather</h4><ul><li><a href="{r}events.html#weddings">Weddings</a></li><li><a href="{r}events.html#corporate">Corporate offsites</a></li><li><a href="{r}events.html#campground">Campground</a></li><li><a href="{r}events.html#parties">Private parties</a></li><li><a href="{r}events.html#enquire">Event enquiry</a></li></ul></div>'
            '<div><h4>Contact</h4><ul class="foot__contact"><li>%s<span>%s</span></li><li>%s<span><a href="tel:%s">%s</a><br><a href="tel:%s">%s</a></span></li>'
            '<li>%s<a href="mailto:%s">%s</a></li><li>%s<span>Events: <a href="tel:%s">%s</a></span></li></ul></div>'
            '</div><div class="foot__legal"><span>&copy; <span data-year>2026</span> Forest Hills at Tala. All rights reserved.</span>'
            '<nav aria-label="Footer"><a href="{r}contact.html#faq">FAQs</a><a href="{r}contact.html">Contact</a><a href="/privacy-policy/">Privacy</a><a href="/terms-and-conditions/">Terms</a><a href="%s" target="_blank" rel="noopener">Book online</a></nav></div></div></footer>') % (
        BRAND, social, stays, ico("pin"), ADDRESS, ico("phone"), TEL1, PHONE1, TEL2, PHONE2, ico("mail"), EMAIL, EMAIL,
        ico("rings"), TEL_EV, PHONE_EV, BOOK_H)
    return out.replace("{r}", r)


def chrome_end(r):
    wa = esc(WA)
    return ('<a class="float-wa" href="%s" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">%s</a>'
            '<button type="button" class="totop" aria-label="Back to top">%s</button>'
            '<button type="button" class="sidetab" data-drawer-open>Enquire now</button>'
            '<nav class="mbar" aria-label="Quick actions"><a href="tel:%s">%sCall</a><a href="%s" target="_blank" rel="noopener">%sWhatsApp</a>'
            '<a class="mbar__book" href="%s" target="_blank" rel="noopener">%sBook now</a></nav>'
            '<div class="drawer" id="drawer" aria-hidden="true"><div class="drawer__scrim" data-drawer-close></div>'
            '<div class="drawer__panel" role="dialog" aria-modal="true" aria-labelledby="drawerTitle">'
            '<div class="drawer__head"><div><p class="eyebrow">Enquire</p><h2 class="h3" id="drawerTitle">Plan your stay</h2></div>'
            '<button type="button" class="round" data-drawer-close aria-label="Close enquiry form">%s</button></div>'
            '<p class="muted">Tell us when you&rsquo;d like to come. We&rsquo;ll reply on WhatsApp with the best stay for your dates.</p>'
            '<form class="form" data-enquiry novalidate style="margin-top:22px">%s'
            '<button class="btn btn--wa btn--block" type="submit">%sSend on WhatsApp</button>'
            '<button class="btn btn--line btn--block" type="button" data-enquiry-mail>%sOr send by email</button>'
            '<p class="form__note" role="status" aria-live="polite"></p></form>'
            '<ul class="clist"><li>%s<span><b><a href="tel:%s">%s</a></b>Reservations, every day</span></li>'
            '<li>%s<span><b><a href="tel:%s">%s</a></b>Weddings and events</span></li></ul></div></div>'
            '<div class="modal" id="vmodal" role="dialog" aria-modal="true" aria-label="Video player" hidden>'
            '<button type="button" class="round round--light modal__close" data-modal-close aria-label="Close video">%s</button><div class="modal__frame"></div></div>'
            '<div class="modal" id="lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer" hidden><span class="lb__count"></span>'
            '<button type="button" class="round round--light modal__close" data-modal-close aria-label="Close photo viewer">%s</button>'
            '<button type="button" class="round round--light lb__nav lb__prev" aria-label="Previous photo">%s</button>'
            '<figure class="lb__fig"><img src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==" alt=""><figcaption></figcaption></figure>'
            '<button type="button" class="round round--light lb__nav lb__next" aria-label="Next photo">%s</button></div>') % (
        wa, ico("wa"), ico("arrow"), TEL1, ico("phone"), wa, ico("wa"), BOOK_H, ico("calendar"), ico("close"),
        enquiry_fields("d"), ico("wa"), ico("mail"), ico("phone"), TEL1, PHONE1, ico("rings"), TEL_EV, PHONE_EV,
        ico("close"), ico("close"), ico("arrow-l"), ico("arrow"))


def asset_version(rel):
    """Short content hash, so browsers fetch new CSS/JS after every change."""
    import hashlib
    with open(os.path.join(ROOT, rel), "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()[:8]


def page(path, title, desc, body, active="", og="hero-infinity-pool", ld=None, cta=True, robots=None):
    """Write one page at its live URL (folder/index.html), with the SEO pack's head tags."""
    live = seo.live_path(path)
    rec = seo.PAGES.get(live)
    lang = "en-IN"
    og_url = src(og, 1600)
    if rec:
        title = seo.clean(rec["title"]) or title
        desc = seo.clean(rec["meta"]) or desc
        lang = rec.get("lang", "en-IN")
        ld = seo.ld_for(rec, og_url) or ld
        robots = robots or rec.get("robots") or "index, follow"
    robots = robots or "index, follow"
    canonical = seo.SITE + live
    canon_tag = "" if live.endswith(".html") else '<link rel="canonical" href="%s">\n' % canonical
    for hl, u in (rec or {}).get("hreflang", []):
        canon_tag += '<link rel="alternate" hreflang="%s" href="%s">\n' % (hl, seo.SITE + u)
    ldj = ""
    if ld:
        ldj = '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
    doc = """<!DOCTYPE html>
<html lang="%(lang)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="robots" content="%(robots)s">
%(canon_tag)s<meta name="theme-color" content="#17291f">
<link rel="icon" href="%(brand)slogo-mark.png">
<meta property="og:type" content="%(ogtype)s">
<meta property="og:site_name" content="Forest Hills at Tala">
<meta property="og:locale" content="%(oglocale)s">
<meta property="og:url" content="%(canonical)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:image" content="%(og)s">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://foresthillstala.vercel.app">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;1,400;1,500&family=Jost:wght@300;400;500&family=Marcellus&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v=%(vcss)s">
<script>document.documentElement.classList.add('js')</script>
%(gtm_head)s%(ld)s
</head>
<body>
%(gtm_body)s%(sprite)s
<a class="skip" href="#main">Skip to content</a>
%(header)s
<main id="main">
%(body)s
</main>
%(footer)s
%(end)s
<script src="/assets/js/main.js?v=%(vjs)s" defer></script>
</body>
</html>
""" % dict(title=esc(title), desc=esc(desc), brand=BRAND, og=og_url, ld=ldj, sprite=sprite(), lang=lang,
           robots=robots, canonical=canonical, canon_tag=canon_tag, oglocale=lang.replace("-", "_"),
           ogtype="article" if rec and rec.get("kind") == "blog" else "website",
           vcss=asset_version("assets/css/style.css"), vjs=asset_version("assets/js/main.js"),
           gtm_head=gtm_head(), gtm_body=gtm_body(),
           header=header("", active), body=body, footer=footer("", cta), end=chrome_end(""))
    doc = seo.relink(doc)
    if live == "/":
        rel = "index.html"
    elif live.endswith(".html"):
        rel = live.lstrip("/")
    else:
        rel = live.strip("/") + "/index.html"
    out = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(doc)
    BUILT.append((live, robots))
    return out


BUILT = []


def gtm_head():
    if not GTM_ID:
        return ""
    return ("<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
            "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;"
            "j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})"
            "(window,document,'script','dataLayer','%s');</script>\n") % GTM_ID


def gtm_body():
    if not GTM_ID:
        return ""
    return ('<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=%s" height="0" width="0" '
            'style="display:none;visibility:hidden"></iframe></noscript>\n') % GTM_ID


H = dict(esc=esc, ico=ico, pic=pic, src=src, mini=mini, stay_info=stay_info, stay_card=stay_card, phero=phero,
         car_ui=car_ui, film_card=film_card, day_track=day_track, day_timeline=day_timeline, values_block=values_block, visit_block=visit_block,
         enquiry_fields=enquiry_fields, stay_by_slug=stay_by_slug, stay_facts=stay_facts, ORNAMENT=ORNAMENT, BOOK_H=BOOK_H)

if __name__ == "__main__":
    import site_files
    written = []
    written += pages_home.build(page, H)
    written += pages_inner.build(page, H)
    written += pages_seo.build(page, H)
    written += site_files.build(ROOT, BUILT, page, H)
    print("Wrote %d files:" % len(written))
    for w in written:
        print("  " + os.path.relpath(w, ROOT))
