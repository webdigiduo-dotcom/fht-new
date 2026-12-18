# -*- coding: utf-8 -*-
"""Inner pages for Forest Hills at Tala (v3)."""
from data import *  # noqa: F401,F403


def build(page, H):
    esc, ico, pic, phero = H["esc"], H["ico"], H["pic"], H["phero"]
    B = H["BOOK_H"]
    out = []

    def zig(img, small, eyebrow, title, paras, extra="", rev=False, w=1024, tone_alt=None, id_=""):
        ps = "".join("<p>%s</p>" % p for p in paras)
        sm = '<div class="zig__small img-reveal" data-reveal style="--d:.25s">%s</div>' % pic(small, None, "22vw", 640) if small else ""
        return ('<div class="zig%s"%s><div class="zig__media"><div class="img-reveal" data-reveal>%s</div>%s</div>'
                '<div class="zig__copy" data-reveal><p class="eyebrow eyebrow--line">%s</p><h2 class="h2">%s</h2>%s%s</div></div>') % (
            " zig--rev" if rev else "", (' id="%s"' % id_) if id_ else "", pic(img, tone_alt, "(max-width: 1024px) 100vw, 50vw", w), sm,
            eyebrow, title, ps, extra)

    def icards(items, cls=""):
        return '<div class="icards %s">%s</div>' % (cls, "".join(
            '<div class="icard" data-reveal style="--d:%.2fs">%s<h3>%s</h3><p>%s</p>%s</div>' % (
                (i % 4) * .07, ico(ic), h, p, ('<small>%s</small>' % s) if s else "")
            for i, (ic, h, p, s) in enumerate(items)))

    def times(items, cls=""):
        return '<ul class="times %s">%s</ul>' % (cls, "".join('<li><small>%s</small><b>%s</b></li>' % (a, b) for a, b in items))

    # ================================================================ STAYS
    r = ""
    chips = [("all", "All", 14), ("villa", "Villas", 4), ("tree", "Tree houses", 2), ("cottage", "Cottages", 6),
             ("tent", "Rooms &amp; tents", 2), ("pool", "With a pool", 2), ("family", "Sleeps 4", 2)]
    chip_html = "".join('<button type="button" class="chip" data-filter="%s" aria-pressed="%s">%s <small>%d</small></button>' % (
        k, "true" if k == "all" else "false", l, n) for k, l, n in chips)
    rows = "".join('<article class="srow" data-cat="%s" id="%s"><div class="srow__media">%s</div>%s</article>' % (
        s["cat"], s["slug"], H["mini"](s, r, "(max-width: 1024px) 100vw, 55vw"), H["stay_info"](s, r, "h2", True)) for s in STAYS)
    every = [("wifi", "Free Wi-Fi", "Across the estate.", ""), ("bell", "24&times;7 room service", "Meals brought to your door.", ""),
             ("paw", "Pets welcome", "In our pet-friendly stays.", ""), ("car", "Transfers", "Vehicle transfers on request.", ""),
             ("parking", "Parking", "Complimentary, on site.", ""), ("noplastic", "Plastic-free", "No single-use plastic, by design.", ""),
             ("pool", "The pools", "The infinity pool is open to every guest.", ""), ("sunset", "Sunset point", "High tea every evening, 5:00 to 6:30.", "")]
    body = (phero(r, "stay-glass-house", "Accommodation", "Fourteen ways<em>to sleep in the forest</em>",
                  "Glass villas, private pool suites, tree houses and earthen cottages, each set apart among the trees.", [("Stays", None)], 2393) +
            '<section class="sec t-ivory"><div class="wrap"><header class="head center" data-reveal><p class="eyebrow eyebrow--lines">The collection</p>'
            '<h2 class="h2">Every stay, <em>its own quiet</em></h2><p>Whichever you choose, the whole estate is yours to wander: the pools, the trails, the sunset point and the restaurant on the edge of the valley.</p></header>'
            '<div class="chips" role="group" aria-label="Filter stays" data-filter-group="stayList">%s</div><div id="stayList">%s</div></div></section>'
            '<section class="sec t-cream"><div class="wrap"><header class="head center" data-reveal><p class="eyebrow eyebrow--lines">With every stay</p>'
            '<h2 class="h2">Looked after, <em>wherever you sleep</em></h2></header>%s</div></section>'
            '<section class="sec t-ivory"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">Good to know</p><h2 class="h2">Plan <em>your stay</em></h2></div>'
            '<p>Please bring a valid Aadhaar card or passport for check-in. Extra mattresses are chargeable; children above 5 are charged &#8377;5,000 per day, and above 15 at the adult rate. '
            'Timings may change with the season and resort policy.</p></div>%s<div class="btn-row center"><a class="btn" href="%s" target="_blank" rel="noopener">See live rates</a>'
            '<a class="btn btn--line" href="contact.html#faq">Stay policies &amp; FAQs</a></div></div></section>') % (
        chip_html, rows, icards(every, "icards--4"), times(TIMES), B)
    out.append(page("stays.html", "Stays | Glass Villas, Tree Houses & Cottages | Forest Hills at Tala",
                    "Fourteen ways to stay at Forest Hills at Tala: the Glass House, Hermitage private pool suites, tree houses, container and tropical villas, themed and earthen cottages.",
                    body, active="stays", og="stay-glass-house"))

    # ================================================================ STAY DETAIL PAGES
    r = "../"
    around = [("sunset-view", "Sunset point", "An uninterrupted horizon, and high tea to go with it.", "experiences.html#views"),
              ("swimming-pool", "The pools", "Swim to the edge and the water seems to pour into the valley.", "spa.html#pools"),
              ("trail-caves", "Kuda Caves trail", "A morning walk through the forest to ancient Buddhist caves.", "experiences.html#adventure")]
    around_html = "".join(('<a class="pcard" href="{r}%s" data-reveal style="--d:%.2fs"><div class="pcard__img">%s</div><div class="pcard__body">'
                           '<small>Around your stay</small><h3>%s</h3><p>%s</p></div></a>') % (
        h, i * .1, pic(img, None, "(max-width: 1024px) 50vw, 30vw", 640), t, p) for i, (img, t, p, h) in enumerate(around)).replace("{r}", r)
    for s in STAYS:
        facts = "".join('<li>%s<span><small>%s</small><b>%s</b></span></li>' % (ico(i), l, esc(v)) for i, l, v in H["stay_facts"](s, 7) if l not in ("Check-in", "Check-out"))
        if s["extra"]:
            facts += '<li>%s<span><small>Extra beds</small><b>%s</b></span></li>' % (ico("plus"), esc(s["extra"].lstrip("+")))
        feats = "".join('<li>%s%s</li>' % (ico("check"), esc(f)) for f in s["features"])
        suites = ""
        if s.get("suites"):
            suites = ('<h3 class="h3" style="margin-top:46px">Four suites, <em>each with its own water</em></h3><ul class="suites">%s</ul>') % "".join(
                '<li><b>%s</b><span>%s &middot; %s</span></li>' % (n, a, b) for n, a, b in s["suites"])
        gal = ""
        if len(s["imgs"]) > 1:
            btns = "".join(('<button type="button" data-lb="stay" data-full="%s" data-alt="%s" aria-label="Open photo %d of %s">%s</button>') % (
                H["src"](n, 1600), esc("%s, photo %d" % (s["name"], i + 1)), i + 1, esc(s["name"]),
                pic(n, "", "(max-width: 720px) 50vw, 25vw" if i else "(max-width: 720px) 100vw, 50vw", 1024 if i == 0 else 640))
                for i, n in enumerate(s["imgs"]))
            gal = ('<section class="sec t-cream"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">A closer look</p>'
                   '<h2 class="h2">Inside the <em>%s</em></h2></div><p>Tap a photo to see it larger.</p></div><div class="sgal" data-reveal>%s</div></div></section>') % (
                esc(s["name"]), btns)
        others = [o for o in STAYS if o["slug"] != s["slug"]]
        idx = STAYS.index(s)
        others = (STAYS[idx + 1:] + STAYS[:idx])[:6]
        cards = "".join(H["stay_card"](o, r) for o in others)
        body = (phero(r, s["imgs"][0], esc(s["type"]), "%s<em>%s</em>" % (esc(s["name"]), esc(s["tagline"])), "",
                      [("Stays", r + "stays.html"), (esc(s["name"]), None)], 1920) +
                '<section class="sfacts" aria-label="At a glance"><div class="wrap"><ul>%s</ul></div></section>'
                '<section class="sec t-ivory"><div class="wrap sdetail"><div data-reveal><p class="eyebrow eyebrow--line">%s</p><h2 class="h2">%s</h2>'
                '<div class="prose lead" style="margin-top:24px">%s</div>'
                '<h3 class="h3" style="margin-top:46px">In the <em>room</em></h3><ul class="ticks">%s</ul>%s</div>'
                '<aside class="bookcard" data-reveal style="--d:.15s"><h3>Reserve the %s</h3><p>See live rates and availability, and book instantly. Or send us your dates and we&rsquo;ll confirm on WhatsApp.</p>'
                '<div class="btn-row"><a class="btn" href="%s" target="_blank" rel="noopener">Check availability</a></div>'
                '<form class="form" data-enquiry novalidate><input type="hidden" name="stay" data-label="Stay" value="%s">'
                '<div class="form__row"><label class="field"><span>Check-in</span><input type="date" name="checkin" data-label="Check-in" required></label>'
                '<label class="field"><span>Check-out</span><input type="date" name="checkout" data-label="Check-out"></label></div>'
                '<div class="form__row"><label class="field"><span>Guests</span><select name="guests" data-label="Guests"><option>2 adults</option><option>1 adult</option><option>2 adults, 1 child</option><option>2 adults, 2 children</option><option>3 adults</option><option>4 adults</option></select></label>'
                '<label class="field"><span>Your name</span><input name="name" data-label="Name" autocomplete="name"></label></div>'
                '<button class="btn btn--wa btn--block" type="submit">%sSend dates on WhatsApp</button><p class="form__note" role="status" aria-live="polite"></p></form></aside></div></section>'
                '%s'
                '<section class="sec t-ivory"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">Step outside</p><h2 class="h2">The estate <em>is yours</em></h2></div>'
                '<p>Wherever you stay, the pools, the trails, the sunset point and Café Valley are a short walk away.</p></div><div class="pcards">%s</div></div></section>'
                '<section class="sec t-sand"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">Good to know</p><h2 class="h2">Plan <em>your stay</em></h2></div>'
                '<p>Please bring a valid Aadhaar card or passport for check-in. Extra mattresses are chargeable; children above 5 are charged &#8377;5,000 per day, and above 15 at the adult rate.</p></div>%s</div></section>'
                '<section class="sec t-ivory"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">Keep exploring</p><h2 class="h2">Other ways <em>to stay</em></h2></div>'
                '<div><p>Thirteen more stays, each with its own character.</p><div class="btn-row" style="margin-top:20px"><a class="more" href="{r}stays.html">Compare all 14 stays %s</a></div></div></div>'
                '<div class="car" data-car data-reveal><div class="car__track">%s</div>%s</div></div></section>') % (
            facts, esc(s["kicker"]), s["title"], "".join("<p>%s</p>" % esc(p) for p in s["body"]), feats, suites,
            esc(s["name"]), B, esc(s["name"]), ico("wa"), gal, around_html, times(TIMES), ico("arrow"), cards, H["car_ui"](False, "stays"))
        body = body.replace("{r}", r)
        out.append(page("stays/%s.html" % s["slug"], "%s | %s | Forest Hills at Tala" % (s["name"], s["type"]),
                        "%s %s Sleeps %s. Book the %s at Forest Hills at Tala, Raigad." % (s["tagline"], s["summary"], s["sleeps"], s["name"]),
                        body, active="stays", og=s["imgs"][0]))

    # ================================================================ EXPERIENCES
    r = ""
    adv_cards = ""
    for i, (name, tag, img, ic, desc) in enumerate(ADVENTURES):
        media = pic(img, None, "(max-width: 720px) 100vw, (max-width: 1024px) 50vw, 33vw", 1024) if img else ico(ic)
        adv_cards += ('<div class="pcard%s" data-reveal style="--d:%.2fs"><div class="pcard__img"><span class="pcard__num">%02d</span>%s</div>'
                      '<div class="pcard__body"><small>%s</small><h3>%s</h3><p>%s</p></div></div>') % (
            "" if img else " pcard--icon", (i % 3) * .08, i + 1, media, esc(tag), esc(name), esc(desc))
    onreq = icards([("sparkle", esc(n), esc(p), esc(t)) for n, t, p in ON_REQUEST], "icards--4")
    fam = icards([("paw", "Petting zoo", "Meet the estate&rsquo;s gentler residents, a favourite with younger guests.", ""),
                  ("clay", "Pottery workshops", "Shape something to take home, at an unhurried pace.", ""),
                  ("sprout", "Organic farm", "See where good food begins, on the estate and at farms close by.", ""),
                  ("fire", "Bonfire nights", "Stories, music and a crackling fire beneath the stars.", "")], "icards--4")
    body = (phero(r, "trail-caves", "Experiences", "Days shaped<em>by the forest</em>",
                  "Sunrise treks, sunset tea, and every gentle adventure in between, for families, couples and friends.", [("Experiences", None)], 2400) +
            '<section class="sec t-ivory"><div class="wrap">%s</div></section>' % zig(
                "infinity-pool-couple", "archery", "The experience", "Fill the day, or leave it <em>beautifully empty</em>",
                ["Wake to birdsong, walk to ancient caves, swim at the edge of the valley, and end the day by a fire beneath more stars than you knew were there.",
                 "The air is fresh, the views are wide, and there is always something to do. Explore the jungle trails, try your hand at archery, or simply settle in by the pool. The estate is made for slowing down as much as for setting off.",
                 "Families find a place for everyone here, from a petting zoo and pottery for the children to quiet corners for grown-ups. Our team will happily plan a day around you."],
                '<div class="btn-row"><button type="button" class="btn" data-drawer-open>Plan my days</button></div>', w=1080) +
            '<section class="sec t-dark" id="adventure"><div class="wrap"><header class="head center" data-reveal><p class="eyebrow eyebrow--lines">Adventure</p>'
            '<h2 class="h2">Seven adventures, <em>one estate</em></h2><p class="muted">From the archery range to the Kuda Caves, every adventure starts a short walk from your stay.</p></header>'
            '<div class="pcards">%s</div></div></section>'
            '<section class="sec t-ivory" id="on-request"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">On request</p><h2 class="h2">A few more, <em>arranged for you</em></h2></div>'
            '<p>These can be arranged at an additional cost or on request, depending on the season. Ask our team when you book.</p></div>%s</div></section>'
            '<section class="sec t-cream day" id="day"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">A day here</p><h2 class="h2">From first light <em>to the last star</em></h2></div>'
            '<p>A suggested rhythm for a day at the estate. Keep what you love and skip the rest.</p></div>%s</div></section>'
            '<section class="sec t-ivory" id="views"><div class="wrap">%s%s</div></section>'
            '<section class="sec t-sand" id="families"><div class="wrap"><header class="head center" data-reveal><p class="eyebrow eyebrow--lines">Families &amp; children</p>'
            '<h2 class="h2">A place for <em>everyone</em></h2><p>Gentle things for little ones, and plenty for the grown-ups to enjoy too.</p></header>%s</div></section>') % (
        adv_cards, onreq, H["day_track"](),
        zig("sunset-view", None, "Sunset point", "An uninterrupted horizon, <em>and high tea</em>",
            ["The estate sits on a hill in the forests of the Sahyadri mountains, so sunrise and sunset come with a view from the stays and from all across the resort.",
             "From the hilltop sunset point there is nothing between you and the horizon. We serve high tea here every evening, so you can enjoy a light bite while the sky changes colour."], w=1600),
        zig("trail-caves", None, "Kuda Caves", "A morning walk to <em>ancient caves</em>",
            ["Close to the estate lie the Kuda Caves, a rare set of ancient Buddhist caves. We arrange a morning trek through the forest to reach them, a walk that wakes up every sense."],
            '<div class="btn-row"><a class="btn btn--line" href="%s" target="_blank" rel="noopener">Plan a trek</a></div>' % esc(WA), rev=True, w=1600),
        fam)
    out.append(page("experiences.html", "Experiences & Adventure | Forest Hills at Tala, Raigad",
                    "Archery, rifle shooting, the Kuda Caves trek, ATV rides, cycling, stargazing and birdwatching on a 110-acre forest estate near Mumbai and Pune.",
                    body, active="experiences", og="trail-caves"))

    # ================================================================ DINING
    body = (phero(r, "dining-view", "Dining", "Dining<em>with the whole valley for a view</em>",
                  "Seasonal plates and soft music beside the infinity pool, from the first coffee to the last course.", [("Dining", None)], 2400) +
            '<section class="sec t-ivory"><div class="wrap">%s%s</div></section>' % (
                zig("dining-view", "evening-gathering", "Café Valley", "The jewel of the resort, <em>on the crest of the valley</em>",
                    ["Perched between a lagoon-like pool and the edge of the valley, Café Valley is a multi-cuisine restaurant with a menu of many hues and a natural ambience that carries you somewhere else entirely.",
                     "Come for the sunset, stay with your favourite drink, and let the evening run on until the first stars appear."], w=1600),
                zig("infinity-pool-couple", None, "Breakfast with a view", "Mornings, served <em>in nature&rsquo;s embrace</em>",
                    ["Step onto your balcony as the panorama unfolds, with a plateful of morning nourishment waiting. Or take breakfast by the pool, from freshly squeezed juices to tropical fruit and hot drinks, with the sun glittering on the water beside you."],
                    rev=True, w=1080)) +
            '<section class="sec t-cream"><div class="wrap"><header class="head center" data-reveal><p class="eyebrow eyebrow--lines">Meal times</p>'
            '<h2 class="h2">The day&rsquo;s <em>table</em></h2><p>Times may change with the season and resort policy. Our team will confirm them when you arrive.</p></header>%s</div></section>'
            '<section class="sec t-ivory" id="high-tea"><div class="wrap">%s</div></section>'
            '<section class="sec t-dark"><div class="wrap"><header class="head center" data-reveal><p class="eyebrow eyebrow--lines">More ways to dine</p>'
            '<h2 class="h2">Your table, <em>wherever you like it</em></h2></header>%s</div></section>') % (
        times([("Breakfast", "8:00 to 10:30 am"), ("Lunch", "1:00 to 3:30 pm"), ("Sunset view tea", "5:00 to 6:30 pm"),
               ("Dinner", "8:30 to 11:00 pm"), ("Room service", "24&times;7"), ("Bonfire &amp; barbecue", "On request")]),
        zig("sunset-view", None, "Sunset high tea", "Tea, a light bite, <em>and the sky on fire</em>",
            ["Every evening from 5:00 to 6:30, high tea is served at the hilltop sunset point, with nothing between you and the horizon."],
            '<div class="btn-row"><a class="btn" href="%s" target="_blank" rel="noopener">Book your stay</a></div>' % B, w=1600),
        icards([("bell", "In-room dining", "Order from the full menu and we&rsquo;ll bring it to your door. Speak to our chefs about something made just for you.", ""),
                ("fire", "Barbecue &amp; bonfire", "Barbecue nights and a crackling bonfire, arranged on request.", ""),
                ("tent", "Six Degree North", "At the campground: a breakfast spread, buffet lunches and dinners, and high tea with the sunset.", "")]))
    out.append(page("dining.html", "Dining at Café Valley | Forest Hills at Tala",
                    "Café Valley, the multi-cuisine poolside restaurant on the crest of the valley, breakfast with a view, sunset high tea and in-room dining at Forest Hills at Tala.",
                    body, active="dining", og="dining-view"))

    # ================================================================ SPA
    menu = [("Oil body massage", [("Balinese", "A blend of techniques: acupressure, skin rolling, friction and percussion, with firm and gentle strokes."),
                                  ("Deep tissue", "Slow, deep strokes and sustained pressure that reach the inner layers of muscle and connective tissue."),
                                  ("Swedish", "The classic therapeutic massage, for muscle relaxation and better circulation."),
                                  ("Aromatherapy", "A massage with aromatic oils such as tea tree, jasmine, lavender and rosemary."),
                                  ("Four-hand", "Two therapists working in synchrony, like two full-body massages at once.")]),
            ("Dry massage", [("Traditional Thai", "Fully clothed, on a mat, with stretching, pulling and rocking to release tension and improve flexibility.")]),
            ("Beauty", [("Facial reflexology", "Gentle pressure on points across the face, forehead, ears and chin."),
                        ("Pedicure", "Nails trimmed and shaped, cuticles tended, feet exfoliated, hydrated and massaged, with polish if you like."),
                        ("Manicure", "Nails filed and shaped, cuticles tidied, a hand massage, and a colour of your choice.")]),
            ("And also", [("Foot reflexology", "Sustained, detailed pressure on specific reflex points of the feet, held until released."),
                          ("Head massage", "A deep, focused massage of the head, for when you need to let go of the day.")])]
    menu_html = '<div class="menu-grid">%s</div>' % "".join(
        '<div data-reveal><h3>%s</h3><ul>%s</ul></div>' % (g, "".join('<li><b>%s</b><span>%s</span></li>' % (n, d) for n, d in items))
        for g, items in menu)
    body = (phero(r, "spa-room", "Spa &amp; pools", "A spa retreat<em>above the hills</em>",
                  "Massage, reflexology and slow beauty rituals, then a long swim at the edge of the valley.", [("Spa &amp; pools", None)], 1600) +
            '<section class="sec t-ivory"><div class="wrap">%s</div></section>' % zig(
                "spa-room", "swimming-pool", "Wellness", "Made for doing <em>as little as possible</em>",
                ["A treatment, a swim, and an afternoon that drifts slowly toward sunset. The spa is a calm, wood-lined space on the hill, with the forest just outside.",
                 "Book at reception when you arrive, or call ahead and we&rsquo;ll keep a time for you."],
                '<div class="btn-row"><a class="btn" href="tel:%s">%sCall to book</a><a class="more" href="#treatments">See the menu %s</a></div>' % (TEL1, ico("phone"), ico("arrow")),
                w=1600) +
            '<section class="sec t-cream" id="treatments"><div class="wrap"><header class="head center" data-reveal><p class="eyebrow eyebrow--lines">Treatments</p>'
            '<h2 class="h2">The treatment <em>menu</em></h2><p>Our therapists will help you choose. Ask about combining treatments for a longer ritual.</p></header>%s</div></section>'
            '<section class="sec t-ivory" id="pools"><div class="wrap">%s%s</div></section>') % (
        menu_html,
        zig("swimming-pool", "hero-infinity-pool", "Infinity pool", "Unwind where the forest <em>meets stillness</em>",
            ["Swim to the edge and the water seems to pour into the valley. Float, read, or simply watch the light move across the hills as the sun sets behind the mountains."], w=1600),
        zig("private-pool-villa", None, "Private plunge pools", "Your own water, <em>your own quiet</em>",
            ["The Hermitage suites each come with a pool of their own, for a dip at dawn or a soak beneath the stars."],
            '<div class="btn-row"><a class="btn btn--line" href="stays/hermitage.html">See the Hermitage</a></div>', rev=True, w=1080))
    out.append(page("spa.html", "Spa & Pools | Forest Hills at Tala",
                    "A hilltop spa with Balinese, Swedish, deep-tissue, aromatherapy and four-hand massages, an infinity pool over the valley and private plunge pools at Forest Hills at Tala.",
                    body, active="spa", og="spa-room"))

    # ================================================================ EVENTS
    def feat(img, w, badge, title, paras, ticks, btns, rev=False, id_=""):
        return ('<div class="feat%s"%s><div class="feat__img img-reveal" data-reveal>%s</div><div class="feat__card" data-reveal style="--d:.15s">'
                '<span class="badge">%s</span><h2 class="h2">%s</h2>%s<ul>%s</ul><div class="btn-row">%s</div></div></div>') % (
            " feat--rev" if rev else "", (' id="%s"' % id_) if id_ else "", pic(img, None, "(max-width: 1024px) 100vw, 58vw", w),
            badge, title, "".join("<p>%s</p>" % p for p in paras), "".join('<li>%s%s</li>' % (ico("check"), t) for t in ticks), btns)
    enq = ('<a class="btn" href="#enquire">Enquire</a>')
    body = (phero(r, "private-party", "Weddings &amp; events", "Celebrations<em>with a forest for a venue</em>",
                  "Destination weddings, corporate retreats, private parties and festival nights across a 110-acre estate.", [("Events", None)], 1920) +
            '<section class="sec t-ivory"><div class="wrap"><header class="head center" data-reveal><p class="eyebrow eyebrow--lines">Gather</p>'
            '<h2 class="h2">From the first idea <em>to the last song</em></h2><p>Our team plans every detail with you: the setting, the menu, the stays and the stars.</p></header>'
            '<dl class="stats" data-reveal style="margin-top:0"><div class="stat"><dd><span data-count="110">110</span></dd><dt>Acres of forest &amp; grounds</dt></div>'
            '<div class="stat"><dd><span data-count="100">100</span></dd><dt>Guests in the conference room</dt></div>'
            '<div class="stat"><dd>2.5</dd><dt>Acre hilltop campground</dt></div>'
            '<div class="stat"><dd><span data-count="14">14</span></dd><dt>Kinds of stay for your guests</dt></div></dl></div></section>'
            '<section class="sec t-cream" id="weddings"><div class="wrap">%s<div style="margin-top:clamp(60px,8vw,110px)">%s</div></div></section>'
            '<section class="sec t-ivory" id="corporate"><div class="wrap">%s<div style="margin-top:clamp(60px,8vw,110px)">%s</div></div></section>'
            '<section class="sec t-cream" id="campground"><div class="wrap">%s</div></section>'
            '<section class="sec t-ivory" id="parties"><div class="wrap">%s</div></section>'
            '<section class="sec t-dark" id="enquire"><div class="wrap zig"><div data-reveal><p class="eyebrow eyebrow--line">Enquire</p>'
            '<h2 class="h2">Tell us what <em>you&rsquo;re celebrating</em></h2><p class="muted" style="margin-top:20px">Share a few details and our events team will come back to you with ideas, spaces and availability.</p>'
            '<ul class="clist"><li>%s<span><b><a href="tel:%s">%s</a></b>Weddings and events team</span></li><li>%s<span><b><a href="mailto:%s">%s</a></b>We usually reply within a day</span></li></ul></div>'
            '<form class="form" data-enquiry novalidate data-reveal>%s<button class="btn btn--wa btn--block" type="submit">%sSend on WhatsApp</button>'
            '<button class="btn btn--light btn--block" type="button" data-enquiry-mail>%sOr send by email</button><p class="form__note" role="status" aria-live="polite"></p></form></div></section>') % (
        feat("wedding-arch", 800, "Destination weddings", "Vows beneath the hills, <em>dinner under the stars</em>",
             ["From dreams to destinations, your love should know no boundaries. Plan the fairy-tale day of your life amid the forest, on a hilltop near Mumbai.",
              "With a banquet hall and lawn, gourmet menus by our master chefs and flexible arrangements, our team works as your partner from the first visit to the final farewell."],
             ["Banquet hall and lawn, indoors and out", "Creative concepts for every ritual", "Fourteen kinds of stay, so everyone wakes up at the wedding"],
             enq + '<button type="button" class="more" data-video="diFpz4c9aXU">%sWatch the film</button>' % ico("play")),
        icards([("rings", "Banquet hall &amp; lawn", "Stylish spaces indoors and out, for the ceremony and every celebration that follows.", ""),
                ("dish", "Gourmet menus", "Creative concepts from our team of master chefs, for every meal of the celebration.", ""),
                ("sparkle", "Creative concepts", "Ideas for every ritual and every space, shaped around the two of you.", ""),
                ("home", "Stays for every guest", "From the Glass House to the tents, the whole party sleeps under one forest canopy.", ""),
                ("calendar", "Flexible arrangements", "Intimate or grand, a single evening or a long weekend.", ""),
                ("guests", "Partners, start to finish", "Every detail, from the smallest to the most significant, taken care of.", "")]),
        feat("conference-hall", 1600, "Corporate offsites", "Offsites where teams <em>actually switch off</em>",
             ["Focused decisions come easier when the mind opens up to nature. Hold the strategy session in the morning, take the team to the archery range in the afternoon, and close the day with a buffet under the stars."],
             ["A conference room for up to 100 guests", "Open event grounds and lawns", "Team-building on the trails and ranges"], enq, rev=True),
        icards([("briefcase", "Conference room", "A professional space with modern amenities for meetings, presentations and workshops, for up to 100 guests.", ""),
                ("leaf", "Event grounds", "Expansive lawns amid the greenery, from team-building activities to networking receptions.", ""),
                ("dish", "Buffets &amp; barbecues", "Menus planned around your schedule, from working lunches to celebration dinners.", ""),
                ("pool", "Swimming pools", "The infinity pool and a pool lined with palms, for a well-earned swim between sessions.", ""),
                ("target", "Team-building", "Archery, the rifle range, trails and cycling: team-building that doesn&rsquo;t feel like work.", ""),
                ("fire", "After hours", "Evenings with a bonfire and music, and the forest all around.", "")]),
        feat("bonfire-night", 1600, "The campground", "Camping, taken to <em>another level</em>",
             ["Our campground sits at the very top of the property, spread over 2.5 acres and overlooking miles of forest. Well-equipped tents, a magnificent bonfire with music, mouthwatering barbecue and movie nights under the stars.",
              "At Six Degree North, the day starts with a breakfast spread, followed by buffets for lunch and dinner, and high tea with the sunset."],
             ["In the package: archery, rifle shooting and the jungle trail to the Kuda Caves", "Add on: horse riding, bullock cart rides, ATV rides and kayaking", "On request: organic and prawn farm visits"], enq),
        feat("full-moon-party", 1800, "Private parties", "Birthdays, reunions and <em>nights by firelight</em>",
             ["Birthdays, anniversaries, reunions and festival nights, with the forest as your backdrop. Tell us the occasion and we&rsquo;ll shape the setting, the menu and the music around it."],
             ["Open lawns and the hilltop campground", "Menus by our chefs, from buffets to barbecues", "Stays for the whole party"],
             enq + '<button type="button" class="more" data-video="hsmjSa_sXec">%sWatch: Holi at the resort</button>' % ico("play"), rev=True),
        ico("rings"), TEL_EV, PHONE_EV, ico("mail"), EMAIL, EMAIL,
        H["enquiry_fields"]("ev", stay_select=False, occasion=True, event=True), ico("wa"), ico("mail"))
    out.append(page("events.html", "Weddings, Corporate Offsites & Events | Forest Hills at Tala",
                    "Destination weddings, corporate offsites, a 2.5-acre hilltop campground and private parties on a 110-acre forest estate near Mumbai and Pune.",
                    body, active="events", og="private-party"))

    # ================================================================ ABOUT
    people = [("VC", "Viresh Chhabra", "Managing Director", "An entrepreneur with more than 25 years across shipping, real estate and hospitality, and an engineering graduate of Boston University. He brings a long-term investment vision and a focus on sustainable development."),
              ("PJ", "Pradeep Jain", "Chairman and Principal Investor", "A legal professional specialising in maritime law and arbitration, whose insight into complex legal and commercial matters guides the organisation&rsquo;s long-term, sustainable growth."),
              ("TS", "Tanashri Shivalkar", "Chief Executive Officer", "Founder of Backpackers India Group, with expertise across travel, tourism and experiential hospitality. She leads the resort&rsquo;s operations, guest experience and growth.")]
    body = (phero(r, "hero-estate-aerial", "Our story", "Built for the forest<em>not over it</em>",
                  "A 110-acre luxury adventure resort in Tala, Raigad, since 2011.", [("About", None)], 1920) +
            '<section class="sec t-ivory"><div class="wrap">%s</div></section>' % zig(
                "estate-aerial-cottages", "road-to-resort", "Since 2011", "The most luxurious thing is <em>the place itself</em>",
                ["Forest Hills at Tala began with a simple belief: the most luxurious thing a resort can offer is the place itself.",
                 "Established in 2011 in Tala village, in the Raigad district of Maharashtra, Forest Hills is a 110-acre luxury adventure resort that blends attentive service with experiences in nature. Its stays range from a duplex glass villa and container villas to private pool suites, themed villas, mud houses, tree houses, cottages and tents.",
                 "Perched on a mountain that faces the sea at sunset and the backwaters at sunrise, and tucked into dense, untouched forest, the estate promises a rare blend of privacy and indulgence, as peaceful or as adrenaline-filled as you like."],
                w=1600) +
            '<section class="sec--tight t-dark"><div class="wrap"><dl class="stats" style="margin-top:0;border:0">'
            '<div class="stat"><dd><span data-count="2011" data-from="1990">2011</span></dd><dt>Our first guests</dt></div>'
            '<div class="stat"><dd><span data-count="110">110</span></dd><dt>Acre private forest estate</dt></div>'
            '<div class="stat"><dd><span data-count="14">14</span></dd><dt>Kinds of stay among the trees</dt></div>'
            '<div class="stat"><dd>Zero</dd><dt>Single-use plastic, by design</dt></div></dl></div></section>'
            '<section class="sec t-ivory"><div class="wrap">%s</div></section>' % zig(
                "hero-deck-sunset", None, "Not just a stay", "A journey into <em>the heart of the Sahyadris</em>",
                ["Set within what looks like an artist&rsquo;s landscape of greenery, still water and the edge of a valley, the estate gives you a chance to rediscover a holistic sense of self, close to Mumbai and Pune yet a world away from both.",
                 "A private sanctuary with a stay for every mood. Families, couples and friends come for the outdoors, and the four-legged members of the family are welcome too. We respect nature to the fullest, and we hope you leave a little more connected to it."],
                '<div class="btn-row"><button type="button" class="btn" data-video="QdvGMgYUaVk">%sWatch the documentary</button></div>' % ico("play"),
                rev=True, w=1600) +
            '<section class="sec t-cream" id="values"><div class="wrap"><header class="head center" data-reveal><p class="eyebrow eyebrow--lines">What we believe</p>'
            '<h2 class="h2">Light on the land, <em>warm to everyone</em></h2></header>%s</div></section>' % H["values_block"]() +
            '<section class="sec t-ivory"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">Community</p><h2 class="h2">Adventure with <em>social responsibility</em></h2></div>'
            '<p>The estate is part of Tala, and Tala is part of the estate. These are the commitments we hold ourselves to.</p></div>%s</div></section>' % icards([
                ("home", "Local employment", "From building houses to organic farming and animal husbandry, the work of the estate is carried out by the people of Tala, so families can prosper close to home.", ""),
                ("school", "Education", "An educated community is essential to a prosperous one, so we support the local school, Ashok Lokhande Vidyamandir in Tala.", ""),
                ("route", "Study tours", "Learning happens everywhere, not only in the classroom. We help fund study tours and picnics so students can see the world beyond the village.", "")]) +
            '<section class="sec t-sand"><div class="wrap"><header class="head center" data-reveal><p class="eyebrow eyebrow--lines">Leadership</p>'
            '<h2 class="h2">The people <em>behind the place</em></h2><p>A team with expertise across law, real estate, entrepreneurship and hospitality, united by a deep appreciation for nature.</p></header>'
            '<div class="people">%s</div></div></section>' % "".join(
                '<div class="person" data-reveal style="--d:%.2fs"><span class="person__in" aria-hidden="true">%s</span><h3>%s</h3><small>%s</small><p>%s</p></div>' % (
                    i * .1, a, n, t, p) for i, (a, n, t, p) in enumerate(people)))
    out.append(page("about.html", "Our Story | Forest Hills at Tala, since 2011",
                    "Forest Hills at Tala is a 110-acre luxury adventure resort in Tala, Raigad, established in 2011: pet-friendly, plastic-free and rooted in the local community.",
                    body, active="about", og="hero-estate-aerial"))

    # ================================================================ GALLERY
    gchips = "".join('<button type="button" class="chip" data-filter="%s" aria-pressed="%s">%s</button>' % (
        k, "true" if k == "all" else "false", esc(l)) for k, l in GALLERY_CATS)
    items = ""
    for n in GALLERY:
        alt, cat = PHOTOS[n]
        items += ('<button type="button" data-cat="%s" data-lb="gal" data-full="%s" data-alt="%s">%s<span>%s</span></button>') % (
            cat, H["src"](n, 1600), esc(alt), pic(n, alt, "(max-width: 720px) 100vw, (max-width: 1100px) 50vw, 33vw", 640), esc(alt))
    body = (phero(r, "hero-glass-house-night", "Gallery", "Moments<em>from the hills</em>",
                  "Stays, pools, trails and evenings around the fire. Tap any photo to see it larger.", [("Gallery", None)], 1920) +
            '<section class="sec t-ivory"><div class="wrap"><div class="chips" role="group" aria-label="Filter photos" data-filter-group="galGrid">%s</div>'
            '<div class="gal" id="galGrid">%s</div></div></section>'
            '<section class="sec t-dark"><div class="wrap"><div class="head head--split" data-reveal><div><p class="eyebrow">On film</p><h2 class="h2">The forest, <em>on film</em></h2></div>'
            '<div><p>Press play, and the hills come to you.</p><div class="btn-row" style="margin-top:20px"><a class="more" href="https://www.youtube.com/@ForestHillsatTala" target="_blank" rel="noopener">Visit our YouTube channel %s</a></div></div></div>'
            '<div class="car" data-car><div class="car__track">%s</div>%s</div></div></section>') % (
        gchips, items, ico("arrow"), "".join(H["film_card"](f) for f in FILMS), H["car_ui"](True, "films"))
    out.append(page("gallery.html", "Gallery | Forest Hills at Tala",
                    "Photos and films of Forest Hills at Tala: the stays, the infinity pool, adventures, dining, events and the 110-acre estate.",
                    body, active="gallery", og="hero-glass-house-night"))

    # ================================================================ CONTACT
    faq = ""
    for group, qs in FAQ:
        faq += '<div class="qa-group"><h3>%s</h3>%s</div>' % (esc(group), "".join(
            '<details class="qa"><summary>%s%s</summary><div class="qa__a">%s</div></details>' % (esc(q), ico("plus"), a.replace("{r}", r))
            for q, a in qs))
    body = (phero(r, "road-to-resort", "Contact", "We&rsquo;d love<em>to hear from you</em>",
                  "Reservations, events, or simply the best time to visit: our team is a call away.", [("Contact", None)], 2400) +
            '<section class="sec t-ivory"><div class="wrap"><div class="ccards" data-reveal>'
            '<div class="ccard">%s<h3>Reservations</h3><a href="tel:%s">%s</a><a href="tel:%s">%s</a><span>Every day, for bookings and stay questions.</span></div>'
            '<div class="ccard">%s<h3>Email</h3><a href="mailto:%s">%s</a><span>For stays, events and everything else.</span></div>'
            '<div class="ccard">%s<h3>Weddings &amp; events</h3><a href="tel:%s">%s</a><span>Talk through your plans with our events team.</span></div>'
            '<div class="ccard">%s<h3>Address</h3><p>Taraste Village, Tala, Raigad, Maharashtra 402111</p><span><a href="%s" target="_blank" rel="noopener" style="font:inherit;font-size:14px;color:var(--brass-2)">Get directions</a></span></div>'
            '</div></div></section>'
            '<section class="sec t-cream" id="write"><div class="wrap zig"><div data-reveal><p class="eyebrow eyebrow--line">Write to us</p>'
            '<h2 class="h2">Send us <em>a note</em></h2><p class="muted" style="margin-top:20px">Tell us when you&rsquo;d like to come and what you have in mind. To book a stay right away, see live rates and availability online.</p>'
            '<div class="btn-row"><a class="btn" href="%s" target="_blank" rel="noopener">Check availability</a><a class="btn btn--line" href="%s" target="_blank" rel="noopener">%sWhatsApp us</a></div></div>'
            '<form class="form" data-enquiry novalidate data-reveal>%s<button class="btn btn--wa btn--block" type="submit">%sSend on WhatsApp</button>'
            '<button class="btn btn--line btn--block" type="button" data-enquiry-mail>%sOr send by email</button><p class="form__note" role="status" aria-live="polite"></p></form></div></section>'
            '<section class="sec t-ivory" id="getting-here">%s</section>'
            '<section class="sec t-cream" id="faq"><div class="wrap faq"><div data-reveal><p class="eyebrow eyebrow--line">Good to know</p><h2 class="h2">Questions, <em>answered</em></h2>'
            '<p class="muted" style="margin-top:20px">Can&rsquo;t find your answer? Call <a href="tel:%s">%s</a> or write to <a href="mailto:%s">%s</a>.</p></div>'
            '<div data-reveal>%s</div></div></section>') % (
        ico("phone"), TEL1, PHONE1, TEL2, PHONE2, ico("mail"), EMAIL, EMAIL, ico("rings"), TEL_EV, PHONE_EV, ico("pin"), MAPS,
        B, esc(WA), ico("wa"), H["enquiry_fields"]("ct", stay_select=True, occasion=True), ico("wa"), ico("mail"),
        H["visit_block"](r), TEL1, PHONE1, EMAIL, EMAIL, faq)
    out.append(page("contact.html", "Contact & Getting Here | Forest Hills at Tala",
                    "Call +91 98192 02000 or email info@foresthillstala.com. Forest Hills at Tala is at Taraste Village, Tala, Raigad, 2 to 3 hours from Mumbai and Pune.",
                    body, active="contact", og="road-to-resort"))
    return out
