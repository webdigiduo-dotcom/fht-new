# -*- coding: utf-8 -*-
"""Home page for Forest Hills at Tala (v3)."""
import re

import seo
from data import *  # noqa: F401,F403

HERO = [
    ("hero-infinity-pool", "Luxury adventure resort &middot; Tala, Raigad", "Where the forest<em>meets luxury</em>", "The infinity pool"),
    ("hero-glass-house-night", "Fourteen ways to stay", "Sleep inside<em>the forest</em>", "The Glass House at night"),
    ("hero-estate-aerial", "110 acres in the Sahyadris", "A private forest<em>a short drive from the city</em>", "The estate from above"),
    ("hero-deck-sunset", "Evenings at Forest Hills", "The mountain<em>faces the sea at sunset</em>", "A plunge pool deck at sunset"),
    ("stargazing", "Dark-sky nights", "More stars<em>than you knew were there</em>", "The Milky Way over the estate"),
]

AMENITIES = [
    ("swimming-pool", "pool", "Infinity pool", "Swim to the edge and the water seems to pour into the valley. Float, read, or watch the light move across the hills.", "spa.html#pools"),
    ("dining-view", "dish", "Cafe Valley", "Multi-cuisine plates on the crest of the valley, from the first coffee to the last course.", "dining.html"),
    ("spa-room", "spa", "Hilltop spa", "Balinese, Swedish, deep-tissue and four-hand massages in a calm, wood-lined space.", "spa.html"),
    ("private-pool-villa", "pool", "Private plunge pools", "The Hermitage suites each come with water of their own, for a dip at dawn or a soak beneath the stars.", "stays/hermitage.html"),
    ("sunset-view", "cup", "Sunset high tea", "Every evening from 5:00 to 6:30 at the hilltop sunset point, with nothing between you and the horizon.", "dining.html#high-tea"),
    ("bonfire-night", "fire", "The campground", "Tents, barbecue, bonfires and movie nights on 2.5 acres at the top of the estate.", "events.html#campground"),
    ("pet-friendly", "paw", "Pets welcome", "Pet-friendly stays mean the four-legged members of the family come along too.", "about.html#values"),
]

MOSAIC = ["hermitage-jasmine", "archery", "glass-house-outdoor-bath", "infinity-pool-couple", "stay-tree-hopper",
          "bonfire-night", "stay-camel-cabin", "sunset-view", "blue-butterfly-4", "stargazing"]


