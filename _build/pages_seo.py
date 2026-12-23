# -*- coding: utf-8 -*-
"""Pages the v3 design did not have yet, built from the SEO pack at their old (ranking) or new URLs:
adventure, views, weddings, corporate, campground, FAQs, /resort/, the four Hermitage suites,
the blog hub and posts (existing and new), and the suggested landing pages S1 to S7."""
import seo
from data import *  # noqa: F401,F403

# hero image, eyebrow, section images, nav item, layout
CFG = {
    "/best-adventure-resort-in-maharashtra/": ("archery", "Adventure", ["rifle-shooting", "trail-caves", "bonfire-night", "stay-tree-hopper"], "experiences", "page"),
    "/views/": ("sunset-view", "Views &amp; sunset point", ["hero-deck-sunset", "stargazing", "hero-estate-aerial"], "experiences", "page"),
    "/destination-wedding/": ("private-party", "Destination weddings", ["wedding-arch", "evening-gathering", "full-moon-party", "hero-glass-house-night"], "events", "page"),
    "/corporate-events/": ("conference-hall", "Corporate offsites", ["archery", "rifle-shooting", "bonfire-night", "swimming-pool"], "events", "page"),
    "/camp-ground/": ("bonfire-night", "The campground", ["stargazing", "evening-gathering", "full-moon-party"], "events", "page"),
    "/faqs/": ("road-to-resort", "FAQs", [], "", "faqs"),
    "/resort/": ("hero-estate-aerial", "Forest resort near Mumbai", ["estate-aerial-cottages", "stay-tree-hopper", "trail-caves", "swimming-pool", "hero-glass-house-night"], "", "page"),
    "/the-hermitage-carnation-php/": ("private-pool-villa", "Hermitage suite", ["stay-hermitage", "hero-deck-sunset"], "stays", "page"),
    "/the-hermitage-marigold-php/": ("hermitage-2", "Hermitage suite", ["private-pool-villa", "hero-deck-sunset"], "stays", "page"),
    "/the-hermitage-jasmine-php/": ("hermitage-jasmine", "Hermitage suite", ["private-pool-villa", "hero-deck-sunset"], "stays", "page"),
    "/the-hermitage-zinnia-php/": ("hermitage-zenia", "Hermitage suite", ["private-pool-villa", "hero-deck-sunset"], "stays", "page"),
    "/history-of-raigad-fort-exploring-secrets-and-beyond/": ("road-to-resort", "Raigad travel guide", [], "", "blog"),
    "/star-gazing-night-forest-hills-at-tala/": ("stargazing", "Stories from the estate", [], "experiences", "blog"),
    "/best-resort-near-mumbai-searching-for-adventures-in-mumbai/": ("hero-infinity-pool", "Travel guide", [], "", "blog"),
    "/top-35-resort-in-raigad-2024/": ("estate-aerial-cottages", "Raigad travel guide", [], "", "blog"),
    "/discover-maharashtras-best-luxury-adventure-escapes-near-mumbai-and-pune/": ("hero-deck-sunset", "Travel guide", [], "", "blog"),
    "/tent-houses-in-the-forest/": ("stay-mini-tent", "Stays", [], "stays", "blog"),
    "/experience-ultimate-luxury-exclusive-resort-near-mumbai-and-pune/": ("hero-glass-house-night", "Stays", [], "stays", "blog"),
    "/unforgettable-moments-sunset-karaoke-delight-at-forest-hills-by-tala/": ("sunset-view", "Stories from the estate", [], "experiences", "blog"),
    "/a-paw-some-valentine-39-s-getaway/": ("pet-friendly", "Stories from the estate", [], "", "blog"),
    "/fluid-art-contest-a-vibrant-evening-at-forest-hills-tala-resort/": ("hero-deck-sunset", "Stories from the estate", [], "experiences", "blog"),
    "/sustainability-php/": ("hero-estate-aerial", "Our promise", [], "about", "blog"),
    "/tamhini-ghat-from-pune/": ("road-to-resort", "Raigad travel guide", [], "", "blog"),
    "/places-to-visit-in-raigad/": ("estate-aerial-cottages", "Raigad travel guide", [], "", "blog"),
    "/family-trip-near-mumbai/": ("hero-infinity-pool", "Travel guide", [], "", "blog"),
    "/mumbai-to-raigad-distance/": ("road-to-resort", "Raigad travel guide", [], "", "blog"),
    "/privacy-policy/": ("road-to-resort", "Forest Hills at Tala", [], "", "doc"),
    "/terms-and-conditions/": ("road-to-resort", "Forest Hills at Tala", [], "", "doc"),
    "/job-openings/": ("hero-estate-aerial", "Work with us", [], "about", "doc"),
    "/thank-you/": ("hero-infinity-pool", "Enquiry", [], "", "doc"),
    "/blog/": ("trail-caves", "Journal", [], "", "hub"),
    "/weekend-getaways-near-mumbai/": ("road-to-resort", "Travel guide", [], "", "blog"),
    "/kuda-caves-tala/": ("trail-caves", "Raigad travel guide", [], "experiences", "blog"),
    "/destination-wedding-near-mumbai-guide/": ("full-moon-party", "Wedding planning", [], "events", "blog"),
    "/corporate-offsite-near-mumbai/": ("conference-hall", "Offsite planning", [], "events", "blog"),
    "/raigad-fort-information-in-marathi/": ("hero-estate-aerial", "रायगड माहिती", [], "", "blog"),
    "/tree-house-stay-near-mumbai-pune/": ("stay-tree-hugger", "Stays", [], "stays", "blog"),
    "/pet-friendly-trip-near-mumbai-checklist/": ("pet-friendly", "Travel with pets", [], "", "blog"),
    "/family-resort-near-mumbai/": ("estate-aerial-cottages", "Family stays", ["infinity-pool-couple", "archery", "stay-blue-butterfly", "bonfire-night"], "", "page"),
    "/couples-resort-near-mumbai/": ("hero-deck-sunset", "Couples &amp; honeymoons", ["hermitage-jasmine", "glass-house-outdoor-bath", "stay-camel-cabin", "sunset-view"], "", "page"),
    "/pet-friendly-resort-near-mumbai/": ("pet-friendly", "Pet-friendly stays", ["stay-mud-houses", "trail-caves", "stay-luxury-houses"], "", "page"),
    "/adventure-resort-near-pune/": ("hero-estate-aerial", "From Pune", ["archery", "rifle-shooting", "stay-tree-hopper", "road-to-resort"], "experiences", "page"),
    "/resort-near-raigad-fort/": ("road-to-resort", "Near Raigad Fort", ["trail-caves", "stay-glass-house", "sunset-view"], "", "page"),
    "/resort-near-kolad/": ("swimming-pool", "Near Kolad", ["archery", "stay-tree-hugger", "hero-infinity-pool"], "experiences", "page"),
    "/offers/": ("hero-infinity-pool", "Offers &amp; packages", ["stay-glass-house", "hermitage-jasmine", "bonfire-night"], "", "page"),
}


