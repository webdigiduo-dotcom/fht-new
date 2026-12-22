# -*- coding: utf-8 -*-
"""Turn the Forest Hills at Tala SEO pack (.docx) into _build/seo_pack.json.

Usage:  python _build/parse_pack.py "path/to/Forest_Hills_Tala_Full_Website_SEO_Pack.docx"

The build (build.py) reads only seo_pack.json, so re-run this when the pack changes.
"""
import html
import json
import os
import re
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://foresthillstala.com"


def text_of(xml):
    return html.unescape("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", xml)))


def runs_html(p, rels):
    """Paragraph XML -> inline HTML with links and bold kept."""
    out = []
    for m in re.finditer(r'<w:hyperlink r:id="([^"]+)"[^>]*>(.*?)</w:hyperlink>|<w:r>.*?</w:r>|<w:r [^>]*>.*?</w:r>', p, re.S):
        if m.group(1):
            url = rels.get(m.group(1), "")
            t = html.escape(text_of(m.group(2)), quote=False)
            if url.startswith(SITE):
                url = url[len(SITE):] or "/"
            out.append('<a href="%s">%s</a>' % (html.escape(url), t))
        else:
            r = m.group(0)
            t = html.escape(text_of(r), quote=False)
            if not t:
                continue
            bold = re.search(r"<w:b/>|<w:b w:val=\"(1|true)\"/>", r)
            out.append("<b>%s</b>" % t if bold else t)
    s = "".join(out)
    return re.sub(r"</b><b>", "", s)


def all_bold(p):
    rs = [r for r in re.findall(r"<w:r>.*?</w:r>|<w:r [^>]*>.*?</w:r>", p, re.S) if text_of(r).strip()]
    return bool(rs) and all(re.search(r"<w:b/>", r) for r in rs) and "<w:hyperlink" not in p


def style(p):
    m = re.search(r'<w:pStyle w:val="([^"]+)"', p)
    return m.group(1) if m else ""


def elements(body, rels):
    for m in re.finditer(r"<w:tbl>.*?</w:tbl>|<w:p[ >].*?</w:p>|<w:p/>", body, re.S):
        e = m.group(0)
        if e.startswith("<w:tbl>"):
            rows = []
            for r in re.findall(r"<w:tr[ >].*?</w:tr>", e, re.S):
                cells = []
                for c in re.findall(r"<w:tc>.*?</w:tc>", r, re.S):
                    ps = re.findall(r"<w:p[ >].*?</w:p>", c, re.S)
                    cells.append({"text": "\n".join(text_of(p) for p in ps).strip(),
                                  "html": "<br>".join(runs_html(p, rels) for p in ps).strip()})
                rows.append(cells)
            yield {"k": "table", "rows": rows}
        else:
            yield {"k": "p", "style": style(e), "text": text_of(e).strip(), "html": runs_html(e, rels).strip(),
                   "bold": all_bold(e)}


def kv(rows):
    return {r[0]["text"]: r[1]["text"] for r in rows if len(r) >= 2}


