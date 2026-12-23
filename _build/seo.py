# -*- coding: utf-8 -*-
"""SEO layer for the Forest Hills at Tala build.

Reads seo_pack.json (made by parse_pack.py from the December 2026 SEO pack) and gives the
build: live URLs, link rewriting, titles/metas, cleaned JSON-LD, and shared content blocks
(hero H1, 'In short' + key facts, FAQs, generic page content).
"""
import copy
import html
import json
import os
import re

from data import IMG, BRAND, SOCIAL, SIZES, PHOTOS, PHONE1, TEL1, BOOK, WA

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://foresthillstala.com"

with open(os.path.join(HERE, "seo_pack.json"), encoding="utf-8") as _fh:
    PACK = json.load(_fh)
PAGES = {p["path"]: p for p in PACK["pages"]}

# ------------------------------------------------------------------ live URLs
# Every page is served at the URL that already ranks (pack section B).
STAY_URL = {
    "glass-house": "/the-glass-house-php/", "hermitage": "/hermitage-php/",
    "blue-butterfly": "/the-blue-butterfly-php/", "pink-parrot": "/the-pink-parrot-php/",
    "tree-hopper": "/the-tree-hopper-php/", "tree-hugger": "/the-tree-hugger-php/",
    "woodpecker": "/the-woodpecker-php/", "camel-cabin": "/the-camel-cabin-php/",
    "indigo-trail": "/the-indigo-trail-php/", "luxury-houses": "/luxury-room-php/",
    "mud-houses": "/the-mud-huts-php/", "sapphire-cottage": "/sapphire-cottage/",
    "premium-cottage": "/premium-room-php/", "mini-tent": "/the-tent-house-php/",
}
LEGACY = {
    "index.html": "/", "stays.html": "/accommodations-php/", "experiences.html": "/experiences-php/",
    "dining.html": "/dining-php/", "spa.html": "/spa/", "events.html": "/events-php/",
    "about.html": "/about_us-php/", "gallery.html": "/gallery-php/", "contact.html": "/contact/",
}
LEGACY.update({"stays/%s.html" % k: v for k, v in STAY_URL.items()})
# old in-page anchors that now have their own (old, ranking) URL
ANCHOR = {
    "experiences.html#adventure": "/best-adventure-resort-in-maharashtra/",
    "experiences.html#views": "/views/",
    "events.html#weddings": "/destination-wedding/",
    "events.html#corporate": "/corporate-events/",
    "events.html#campground": "/camp-ground/",
    "contact.html#faq": "/faqs/",
}


def live_path(path):
    if path in LEGACY:
        return LEGACY[path]
    return path


def map_url(v):
    if not v or v.startswith(("http:", "https:", "tel:", "mailto:", "data:", "#", "//")):
        return v
    s = re.sub(r"^(\.\./)+", "", v)
    if s.startswith("assets/"):
        return "/" + s
    if s in ANCHOR:
        return ANCHOR[s]
    base, _, frag = s.partition("#")
    if base in LEGACY:
        return LEGACY[base] + ("#" + frag if frag else "")
    return v


def relink(doc):
    return re.sub(r'(\s(?:href|src|data-full))="([^"]*)"', lambda m: '%s="%s"' % (m.group(1), map_url(m.group(2))), doc)


# ------------------------------------------------------------------ text cleaning
BRACKET = re.compile(r"\s*\[[^\]]*\]")


def clean(s):
    """Drop the pack's [square-bracket] editorial notes (facts still to confirm)."""
    s = BRACKET.sub("", s or "")
    s = re.sub(r"\s+([.,;:])", r"\1", s)
    s = re.sub(r"\(\s*\)", "", s)
    return re.sub(r"\s{2,}", " ", s).strip()


def clean_html(h):
    h = clean(h)
    h = re.sub(r"<b>\s*</b>", "", h)
    h = re.sub(r"<p>\s*</p>|<li>\s*</li>|<ul>\s*</ul>", "", h)
    return h.strip()


def plain(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h or "")).strip()


def short_name(name):
    return re.sub(r"^(NEW Blog( \(Marathi\))?|Blog|SUGGESTED):\s*", "", name).strip()


def faqs(p):
    out = []
    for f in p.get("faqs", []):
        q, a = clean(f["q"]), clean_html(f["a"])
        if q and plain(a):
            out.append((q, a))
    return out