def build(page, H):
    esc, ico, pic, phero = H["esc"], H["ico"], H["pic"], H["phero"]
    out = []

    def hero(P, img, eyebrow):
        title, long = seo.h1_title(P["h1"])
        return phero("", img, eyebrow, title, "", seo.crumbs(P), 1920, long)

    def zig(img, title, body, rev, alt):
        return ('<div class="zig%s" style="margin-top:0"><div class="zig__media"><div class="img-reveal" data-reveal>%s</div></div>'
                '<div class="zig__copy" data-reveal><h2 class="h2">%s</h2><div class="prose doc">%s</div></div></div>') % (
            " zig--rev" if rev else "", pic(img, alt, "(max-width: 1024px) 100vw, 50vw", 1024), title, body)

    def resort_form():
        """The contact page's enquiry form; after sending, the visitor goes to /thank-you/ so ad conversions are counted."""
        return ('<section class="sec t-sand" id="enquire"><div class="wrap wrap--narrow">'
                '<form class="form" data-enquiry data-thanks="/thank-you/" novalidate data-reveal><p class="h3" style="margin-bottom:18px">Send us a note</p>%s'
                '<button class="btn btn--wa btn--block" type="submit">%sSend on WhatsApp</button>'
                '<button class="btn btn--line btn--block" type="button" data-enquiry-mail>%sOr send by email</button>'
                '<p class="form__note" role="status" aria-live="polite"></p></form></div></section>') % (
            H["enquiry_fields"]("rs", stay_select=True, occasion=False), ico("wa"), ico("mail"))

    def page_layout(P, imgs):
        lead, secs = seo.split_sections(P)
        secs = [(h, bl) for h, bl in secs if seo.plain(seo.blocks(bl)).strip()]  # the pack gives some headings no copy
        html_ = seo.intro(P, seo.blocks(lead)) + (resort_form() if P["path"] == "/resort/" else "")
        pool = list(imgs)
        for i, (h2, bl) in enumerate(secs):
            tone = "t-cream" if i % 2 == 0 else "t-ivory"
            kinds = {b["t"] for b in bl}
            body = seo.blocks(bl, 0)
            simple = not (kinds & {"table", "h3", "ol"}) and len(bl) <= 4 and len(seo.plain(body)) < 900
            if simple and pool:
                img = pool.pop(0)
                html_ += '<section class="sec %s"><div class="wrap">%s</div></section>' % (
                    tone, zig(img, h2, body, i % 2 == 1, seo.alt_for(P, len(imgs) - len(pool), None)))
            else:
                html_ += ('<section class="sec %s"><div class="wrap wrap--narrow" data-reveal><h2 class="h2">%s</h2>'
                          '<div class="prose doc" style="margin-top:26px">%s</div></div></section>') % (tone, h2, body)
        return html_ + seo.faq_section(P, "t-sand", ico=ico)

    def bookcard():
        return ('<aside class="article__aside"><div class="bookcard"><p class="h3">Stay at Forest Hills at Tala</p>'
                '<p>A 110-acre private forest estate in Tala, Raigad: glass villa, tree houses, private-pool suites, an infinity pool and adventure on site.</p>'
                '<div class="btn-row"><a class="btn" href="%s" target="_blank" rel="noopener">Check availability</a>'
                '<a class="btn btn--line" href="tel:%s">Call %s</a><a class="btn btn--line" href="%s" target="_blank" rel="noopener">%sWhatsApp</a></div></div></aside>') % (
            H["BOOK_H"], TEL1, PHONE1, esc(WA), ico("wa"))

    def blog_layout(P):
        lead, _ = seo.split_sections(P)
        by = [b for b in lead if "\u00b7" in b["html"]]  # the byline sits under the summary; the introduction opens the article
        rest = [b for b in lead if b not in by] + P["blocks"][len(lead):]
        return (seo.intro(P, seo.blocks(by)) +
                '<section class="sec t-ivory"><div class="wrap article"><article class="prose doc doc--article" data-reveal style="min-width:0">%s</article>%s</div></section>' % (
                    seo.blocks(rest), bookcard()) +
                seo.faq_section(P, "t-cream", ico=ico))

    def hub_layout(P):
        posts = [seo.PAGES[u] for u in seo.PACK["blog_order"]]
        cards = "".join(('<a class="pcard" href="%s" data-reveal><div class="pcard__img">%s</div><div class="pcard__body"><small>%s</small>'
                         '<h3>%s</h3><p>%s</p></div></a>') % (
            p["path"], pic(CFG[p["path"]][0], "", "(max-width: 720px) 84vw, (max-width: 1024px) 45vw, 30vw", 640),
            CFG[p["path"]][1], esc(seo.clean(p["h1"])), esc(seo.clean(p["meta"])))
            for p in posts)
        return (blog_layout(P).replace('<section class="sec t-cream" id="faq">',
                                       '<section class="sec t-cream"><div class="wrap"><header class="head center" data-reveal><p class="eyebrow eyebrow--lines">All posts</p>'
                                       '<p class="h2">Guides <em>and stories</em></p></header><div class="pcards">%s</div></div></section>'
                                       '<section class="sec t-sand" id="faq">' % cards, 1))

    def doc_layout(P):
        if not P["blocks"]:
            return seo.intro(P)
        return (seo.intro(P) + '<section class="sec t-cream"><div class="wrap wrap--narrow"><article class="prose doc doc--article" data-reveal>%s</article></div></section>' %
                seo.blocks(P["blocks"]))

    def faqs_layout(P):
        lead, secs = seo.split_sections(P)
        groups, all_q = "", []
        for h2, bl in secs:
            items, q, tail = [], None, ""
            for b in bl:
                if b.get("tail"):  # a link that closes the group, not part of the last answer
                    tail += seo.block_html(b)
                elif b["t"] == "h3":
                    q = [seo.clean_html(b["html"]), ""]
                    items.append(q)
                elif q is not None:
                    q[1] += seo.block_html(b)
            items = [(qq, aa) for qq, aa in items if seo.plain(aa)]
            if not items:
                continue
            all_q += items
            groups += '<div class="qa-group"><h2>%s</h2>%s%s</div>' % (h2, "".join(
                '<details class="qa"><summary><h3 class="qa__q">%s</h3>%s</summary><div class="qa__a">%s</div></details>' % (q_, ico("plus"), a_)
                for q_, a_ in items), ('<div class="prose doc" style="margin-top:18px">%s</div>' % tail) if tail else "")
        P["faqs"] = [{"q": seo.plain(q_), "a": a_} for q_, a_ in all_q]  # feeds the FAQPage schema
        return (seo.intro(P, seo.blocks(lead)) +
                '<section class="sec t-cream" id="faq"><div class="wrap faq"><div data-reveal><p class="eyebrow eyebrow--line">Good to know</p>'
                '<p class="h2">Questions, <em>answered</em></p><p class="muted" style="margin-top:20px">Can&rsquo;t find your answer? Call <a href="tel:%s">%s</a> or write to <a href="mailto:%s">%s</a>.</p></div>'
                '<div data-reveal>%s</div></div></section>') % (TEL1, PHONE1, EMAIL, EMAIL, groups)

    for path, (img, eyebrow, imgs, active, kind) in CFG.items():
        P = seo.PAGES[path]
        if kind == "page":
            body = page_layout(P, imgs)
        elif kind == "faqs":
            body = faqs_layout(P)
        elif kind == "doc":
            body = doc_layout(P)
        elif kind == "hub":
            body = hub_layout(P)
        else:
            body = blog_layout(P)
        out.append(page(path, "", "", hero(P, img, eyebrow) + body, active=active, og=img))
    return out