def build(page, H):
    esc, ico, pic, mini, stay_info = H["esc"], H["ico"], H["pic"], H["mini"], H["stay_info"]
    r = ""
    B = H["BOOK_H"]
    P = seo.PAGES["/"]
    lead, _ = seo.split_sections(P)

    def sec(name):
        h, bl = seo.find_section(P, name)
        return h, seo.blocks([b for b in bl if b["t"] != "cta"]), "".join(seo.cta_html(b) for b in bl if b["t"] == "cta")

    # ---------------- hero + booking bar
    slides = "".join(
        '<div class="hero__slide%s" data-cap="%s" aria-hidden="%s">%s</div>' % (
            " is-active" if i == 0 else "", c, "false" if i == 0 else "true",
            pic(img, "", "100vw", 1920, eager=(i == 0)))
        for i, (img, e, t, c) in enumerate(HERO))
    texts = "".join(
        '<div class="hero__text%s" aria-hidden="%s"><p class="eyebrow eyebrow--lines">%s</p><p class="hero__title">%s</p></div>' % (
            " is-active" if i == 0 else "", "false" if i == 0 else "true", e, t)
        for i, (img, e, t, c) in enumerate(HERO))
    hero = ('<section class="hero" data-hero aria-label="Welcome to Forest Hills at Tala"><div class="hero__stage">%s'
            '<div class="hero__shade"></div><div class="hero__copy">%s</div>'
            '<div class="hero__ui wrap"><div class="hero__count"><b data-hero-cur>01</b><span class="hero__bar"><i></i></span><span>%02d</span><span class="hero__capt" data-hero-cap>The infinity pool</span></div>'
            '<div class="hero__right"><button type="button" class="hero__film" data-video="DTUF9aSOta8"><span>%s</span>Watch the resort film</button>'
            '<div class="hero__arrows"><button type="button" class="round round--light" data-hero-prev aria-label="Previous slide">%s</button>'
            '<button type="button" class="round round--light" data-hero-next aria-label="Next slide">%s</button></div></div></div>'
            '</div>'
            '<div class="bookbar"><div class="wrap"><form class="bookbar__form" data-bookbar aria-label="Check availability">'
            '<label class="bookbar__f"><span>%sCheck-in</span><input type="date" name="checkin" required></label>'
            '<label class="bookbar__f"><span>%sCheck-out</span><input type="date" name="checkout" required></label>'
            '<div class="bookbar__f bookbar__f--guests"><span>%sGuests &amp; rooms</span>'
            '<button type="button" class="bookbar__guests-btn" aria-haspopup="true" aria-expanded="false" aria-controls="guestsPop">2 Adults &middot; 1 Room</button>'
            '<div class="guests-pop" id="guestsPop" role="group" aria-label="Guests and rooms">'
            '<div class="guests-pop__row" data-count-key="adults" data-min="1" data-max="20"><span><b>Adults</b><small>Ages 15 and above</small></span><span class="stepper"><button type="button" data-step="-1" aria-label="Fewer adults">&minus;</button><output>2</output><button type="button" data-step="1" aria-label="More adults">+</button></span></div>'
            '<div class="guests-pop__row" data-count-key="children" data-min="0" data-max="10"><span><b>Children</b><small>Under 15</small></span><span class="stepper"><button type="button" data-step="-1" aria-label="Fewer children">&minus;</button><output>0</output><button type="button" data-step="1" aria-label="More children">+</button></span></div>'
            '<div class="guests-pop__row" data-count-key="rooms" data-min="1" data-max="10"><span><b>Rooms</b><small>Or villas</small></span><span class="stepper"><button type="button" data-step="-1" aria-label="Fewer rooms">&minus;</button><output>1</output><button type="button" data-step="1" aria-label="More rooms">+</button></span></div>'
            '<button type="button" class="btn btn--sm guests-pop__done">Done</button></div></div>'
            '<div class="bookbar__go"><button class="btn" type="submit">Check availability</button></div></form>'
            '<p class="bookbar__alt">Prefer to talk it through? <a href="#" data-bookbar-wa>WhatsApp us your dates</a> or call <a href="tel:%s">%s</a></p></div></div></section>') % (
        slides, texts, len(HERO), ico("play"), ico("arrow-l"), ico("arrow"), ico("calendar"), ico("calendar"), ico("guests"), TEL1, PHONE1)

    # ---------------- welcome
    trip = [("estate-aerial-cottages", "Red roofs among the trees"), ("infinity-pool-couple", "Breakfast, afloat"),
            ("glass-house-outdoor-bath", "An open-air bath on the deck")]
    figs = "".join('<figure><div class="img-reveal" data-reveal style="--d:%.2fs">%s</div><figcaption>%s</figcaption></figure>' % (
        i * .12, pic(n, None, "(max-width: 720px) 50vw, 33vw", 1024), c) for i, (n, c) in enumerate(trip))
    welcome = ('<section class="sec t-ivory" id="welcome"><div class="wrap">'
               '<header class="head center" data-reveal><p class="eyebrow eyebrow--lines">Welcome to</p>'
               '<h1 class="h2 home-h1">Forest Hills <em>at Tala</em><span class="sr">: </span><span class="home-h1__sub">Luxury Adventure Resort in Raigad, Maharashtra, near Mumbai and Pune</span></h1>'
               '<p class="intro__short intro__short--center">%s</p>%s</header>'
               '<div class="welcome__trip">%s</div>'
               '<dl class="stats" data-reveal>'
               '<div class="stat"><dd><span data-count="110">110</span></dd><dt>Acres of private forest</dt></div>'
               '<div class="stat"><dd><span data-count="14">14</span></dd><dt>Kinds of stay</dt></div>'
               '<div class="stat"><dd><span data-count="2011" data-from="1990">2011</span></dd><dt>Welcoming guests since</dt></div>'
               '<div class="stat"><dd>3&ndash;4<small>hrs</small></dd><dt>From Mumbai &amp; Pune</dt></div></dl>'
               '%s'
               '<div class="btn-row center"><a class="btn btn--line" href="about.html">Our story</a></div>'
               '</div></section>') % (seo.merge_intro(P, seo.blocks([b for b in lead if b["t"] != "cta"]))[0], H["ORNAMENT"], figs,
                                      "".join(seo.cta_html(b) for b in lead if b["t"] == "cta"))

    # ---------------- stay categories: split header + one card per category with its stays
    _, st_bl = seo.find_section(P, "Fourteen ways")
    st_paras = seo.blocks([b for b in st_bl if b["t"] == "p" and "accommodations page" not in seo.plain(b["html"])])
    st_items = next((b["items"] for b in st_bl if b["t"] == "ul"), [])
    names = []
    for it in st_items:
        it = seo.clean_html(it)
        names.append(re.sub(r"^<b>[^<]*</b>\s*", "", it))
    perks = [("wifi", "Wi-Fi"), ("bell", "24&times;7 room service"), ("leaf", "Air-conditioned"), ("paw", "Pet-friendly stays")]
    cards = "".join(('<article class="scat" data-reveal style="--d:%.2fs"><a class="scat__media" href="stays.html#%s">%s'
                     '<span class="cat__frame"></span><span class="scat__num">%02d</span>'
                     '<span class="scat__label"><h3>%s</h3><small>%s</small><span class="cat__more">Explore %s</span></span></a>'
                     '<div class="scat__body"><p class="doc">%s</p></div></article>') % (
        i * .1, key, pic(img, PHOTOS.get(img, (label, ""))[0], "(max-width: 720px) 50vw, (max-width: 1024px) 50vw, 25vw", 1024),
        i + 1, esc(label), cnt, ico("arrow"), names[i] if i < len(names) else esc(p))
        for i, (key, label, cnt, img, p) in enumerate(CATS))
    stay_cats = ('<section class="sec t-cream" id="stay"><div class="wrap">'
                 '<div class="stayhead" data-reveal><div class="stayhead__title"><p class="eyebrow eyebrow--line">Stay</p>'
                 '<h2 class="h2">Fourteen ways to sleep <em>in the forest</em></h2><p class="sub">Glass, timber and earth</p></div>'
                 '<div class="stayhead__copy"><div class="prose doc">%s</div><ul class="perks">%s</ul></div></div>'
                 '<div class="scats">%s</div>'
                 '<div class="btn-row center"><a class="more" href="stays.html">Compare every option on our luxury accommodations page %s</a></div>'
                 '</div></section>') % (
        st_paras, "".join('<li>%s%s</li>' % (ico(ic), t) for ic, t in perks), cards, ico("arrow"))

    # ---------------- signature stays showcase (Forest Club-style)
    sig = [H["stay_by_slug"](s) for s in SIGNATURE]
    tabs = "".join('<button type="button" role="tab" id="t-%s" aria-controls="p-%s" aria-selected="%s" tabindex="%s">%s</button>' % (
        s["slug"], s["slug"], "true" if i == 0 else "false", "0" if i == 0 else "-1", esc(s["name"])) for i, s in enumerate(sig))
    panels = "".join('<div class="show__panel" role="tabpanel" id="p-%s" aria-labelledby="t-%s"%s><div class="show__media">%s</div>%s</div>' % (
        s["slug"], s["slug"], "" if i == 0 else " hidden", mini(s, r), stay_info(s, r)) for i, s in enumerate(sig))
    show = ('<section class="show" id="signature" data-tabs><div class="show__band"><div class="wrap">'
            '<div class="head--split" data-reveal><div><p class="eyebrow">Signature stays</p><p class="h2">Luxurious <em>accommodations</em></p></div>'
            '<p>The stays our guests ask for by name. Choose one to look inside, then book it directly or send us your dates.</p></div>'
            '<div class="tabs" role="tablist" aria-label="Signature stays">%s</div></div></div>'
            '<div class="wrap show__panels" data-reveal>%s'
            '<div class="btn-row center"><a class="more" href="stays.html">Explore all 14 stays %s</a></div></div></section>') % (
        tabs, panels, ico("arrow"))

    # ---------------- amenities (Oleander-style, parallax + carousel)
    acards = "".join(('<a class="acard" href="%s"><div class="acard__img">%s</div><div class="acard__body">%s<h3>%s</h3><p>%s</p>'
                      '<span class="more">Discover %s</span></div></a>') % (
        href, pic(img, None, "(max-width: 720px) 84vw, (max-width: 1024px) 45vw, 30vw", 640), ico(ic), esc(t), esc(p), ico("arrow"))
        for img, ic, t, p, href in AMENITIES)
    amen = ('<section class="amen sec" id="amenities"><div class="amen__bg" data-parallax>%s</div><div class="wrap">'
            '<header class="head center" data-reveal><p class="eyebrow eyebrow--lines eyebrow--light">Unwind</p>'
            '<h2 class="h2">Infinity pool, hilltop spa <em>and sunset high tea</em></h2><div class="prose doc">%s</div></header>'
            '<div class="car" data-car data-reveal><div class="car__track">%s</div>%s</div></div></section>') % (
        pic("estate-aerial-cottages", "", "100vw", 1600), sec("Unwind")[1], acards, H["car_ui"](True, "experiences"))

    # ---------------- adventure switcher
    items, panes = "", ""
    for i, (name, tag, img, ic, desc) in enumerate(ADVENTURES):
        n = i + 1
        items += ('<button type="button" class="adv__item" role="tab" id="adv-t%d" aria-controls="adv-p%d" aria-selected="%s" tabindex="%s">'
                  '<span>%02d</span><b>%s</b><small>%s</small></button>') % (n, n, "true" if i == 0 else "false", "0" if i == 0 else "-1", n, esc(name), esc(tag))
        media = pic(img, None, "(max-width: 1024px) 100vw, 50vw", 1024) if img else ico(ic)
        panes += ('<div class="adv__pane%s%s" role="tabpanel" id="adv-p%d" aria-labelledby="adv-t%d">%s'
                  '<div class="adv__cap"><small>%02d &middot; %s</small><p>%s</p></div></div>') % (
            " is-active" if i == 0 else "", "" if img else " adv__pane--icon", n, n, media, n, esc(name), esc(desc))
    adv = ('<section class="sec t-dark" id="adventure"><div class="wrap adv" data-tabs data-tabs-keep data-tabs-hover>'
           '<div class="adv__col"><div class="adv__head" data-reveal><p class="eyebrow eyebrow--line">Adventure</p><h2 class="h2">Seven adventures <em>at a luxury adventure resort in Maharashtra</em></h2>'
           '<div class="prose doc muted" style="margin-top:20px;max-width:560px">%s</div></div>'
           '<div class="adv__body" data-reveal><div class="adv__list" role="tablist" aria-label="Adventures" aria-orientation="vertical">%s</div>'
           '<p class="adv__more"><b>On request:</b> horse riding, bullock cart rides, kayaking, and visits to organic and prawn farms.</p>'
           '<div class="btn-row"><a class="btn" href="experiences.html#adventure">Plan your adventure</a></div></div></div>'
           '<div class="adv__stage" data-reveal="fade">%s</div></div></section>') % (sec("Seven adventures")[1], items, panes)

    # ---------------- celebrations (Della-style feature blocks)
    celebrate = ('<section class="sec t-ivory" id="celebrate"><div class="wrap">'
                 '<header class="head center" data-reveal><p class="eyebrow eyebrow--lines">Weddings &amp; events</p>'
                 '<h2 class="h2">Destination weddings, <em>offsites and celebrations</em></h2>'
                 '<div class="prose doc">%s</div></header>'
                 '<div class="feat"><div class="feat__img img-reveal" data-reveal>%s</div>'
                 '<div class="feat__card" data-reveal style="--d:.15s"><span class="badge">Destination weddings</span>'
                 '<h3 class="h2">Vows atop a hill, <em>dinner under the stars</em></h3>'
                 '<p>Exchange vows on a forested hilltop near Mumbai, with a banquet hall and lawn, gourmet menus by our chefs, and fourteen kinds of stay so every guest wakes up at the wedding.</p>'
                 '<ul><li>%sBanquet hall and lawn</li><li>%sMenus by our master chefs</li><li>%sStays for every guest, from tents to the Glass House</li></ul>'
                 '<div class="btn-row"><a class="btn" href="events.html#weddings">Plan your wedding</a>'
                 '<button type="button" class="more" data-video="diFpz4c9aXU">%sWatch the film</button></div></div></div>'
                 '<div class="feat feat--rev"><div class="feat__img img-reveal" data-reveal>%s</div>'
                 '<div class="feat__card" data-reveal style="--d:.15s"><span class="badge">Corporate offsites</span>'
                 '<h3 class="h2">Offsites where teams <em>actually switch off</em></h3>'
                 '<p>Hold the strategy session in the morning, take the team to the archery range in the afternoon, and close the day with a buffet under the stars.</p>'
                 '<ul><li>%sA conference room for up to 100 guests</li><li>%sOpen event grounds and lawns</li><li>%sTeam-building on the trails and ranges</li></ul>'
                 '<div class="btn-row"><a class="btn" href="events.html#corporate">Plan an offsite</a></div></div></div>'
                 '<div class="duo">'
                 '<a class="duo__card" href="events.html#campground" data-reveal>%s<div class="duo__body"><p class="eyebrow eyebrow--light">2.5 acres, at the top</p><h3>The campground</h3>'
                 '<p>Tents, barbecue, bonfires and movie nights at the highest point of the estate.</p><span class="more">Discover %s</span></div></a>'
                 '<a class="duo__card" href="events.html#parties" data-reveal style="--d:.12s">%s<div class="duo__body"><p class="eyebrow eyebrow--light">By firelight</p><h3>Private parties</h3>'
                 '<p>Birthdays, anniversaries, reunions and festival nights, planned with you.</p><span class="more">Discover %s</span></div></a>'
                 '</div></div></section>') % (
        sec("Destination weddings")[1], pic("wedding-arch", None, "(max-width: 1024px) 100vw, 58vw", 800),
        ico("check"), ico("check"), ico("check"), ico("play"),
        pic("conference-hall", None, "(max-width: 1024px) 100vw, 58vw", 1600),
        ico("check"), ico("check"), ico("check"),
        pic("bonfire-night", None, "(max-width: 720px) 100vw, 50vw", 1024), ico("arrow"),
        pic("full-moon-party", None, "(max-width: 720px) 100vw, 50vw", 1024), ico("arrow"))

    # ---------------- a day here: sticky photo panel + vertical timeline
    day = ('<section class="sec t-cream" id="day"><div class="wrap day2">'
           '<div class="day2__aside" data-reveal><p class="eyebrow eyebrow--line">A day here</p>'
           '<p class="h2">From first light <em>to the last star</em></p>'
           '<p class="day2__lede">A suggested rhythm for a day at the estate. Keep what you love and skip the rest; our team will plan it around you.</p>'
           '<div class="day2__img img-reveal" data-reveal>%s<span class="day2__cap">Sunset over the valley, from the estate</span></div>'
           '<a class="more" href="experiences.html#day">See the full day %s</a></div>%s</div></section>') % (
        pic("sunset-view", None, "(max-width: 1024px) 100vw, 40vw", 1024), ico("arrow"), H["day_timeline"]())

    # ---------------- film band
    film = ('<section class="film" aria-label="Resort film"><div class="film__bg" data-parallax>%s</div><div class="film__copy" data-reveal>'
            '<button type="button" class="play" data-video="DTUF9aSOta8"><span class="play__ring">%s</span><small>Watch the resort film &middot; 3:33</small></button>'
            '<p class="film__title">Far enough <em>to forget the city</em></p>'
            '<p class="lead" style="color:rgba(255,255,255,.85);max-width:620px;margin:22px auto 0">A hundred and ten acres between you and the city. No crowds, no noise. Just birdsong, and the long road up through the trees.</p>'
            '</div></section>') % (pic("sunset-view", "", "100vw", 1600), ico("play"))

    # ---------------- values + reviews
    values = ('<section class="sec t-ivory" id="values"><div class="wrap">'
              '<header class="head center" data-reveal><p class="eyebrow eyebrow--lines">Our promise</p><h2 class="h2">Light on the land, <em>warm to everyone</em></h2></header>'
              '%s<p class="center" style="margin-top:30px">Read <a class="more" href="about.html">our story</a> or browse the <a class="more" href="gallery.html">photo gallery</a>.</p><div class="rband" data-reveal><span class="rband__g" aria-hidden="true">G</span><div><h3>Read what our guests say</h3>'
              '<p>Reviews and photos from our guests, on Google.</p></div>'
              '<a class="btn btn--line" href="%s" target="_blank" rel="noopener">Read reviews on Google</a></div></div></section>') % (
        H["values_block"](), MAPS)

    # ---------------- films
    films = ('<section class="sec t-dark" id="films"><div class="wrap">'
             '<div class="head head--split" data-reveal><div><p class="eyebrow">On film</p><p class="h2">The forest, <em>on film</em></p></div>'
             '<div><p>Films from our YouTube channel. Press play, and the hills come to you.</p><div class="btn-row" style="margin-top:20px">'
             '<a class="more" href="https://www.youtube.com/@ForestHillsatTala" target="_blank" rel="noopener">Visit our YouTube channel %s</a></div></div></div>'
             '<div class="car" data-car data-reveal><div class="car__track">%s</div>%s</div></div></section>') % (
        ico("arrow"), "".join(H["film_card"](f) for f in FILMS), H["car_ui"](True, "films"))

    # ---------------- moments mosaic
    mos = "".join('<a href="gallery.html" aria-label="Open the gallery">%s%s</a>' % (pic(n, None, "(max-width: 1024px) 33vw, 17vw", 640), ico("camera"))
                  for n in MOSAIC)
    moments = ('<section class="sec t-ivory" id="moments"><div class="wrap">'
               '<header class="head center" data-reveal><p class="eyebrow eyebrow--lines">@foresthillstala</p><p class="h2">Moments <em>from the hills</em></p></header>'
               '<div class="mosaic" data-reveal>%s</div>'
               '<div class="btn-row center"><a class="btn btn--line" href="gallery.html">Open the gallery</a>'
               '<a class="btn" href="https://www.instagram.com/foresthillstala/" target="_blank" rel="noopener">%sFollow on Instagram</a></div></div></section>') % (mos, ico("insta"))

    nm_h, nm_body, _ = sec("A forest resort")
    near = ('<section class="sec t-ivory" id="near"><div class="wrap"><div class="zig" style="margin-top:0"><div class="zig__media"><div class="img-reveal" data-reveal>%s</div></div>'
            '<div class="zig__copy" data-reveal><p class="eyebrow eyebrow--line">Getting away</p><h2 class="h2">A forest resort <em>near Mumbai and Pune</em></h2>'
            '<div class="prose doc">%s</div></div></div></div></section>') % (
        pic("road-to-resort", None, "(max-width: 1024px) 100vw, 50vw", 1024), nm_body)
    pl_h, pl_body, pl_cta = sec("How to reach")
    visit = '<section class="sec t-cream" id="visit">%s<div class="wrap">%s</div></section>' % (
        H["visit_block"](r, eyebrow="Plan your stay", title="How to reach Forest Hills at Tala <em>from Mumbai and Pune</em>"), pl_cta)
    faq = seo.faq_section(P, "t-ivory", ico=ico)

    # The resort film band is switched off on the home page (it was commented out by hand in the HTML).
    film = "<!--" + film + "-->"
    body = hero + welcome + stay_cats + show + adv + amen + near + celebrate + day + film + values + films + moments + visit + faq

    return [page("index.html", "", "", body, active="home")]