# ------------------------------------------------------------------ JSON-LD
def _fill(o, page_img):
    if isinstance(o, dict):
        return {k: _fill(v, page_img) for k, v in o.items()}
    if isinstance(o, list):
        res = []
        for v in o:
            if isinstance(v, str) and "REPLACE" in v and ("instagram" in v or "facebook" in v):
                continue  # replaced below with the real profiles
            if isinstance(v, str) and "REPLACE" in v:
                continue  # unknown profile URLs (GBP, Tripadvisor): left out until confirmed
            res.append(_fill(v, page_img))
        return res
    if isinstance(o, str):
        if "REPLACE-with-logo-url" in o:
            return BRAND + "logo.png"
        if "REPLACE" in o:
            return page_img
        return clean(o)
    return o


def ld_for(p, page_img):
    ld = copy.deepcopy(p.get("jsonld"))
    if not ld:
        return None
    ld = _fill(ld, page_img)
    for node in ld.get("@graph", []):
        t = node.get("@type")
        types = t if isinstance(t, list) else [t]
        if "Resort" in types:
            node["sameAs"] = [u for _, _, u in SOCIAL]
        if t == "BreadcrumbList":
            for it in node.get("itemListElement", []):
                it["name"] = short_name(it.get("name", ""))
        if t == "FAQPage":
            node["mainEntity"] = [{"@type": "Question", "name": q,
                                   "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faqs(p)]
    ld["@graph"] = [n for n in ld.get("@graph", []) if not (n.get("@type") == "FAQPage" and not n.get("mainEntity"))]
    return ld


def crumbs(p):
    """Visual breadcrumb (label, href or None) from the pack's BreadcrumbList, without Home."""
    out = []
    for node in (p.get("jsonld") or {}).get("@graph", []):
        if node.get("@type") == "BreadcrumbList":
            items = node["itemListElement"][1:]
            for i, it in enumerate(items):
                href = it.get("item", "").replace(SITE, "") or "/"
                out.append((html.escape(short_name(it["name"])), None if i == len(items) - 1 else href))
    return out or [(html.escape(short_name(p["name"])), None)]


# ------------------------------------------------------------------ blocks
def esc(s):
    return html.escape(s, quote=True)


def h1_title(h1):
    """The pack's H1, styled for the page hero: 'Lead: <em>rest</em>'."""
    h1 = esc(h1)
    if ": " in h1:
        a, b = h1.split(": ", 1)
        return "%s:<em> %s</em>" % (a, b), len(a) > 22
    return h1, len(h1) > 30


def table_html(rows):
    # an empty first column or heading stays empty; an empty value means the fact is given on request
    rows = [[clean_html(c) or ("" if ri == 0 or ci == 0 else "On request") for ci, c in enumerate(r)] for ri, r in enumerate(rows)]
    if not rows:
        return ""
    head = "".join("<th scope=\"col\">%s</th>" % re.sub(r"</?b>", "", c) for c in rows[0])
    body = "".join("<tr>%s</tr>" % "".join(("<th scope=\"row\">%s</th>" if i == 0 else "<td>%s</td>") % c for i, c in enumerate(r))
                   for r in rows[1:])
    return '<div class="dtable"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (head, body)


def cta_html(b):
    txt = clean_html(b["html"])
    txt = re.sub(r"</?b>", "", txt)
    return ('<div class="dcta"><p>%s</p><div class="btn-row"><a class="btn" href="%s" target="_blank" rel="noopener">Book direct</a>'
            '<a class="btn btn--line" href="tel:%s">Call %s</a></div></div>') % (txt, esc(BOOK), TEL1, PHONE1)


def block_html(b, hlevel_shift=0):
    t = b["t"]
    if t in ("h2", "h3"):
        lvl = int(t[1]) + hlevel_shift
        return "<h%d>%s</h%d>" % (lvl, clean_html(b["html"]), lvl)
    if t == "p":
        h = clean_html(b["html"])
        return "<p>%s</p>" % h if h else ""
    if t in ("ul", "ol"):
        items = [clean_html(i) for i in b["items"]]
        items = [i for i in items if plain(i)]
        return "<%s>%s</%s>" % (t, "".join("<li>%s</li>" % i for i in items), t) if items else ""
    if t == "table":
        return table_html(b["rows"])
    if t == "cta":
        return cta_html(b)
    return ""


def split_sections(p):
    """Leading blocks (before the first H2) and [(h2_html, blocks)]."""
    lead, secs = [], []
    for b in p["blocks"]:
        if b["t"] == "h2":
            secs.append([clean_html(b["html"]), []])
        elif secs:
            secs[-1][1].append(b)
        else:
            lead.append(b)
    return lead, secs


def find_section(p, starts):
    _, secs = split_sections(p)
    for h, bl in secs:
        if plain(h).lower().startswith(starts.lower()):
            return h, bl
    return None, []


def blocks(bl, shift=0):
    return "".join(block_html(b, shift) for b in bl)


def inshort(p):
    return clean_html(p.get("inshort_html") or esc(p.get("inshort", "")))


def facts_box(p, title="Key facts"):
    rows = [(clean(k), clean(v)) for k, v in p.get("facts", []) if clean(v)]
    if not rows:
        return ""
    return ('<aside class="kfacts" aria-label="%s"><p class="eyebrow">%s</p><dl>%s</dl></aside>') % (
        esc(title), esc(title), "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (esc(k), esc(v)) for k, v in rows))


def merge_intro(p, lead_html):
    """The pack's summary and the page's opening paragraph say the same thing: keep the summary only.
    Links from the dropped paragraph move onto the same words in the summary; a sentence carrying a link
    whose words the summary lacks (e.g. "Contact us") is kept after it. Bylines and CTA blocks stay."""
    state = {"s": inshort(p)}
    kept_tail = []

    def drop(m):
        summary = state["s"]
        para = m.group(1)
        t = plain(para)
        if not t or t.startswith("By ") or "\u00b7" in t:   # blog byline: not a repeat
            return m.group(0)
        for sent in re.split(r"(?<=[.!])\s+", para):
            links = re.findall(r'<a [^>]*>.*?</a>', sent)
            orphan = False
            for a_html in links:
                words = plain(a_html)
                low = plain(summary).lower()
                if words and words.lower() in low and words.lower() not in [plain(x).lower() for x in re.findall(r'<a [^>]*>.*?</a>', summary)]:
                    summary_new = re.sub(r"(?i)(?<![\w>])(%s)(?![^<]*</a>)" % re.escape(words),
                                         lambda mm: re.sub(r">.*?</a>", ">%s</a>" % mm.group(1), a_html, count=1), summary, count=1)
                    if summary_new != summary:
                        summary = state["s"] = summary_new
                        continue
                orphan = True
            if orphan:
                kept_tail.append(sent.strip())
        return ""

    rest = re.sub(r"<p>(.*?)</p>", drop, lead_html, flags=re.S)
    summary = state["s"]
    if kept_tail:
        summary += " " + " ".join(kept_tail)
    return summary, rest


def intro(p, lead_html="", tone="t-ivory", h1=None, extra=""):
    """The page's answer-first opening right under the H1 (one paragraph, no repeat), then any byline/CTA."""
    h1_html = ('<h1 class="intro__h1">%s</h1>' % esc(h1)) if h1 else ""
    summary, rest = merge_intro(p, lead_html)
    rest_html = ('<div class="prose doc">%s</div>' % rest) if rest.strip() else ""
    return ('<section class="sec sec--tight %s intro"><div class="wrap intro__in"><div class="intro__copy" data-reveal>%s'
            '<p class="intro__short">%s</p>%s%s</div></div></section>') % (
        tone, h1_html, summary, rest_html, extra)


def faq_section(p, tone="t-cream", heading=None, ico=None):
    qs = faqs(p)
    if not qs:
        return ""
    plus = ico("plus") if ico else "+"
    heading = heading or clean(p.get("faq_heading") or "Frequently asked questions")
    items = "".join('<details class="qa"><summary><h3 class="qa__q">%s</h3>%s</summary><div class="qa__a">%s</div></details>' % (
        esc(q), plus, a) for q, a in qs)
    return ('<section class="sec %s" id="faq"><div class="wrap faq"><div data-reveal><p class="eyebrow eyebrow--line">Good to know</p>'
            '<h2 class="h2">%s</h2><p class="muted" style="margin-top:20px">Still unsure? Call or WhatsApp <a href="tel:%s">%s</a>.</p></div>'
            '<div data-reveal>%s</div></div></section>') % (tone, esc(heading), TEL1, PHONE1, items)


def alt_for(p, i, fallback):
    imgs = p.get("images") or []
    if i < len(imgs) and imgs[i][1]:
        return imgs[i][1]
    return fallback
