# -*- coding: utf-8 -*-
"""Site-wide files: vercel.json (301s, 410s, trailing slash, noindex on vercel.app), sitemap.xml,
robots.txt, llms.txt and the 404 page. Also removes the old .html build outputs."""
import datetime
import json
import os
import shutil

import seo
from data import ADDRESS, PHONE1, PHONE_EV, EMAIL

TODAY = datetime.date.today().isoformat()

# Pack section B: the only redirects (single-hop 301)
REDIRECTS = [
    (r"^/index\.html$", "/"),
    (r"^/faq/?$", "/faqs/"),
    (r"^/about/?$", "/about_us-php/"),
    (r"^/our-team/?$", "/about_us-php/"),
    (r"^/luxury-room\.php/?$", "/luxury-room-php/"),
    (r"^/best-forest-adventure-luxury-resort/?$", "/resort/"),
    (r"^/sustainability-php/?$", "/about_us-php/"),
    (r"^/property(/.*)?$", "/accommodations-php/"),
    (r"^/pricing/?$", "/offers/"),
    (r"^/our-services/?$", "/experiences-php/"),
    (r"^/foresthillstala\.com/foresthillstala\.com\.php$", "/"),  # broken path seen in GA4
]
# Pack section C: theme demo URLs -> 410 Gone
GONE = [
    r"^/portfolio(/.*)?$", r"^/portfolio_group(/.*)?$", r"^/portfolio-blog(/.*)?$",
    r"^/layouts(/.*)?$", r"^/services(/.*)?$", r"^/services_group(/.*)?$", r"^/team(/.*)?$",
    r"^/(typography|grid-overlay|metro-big|private-vip-transfer|private-island|luxury-hotel|tourism|services-plus|private-tour|newsletter-popups)/?$",
    r"^/(category|tag|author)(/.*)?$",
]


def vercel_json():
    routes = [
        {"src": "/(.*)", "has": [{"type": "host", "value": "fht-new.vercel.app"}],
         "headers": {"X-Robots-Tag": "noindex, nofollow"}, "continue": True},
        {"src": "/assets/(.*)", "headers": {"Cache-Control": "public, max-age=31536000, immutable"}, "continue": True},
    ]
    # every .html path of the new build -> its live URL
    for legacy, live in sorted(seo.LEGACY.items()):
        if legacy == "index.html":
            continue
        routes.append({"src": "^/%s$" % legacy.replace(".", r"\."), "status": 301, "headers": {"Location": live}})
    for src, dest in REDIRECTS:
        routes.append({"src": src, "status": 301, "headers": {"Location": dest}})
    for src in GONE:
        routes.append({"src": src, "status": 410, "dest": "/410.html"})
    routes += [
        {"src": r"^/((?:[^/.]+/)*[^/.]+)$", "status": 301, "headers": {"Location": "/$1/"}},
        {"handle": "filesystem"},
        {"src": "/(.*)", "status": 404, "dest": "/404.html"},
    ]
    return {"$schema": "https://openapi.vercel.sh/vercel.json", "routes": routes}


def build(root, built, page, H):
    out = []
    # 404 and 410 pages (noindex)
    for code, title, msg in [("404", "Page not found", "This page has moved or no longer exists."),
                             ("410", "Page removed", "This page has been removed permanently.")]:
        body = ('<section class="phero phero--short"><div class="phero__img">%s</div><div class="wrap phero__copy">'
                '<p class="eyebrow eyebrow--line">%s</p><h1 class="phero__title">%s</h1><p class="phero__sub">%s</p></div></section>'
                '<section class="sec t-ivory"><div class="wrap wrap--narrow center"><p class="lead">Try one of these instead:</p>'
                '<ul class="linklist"><li><a href="/">Home</a></li><li><a href="/accommodations-php/">All 14 stays</a></li>'
                '<li><a href="/experiences-php/">Experiences</a></li><li><a href="/events-php/">Weddings &amp; events</a></li>'
                '<li><a href="/faqs/">FAQs</a></li><li><a href="/contact/">Contact &amp; directions</a></li></ul></div></section>') % (
            H["pic"]("road-to-resort", "", "100vw", 1600, eager=True), code, title, msg)
        out.append(page("/%s.html" % code, title + " | Forest Hills at Tala", msg, body, robots="noindex, follow"))

    urls = [u for u, robots in built if robots.startswith("index") and not u.endswith(".html")]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        pri = "1.0" if u == "/" else "0.8"
        sm.append("  <url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>" % (seo.SITE, u, TODAY, pri))
    sm.append("</urlset>")

    robots = ["User-agent: *", "Allow: /", ""]
    for bot in ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "ClaudeBot", "Claude-SearchBot", "Google-Extended"]:
        robots += ["User-agent: %s" % bot, "Allow: /", ""]
    robots.append("Sitemap: %s/sitemap.xml" % seo.SITE)

    llms = ["# Forest Hills at Tala", "",
            "> Luxury adventure and nature resort on a 110-acre private forest estate in Tala, Raigad district, Maharashtra, open since 2011. "
            "14 stay types (glass villa, private-pool suites, tree houses, mud houses, cottages, a tent), an infinity pool, a hilltop spa, "
            "archery, rifle shooting, ATV rides, cycling, a guided Kuda Caves trek and stargazing.", "",
            "- Address: %s (about 15 km off the Mumbai-Goa highway at Indapur)" % ADDRESS,
            "- Distance: about 150 km from Mumbai and from Pune, roughly 3 to 4 hours by road",
            "- Check-in 1:00 pm, check-out 11:00 am",
            "- Reservations and WhatsApp: %s; weddings and events: %s; email: %s" % (PHONE1, PHONE_EV, EMAIL),
            "- Pets: welcome in designated pet-friendly stays", "", "## Main pages", ""]
    for p in seo.PACK["pages"]:
        if p["path"] in [u for u in urls]:
            llms.append("- [%s](%s%s): %s" % (seo.clean(p["title"]), seo.SITE, p["path"], seo.clean(p["meta"])))

    files = {"sitemap.xml": "\n".join(sm) + "\n", "robots.txt": "\n".join(robots) + "\n", "llms.txt": "\n".join(llms) + "\n",
             "vercel.json": json.dumps(vercel_json(), indent=2) + "\n"}
    for name, txt in files.items():
        fp = os.path.join(root, name)
        with open(fp, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(txt)
        out.append(fp)

    # remove the old .html outputs; vercel.json 301s those paths to the live URLs
    for legacy in seo.LEGACY:
        if legacy == "index.html":
            continue
        fp = os.path.join(root, legacy)
        if os.path.isfile(fp):
            os.remove(fp)
    sd = os.path.join(root, "stays")
    if os.path.isdir(sd) and not os.listdir(sd):
        shutil.rmtree(sd)
    return out
