# -*- coding: utf-8 -*-
"""Inner pages for Forest Hills at Tala (v3).

Copy, headings, links and FAQs follow the December 2026 SEO pack (seo_pack.json); the layout
components are the v3 design's. Each page is written at its old, ranking URL.
"""
import re

import seo
from data import *  # noqa: F401,F403


def build(page, H):
    esc, ico, pic, phero = H["esc"], H["ico"], H["pic"], H["phero"]
    B = H["BOOK_H"]
    out = []
    r = ""

    def hero(P, img, eyebrow, sub="", w=1920):
        title, long = seo.h1_title(P["h1"])
        return phero(r, img, eyebrow, title, sub, seo.crumbs(P), w, long)

    def zig(img, small, eyebrow, title, body, extra="", rev=False, w=1024, tone_alt=None, id_=""):
        if isinstance(body, (list, tuple)):
            body = "".join("<p>%s</p>" % p for p in body)
        sm = '<div class="zig__small img-reveal" data-reveal style="--d:.25s">%s</div>' % pic(small, None, "22vw", 640) if small else ""
        return ('<div class="zig%s"%s><div class="zig__media"><div class="img-reveal" data-reveal>%s</div>%s</div>'
                '<div class="zig__copy" data-reveal><p class="eyebrow eyebrow--line">%s</p><h2 class="h2">%s</h2><div class="prose doc">%s</div>%s</div></div>') % (
            " zig--rev" if rev else "", (' id="%s"' % id_) if id_ else "", pic(img, tone_alt, "(max-width: 1024px) 100vw, 50vw", w), sm,
            eyebrow, title, body, extra)

    def icards(items, cls=""):
        return '<div class="icards %s">%s</div>' % (cls, "".join(
            '<div class="icard" data-reveal style="--d:%.2fs">%s<h3>%s</h3><p>%s</p>%s</div>' % (
                (i % 4) * .07, ico(ic), h, p, ('<small>%s</small>' % s) if s else "")
            for i, (ic, h, p, s) in enumerate(items)))

    def ul_items(bl):
        for b in bl:
            if b["t"] == "ul":
                return [seo.clean_html(i) for i in b["items"] if seo.plain(seo.clean_html(i))]
        return []

    def split_lead(item):
        """'<b>Title:</b> text' -> ('Title', 'text')."""
        m = re.match(r"<b>([^<]+?):?</b>:?\s*(.*)$", item)
        if m:
            return m.group(1).rstrip(":"), m.group(2)
        return "", item

    def rest(bl, skip=("ul", "table")):
        return seo.blocks([b for b in bl if b["t"] not in skip])

    def head(eyebrow, h2, p_html="", center=True, light=False):
        return ('<header class="head%s" data-reveal><p class="eyebrow eyebrow--lines%s">%s</p><h2 class="h2">%s</h2>%s</header>') % (
            " center" if center else "", " eyebrow--light" if light else "", eyebrow, h2, ('<div class="prose doc">%s</div>' % p_html) if p_html else "")

    def times(items, cls=""):
        return '<ul class="times %s">%s</ul>' % (cls, "".join('<li><small>%s</small><b>%s</b></li>' % (a, b) for a, b in items))

    def table_rows(bl):
        for b in bl:
            if b["t"] == "table":
                return [[seo.clean_html(c) for c in row] for row in b["rows"]]
        return []

    def prose_sec(h2, bl, tone):
        """A plain text or table section, as on the landing pages."""
        if not h2:
            return ""
        return ('<section class="sec %s"><div class="wrap wrap--narrow" data-reveal><h2 class="h2">%s</h2>'
                '<div class="prose doc" style="margin-top:26px">%s</div></div></section>') % (tone, h2, seo.blocks(bl))

    def ctas(bl):
        return "".join(seo.cta_html(b) for b in bl if b["t"] == "cta")

    # ================================================================ STAYS HUB  (/accommodations-php/)
    P = seo.PAGES["/accommodations-php/"]
    lead, _ = seo.split_sections(P)
    h_cmp, bl_cmp = seo.find_section(P, "Compare all")
    cat_sec = {"villa": seo.find_section(P, "Villas"), "tree": seo.find_section(P, "Tree houses"),
               "cottage": seo.find_section(P, "Cottages"), "tent": seo.find_section(P, "Cosy cottages")}
    h_look, bl_look = seo.find_section(P, "Looked after")
    groups = ""
    for gi, (key, label, cnt, img, blurb) in enumerate(CATS):
        items = [s for s in STAYS if s["cat"].split()[0] == key]
        rows = "".join('<article class="srow" id="%s"><div class="srow__media">%s</div>%s</article>' % (
            s["slug"], H["mini"](s, r, "(max-width: 1024px) 100vw, 55vw"), H["stay_info"](s, r, "h3", True)) for s in items)
        h2, bl = cat_sec[key]
        groups += ('<section class="sec %s" id="%s"><div class="wrap"><header class="head center" data-reveal><p class="eyebrow eyebrow--lines">%s</p>'
                   '<h2 class="h2">%s</h2><div class="prose doc">%s</div></header>%s</div></section>') % (
            "t-ivory" if gi % 2 == 0 else "t-cream", key, cnt, h2, seo.blocks(bl), rows)
    look_items = ul_items(bl_look)
    look_icons = ["wifi", "parking", "noplastic", "pool", "plus", "check"]
    body = (hero(P, "stay-glass-house", "Accommodation", w=2393) +
            seo.intro(P, seo.blocks(lead)) +
            '<section class="sec t-cream" id="compare"><div class="wrap">%s%s</div></section>' % (
                head("All 14 stays at a glance", h_cmp), seo.blocks(bl_cmp)) +
            groups +
            '<section class="sec t-sand"><div class="wrap">%s%s<div style="margin-top:46px">%s</div>%s</div></section>' % (
                head("With every stay", h_look), '<ul class="ticks ticks--grid" data-reveal>%s</ul>' % "".join(
                    '<li>%s<span>%s</span></li>' % (ico(look_icons[i % 6]), it) for i, it in enumerate(look_items)),
                times(TIMES), ('<div class="prose doc center" style="margin-top:36px">%s</div>' % rest(bl_look, ("ul", "cta"))) + ctas(bl_look)) +
            seo.faq_section(P, "t-ivory", ico=ico))
    out.append(page("stays.html", "", "", body, active="stays", og="stay-glass-house"))

    # ================================================================ STAY DETAIL PAGES
    around = [("sunset-view", "Sunset point", "An uninterrupted horizon, and high tea to go with it.", "/views/"),
              ("swimming-pool", "The pools", "Swim to the edge and the water seems to pour into the valley.", "/spa/"),
              ("trail-caves", "Kuda Caves trail", "A morning walk through the forest to ancient Buddhist caves.", "/kuda-caves-tala/")]

    def around_html(skip=()):
        return "".join(('<a class="pcard" href="%s" data-reveal style="--d:%.2fs"><div class="pcard__img">%s</div><div class="pcard__body">'
                        '<small>Around your stay</small><h3>%s</h3><p>%s</p></div></a>') % (
            h, i * .1, pic(img, None, "(max-width: 1024px) 50vw, 30vw", 640), t, p)
            for i, (img, t, p, h) in enumerate([a for a in around if a[3] not in skip]))

    for s in STAYS:
        url = seo.STAY_URL[s["slug"]]
        P = seo.PAGES[url]
        lead, secs = seo.split_sections(P)
        facts = "".join('<li>%s<span><small>%s</small><b>%s</b></span></li>' % (ico(i), l, esc(v)) for i, l, v in H["stay_facts"](s, 7) if l not in ("Check-in", "Check-out"))
        if s["extra"]:
            facts += '<li>%s<span><small>Extra beds</small><b>%s</b></span></li>' % (ico("plus"), esc(s["extra"].lstrip("+")))
        main, other_h, other_p = "", "Other ways to stay", ""
        for i, (h2, bl) in enumerate(secs):
            if seo.plain(h2).lower().startswith("other ways"):
                other_h, other_p = h2, seo.blocks([b for b in bl if b["t"] != "cta"])
                continue
            content = ""
            for b in bl:
                if b["t"] == "cta":
                    continue
                if b["t"] == "ul":
                    content += '<ul class="ticks">%s</ul>' % "".join(
                        '<li>%s<span>%s</span></li>' % (ico("check"), seo.clean_html(it)) for it in b["items"] if seo.plain(seo.clean_html(it)))
                else:
                    content += seo.block_html(b)
            main += '<h2 class="%s">%s</h2><div class="prose doc">%s</div>' % ("h2" if i == 0 else "h3 sdetail__h", h2, content)
        suites = ""  # the pack's "Choose your suite" table links each Hermitage suite page
        gal = ""
        shots = [(n, seo.alt_for(P, i, "%s at Forest Hills at Tala, photo %d" % (s["name"], i + 1))) for i, n in enumerate(s["imgs"])] + s.get("photos", [])
        if len(shots) > 1:
            btns = "".join(('<button type="button" data-lb="stay" data-full="%s" data-alt="%s" aria-label="Open photo %d of %s">%s</button>') % (
                H["src"](n, 1600), esc(alt if "://" in n else "%s, photo %d" % (s["name"], i + 1)), i + 1, esc(s["name"]),
                pic(n, alt,
                    "(max-width: 720px) 50vw, 25vw" if i else "(max-width: 720px) 100vw, 50vw", 1024 if i == 0 else 640))
                for i, (n, alt) in enumerate(shots))
            gal = ('<section class="sec t-cream"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">A closer look</p>'
                   '<p class="h2">Inside the <em>%s</em></p></div><p>Tap a photo to see it larger.</p></div><div class="sgal" data-reveal>%s</div></div></section>') % (
                esc(s["name"]), btns)
        idx = STAYS.index(s)
        others = (STAYS[idx + 1:] + STAYS[:idx])[:6]
        cards = "".join(H["stay_card"](o, "../") for o in others)
        title, long = seo.h1_title(P["h1"])
        body = (phero(r, s["imgs"][0], esc(s["type"]), title, "", seo.crumbs(P), 1920, long) +
                '<section class="sfacts" aria-label="At a glance"><div class="wrap"><ul>%s</ul></div></section>' % facts +
                seo.intro(P, seo.blocks(lead)) +
                '<section class="sec t-ivory"><div class="wrap sdetail"><div data-reveal style="min-width:0">%s%s</div>'
                '<aside class="bookcard" data-reveal style="--d:.15s"><h2 class="h3">Reserve the %s</h2><p>See live rates and availability, and book instantly. Or send us your dates and we&rsquo;ll confirm on WhatsApp.</p>'
                '<div class="btn-row"><a class="btn" href="%s" target="_blank" rel="noopener">Check availability</a><a class="btn btn--line" href="tel:%s">Call %s</a></div>'
                '<form class="form" data-enquiry novalidate><input type="hidden" name="stay" data-label="Stay" value="%s">'
                '<div class="form__row"><label class="field"><span>Check-in</span><input type="date" name="checkin" data-label="Check-in" required></label>'
                '<label class="field"><span>Check-out</span><input type="date" name="checkout" data-label="Check-out"></label></div>'
                '<div class="form__row"><label class="field"><span>Guests</span><select name="guests" data-label="Guests"><option>2 adults</option><option>1 adult</option><option>2 adults, 1 child</option><option>2 adults, 2 children</option><option>3 adults</option><option>4 adults</option></select></label>'
                '<label class="field"><span>Your name</span><input name="name" data-label="Name" autocomplete="name"></label></div>'
                '<button class="btn btn--wa btn--block" type="submit">%sSend dates on WhatsApp</button><p class="form__note" role="status" aria-live="polite"></p></form></aside></div></section>'
                '%s'
                '<section class="sec t-sand"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">Step outside</p><p class="h2">The estate <em>is yours</em></p></div>'
                '<p>Wherever you stay, the pools, the trails, the sunset point and Cafe Valley are a short walk away.</p></div><div class="pcards">%s</div></div></section>'
                '<section class="sec t-ivory"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">Keep exploring</p><h2 class="h2">%s</h2></div>'
                '<div class="prose doc">%s</div></div>'
                '<div class="car" data-car data-reveal><div class="car__track">%s</div>%s</div></div></section>' % (
                    main, suites, esc(s["name"]), B, TEL1, PHONE1, esc(s["name"]), ico("wa"), gal,
                    around_html(), other_h, other_p, cards, H["car_ui"](False, "stays")) +
                seo.faq_section(P, "t-cream", ico=ico))
        out.append(page("stays/%s.html" % s["slug"], "", "", body, active="stays", og=s["imgs"][0]))

    # ================================================================ EXPERIENCES  (/experiences-php/)
    P = seo.PAGES["/experiences-php/"]
    lead, _ = seo.split_sections(P)
    h_adv, bl_adv = seo.find_section(P, "Seven outdoor")
    h_req, bl_req = seo.find_section(P, "A few more")
    h_day, bl_day = seo.find_section(P, "From first light")
    h_fam, bl_fam = seo.find_section(P, "Activities for families")
    h_unw, bl_unw = seo.find_section(P, "Prefer to do")
    h_x, bl_x = seo.find_section(P, "Which activities")
    zoo = seo.clean_html(bl_fam[-1]["html"])  # the petting zoo card; the paragraphs before its heading open the section
    bl_fam = bl_fam[:next(i for i, b in enumerate(bl_fam) if b["t"] == "h3")]
    guide = {"Kuda Caves morning walk": ' Read our <a href="/kuda-caves-tala/">Kuda Caves guide</a> before you go.',
             "Stargazing": ' <a href="/star-gazing-night-forest-hills-at-tala/">How we do it</a>.'}
    adv_cards = ""
    for i, (name, tag, img, ic, desc) in enumerate(ADVENTURES):
        media = pic(img, None, "(max-width: 720px) 100vw, (max-width: 1024px) 50vw, 33vw", 1024) if img else ico(ic)
        adv_cards += ('<div class="pcard%s" data-reveal style="--d:%.2fs"><div class="pcard__img"><span class="pcard__num">%02d</span>%s</div>'
                      '<div class="pcard__body"><small>%s</small><h3>%s</h3><p>%s%s</p></div></div>') % (
            "" if img else " pcard--icon", (i % 3) * .08, i + 1, media, esc(tag), esc(name), esc(desc), guide.get(name, ""))
    onreq = icards([("sparkle", esc(n), esc(p), esc(t)) for n, t, p in ON_REQUEST], "icards--4")
    fam = icards([("paw", "Petting zoo", zoo, ""),
                  ("clay", "Pottery workshops", "Shape something to take home, at an unhurried pace.", ""),
                  ("sprout", "Organic farm", "See where good food begins, on the estate and at farms close by.", ""),
                  ("fire", "Bonfire nights", "Stories, music and a crackling fire beneath the stars.", "")], "icards--4")
    day_links = {2: 'On your balcony or at <a href="/dining-php/">Cafe Valley</a>. Breakfast is served until 10:30 am, so there is no need to rush back.',
                 5: 'Float at the edge of the hill, or book a <a href="/spa/">spa treatment</a> and let the afternoon drift.',
                 6: 'High tea at the <a href="/views/">sunset point</a> as the valley turns gold, then blue.'}
    body = (hero(P, "trail-caves", "Experiences", "Sunrise treks, sunset tea, and every gentle adventure in between, for families, couples and friends.", 2400) +
            seo.intro(P, seo.blocks(lead)) +
            '<section class="sec t-dark" id="adventure"><div class="wrap">%s<div class="pcards">%s</div><div class="prose doc center" style="margin-top:40px">%s</div></div></section>' % (
                head("Adventure", h_adv, light=True), adv_cards, rest(bl_adv)) +
            '<section class="sec t-ivory" id="on-request"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">On request</p><h2 class="h2">%s</h2></div>'
            '<div class="prose doc">%s</div></div>%s</div></section>' % (h_req, seo.blocks(bl_req), onreq) +
            '<section class="sec t-cream day" id="day"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">A day here</p><h2 class="h2">%s</h2></div>'
            '<p>A suggested rhythm for a day at the estate. Keep what you love and skip the rest.</p></div><div class="day2--wide">%s</div></div></section>' % (h_day, H["day_timeline"](day_links)) +
            '<section class="sec t-sand" id="families"><div class="wrap">%s%s</div></section>' % (head("Families &amp; children", h_fam, seo.blocks(bl_fam)), fam) +
            '<section class="sec t-ivory" id="unwind"><div class="wrap">%s</div></section>' % zig(
                "infinity-pool-couple", "archery", "Slow days", h_unw, rest(bl_unw, ("cta",)), ctas(bl_unw), w=1080) +
            prose_sec(h_x, bl_x, "t-sand") +
            seo.faq_section(P, "t-cream", ico=ico))
    out.append(page("experiences.html", "", "", body, active="experiences", og="trail-caves"))

    # ================================================================ DINING  (/dining-php/)
    P = seo.PAGES["/dining-php/"]
    lead, _ = seo.split_sections(P)
    h_cv, bl_cv = seo.find_section(P, "Cafe Valley")
    h_mt, bl_mt = seo.find_section(P, "The day")
    h_ht, bl_ht = seo.find_section(P, "High tea at")
    h_jn, bl_jn = seo.find_section(P, "Jain")
    h_mw, bl_mw = seo.find_section(P, "More ways")
    meal_rows = table_rows(bl_mt)[1:]
    mw = []
    for it, ic in zip(ul_items(bl_mw), ["bell", "fire", "tent"]):
        t, d = split_lead(it)
        mw.append((ic, t, d, ""))
    body = (hero(P, "dining-view", "Dining", "Seasonal plates and soft music beside the infinity pool, from the first coffee to the last course.", 2400) +
            seo.intro(P, seo.blocks(lead)) +
            '<section class="sec t-ivory"><div class="wrap">%s</div></section>' % zig(
                "dining-view", "evening-gathering", "Cafe Valley", h_cv, seo.blocks(bl_cv), w=1600) +
            '<section class="sec t-cream"><div class="wrap">%s%s</div></section>' % (
                head("Meal times", h_mt, rest(bl_mt)), times([(a, b) for a, b in meal_rows])) +
            '<section class="sec t-ivory" id="high-tea"><div class="wrap">%s</div></section>' % zig(
                "sunset-view", None, "Every evening", h_ht, seo.blocks(bl_ht),
                '<div class="btn-row"><a class="btn" href="%s" target="_blank" rel="noopener">Book your stay</a></div>' % B, w=1600) +
            prose_sec(h_jn, bl_jn, "t-sand") +
            '<section class="sec t-dark"><div class="wrap">%s%s<div class="prose doc center" style="margin-top:36px">%s</div>%s</div></section>' % (
                head("More ways to dine", h_mw, light=True), icards(mw), rest(bl_mw, ("ul", "cta")), ctas(bl_mw)) +
            seo.faq_section(P, "t-cream", ico=ico))
    out.append(page("dining.html", "", "", body, active="dining", og="dining-view"))

    # ================================================================ SPA  (/spa/)
    P = seo.PAGES["/spa/"]
    lead, _ = seo.split_sections(P)
    h_tm, bl_tm = seo.find_section(P, "The treatment")
    h_ip, bl_ip = seo.find_section(P, "Infinity pool")
    h_ow, bl_ow = seo.find_section(P, "A pool only")
    h_wm, bl_wm = seo.find_section(P, "Which massage")
    h_ww, bl_ww = seo.find_section(P, "Make it")
    menu = [("Oil body massage", [("Balinese", "A blend of techniques: acupressure, skin rolling, friction and percussion, with firm and gentle strokes."),
                                  ("Deep tissue", "Slow, deep strokes and sustained pressure that reach the inner layers of muscle and connective tissue."),
                                  ("Swedish", "The classic therapeutic massage, for muscle relaxation and better circulation."),
                                  ("Aromatherapy", "A massage with aromatic oils such as tea tree, jasmine, lavender and rosemary."),
                                  ("Four-hand", "Two therapists work on one guest at the same time, with matched movements. It is the one to book when you cannot decide.")]),
            ("Dry massage", [("Traditional Thai", "Fully clothed, on a mat, with stretching, pulling and rocking to release tension and improve flexibility.")]),
            ("Beauty", [("Facial reflexology", "Gentle pressure on points across the face, forehead, ears and chin."),
                        ("Pedicure", "Nails trimmed and shaped, cuticles tended, feet exfoliated, hydrated and massaged, with polish if you like."),
                        ("Manicure", "Nails filed and shaped, cuticles tidied, a hand massage, and a colour of your choice.")]),
            ("Quick treatments", [("Back, neck and shoulder massage", "Made for people who have just driven for four hours. It eases tight muscles and helps you relax."),
                          ("Foot reflexology", "Steady pressure on points of the foot, held until they release."),
                          ("Head massage", "Slow, firm strokes on the scalp and neck. Good at the end of the day.")])]
    menu_html = '<div class="menu-grid">%s</div>' % "".join(
        '<div data-reveal><h3>%s</h3><ul>%s</ul></div>' % (g, "".join('<li><b>%s</b><span>%s</span></li>' % (n, d) for n, d in items))
        for g, items in menu)
    body = (hero(P, "spa-room", "Spa &amp; pools", "Massage, reflexology and slow beauty rituals, then a long swim at the edge of the valley.", 1600) +
            seo.intro(P, seo.blocks(lead)) +
            '<section class="sec t-cream" id="treatments"><div class="wrap">%s%s<div class="btn-row center"><a class="btn" href="tel:%s">%sCall to book</a></div></div></section>' % (
                head("Treatments", h_tm, rest(bl_tm)), menu_html, TEL1, ico("phone")) +
            prose_sec(h_wm, bl_wm, "t-sand") +
            '<section class="sec t-ivory" id="pools"><div class="wrap">%s%s</div></section>' % (
                zig("swimming-pool", "hero-infinity-pool", "Infinity pool", h_ip, seo.blocks(bl_ip), w=1600),
                zig("private-pool-villa", None, "Private plunge pools", h_ow, seo.blocks(bl_ow), rev=True, w=1080)) +
            '<section class="sec t-sand"><div class="wrap wrap--narrow">%s</div></section>' % head("A slow day", h_ww, seo.blocks(bl_ww)) +
            seo.faq_section(P, "t-cream", ico=ico))
    out.append(page("spa.html", "", "", body, active="spa", og="spa-room"))

    # ================================================================ EVENTS HUB  (/events-php/)
    P = seo.PAGES["/events-php/"]
    lead, _ = seo.split_sections(P)

    def feat(img, w, badge, title, body_html, ticks, btns, rev=False, id_=""):
        return ('<div class="feat%s"%s><div class="feat__img img-reveal" data-reveal>%s</div><div class="feat__card" data-reveal style="--d:.15s">'
                '<span class="badge">%s</span><h2 class="h2">%s</h2><div class="prose doc">%s</div><ul>%s</ul><div class="btn-row">%s</div></div></div>') % (
            " feat--rev" if rev else "", (' id="%s"' % id_) if id_ else "", pic(img, None, "(max-width: 1024px) 100vw, 58vw", w),
            badge, title, body_html, "".join('<li>%s%s</li>' % (ico("check"), t) for t in ticks), btns)
    enq = '<a class="btn" href="#enquire">Enquire</a>'
    h_w, bl_w = seo.find_section(P, "Destination weddings")
    h_c, bl_c = seo.find_section(P, "Corporate")
    h_g, bl_g = seo.find_section(P, "The campground")
    h_b, bl_b = seo.find_section(P, "Birthdays")
    h_t, bl_t = seo.find_section(P, "Tell us")
    stats = ('<dl class="stats" style="margin-top:36px"><div class="stat"><dd><span data-count="110">110</span></dd><dt>Acres of forest &amp; grounds</dt></div>'
             '<div class="stat"><dd><span data-count="100">100</span></dd><dt>Guests in the conference room</dt></div>'
             '<div class="stat"><dd>2.5</dd><dt>Acre hilltop campground</dt></div>'
             '<div class="stat"><dd><span data-count="14">14</span></dd><dt>Kinds of stay for your guests</dt></div></dl>')
    body = (hero(P, "private-party", "Weddings &amp; events", "Destination weddings, corporate retreats, private parties and festival nights across a 110-acre estate.") +
            seo.intro(P, seo.blocks(lead), extra=stats) +
            '<section class="sec t-cream" id="weddings"><div class="wrap">%s</div></section>' % feat(
                "wedding-arch", 800, "Weddings", h_w, seo.blocks(bl_w),
                ["Banquet hall and lawn, indoors and out", "Menus by our master chefs", "Fourteen kinds of stay, so everyone wakes up at the wedding"],
                enq + '<button type="button" class="more" data-video="diFpz4c9aXU">%sWatch the film</button>' % ico("play")) +
            '<section class="sec t-ivory" id="corporate"><div class="wrap">%s</div></section>' % feat(
                "conference-hall", 1600, "Offsites", h_c, seo.blocks(bl_c),
                ["A conference room for up to 100 guests", "Open event grounds and lawns", "Team-building on the trails and ranges"], enq, rev=True) +
            '<section class="sec t-cream" id="campground"><div class="wrap">%s</div></section>' % feat(
                "bonfire-night", 1600, "2.5 acres, at the top", h_g, seo.blocks(bl_g),
                ["Archery, rifle shooting and the Kuda Caves trail in the package", "Horse riding, bullock cart rides, ATV rides and kayaking as add-ons", "Buffets and high tea at Six Degree North"], enq) +
            '<section class="sec t-ivory" id="parties"><div class="wrap">%s</div></section>' % feat(
                "full-moon-party", 1800, "Private parties", h_b, seo.blocks(bl_b),
                ["Open lawns and the hilltop campground", "Menus by our chefs, from buffets to barbecues", "Stays for the whole party"],
                enq + '<button type="button" class="more" data-video="hsmjSa_sXec">%sWatch: Holi at the resort</button>' % ico("play"), rev=True) +
            '<section class="sec t-dark" id="enquire"><div class="wrap zig"><div data-reveal><p class="eyebrow eyebrow--line">Enquire</p>'
            '<h2 class="h2">%s</h2><ul class="clist">%s</ul></div>'
            '<form class="form" data-enquiry novalidate data-reveal>%s<button class="btn btn--wa btn--block" type="submit">%sSend on WhatsApp</button>'
            '<button class="btn btn--light btn--block" type="button" data-enquiry-mail>%sOr send by email</button><p class="form__note" role="status" aria-live="polite"></p></form></div></section>' % (
                h_t, "".join('<li>%s<span>%s</span></li>' % (ico(ic), it) for it, ic in zip(ul_items(bl_t), ["rings", "mail", "guests", "clock"])),
                H["enquiry_fields"]("ev", stay_select=False, occasion=True, event=True), ico("wa"), ico("mail")) +
            seo.faq_section(P, "t-cream", ico=ico))
    out.append(page("events.html", "", "", body, active="events", og="private-party"))

    # ================================================================ ABOUT  (/about_us-php/)
    P = seo.PAGES["/about_us-php/"]
    lead, _ = seo.split_sections(P)
    h_j, bl_j = seo.find_section(P, "How the resort")
    h_l, bl_l = seo.find_section(P, "Light on the land")
    h_s, bl_s = seo.find_section(P, "Adventure with")
    h_p, bl_p = seo.find_section(P, "The people")
    vals = []
    for it, ic in zip(ul_items(bl_l), ["paw", "noplastic", "home", "moon"]):
        t, d = split_lead(it)
        vals.append('<div class="value" data-reveal>%s<h3>%s</h3><p>%s</p></div>' % (ico(ic), t, d))
    comm = []
    for it, ic in zip(ul_items(bl_s), ["home", "school", "route"]):
        t, d = split_lead(it)
        comm.append((ic, t, d, ""))
    people = []
    for i, it in enumerate(ul_items(bl_p)):
        t, d = split_lead(it)
        name, _, role = t.partition(", ")
        ini = "".join(w[0] for w in name.split()[:2])
        people.append('<div class="person" data-reveal style="--d:%.2fs"><span class="person__in" aria-hidden="true">%s</span><h3>%s</h3><small>%s</small><p>%s</p></div>' % (
            i * .1, ini, name, role, d))
    body = (hero(P, "hero-estate-aerial", "Our story", "A 110-acre luxury adventure resort in Tala, Raigad, since 2011.") +
            seo.intro(P, seo.blocks(lead)) +
            '<section class="sec--tight t-dark"><div class="wrap"><dl class="stats" style="margin-top:0;border:0">'
            '<div class="stat"><dd><span data-count="2011" data-from="1990">2011</span></dd><dt>Our first guests</dt></div>'
            '<div class="stat"><dd><span data-count="110">110</span></dd><dt>Acre private forest estate</dt></div>'
            '<div class="stat"><dd><span data-count="14">14</span></dd><dt>Kinds of stay among the trees</dt></div>'
            '<div class="stat"><dd>Zero</dd><dt>Single-use plastic, by design</dt></div></dl></div></section>'
            '<section class="sec t-ivory"><div class="wrap">%s</div></section>' % zig(
                "estate-aerial-cottages", "road-to-resort", "Not just a stay", h_j, seo.blocks(bl_j),
                '<div class="btn-row"><button type="button" class="btn" data-video="QdvGMgYUaVk">%sWatch the documentary</button></div>' % ico("play"), w=1600) +
            '<section class="sec t-cream" id="values"><div class="wrap">%s<div class="values">%s</div></div></section>' % (head("What we believe", h_l), "".join(vals)) +
            '<section class="sec t-ivory"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">Community</p><h2 class="h2">%s</h2></div>'
            '<p>The estate is part of Tala, and Tala is part of the estate. These are the commitments we hold ourselves to.</p></div>%s</div></section>' % (h_s, icards(comm)) +
            '<section class="sec t-sand"><div class="wrap">%s<div class="people">%s</div><div class="prose doc center" style="margin-top:44px">%s</div></div></section>' % (
                head("Leadership", h_p), "".join(people), rest(bl_p)) +
            seo.faq_section(P, "t-cream", ico=ico))
    out.append(page("about.html", "", "", body, active="about", og="hero-estate-aerial"))

    # ================================================================ GALLERY  (/gallery-php/)
    P = seo.PAGES["/gallery-php/"]
    lead, secs = seo.split_sections(P)
    gchips = "".join('<button type="button" class="chip" data-filter="%s" aria-pressed="%s">%s</button>' % (
        k, "true" if k == "all" else "false", esc(l)) for k, l in GALLERY_CATS)
    items = ""
    for n in GALLERY:
        alt, cat = PHOTOS[n]
        items += ('<button type="button" data-cat="%s" data-lb="gal" data-full="%s" data-alt="%s">%s<span>%s</span></button>') % (
            cat, H["src"](n, 1600), esc(alt), pic(n, alt, "(max-width: 720px) 100vw, (max-width: 1100px) 50vw, 33vw", 640), esc(alt))
    guide = "".join('<div class="gguide__item" data-reveal><h2 class="h3">%s</h2><div class="prose doc">%s</div></div>' % (h2, seo.blocks(bl))
                    for h2, bl in secs if not seo.plain(h2).lower().startswith("the forest, on film"))
    h_f, _ = seo.find_section(P, "The forest, on film")
    body = (hero(P, "hero-glass-house-night", "Gallery", "Stays, pools, trails and evenings around the fire. Tap any photo to see it larger.") +
            seo.intro(P, seo.blocks(lead)) +
            '<section class="sec t-ivory"><div class="wrap"><div class="gguide">%s</div>'
            '<div class="chips" role="group" aria-label="Filter photos" data-filter-group="galGrid">%s</div>'
            '<div class="gal" id="galGrid">%s</div></div></section>'
            '<section class="sec t-dark" id="films"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">On film</p><h2 class="h2">%s</h2></div>'
            '<div><p>Press play, and the hills come to you.</p><div class="btn-row" style="margin-top:20px"><a class="more" href="https://www.youtube.com/@ForestHillsatTala" target="_blank" rel="noopener">Visit our YouTube channel %s</a></div></div></div>'
            '<div class="car" data-car><div class="car__track">%s</div>%s</div></div></section>' % (
                guide, gchips, items, h_f or "The forest, on film", ico("arrow"), "".join(H["film_card"](f) for f in FILMS), H["car_ui"](True, "films")) +
            seo.faq_section(P, "t-cream", ico=ico))
    out.append(page("gallery.html", "", "", body, active="gallery", og="hero-glass-house-night"))

    # ================================================================ CONTACT  (/contact/)
    P = seo.PAGES["/contact/"]
    lead, _ = seo.split_sections(P)
    h_r, bl_r = seo.find_section(P, "Reach us")
    h_g, bl_g = seo.find_section(P, "Getting here")
    h_k, bl_k = seo.find_section(P, "Good to know")
    body = (hero(P, "road-to-resort", "Contact", "Reservations, events, or simply the best time to visit: our team is a call away.", 2400) +
            seo.intro(P, seo.blocks(lead)) +
            '<section class="sec t-cream"><div class="wrap">%s<div class="ccards" data-reveal>'
            '<div class="ccard">%s<h3>Reservations &amp; WhatsApp</h3><a href="tel:%s">%s</a><a href="tel:%s">%s</a><span>Every day, for bookings and stay questions.</span></div>'
            '<div class="ccard">%s<h3>Email</h3><a href="mailto:%s">%s</a><span>For stays, events and everything else.</span></div>'
            '<div class="ccard">%s<h3>Weddings &amp; events</h3><a href="tel:%s">%s</a><span>Talk through your plans with our events team.</span></div>'
            '<div class="ccard">%s<h3>Address</h3><p>%s</p><span><a href="%s" target="_blank" rel="noopener" style="font:inherit;font-size:14px;color:var(--brass-2)">Get directions</a></span></div>'
            '</div></div></section>' % (
                head("Talk to us", h_r), ico("phone"), TEL1, PHONE1, TEL2, PHONE2, ico("mail"), EMAIL, EMAIL, ico("rings"), TEL_EV, PHONE_EV,
                ico("pin"), ADDRESS, MAPS) +
            '<section class="sec t-ivory" id="getting-here">%s<div class="wrap" style="margin-top:clamp(50px,6vw,80px)" data-reveal>%s</div></section>' % (
                H["visit_block"](r, "Directions", h_g), seo.blocks(bl_g)) +
            '<section class="sec t-sand"><div class="wrap zig" style="margin-top:0"><div data-reveal><p class="eyebrow eyebrow--line">Before you come</p>'
            '<h2 class="h2">%s</h2><ul class="ticks">%s</ul></div>'
            '<form class="form" data-enquiry novalidate data-reveal><p class="h3" style="margin-bottom:18px">Send us a note</p>%s<button class="btn btn--wa btn--block" type="submit">%sSend on WhatsApp</button>'
            '<button class="btn btn--line btn--block" type="button" data-enquiry-mail>%sOr send by email</button><p class="form__note" role="status" aria-live="polite"></p></form></div></section>' % (
                h_k, "".join('<li>%s<span>%s</span></li>' % (ico("check"), it) for it in ul_items(bl_k)),
                H["enquiry_fields"]("ct", stay_select=True, occasion=True), ico("wa"), ico("mail")) +
            seo.faq_section(P, "t-cream", ico=ico))
    out.append(page("contact.html", "", "", body, active="contact", og="road-to-resort"))
    return out
