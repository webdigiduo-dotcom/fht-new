# -*- coding: utf-8 -*-
"""Home page for Forest Hills at Tala (v3)."""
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
    ("dining-view", "dish", "Café Valley", "Multi-cuisine plates on the crest of the valley, from the first coffee to the last course.", "dining.html"),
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
            '<div class="hero__shade"></div><div class="hero__copy"><h1 class="sr">Forest Hills at Tala, a luxury adventure nature resort in Raigad, near Mumbai and Pune</h1>%s</div>'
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
               '<h2 class="h2">Forest Hills <em>at Tala</em></h2><p class="sub">Where nature and luxury meet</p>'
               '<p class="lead">A 110-acre private estate on a hill in the Sahyadris, facing the sea at sunset and the backwaters at sunrise. '
               'Since 2011 we have welcomed guests to glass villas, tree houses and earthen cottages set apart among the trees, with an infinity pool, '
               'a hilltop spa and trails that begin at the door.</p>%s</header>'
               '<div class="welcome__trip">%s</div>'
               '<dl class="stats" data-reveal>'
               '<div class="stat"><dd><span data-count="110">110</span></dd><dt>Acres of private forest</dt></div>'
               '<div class="stat"><dd><span data-count="14">14</span></dd><dt>Kinds of stay</dt></div>'
               '<div class="stat"><dd><span data-count="2011" data-from="1990">2011</span></dd><dt>Welcoming guests since</dt></div>'
               '<div class="stat"><dd>2&ndash;3<small>hrs</small></dd><dt>From Mumbai &amp; Pune</dt></div></dl>'
               '<div class="btn-row center"><a class="btn btn--line" href="about.html">Our story</a></div>'
               '</div></section>') % (H["ORNAMENT"], figs)

    # ---------------- stay categories (Della-style)
    cats = "".join(('<a class="cat" href="stays.html#%s" data-reveal style="--d:%.2fs">%s<span class="cat__frame"></span>'
                    '<span class="cat__body"><h3>%s</h3><small>%s</small><p>%s</p><span class="cat__more">Explore %s</span></span></a>') % (
        key, i * .1, pic(img, "", "(max-width: 1024px) 50vw, 25vw", 1024), esc(label), cnt, esc(p), ico("arrow"))
        for i, (key, label, cnt, img, p) in enumerate(CATS))
    stay_cats = ('<section class="sec t-cream" id="stay"><div class="wrap">'
                 '<header class="head center" data-reveal><p class="eyebrow eyebrow--lines">Stay</p>'
                 '<h2 class="h2">Fourteen ways to sleep <em>in the forest</em></h2><p class="sub">Glass, timber, earth and canvas</p>'
                 '<p>Every stay keeps its own character and its own quiet, from a duplex wrapped in glass to a mud house under thatch.</p></header>'
                 '<div class="cats">%s</div></div></section>') % cats

    # ---------------- signature stays showcase (Forest Club-style)
    sig = [H["stay_by_slug"](s) for s in SIGNATURE]
    tabs = "".join('<button type="button" role="tab" id="t-%s" aria-controls="p-%s" aria-selected="%s" tabindex="%s">%s</button>' % (
        s["slug"], s["slug"], "true" if i == 0 else "false", "0" if i == 0 else "-1", esc(s["name"])) for i, s in enumerate(sig))
    panels = "".join('<div class="show__panel" role="tabpanel" id="p-%s" aria-labelledby="t-%s"%s><div class="show__media">%s</div>%s</div>' % (
        s["slug"], s["slug"], "" if i == 0 else " hidden", mini(s, r), stay_info(s, r)) for i, s in enumerate(sig))
    show = ('<section class="show" id="signature" data-tabs><div class="show__band"><div class="wrap">'
            '<div class="head--split" data-reveal><div><p class="eyebrow">Signature stays</p><h2 class="h2">Luxurious <em>accommodations</em></h2></div>'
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
            '<header class="head center" data-reveal><p class="eyebrow eyebrow--lines eyebrow--light">Unforgettable experiences</p>'
            '<h2 class="h2">Discover <em>the estate</em></h2><p>Everything is a short walk from your door, and the whole estate is yours to wander.</p></header>'
            '<div class="car" data-car data-reveal><div class="car__track">%s</div>%s</div></div></section>') % (
        pic("estate-aerial-cottages", "", "100vw", 1600), acards, H["car_ui"](True, "experiences"))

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
           '<div class="adv__col"><div class="adv__head" data-reveal><p class="eyebrow eyebrow--line">Adventure</p><h2 class="h2">Seven adventures, <em>one estate</em></h2>'
           '<p class="muted" style="margin-top:20px;max-width:520px">Fast and muddy, quiet and patient, or lying back to count the stars. '
           'Every adventure starts a short walk from your stay, for adults and children alike.</p></div>'
           '<div class="adv__body" data-reveal><div class="adv__list" role="tablist" aria-label="Adventures" aria-orientation="vertical">%s</div>'
           '<p class="adv__more"><b>On request:</b> horse riding, bullock cart rides, kayaking, and visits to organic and prawn farms.</p>'
           '<div class="btn-row"><a class="btn" href="experiences.html#adventure">Plan your adventure</a></div></div></div>'
           '<div class="adv__stage" data-reveal="fade">%s</div></div></section>') % (items, panes)

    # ---------------- celebrations (Della-style feature blocks)
    celebrate = ('<section class="sec t-ivory" id="celebrate"><div class="wrap">'
                 '<header class="head center" data-reveal><p class="eyebrow eyebrow--lines">Weddings &amp; events</p>'
                 '<h2 class="h2">Celebrations with a <em>forest for a venue</em></h2>'
                 '<p>From the first idea to the last song, our team plans every detail with you: the setting, the menu, the stays and the stars.</p></header>'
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
        pic("wedding-arch", None, "(max-width: 1024px) 100vw, 58vw", 800),
        ico("check"), ico("check"), ico("check"), ico("play"),
        pic("conference-hall", None, "(max-width: 1024px) 100vw, 58vw", 1600),
        ico("check"), ico("check"), ico("check"),
        pic("bonfire-night", None, "(max-width: 720px) 100vw, 50vw", 1024), ico("arrow"),
        pic("full-moon-party", None, "(max-width: 720px) 100vw, 50vw", 1024), ico("arrow"))

    # ---------------- a day here
    day = ('<section class="sec t-cream day" id="day"><div class="wrap">'
           '<div class="head head--split" data-reveal><div><p class="eyebrow">A day here</p><h2 class="h2">From first light <em>to the last star</em></h2></div>'
           '<div><p>A suggested rhythm for a day at the estate. Keep what you love and skip the rest; our team will plan it around you.</p>'
           '<div class="btn-row" style="margin-top:20px"><a class="more" href="experiences.html#day">See the full day %s</a></div></div></div>%s</div></section>') % (
        ico("arrow"), H["day_track"]())

    # ---------------- film band
    film = ('<section class="film" aria-label="Resort film"><div class="film__bg" data-parallax>%s</div><div class="film__copy" data-reveal>'
            '<button type="button" class="play" data-video="DTUF9aSOta8"><span class="play__ring">%s</span><small>Watch the resort film &middot; 3:33</small></button>'
            '<h2 class="film__title">Far enough <em>to forget the city</em></h2>'
            '<p class="lead" style="color:rgba(255,255,255,.85);max-width:620px;margin:22px auto 0">A hundred and ten acres between you and the city. No crowds, no noise. Just birdsong, and the long road up through the trees.</p>'
            '</div></section>') % (pic("sunset-view", "", "100vw", 1600), ico("play"))

    # ---------------- values + reviews
    values = ('<section class="sec t-ivory" id="values"><div class="wrap">'
              '<header class="head center" data-reveal><p class="eyebrow eyebrow--lines">Our promise</p><h2 class="h2">Light on the land, <em>warm to everyone</em></h2></header>'
              '%s<div class="rband" data-reveal><span class="rband__g" aria-hidden="true">G</span><div><h3>Read what our guests say</h3>'
              '<p>Reviews and photos from our guests, on Google.</p></div>'
              '<a class="btn btn--line" href="%s" target="_blank" rel="noopener">Read reviews on Google</a></div></div></section>') % (
        H["values_block"](), MAPS)

    # ---------------- films
    films = ('<section class="sec t-dark" id="films"><div class="wrap">'
             '<div class="head head--split" data-reveal><div><p class="eyebrow">On film</p><h2 class="h2">The forest, <em>on film</em></h2></div>'
             '<div><p>Films from our YouTube channel. Press play, and the hills come to you.</p><div class="btn-row" style="margin-top:20px">'
             '<a class="more" href="https://www.youtube.com/@ForestHillsatTala" target="_blank" rel="noopener">Visit our YouTube channel %s</a></div></div></div>'
             '<div class="car" data-car data-reveal><div class="car__track">%s</div>%s</div></div></section>') % (
        ico("arrow"), "".join(H["film_card"](f) for f in FILMS), H["car_ui"](True, "films"))

    # ---------------- moments mosaic
    mos = "".join('<a href="gallery.html" aria-label="Open the gallery">%s%s</a>' % (pic(n, None, "(max-width: 1024px) 33vw, 17vw", 640), ico("camera"))
                  for n in MOSAIC)
    moments = ('<section class="sec t-ivory" id="moments" style="padding-top:0"><div class="wrap">'
               '<header class="head center" data-reveal><p class="eyebrow eyebrow--lines">@foresthillstala</p><h2 class="h2">Moments <em>from the hills</em></h2></header>'
               '<div class="mosaic" data-reveal>%s</div>'
               '<div class="btn-row center"><a class="btn btn--line" href="gallery.html">Open the gallery</a>'
               '<a class="btn" href="https://www.instagram.com/foresthillstala/" target="_blank" rel="noopener">%sFollow on Instagram</a></div></div></section>') % (mos, ico("insta"))

    visit = '<section class="sec t-cream" id="visit">%s</section>' % H["visit_block"](r)

    body = hero + welcome + stay_cats + show + amen + adv + celebrate + day + film + values + films + moments + visit

    ld = {
        "@context": "https://schema.org", "@type": "Resort", "name": "Forest Hills at Tala",
        "description": "A 110-acre luxury adventure nature resort in Tala, Raigad, Maharashtra, near Mumbai and Pune.",
        "url": "https://foresthillstala.com/", "telephone": PHONE1, "email": EMAIL, "foundingDate": "2011",
        "address": {"@type": "PostalAddress", "streetAddress": "Taraste Village", "addressLocality": "Tala",
                    "addressRegion": "Maharashtra", "postalCode": "402111", "addressCountry": "IN"},
        "checkinTime": "13:00", "checkoutTime": "11:00", "petsAllowed": True,
        "image": IMG + "hero-infinity-pool-1600.webp",
        "sameAs": [u for _, _, u in SOCIAL],
    }
    return [page("index.html", "Forest Hills at Tala | Luxury Adventure Nature Resort in Raigad, near Mumbai & Pune",
                 "A private 110-acre forest estate in Tala, Raigad. Glass houses, tree houses and mud houses, an infinity pool, a hilltop spa, adventure and events, 2 to 3 hours from Mumbai and Pune.",
                 body, active="home", ld=ld)]