def parse(docx):
    z = zipfile.ZipFile(docx)
    x = z.read("word/document.xml").decode("utf8")
    rel = z.read("word/_rels/document.xml.rels").decode("utf8")
    rels = dict(re.findall(r'Id="([^"]+)"[^>]*?Target="([^"]+)"', rel))
    rels.update({a: b for b, a in re.findall(r'Target="([^"]+)"[^>]*?Id="([^"]+)"', rel)})
    body = x.split("<w:body>")[1]
    els = list(elements(body, rels))

    # split by Heading1
    tabs, cur = [], None
    for e in els:
        if e["k"] == "p" and e["style"] == "Heading1":
            cur = {"h1": e["text"], "els": []}
            tabs.append(cur)
        elif cur is not None:
            cur["els"].append(e)

    pages = []
    for t in tabs:
        m = re.match(r"Tab (S?\d+): (.*?)\s+\((/[^)]*)\)\s*$", t["h1"])
        if not m:
            continue
        tab, name, path = m.group(1), m.group(2).strip(), m.group(3)
        name = re.sub(r"\s*\(/[^)]*\)$", "", name)
        pg = {"tab": tab, "name": name, "path": path}
        els_ = t["els"]
        # first table = fields
        fi = next(i for i, e in enumerate(els_) if e["k"] == "table")
        f = kv(els_[fi]["rows"])
        pg["fields"] = f
        pg["title"] = re.sub(r"\s+\(\d+ chars\)\s*$", "", f.get("SEO title", "")).strip()
        pg["meta"] = re.sub(r"\s+\(\d+ chars\)\s*$", "", f.get("Meta description", "")).strip()
        pg["h1"] = f.get("H1", "").strip()
        pg["canonical"] = f.get("Canonical", "").strip()
        pg["robots"] = f.get("Robots", "index, follow").strip()
        pg["lang"] = "mr-IN" if "Marathi" in name else "en-IN"

        # sections by Heading2
        secs, sname = {}, None
        for e in els_[fi + 1:]:
            if e["k"] == "p" and e["style"] == "Heading2":
                sname = e["text"]
                secs[sname] = []
            elif sname:
                secs[sname].append(e)
        pg["sections_seen"] = list(secs.keys())

        def sec(prefix):
            for k, v in secs.items():
                if k.startswith(prefix):
                    return v
            return []

        # AEO block
        aeo = sec("AEO and GEO")
        pg["inshort"] = ""
        pg["facts"] = []
        pg["questions"] = ""
        for i, e in enumerate(aeo):
            if e["k"] == "p" and e["text"].startswith("Answer-first summary") and i + 1 < len(aeo):
                pg["inshort"] = aeo[i + 1]["text"]
            if e["k"] == "table" and not pg["facts"]:
                pg["facts"] = [[r[0]["text"], r[1]["text"]] for r in e["rows"][1:] if len(r) >= 2]
            if e["k"] == "p" and e["text"].startswith("Questions this page answers"):
                pg["questions"] = e["text"]

        # page content
        content = sec("Page content")
        blocks, faqs = [], []
        in_faq = False
        skipped_h1 = False
        q = None
        for e in content:
            if e["k"] == "table":
                blocks.append({"t": "table", "rows": [[c["html"] for c in r] for r in e["rows"]]})
                continue
            s, txt, h = e["style"], e["text"], e["html"]
            if not txt:
                continue
            if not skipped_h1 and not s and txt.strip() == pg["h1"].strip():
                skipped_h1 = True
                continue
            skipped_h1 = True
            if s == "Heading3":
                in_faq = txt.lower().startswith("frequently asked") or txt.startswith("वारंवार") or "प्रश्न" in txt
                if in_faq:
                    pg["faq_heading"] = txt
                    continue
                blocks.append({"t": "h2", "html": h})
            elif s == "Heading4":
                if in_faq:
                    q = {"q": txt, "a": ""}
                    faqs.append(q)
                else:
                    blocks.append({"t": "h3", "html": h})
            elif s == "ListBullet":
                if in_faq and q is not None:
                    q["a"] += "<ul><li>%s</li></ul>" % h
                elif blocks and blocks[-1]["t"] == "ul":
                    blocks[-1]["items"].append(h)
                else:
                    blocks.append({"t": "ul", "items": [h]})
            elif s == "ListNumber":
                if blocks and blocks[-1]["t"] == "ol":
                    blocks[-1]["items"].append(h)
                else:
                    blocks.append({"t": "ol", "items": [h]})
            else:
                if in_faq and q is not None:
                    q["a"] += ("<p>%s</p>" % h)
                    q.setdefault("text", "")
                    q["text"] = (q["text"] + " " + txt).strip()
                elif txt.startswith("In short:") or txt.startswith("थोडक्यात"):
                    pg["inshort_html"] = re.sub(r"^<b>[^<]*</b>\s*", "", h)
                elif e["bold"]:
                    blocks.append({"t": "cta", "html": h, "text": txt})
                else:
                    blocks.append({"t": "p", "html": h})
        pg["blocks"] = blocks
        pg["faqs"] = faqs

        # internal links
        links = []
        for e in sec("Internal links"):
            if e["k"] == "table":
                for r in e["rows"][1:]:
                    if len(r) >= 2:
                        links.append([r[0]["text"], r[1]["text"], r[2]["text"] if len(r) > 2 else ""])
        pg["links"] = links

        imgs = []
        for e in sec("Images"):
            if e["k"] == "table":
                imgs = [[r[0]["text"], r[1]["text"]] for r in e["rows"][1:] if len(r) >= 2]
        pg["images"] = imgs
        pg["tech"] = [e["text"] for e in sec("Technical notes") if e["k"] == "p" and e["text"]]
        pg["data"] = [e["text"] for e in sec("What the data says") if e["k"] == "p" and e["text"]]
        pg["decision"] = [e["text"] for e in sec("SEO decision") if e["k"] == "p" and e["text"]]
        why = sec("Why this page")
        pg["why"] = [e["text"] for e in why if e["k"] == "p" and e["text"]]

        # JSON-LD
        ld = None
        for e in sec("JSON-LD"):
            if e["k"] == "p" and "application/ld+json" in e["text"]:
                raw = e["text"]
                raw = raw[raw.index(">") + 1:raw.rindex("</script>")]
                try:
                    ld = json.loads(raw)
                except ValueError as err:
                    print("JSON-LD parse error on tab %s: %s" % (tab, err))
        pg["jsonld"] = ld
        pages.append(pg)

    # the H section (facts to confirm)
    confirm = []
    on = False
    for e in els:
        if e["k"] == "p" and e["style"] == "Heading1":
            on = e["text"].startswith("H. ")
            continue
        if on and e["k"] == "p" and e["text"]:
            confirm.append(e["text"])
        if on and e["k"] == "table":
            for r in e["rows"]:
                confirm.append(" | ".join(c["text"] for c in r))
    return {"pages": pages, "confirm": confirm}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    data = parse(sys.argv[1])
    out = os.path.join(HERE, "seo_pack.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
    for p in data["pages"]:
        print("%-4s %-45s blocks=%-3d faqs=%-2d links=%-2d facts=%-2d ld=%s inshort=%s" % (
            p["tab"], p["path"], len(p["blocks"]), len(p["faqs"]), len(p["links"]), len(p["facts"]),
            "y" if p["jsonld"] else "N", "y" if p.get("inshort_html") else "N"))
    print("wrote", out)
