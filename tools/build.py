# -*- coding: utf-8 -*-
"""Generates every page of the website as plain HTML.

Usage (from the project folder):   python tools/build.py

Edit wording in tools/content.py, styles in assets/css/style.css.
The generated .html files are what GitHub Pages serves – no build step is needed on GitHub.
"""
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(__file__))
from content import (SITE, OFFICES, ASSOCIATES, SERVICES, SERVICE_GROUPS, INDUSTRIES,
                     SLIDES, CALENDAR, FAQ_GENERAL, POSTS)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SVC = {s["slug"]: s for s in SERVICES}

# ------------------------------------------------------------------ icons
ICONS = {
    "tax": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5"/><path d="M10 13h6M10 17h4"/><circle cx="4" cy="12" r="0"/>',
    "gst": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18"/><path d="M8 14h3M8 17h6"/><path d="M15 13l3 3"/>',
    "books": '<path d="M4 4h6a3 3 0 013 3v13a2 2 0 00-2-2H4z"/><path d="M20 4h-6a3 3 0 00-3 3v13a2 2 0 012-2h7z"/>',
    "bank": '<path d="M3 10l9-6 9 6"/><path d="M5 10v8M9.5 10v8M14.5 10v8M19 10v8"/><path d="M3 20h18"/>',
    "building": '<path d="M4 21V5l8-2v18"/><path d="M12 9h8v12"/><path d="M7 8h2M7 12h2M7 16h2M15 13h2M15 17h2"/><path d="M2 21h20"/>',
    "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 012-2h2a2 2 0 012 2v2"/><path d="M3 13h18"/>',
    "truck": '<path d="M2 6h12v10H2z"/><path d="M14 10h4l3 3v3h-7"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
    "factory": '<path d="M2 21V10l6 4V10l6 4V6h4l2 15z"/><path d="M2 21h20"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/>',
    "rocket": '<path d="M5 15c-1 1-2 4-2 6 2 0 5-1 6-2"/><path d="M9 15l-3-3c2-6 7-9 14-9 0 7-3 12-9 14z"/><circle cx="15" cy="9" r="2"/>',
    "shop": '<path d="M3 9l2-5h14l2 5"/><path d="M3 9a3 3 0 006 0 3 3 0 006 0 3 3 0 006 0"/><path d="M5 12v9h14v-9"/><path d="M10 21v-5h4v5"/>',
    "phone": '<path d="M5 3h4l2 5-3 2a12 12 0 006 6l2-3 5 2v4a2 2 0 01-2 2A17 17 0 013 5a2 2 0 012-2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "pin": '<path d="M12 21s-7-6.5-7-12a7 7 0 0114 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "people": '<circle cx="9" cy="8" r="3.5"/><path d="M2 20c.8-3.5 3.5-5.5 7-5.5s6.2 2 7 5.5"/><circle cx="17" cy="9" r="2.5"/><path d="M17 14c2.5 0 4.3 1.6 5 4.5"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="M7 14h2M11 14h2M15 14h2M7 17h2M11 17h2"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
    "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
}


# Free-licence photos from Unsplash (https://unsplash.com/license), served from Unsplash's image CDN.
PHOTO = {
    "income-tax": "1554224155-6726b3ff858f", "gst": "1772588627342-5ec373e236d8",
    "accounting-audit": "1709880945165-d2208c6ad2ec", "project-finance": "1565373679107-344d38dbf734",
    "rera": "1644221150167-fb4fafa7f411", "business-registration": "1672380135241-c024f7fbfa13",
    "real-estate": "1768926968986-a88590ce5025", "traders-distributors": "1553413077-190dd305871c",
    "manufacturing-msme": "1589793463357-5fb813435467", "professionals-salaried": "1770626899426-baed57609a30",
    "startups": "1522071820081-009f0129c71c", "retail-shops": "1624831466206-5b15053baabb",
    "about": "1577962917302-cd874c4e31d2", "careers": "1522202176988-66273c2fd55f",
    "contact": "1521791136064-7986c2920216", "services": "1772588627373-729b0f47e5bb",
    "industries": "1553413077-190dd305871c", "calendar": "1642043175009-5997b3a078d8",
    "blog": "1554224154-26032ffc0d07", "faq": "1709880945165-d2208c6ad2ec", "associates": "1565946606128-949cfcbebd3e",
    "gst-due-dates-small-business": "1772588627373-729b0f47e5bb", "old-vs-new-tax-regime": "1554224154-26032ffc0d07",
    "company-vs-llp-vs-partnership": "1521791136064-7986c2920216", "project-report-bank-loan": "1751273907387-cf1f5d273960",
}


def photo(key, w=1200):
    return "https://images.unsplash.com/photo-%s?auto=format&fit=crop&w=%d&q=70" % (PHOTO[key], w)


def img(key, alt, w=800, cls="", eager=False):
    return ('<img%s src="%s" srcset="%s 480w, %s %dw" sizes="(max-width: 700px) 100vw, %dpx" alt="%s"%s decoding="async">'
            % (' class="%s"' % cls if cls else "", photo(key, w), photo(key, 480), photo(key, w), w, w // 2 if w > 600 else w, alt,
               "" if eager else ' loading="lazy"'))


def icon(name, cls=""):
    return ('<svg%s viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
            % (' class="%s"' % cls if cls else "", ICONS[name]))


WA_SVG = ('<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3a13 13 0 00-11.2 19.6L3 29l6.6-1.7A13 13 0 1016 3zm0 23.6a10.6 10.6 0 01-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1116 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 01-4.3-3.8c-.3-.6.3-.5 1-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 00-.9.4 3.6 3.6 0 00-1.1 2.7 6.3 6.3 0 001.3 3.3 14.4 14.4 0 005.5 4.9c2 .9 2.8.9 3.9.8a3.3 3.3 0 002.1-1.5 2.7 2.7 0 00.2-1.5c-.1-.2-.3-.3-.6-.4z"/></svg>')


def hero_art(kind="gold", main="chart"):
    """Flat illustration in the brand colours (no external images needed)."""
    acc = "#f2c433" if kind == "gold" else "#4169e1"
    panel = {
        "chart": '<rect x="250" y="120" width="34" height="90" rx="4" fill="%s"/><rect x="296" y="90" width="34" height="120" rx="4" fill="#00267a"/><rect x="342" y="140" width="34" height="70" rx="4" fill="#d6deef"/><rect x="388" y="70" width="34" height="140" rx="4" fill="%s"/>' % (acc, acc),
        "pie": '<circle cx="335" cy="140" r="70" fill="#d6deef"/><path d="M335 140V70a70 70 0 0166 47z" fill="#00267a"/><path d="M335 140l66-23a70 70 0 01-31 84z" fill="%s"/>' % acc,
    }[main]
    return ('<svg class="hero-art" viewBox="0 0 520 420" role="img" aria-label="Illustration of accounts and reports">'
            '<ellipse cx="260" cy="392" rx="230" ry="16" fill="#d6deef"/>'
            '<rect x="200" y="30" width="270" height="230" rx="14" fill="#fff" stroke="#d6deef" stroke-width="3"/>'
            '<rect x="200" y="30" width="270" height="34" rx="14" fill="#00267a"/><circle cx="222" cy="47" r="5" fill="%s"/><circle cx="240" cy="47" r="5" fill="#fff"/>'
            '%s'
            '<rect x="230" y="226" width="210" height="8" rx="4" fill="#eef2fa"/>'
            # document stack
            '<rect x="40" y="150" width="140" height="180" rx="10" fill="#fff" stroke="#d6deef" stroke-width="3" transform="rotate(-6 110 240)"/>'
            '<rect x="55" y="140" width="140" height="180" rx="10" fill="#fff" stroke="#00267a" stroke-width="3"/>'
            '<rect x="75" y="165" width="70" height="10" rx="5" fill="#00267a"/><rect x="75" y="188" width="100" height="7" rx="3" fill="#d6deef"/>'
            '<rect x="75" y="205" width="90" height="7" rx="3" fill="#d6deef"/><rect x="75" y="222" width="100" height="7" rx="3" fill="#d6deef"/>'
            '<rect x="75" y="250" width="50" height="22" rx="5" fill="%s"/><path d="M150 285l10 10 18-22" fill="none" stroke="#25a35a" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
            # calculator
            '<rect x="330" y="270" width="110" height="120" rx="12" fill="#00267a"/><rect x="344" y="284" width="82" height="24" rx="5" fill="#d6deef"/>'
            '<g fill="#fff"><circle cx="356" cy="327" r="7"/><circle cx="385" cy="327" r="7"/><circle cx="414" cy="327" r="7"/><circle cx="356" cy="355" r="7"/><circle cx="385" cy="355" r="7"/></g><circle cx="414" cy="355" r="7" fill="%s"/>'
            # coin
            '<circle cx="250" cy="330" r="34" fill="%s"/><circle cx="250" cy="330" r="25" fill="none" stroke="#00267a" stroke-width="3"/><text x="250" y="341" text-anchor="middle" font-family="Poppins,Arial" font-weight="700" font-size="30" fill="#00267a">&#8377;</text>'
            '</svg>') % (acc, panel, acc, acc, "#f2c433")


# ------------------------------------------------------------------ layout pieces
def nav(p, active):
    def li_dd(key, label, inner, mega=False):
        cls = "has-dd" + (" active" if active == key else "")
        return ('<li class="%s"><button type="button" aria-expanded="false">%s'
                '<svg class="caret" viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>'
                '<div class="dropdown%s">%s</div></li>') % (cls, label, " mega" if mega else "", inner)

    mega = ""
    for g in SERVICE_GROUPS:
        mega += "<div><h4>%s</h4>%s</div>" % (g, "".join(
            '<a href="%sservices/%s.html">%s</a>' % (p, s["slug"], s["menu"]) for s in SERVICES if s["group"] == g))
    mega += '<div><h4>All services</h4><a href="%sservices/index.html">View all services</a><a href="%scompliance-calendar.html">Compliance calendar</a></div>' % (p, p)
    ind = "".join('<a href="%sindustries/%s.html">%s</a>' % (p, i["slug"], i["name"]) for i in INDUSTRIES)
    ind += '<a href="%sindustries/index.html">All industries</a>' % p
    about = ('<a href="{p}about.html">Why Sairaj</a><a href="{p}associates.html">Our Associates</a>'
             '<a href="{p}careers.html">Careers</a>').format(p=p)
    res = ('<a href="{p}blog/index.html">Blog</a><a href="{p}compliance-calendar.html">Compliance Calendar</a>'
           '<a href="{p}faq.html">FAQs</a>').format(p=p)
    return ('<nav id="nav" class="nav" aria-label="Main"><ul>'
            + li_dd("services", "Services", mega, mega=True)
            + li_dd("industries", "Industries", ind)
            + li_dd("about", "About Us", about)
            + '<li%s><a href="%scareers.html">Careers</a></li>' % (' class="active"' if active == "careers" else "", p)
            + li_dd("resources", "Resources", res)
            + '</ul><a class="btn btn-navy" href="%scontact.html">Contact Us</a></nav>' % p)


def header(p, active):
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap">
  <div class="tb-left"><a href="tel:{SITE['phone_main_tel']}">&#9742; {SITE['phone_main']}</a><a href="mailto:{SITE['email']}">&#9993; {SITE['email']}</a></div>
  <div class="tb-right">ISO/IEC 9001:2015 QMS certified company · Badlapur (E) &amp; Neral (W)</div>
</div></div>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{p}index.html" aria-label="{SITE['name']} – home">
      <img src="{p}assets/img/logo.svg" alt="" width="48" height="48">
      <span><strong>SAIRAJ</strong><small>Accounting Solutions Pvt. Ltd.</small></span>
    </a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><span></span><span></span><span></span></button>
    {nav(p, active)}
  </div>
</header>'''


def service_options(selected=""):
    opts = ['<option value="">Select a service</option>']
    for s in SERVICES:
        n = s["name"].replace("&amp;", "&")
        opts.append('<option%s>%s</option>' % (" selected" if n == selected else "", s["name"]))
    opts.append("<option>Something else</option>")
    return "".join(opts)


_FORM_N = [0]


def enquiry_form(title="Tell us what you need", sub="Share a few details and our team will call you back.", service="", extra_cls=""):
    _FORM_N[0] += 1
    n = _FORM_N[0]
    return f'''<form class="form-card {extra_cls}" data-enquiry novalidate>
  <h3>{title}</h3><p class="meta">{sub}</p>
  <div class="field-row">
    <div class="field"><label for="f-name-{n}">Your name *</label><input id="f-name-{n}" name="name" autocomplete="name" required></div>
    <div class="field"><label for="f-ph-{n}">Phone number *</label><input id="f-ph-{n}" name="phone" type="tel" autocomplete="tel" required></div>
  </div>
  <div class="field-row">
    <div class="field"><label for="f-em-{n}">Email</label><input id="f-em-{n}" name="email" type="email" autocomplete="email"></div>
    <div class="field"><label for="f-sv-{n}">Service</label><select id="f-sv-{n}" name="service">{service_options(service)}</select></div>
  </div>
  <div class="field"><label for="f-msg-{n}">Message</label><textarea id="f-msg-{n}" name="message" rows="3"></textarea></div>
  <p class="form-err" role="alert">Please enter your name and a valid phone number.</p>
  <div class="btn-row" style="margin-top:6px">
    <button class="btn btn-navy" type="submit" value="whatsapp">Send on WhatsApp</button>
    <button class="btn btn-outline" type="submit" value="email">Send by email</button>
  </div>
  <p class="form-note">Your details are only used to reply to your enquiry.</p>
</form>'''


def footer(p):
    svc = "".join('<li><a href="%sservices/%s.html">%s</a></li>' % (p, s["slug"], s["menu"]) for s in SERVICES)
    return f'''<footer class="site-footer">
  <div class="wrap foot-grid">
    <div>
      <a class="brand" href="{p}index.html"><img src="{p}assets/img/logo.svg" alt="" width="48" height="48"><span><strong>SAIRAJ</strong><small>Accounting Solutions Pvt. Ltd.</small></span></a>
      <p style="margin-top:16px">Income tax, GST, accounts, RERA, business registration and bank finance for individuals and businesses in Badlapur, Neral and nearby.</p>
      <span class="iso"><b>ISO/IEC 9001:2015</b> QMS certified company</span>
    </div>
    <div><h4>Services</h4><ul>{svc}</ul></div>
    <div><h4>Quick links</h4><ul>
      <li><a href="{p}about.html">Why Sairaj</a></li><li><a href="{p}industries/index.html">Industries</a></li>
      <li><a href="{p}associates.html">Our Associates</a></li><li><a href="{p}blog/index.html">Blog</a></li>
      <li><a href="{p}compliance-calendar.html">Compliance Calendar</a></li><li><a href="{p}faq.html">FAQs</a></li>
      <li><a href="{p}careers.html">Careers</a></li><li><a href="{p}contact.html">Contact Us</a></li></ul></div>
    <div><h4>Contact</h4><ul>
      <li>Shop No. 2 &amp; 3, Sairaj Apartment, Near Thackray Garden, MIDC Road, Badlapur (E) – 421 503</li>
      <li>Flat C102, Regency Plaza, Station Road, Neral (W) – 410 101</li>
      <li><a href="tel:{SITE['phone_main_tel']}">{SITE['phone_main']}</a> · <a href="tel:{SITE['mobile_tel']}">{SITE['mobile']}</a></li>
      <li><a href="mailto:{SITE['email']}">{SITE['email']}</a></li></ul></div>
  </div>
  <div class="foot-bottom"><div class="wrap"><span>&copy; <span id="year">{date.today().year}</span> {SITE['name']} All rights reserved.</span><span>Badlapur (E) · Neral (W) · Maharashtra</span></div></div>
</footer>
<a class="wa-float" href="https://wa.me/{SITE['whatsapp']}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{WA_SVG}</a>
<button class="btn btn-gold callback-float" type="button" data-callback="">Get a call back</button>
<div class="modal" id="callback" role="dialog" aria-modal="true" aria-labelledby="cb-title">
  <form class="form-card" data-enquiry novalidate>
    <button class="modal-close" type="button" aria-label="Close">&times;</button>
    <h3 id="cb-title">Get a call back</h3><p class="meta">Leave your number and we will call you during office hours.</p>
    <div class="field"><label for="cb-name">Your name *</label><input id="cb-name" name="name" autocomplete="name" required></div>
    <div class="field"><label for="cb-phone">Phone number *</label><input id="cb-phone" name="phone" type="tel" autocomplete="tel" required></div>
    <div class="field"><label for="cb-svc">Service</label><select id="cb-svc" name="service">{service_options()}</select></div>
    <p class="form-err" role="alert">Please enter your name and a valid phone number.</p>
    <div class="btn-row"><button class="btn btn-navy" type="submit" value="whatsapp">Send on WhatsApp</button><button class="btn btn-outline" type="submit" value="email">Send by email</button></div>
  </form>
</div>
<script src="{p}assets/js/main.js" defer></script>'''


HERO_KEY = {}


def page(path, title, desc, body, active="", schema="", hero=None):
    depth = path.count("/")
    p = "../" * depth
    canonical = SITE["domain"] + "/" + (path[:-10] if path.endswith("index.html") else path)
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#00267a">
<script>document.documentElement.className += " js";</script>
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<link rel="icon" href="{p}assets/img/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.unsplash.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,600&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/css/style.css">
{schema}
</head>
<body>
<div class="scroll-progress" aria-hidden="true"></div>
{header(p, active)}
<main id="main">
{photo_hero(body(p), hero)}
</main>
{footer(p)}
</body>
</html>
'''
    out = os.path.join(ROOT, path.replace("/", os.sep))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    PAGES.append(path)


PAGES = []


def photo_hero(html, key):
    """Gives the page's top banner a photo background with a navy overlay."""
    if not key:
        return html
    import re
    return re.sub(r'<section class="page-hero( simple)?"',
                  lambda m: '<section class="page-hero photo%s" style="--hero-img:url(\'%s\')"' % (m.group(1) or "", photo(key, 1800)),
                  html, count=1)


def cta_band(p, h="How Sairaj can help you", sub="Talk to our team about your tax, GST, accounts or compliance needs.", service=""):
    return f'''<div class="cta-band reveal"><div><h3>{h}</h3><p>{sub}</p></div>
<button class="btn btn-gold" type="button" data-callback="{service}">Book an appointment {icon("arrow")}</button></div>'''


def faq_block(items):
    return '<div class="faq">' + "".join(
        '<details><summary>%s</summary><div class="ans">%s</div></details>' % (q, a) for q, a in items) + "</div>"


def faq_schema(items):
    import json, re
    data = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": re.sub("<[^>]+>", "", q).replace("&amp;", "&"),
         "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a).replace("&amp;", "&")}} for q, a in items]}
    return '<script type="application/ld+json">%s</script>' % json.dumps(data, ensure_ascii=False)


ORG_SCHEMA = '''<script type="application/ld+json">{"@context":"https://schema.org","@type":"AccountingService","name":"Sairaj Accounting Solutions Pvt. Ltd.","url":"https://sairajaccounting.com","email":"sairajfinancial@gmail.com","telephone":"+91-251-3504100","address":{"@type":"PostalAddress","streetAddress":"Shop No. 2 & 3, Sairaj Apartment, Near Thackray Garden, MIDC Road","addressLocality":"Badlapur (E)","addressRegion":"Maharashtra","postalCode":"421503","addressCountry":"IN"},"areaServed":["Badlapur","Ambernath","Neral","Karjat","Thane","Raigad"]}</script>'''


def office_cards():
    out = ""
    for o in OFFICES:
        rows = "".join("<dt>%s</dt><dd>%s</dd>" % r for r in o["rows"])
        out += f'''<div class="office reveal"><div class="info"><span class="badge">{o["badge"]}</span><h3>{o["city"]}</h3>
<p class="meta" style="margin:0">{o["address"]}</p><dl>{rows}</dl></div>
<iframe class="map" title="Map of the {o["city"]} office" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{o["map"]}"></iframe></div>'''
    return '<div class="grid-2">%s</div>' % out


def stats():
    return '''<div class="stats">
<div class="stat reveal"><div class="num">ISO</div><p>ISO/IEC 9001:2015 QMS certified company</p></div>
<div class="stat reveal"><div class="num" data-count="2">2</div><p>Offices – Badlapur (E) &amp; Neral (W)</p></div>
<div class="stat reveal"><div class="num" data-count="30">30</div><p>Telephone lines so you always get through</p></div>
<div class="stat reveal"><div class="num" data-count="8">8</div><p>Associate firms in our business network</p></div></div>'''


def post_card(p, post):
    return f'''<article class="post reveal"><a class="thumb" href="{p}blog/{post["slug"]}.html" tabindex="-1" aria-hidden="true">{img(post["slug"], "", 640)}<span class="thumb-tag">{post["tag"]}</span></a><div class="body">
<span class="tag">{post["tag"]}</span><h3><a href="{p}blog/{post["slug"]}.html">{post["title"]}</a></h3>
<p>{post["summary"]}</p><a class="more" href="{p}blog/{post["slug"]}.html">Read more &rarr;</a></div></article>'''


def service_card(p, s):
    return f'''<a class="card photo-card reveal" href="{p}services/{s["slug"]}.html"><div class="card-img">{img(s["slug"], "", 640)}</div>
<div class="card-body"><div class="ico">{icon(s["icon"])}</div><h3>{s["name"]}</h3><p>{s["short"]}</p><span class="more">Learn more &rarr;</span></div></a>'''


def industry_tiles(p, items):
    return '<div class="tiles">' + "".join(
        f'''<a class="tile reveal" href="{p}industries/{i["slug"]}.html">{img(i["slug"], "", 640)}
<span class="tile-txt"><span class="tile-ico">{icon(i["icon"])}</span><b>{i["name"]}</b><span class="tile-more">Explore &rarr;</span></span></a>''' for i in items) + "</div>"


# ------------------------------------------------------------------ HOME
def home(p):
    slides = ""
    for i, (eyebrow, h, offer, slug, kind) in enumerate(SLIDES):
        tag = "h1" if i == 0 else "h2"
        cls = "" if i == 0 else ' class="h1"'
        btn2 = (f'<a class="btn btn-outline" href="{p}contact.html">Contact Us</a>' if i % 2 == 0
                else f'<a class="btn btn-outline" href="{p}services/{slug}.html">See services</a>')
        btn2 = btn2.replace("btn-outline", "btn-ghost")
        slides += f'''<article class="slide{" is-active" if i == 0 else ""}" aria-roledescription="slide" aria-label="{i+1} of {len(SLIDES)}">
<div class="slide-bg" style="background-image:url('{photo(slug, 1900)}')"></div><div class="wrap">
<div class="slide-txt"><span class="eyebrow">{eyebrow}</span><{tag}{cls}>{h}</{tag}><p class="offer">{offer}</p>
<div class="btn-row"><button class="btn btn-gold" type="button" data-callback="{SVC[slug]["name"]}">Book an appointment</button>{btn2}</div></div></div></article>'''

    tabs, panels = "", ""
    for i, s in enumerate(SERVICES):
        sel = "true" if i == 0 else "false"
        tabs += f'<button role="tab" id="t-{s["slug"]}" aria-controls="p-{s["slug"]}" aria-selected="{sel}" tabindex="{0 if i == 0 else -1}"><small>0{i+1}</small>{s["menu"]}</button>'
        items = "".join(f'<div class="wwd-item"><span class="n">0{j+1}</span><div><h4>{t}</h4><p>{d}</p></div></div>'
                        for j, (t, d) in enumerate(s["offers"][:4]))
        panels += f'''<div class="wwd-panel" role="tabpanel" id="p-{s["slug"]}" aria-labelledby="t-{s["slug"]}"{"" if i == 0 else " hidden"}>
<h3>{s["name"]}</h3><p class="meta">{s["lead"]}</p><div class="wwd-items">{items}</div>
<a class="btn btn-navy" href="{p}services/{s["slug"]}.html">Know more</a></div>'''

    chips = "".join(f'<a class="chip" href="{p}industries/{i["slug"]}.html">{icon(i["icon"])}{i["name"]}</a>' for i in INDUSTRIES)
    cal_rows = "".join(f'<div class="row"><span>{t}</span><b>{d}</b></div>' for d, t in
                       [("11th", "GSTR-1"), ("20th", "GSTR-3B"), ("7th", "TDS payment"), ("15 Jun", "Advance tax"), ("31 Jul", "ITR (non-audit)")])
    posts = "".join(post_card(p, x) for x in POSTS[:4])
    return f'''
<section class="hero" aria-roledescription="carousel" aria-label="What we help with">
  <div class="slides">{slides}</div>
  <div class="hero-card" aria-hidden="true">
    <div class="hc-row"><span class="hc-ico">{icon("shield")}</span><div><b>ISO/IEC 9001:2015</b><small>QMS certified company</small></div></div>
    <div class="hc-row"><span class="hc-ico">{icon("phone")}</span><div><b>30 telephone lines</b><small>You always get through</small></div></div>
    <div class="hc-row"><span class="hc-ico">{icon("pin")}</span><div><b>Badlapur &amp; Neral</b><small>Two offices near you</small></div></div>
  </div>
  <div class="hero-controls"><div class="wrap"><button class="arrow prev" type="button" aria-label="Previous slide">&#8249;</button><div class="dots"></div><button class="arrow next" type="button" aria-label="Next slide">&#8250;</button></div></div>
  <div class="hero-progress" aria-hidden="true"><span></span></div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head reveal"><span class="kicker">Why businesses choose us</span><h2>Get the Sairaj Advantage for your business</h2>
    <p>Tax, GST, accounts and compliance handled by one dependable team – close to home in Badlapur and Neral.</p></div>
    {stats()}
  </div>
</section>

<section class="sec alt">
  <div class="wrap split">
    <div class="photo-frame reveal from-left">{img("about", "Accounting team meeting with clients", 900)}
      <div class="float-badge"><b>ISO</b><span>9001:2015<br>certified</span></div></div>
    <div class="reveal from-right"><span class="kicker">Who we are</span><h2>Your accounts, taxes and compliance – <em>in safe hands</em></h2>
    <p class="meta">From our offices in Badlapur (E) and Neral (W), our team looks after income tax, GST, accounts, RERA, business registration and bank finance for families, professionals and growing businesses.</p>
    <ul class="ticks"><li><b>One team for everything</b> – filings that stay consistent with each other.</li>
    <li><b>Always reachable</b> – 30 telephone lines and two offices close to you.</li>
    <li><b>Specialists when needed</b> – a network of 8 associate firms.</li></ul>
    <div class="btn-row"><a class="btn btn-navy" href="{p}about.html">Why Sairaj</a><button class="btn btn-outline" type="button" data-callback="">Get a call back</button></div></div>
  </div>
</section>

<section class="sec">
  <div class="wrap"><div class="sec-head reveal"><span class="kicker">Industries</span><h2>Industries we serve</h2><p>Every business has its own compliance pattern. We understand the ones that matter to you.</p></div>
  {industry_tiles(p, INDUSTRIES)}
  <div style="margin-top:56px">{cta_band(p)}</div></div>
</section>

<section class="sec" id="services">
  <div class="wrap">
    <div class="sec-head reveal"><span class="kicker">Services</span><h2>What we do</h2><p>Everything a growing business, professional or family needs to stay compliant and financially organised – under one roof.</p></div>
    <div class="wwd reveal"><div class="wwd-tabs" role="tablist" aria-label="Our services" aria-orientation="vertical">{tabs}</div><div>{panels}</div></div>
  </div>
</section>

<section class="sec alt">
  <div class="wrap">
    <div class="sec-head reveal"><span class="kicker">How we work</span><h2>Simple from your first call</h2></div>
    <div class="steps">
      <div class="step reveal"><h3>Call or visit</h3><p>Tell us what you need at our Badlapur or Neral office, by phone, WhatsApp or email.</p></div>
      <div class="step reveal"><h3>Share your documents</h3><p>We tell you exactly what is required and review everything for you.</p></div>
      <div class="step reveal"><h3>We file &amp; follow up</h3><p>Your work is completed on time and we keep you informed at every step.</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap"><div class="promo reveal">
    <div><span class="kicker">Free resource</span><h2>Never miss a due date again</h2>
    <p>Our compliance calendar lists the key GST, TDS, advance tax and income tax due dates in one place – bookmark it, print it, share it with your team.</p>
    <div class="btn-row"><a class="btn btn-gold" href="{p}compliance-calendar.html">View the calendar</a><button class="btn btn-white" type="button" data-callback="">Ask us a question</button></div></div>
    <div class="cal-card" aria-hidden="true"><div class="cal-top">Key due dates</div>{cal_rows}</div>
  </div></div>
</section>

<section class="sec alt">
  <div class="wrap">
    <div class="sec-head reveal"><span class="kicker">Resources</span><h2>Blog</h2><p>Plain-language guides on tax, GST and running a business.</p></div>
    <div class="grid-4">{posts}</div>
    <div style="text-align:center;margin-top:34px"><a class="btn btn-outline" href="{p}blog/index.html">View all articles</a></div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head reveal"><span class="kicker">Visit us</span><h2>Our offices</h2></div>
    {office_cards()}
  </div>
</section>

<section class="sec alt">
  <div class="wrap">
    <div class="sec-head reveal"><span class="kicker">FAQs</span><h2>Frequently asked questions</h2></div>
    {faq_block(FAQ_GENERAL[:4])}
  </div>
</section>

<section class="sec" id="contact">
  <div class="wrap split">
    <div class="reveal"><span class="kicker">Begin your journey</span><h2>Need help with tax or compliance? Let's connect.</h2>
    <p class="meta">Send us a short message and our team will get back to you. Prefer to talk? Call us directly.</p>
    <ul class="ticks"><li><b>Shailendra S. Bhostekar</b> – <a href="tel:+919322894750">+91 93228 94750</a> · <a href="tel:+919860767555">+91 98607 67555</a></li>
    <li><b>Office</b> – <a href="tel:+912513504100">0251-3504100</a> · <a href="tel:+912512692555">0251-2692555</a></li>
    <li><b>Email</b> – <a href="mailto:sairajfinancial@gmail.com">sairajfinancial@gmail.com</a></li></ul></div>
    {enquiry_form()}
  </div>
</section>'''


# ------------------------------------------------------------------ SERVICE page
def service_page(s):
    def body(p):
        chal = "".join(f'<div class="card problem reveal"><h3>{t}</h3><p>{d}</p></div>' for t, d in s["challenges"])
        offers = "".join(f'<div class="card reveal"><div class="ico">{icon("check")}</div><h3>{t}</h3><p>{d}</p></div>' for t, d in s["offers"])
        others = [r for r in SERVICES if r["slug"] != s["slug"]][:3]
        related = "".join(service_card(p, r) for r in others)
        inds = [i for i in INDUSTRIES if s["slug"] in i["services"]]
        chips = "".join(f'<a class="chip" href="{p}industries/{i["slug"]}.html">{icon(i["icon"])}{i["name"]}</a>' for i in inds)
        plain = s["name"].replace("&amp;", "&")
        return f'''
<section class="page-hero"><div class="wrap">
  <div><div class="crumbs"><a href="{p}index.html">Home</a> / <a href="{p}services/index.html">Services</a> / {s["name"]}</div>
  <h1>{s["title"]}</h1><p class="lead">{s["lead"]}</p>
  <div class="btn-row"><button class="btn btn-navy" type="button" data-callback="{s["name"]}">Schedule an appointment</button><a class="btn btn-outline" href="{p}compliance-calendar.html">View compliance calendar</a></div></div>
  {hero_art("gold", "pie")}
</div></section>

<section class="sec tight alt"><div class="wrap"><div class="sec-head reveal" style="margin-bottom:24px"><h2 style="font-size:22px">Who we help</h2></div><div class="strip">{chips}</div></div></section>

<section class="sec"><div class="wrap split">
  <div class="reveal"><span class="kicker">Overview</span><h2>What is {s["name"]}?</h2><p>{s["what"]}</p></div>
  <div class="photo-frame reveal from-right">{img(s["slug"], "", 900)}<div class="float-badge"><b>ISO</b><span>9001:2015<br>certified</span></div></div>
</div></section>
<section class="sec tight"><div class="wrap">{stats()}</div></section>

<section class="sec alt"><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">Challenges</span><h2>Common challenges we solve for our clients</h2></div>
  <div class="grid-2">{chal}</div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">Services</span><h2>Our core {s["name"]} services</h2></div>
  <div class="grid-3">{offers}</div>
  <div style="margin-top:50px">{cta_band(p, "Need help with " + s["name"] + "? Let's connect with a quick call.", "Our team will understand your requirement and tell you the next steps.", s["name"])}</div>
</div></section>

<section class="sec alt"><div class="wrap split">
  <div class="reveal"><span class="kicker">Why Sairaj</span><h2>Why choose Sairaj for {s["name"]}</h2>
  <ul class="ticks"><li><b>One team for everything</b> – tax, GST, accounts and compliance stay consistent with each other.</li>
  <li><b>Quality you can count on</b> – an ISO/IEC 9001:2015 QMS certified company.</li>
  <li><b>Always reachable</b> – 30 telephone lines and two offices close to you.</li>
  <li><b>Specialists when needed</b> – a network of 8 associate firms for audits and specialised work.</li></ul></div>
  <div class="reveal">{enquiry_form("Begin your journey", "Tell us about your requirement.", plain)}</div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">Related</span><h2>Related services</h2></div>
  <div class="grid-3">{related}</div>
</div></section>

<section class="sec alt"><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">FAQs</span><h2>Frequently asked questions</h2></div>
  {faq_block(s["faqs"])}
</div></section>'''
    title = "%s | Sairaj Accounting Solutions" % s["name"].replace("&amp;", "&")
    page("services/%s.html" % s["slug"], title.replace("&", "&amp;"), s["lead"], body, "services", faq_schema(s["faqs"]), hero=s["slug"])


def services_index(p):
    groups = ""
    for g in SERVICE_GROUPS:
        cards = "".join(service_card(p, s) for s in SERVICES if s["group"] == g)
        groups += f'<div style="margin-bottom:50px"><h2 class="reveal" style="color:var(--navy);font-size:24px">{g}</h2><div class="grid-3">{cards}</div></div>'
    return f'''
<section class="page-hero"><div class="wrap">
  <div><div class="crumbs"><a href="{p}index.html">Home</a> / Services</div><h1>Our services</h1>
  <p class="lead">Income tax, GST, accounts, RERA, business registration and bank finance – everything a business, professional or family needs, under one roof.</p>
  <div class="btn-row"><button class="btn btn-navy" type="button" data-callback="">Book an appointment</button><a class="btn btn-outline" href="{p}contact.html">Contact Us</a></div></div>
  {hero_art("navy", "chart")}
</div></section>
<section class="sec"><div class="wrap">{groups}{cta_band(p)}</div></section>'''


# ------------------------------------------------------------------ INDUSTRY pages
def industry_page(ind):
    def body(p):
        needs = "".join("<li>%s</li>" % n for n in ind["needs"])
        cards = "".join(service_card(p, SVC[s]) for s in ind["services"])
        others = "".join(f'<a class="chip" href="{p}industries/{i["slug"]}.html">{icon(i["icon"])}{i["name"]}</a>' for i in INDUSTRIES if i["slug"] != ind["slug"])
        return f'''
<section class="page-hero"><div class="wrap">
  <div><div class="crumbs"><a href="{p}index.html">Home</a> / <a href="{p}industries/index.html">Industries</a> / {ind["name"]}</div>
  <h1>Accounting &amp; compliance for {ind["name"]}</h1><p class="lead">{ind["lead"]}</p>
  <div class="btn-row"><button class="btn btn-navy" type="button" data-callback="">Book an appointment</button><a class="btn btn-outline" href="{p}contact.html">Contact Us</a></div></div>
  {hero_art("gold", "chart")}
</div></section>
<section class="sec"><div class="wrap split">
  <div class="reveal"><span class="kicker">What you need</span><h2>How we support {ind["name"]}</h2><ul class="ticks">{needs}</ul></div>
  <div class="reveal">{enquiry_form("Talk to our team", "We will understand your business and suggest what you need.")}</div>
</div></section>
<section class="sec alt"><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">Services</span><h2>Services for {ind["name"]}</h2></div>
  <div class="grid-4">{cards}</div><div style="margin-top:50px">{cta_band(p)}</div>
</div></section>
<section class="sec tight"><div class="wrap"><div class="sec-head reveal" style="margin-bottom:24px"><h2 style="font-size:22px">Other industries we serve</h2></div><div class="strip">{others}</div></div></section>'''
    page("industries/%s.html" % ind["slug"], "%s | Sairaj Accounting Solutions" % ind["name"],
         ind["lead"], body, "industries", hero=ind["slug"])


def industries_index(p):
    cards = "".join(f'''<a class="card reveal" href="{p}industries/{i["slug"]}.html"><div class="ico">{icon(i["icon"])}</div>
<h3>{i["name"]}</h3><p>{i["lead"]}</p><span class="more">Learn more &rarr;</span></a>''' for i in INDUSTRIES)
    return f'''
<section class="page-hero simple"><div class="wrap"><div><div class="crumbs"><a href="{p}index.html">Home</a> / Industries</div>
<h1>Industries we serve</h1><p class="lead">Every business has its own compliance pattern. We understand the ones that matter to you.</p></div></div></section>
<section class="sec"><div class="wrap">{industry_tiles(p, INDUSTRIES)}<div style="margin-top:50px">{cta_band(p)}</div></div></section>'''


# ------------------------------------------------------------------ ABOUT etc.
def about(p):
    return f'''
<section class="page-hero"><div class="wrap">
  <div><div class="crumbs"><a href="{p}index.html">Home</a> / Why Sairaj</div><h1>Why Sairaj</h1>
  <p class="lead">Sairaj Accounting Solutions Pvt. Ltd. is an ISO/IEC 9001:2015 QMS certified company helping individuals and businesses in Badlapur, Neral and nearby areas stay compliant and financially organised.</p>
  <div class="btn-row"><button class="btn btn-navy" type="button" data-callback="">Book an appointment</button><a class="btn btn-outline" href="{p}associates.html">Our associates</a></div></div>
  {hero_art("navy", "pie")}
</div></section>
<section class="sec"><div class="wrap">{stats()}</div></section>
<section class="sec alt"><div class="wrap split">
  <div class="reveal from-left"><span class="kicker">Who we are</span><h2>A local team with the <em>reach of a network</em></h2>
  <p>From our registered office in Badlapur (E) and our branch in Neral (W), we handle income tax, GST, accounts writing and auditing, RERA, business registration and bank finance for salaried families, professionals, shops, traders, manufacturers and builders.</p>
  <p>We work together with a network of eight associate firms, so every requirement – from a simple return to an audit or a project report – is handled by the right specialist.</p></div>
  <div class="reveal"><ul class="ticks">
    <li><b>Certified quality</b> – our processes follow an ISO/IEC 9001:2015 quality management system.</li>
    <li><b>Easy to reach</b> – 30 telephone lines and two offices, so you always get through.</li>
    <li><b>Everything under one roof</b> – tax, GST, accounts and compliance that stay consistent.</li>
    <li><b>On-time, every time</b> – a calendar-driven process so due dates are never missed.</li>
    <li><b>Plain language</b> – we explain what is needed and why, without jargon.</li></ul></div>
</div></section>
<section class="sec"><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">Our values</span><h2>How we work with you</h2></div>
  <div class="grid-3">
    <div class="card reveal"><div class="ico">{icon("shield")}</div><h3>Integrity</h3><p>Correct filings, honest advice and complete confidentiality of your information.</p></div>
    <div class="card reveal"><div class="ico">{icon("clock")}</div><h3>Timeliness</h3><p>We track every due date so your work is completed before the deadline, not on it.</p></div>
    <div class="card reveal"><div class="ico">{icon("people")}</div><h3>Relationships</h3><p>Many of our clients stay with us for years – their family, business and next venture too.</p></div>
  </div><div style="margin-top:50px">{cta_band(p)}</div>
</div></section>'''


def associates(p):
    cards = "".join(f'<div class="assoc reveal"><span class="mono">{a.replace("&amp;", "&")[0]}</span><b>{a}</b></div>' for a in ASSOCIATES)
    return f'''
<section class="page-hero simple"><div class="wrap"><div><div class="crumbs"><a href="{p}index.html">Home</a> / Our Associates</div>
<h1>Our business associates</h1><p class="lead">A group of firms working together so every requirement can be handled by the right specialist.</p></div></div></section>
<section class="sec"><div class="wrap"><div class="grid-2">{cards}</div><div style="margin-top:50px">{cta_band(p)}</div></div></section>'''


def careers(p):
    return f'''
<section class="page-hero"><div class="wrap">
  <div><div class="crumbs"><a href="{p}index.html">Home</a> / Careers</div><h1>Build your career with Sairaj</h1>
  <p class="lead">We are always happy to hear from accountants, tax assistants, article trainees and freshers in commerce who want hands-on experience across income tax, GST, accounts and compliance.</p></div>
  {hero_art("gold", "chart")}
</div></section>
<section class="sec"><div class="wrap">
  <div class="sec-head reveal"><span class="kicker">Why join us</span><h2>What you will learn</h2></div>
  <div class="grid-3">
    <div class="card reveal"><div class="ico">{icon("books")}</div><h3>Real client work</h3><p>Bookkeeping, finalisation, GST returns and income tax returns for a wide range of clients.</p></div>
    <div class="card reveal"><div class="ico">{icon("people")}</div><h3>Guidance</h3><p>Work alongside experienced professionals and our associate firms.</p></div>
    <div class="card reveal"><div class="ico">{icon("pin")}</div><h3>Close to home</h3><p>Offices in Badlapur (E) and Neral (W).</p></div>
  </div>
</div></section>
<section class="sec alt"><div class="wrap split">
  <div class="reveal"><span class="kicker">Apply</span><h2>Send us your details</h2><p class="meta">Fill in the form – it opens WhatsApp or your email app with the message ready. Please also email your CV to <a href="mailto:{SITE['email']}?subject=Job%20application">{SITE['email']}</a>.</p>
  <ul class="ticks"><li>Accounts assistant / accountant</li><li>GST &amp; income tax executive</li><li>Office administration</li><li>Interns and freshers (B.Com / M.Com)</li></ul></div>
  <form class="form-card reveal" data-enquiry novalidate><h3>Job application</h3>
    <div class="field-row"><div class="field"><label for="c-name">Full name *</label><input id="c-name" name="name" required></div>
    <div class="field"><label for="c-ph">Phone *</label><input id="c-ph" name="phone" type="tel" required></div></div>
    <div class="field-row"><div class="field"><label for="c-em">Email</label><input id="c-em" name="email" type="email"></div>
    <div class="field"><label for="c-city">City</label><input id="c-city" name="city"></div></div>
    <div class="field"><label for="c-role">Position</label><select id="c-role" name="service"><option>Accounts assistant / accountant</option><option>GST &amp; income tax executive</option><option>Office administration</option><option>Intern / fresher</option></select></div>
    <div class="field"><label for="c-msg">Qualification &amp; experience</label><textarea id="c-msg" name="message" rows="3"></textarea></div>
    <p class="form-err" role="alert">Please enter your name and a valid phone number.</p>
    <div class="btn-row"><button class="btn btn-navy" type="submit" value="whatsapp">Send on WhatsApp</button><button class="btn btn-outline" type="submit" value="email">Send by email</button></div></form>
</div></section>'''


def contact(p):
    return f'''
<section class="page-hero simple"><div class="wrap"><div><div class="crumbs"><a href="{p}index.html">Home</a> / Contact Us</div>
<h1>Contact us</h1><p class="lead">Call, WhatsApp, email or visit one of our offices. We are happy to help.</p></div></div></section>
<section class="sec"><div class="wrap split" style="align-items:start">
  <div class="contact-box reveal"><h2>Get in touch</h2>
    <div class="line">{icon("user")}<div><b>Shailendra S. Bhostekar</b><br><a href="tel:+919322894750">+91 93228 94750</a> · <a href="tel:+919860767555">+91 98607 67555</a> · <a href="tel:+919673767555">+91 96737 67555</a></div></div>
    <div class="line">{icon("phone")}<div><b>Office telephone</b><br><a href="tel:+912513504100">0251-3504100</a> – 129 (30 lines)<br>0251-2692555 / 2655 / 8555 / 7556</div></div>
    <div class="line">{icon("mail")}<div><b>Email</b><br><a href="mailto:sairajfinancial@gmail.com">sairajfinancial@gmail.com</a><br><a href="mailto:sairajofficeneral@gmail.com">sairajofficeneral@gmail.com</a> (Neral)</div></div>
    <div class="line">{icon("chat")}<div><b>WhatsApp</b><br><a href="https://wa.me/{SITE['whatsapp']}" target="_blank" rel="noopener">Chat with us on WhatsApp</a></div></div>
  </div>
  <div class="reveal">{enquiry_form()}</div>
</div></section>
<section class="sec alt"><div class="wrap"><div class="sec-head reveal"><span class="kicker">Visit us</span><h2>Our offices</h2></div>{office_cards()}</div></section>'''


def faq_page(p):
    items = FAQ_GENERAL + [(q, a) for s in SERVICES for q, a in s["faqs"][:2]]
    return f'''
<section class="page-hero simple"><div class="wrap"><div><div class="crumbs"><a href="{p}index.html">Home</a> / FAQs</div>
<h1>Frequently asked questions</h1><p class="lead">Quick answers to the questions we hear most often. Can't find yours? <a href="{p}contact.html">Ask us</a>.</p></div></div></section>
<section class="sec"><div class="wrap">{faq_block(items)}<div style="margin-top:50px">{cta_band(p)}</div></div></section>'''


def calendar_page(p):
    months = "".join('<div class="month reveal"><h3>%s</h3><ul>%s</ul></div>' % (
        h, "".join("<li><b>%s</b><span>%s</span></li>" % r for r in rows)) for h, rows in CALENDAR)
    return f'''
<section class="page-hero simple"><div class="wrap"><div><div class="crumbs"><a href="{p}index.html">Home</a> / Compliance Calendar</div>
<h1>Compliance calendar</h1><p class="lead">The key GST, TDS, advance tax and income tax due dates for individuals and businesses – in one place.</p>
<div class="btn-row"><button class="btn btn-navy" type="button" onclick="window.print()">Print this calendar</button><button class="btn btn-outline" type="button" data-callback="">Ask about a due date</button></div></div></div></section>
<section class="sec"><div class="wrap">
  <div class="grid-2">{months}</div>
  <p class="note" style="margin-top:30px">These are the usual statutory due dates. The government sometimes extends them, and some dates depend on your state, turnover or scheme. Please confirm the current date with us before relying on it.</p>
  <div style="margin-top:40px">{cta_band(p, "Want us to track your due dates?", "We file on time so you never pay a late fee.")}</div>
</div></section>'''


def blog_index(p):
    posts = "".join(post_card(p, x) for x in POSTS)
    return f'''
<section class="page-hero simple"><div class="wrap"><div><div class="crumbs"><a href="{p}index.html">Home</a> / Blog</div>
<h1>Blog</h1><p class="lead">Plain-language guides on tax, GST, registration and bank finance.</p></div></div></section>
<section class="sec"><div class="wrap"><div class="grid-3">{posts}</div></div></section>'''


def blog_post(post):
    def body(p):
        more = "".join(post_card(p, x) for x in POSTS if x["slug"] != post["slug"])
        return f'''
<section class="page-hero simple"><div class="wrap"><div><div class="crumbs"><a href="{p}index.html">Home</a> / <a href="{p}blog/index.html">Blog</a> / {post["tag"]}</div>
<h1 style="max-width:860px;margin:0 auto 12px">{post["title"]}</h1><p class="meta">{post["tag"]} · Sairaj Accounting Solutions</p></div></div></section>
<section class="sec"><div class="wrap"><figure class="article-img reveal">{img(post["slug"], "", 1200, eager=True)}</figure><article class="article">{post["body"]}</article>
<div style="max-width:780px;margin:40px auto 0">{cta_band(p)}</div></div></section>
<section class="sec alt"><div class="wrap"><div class="sec-head reveal"><h2>More articles</h2></div><div class="grid-3">{more}</div></div></section>'''
    page("blog/%s.html" % post["slug"], "%s | Sairaj Blog" % post["title"], post["summary"], body, "resources", hero=post["slug"])


def not_found(p):
    return f'''<section class="page-hero simple" style="padding:100px 0"><div class="wrap"><div>
<h1>Page not found</h1><p class="lead">Sorry, we couldn't find that page. It may have moved.</p>
<div class="btn-row"><a class="btn btn-navy" href="/">Go to home page</a><a class="btn btn-outline" href="/contact.html">Contact Us</a></div></div></div></section>'''


# ------------------------------------------------------------------ build all
def main():
    page("index.html", "Sairaj Accounting Solutions | Income Tax, GST, Accounts &amp; RERA – Badlapur &amp; Neral",
         "ISO/IEC 9001:2015 certified accounting firm in Badlapur and Neral for income tax, GST, accounts and audit, RERA, company/LLP registration and project reports for bank finance.",
         home, "", ORG_SCHEMA + faq_schema(FAQ_GENERAL[:4]))
    page("services/index.html", "Our Services | Sairaj Accounting Solutions",
         "Income tax, GST, accounts writing and auditing, RERA, company and LLP registration, and project reports for bank finance.", services_index, "services", hero="services")
    for s in SERVICES:
        service_page(s)
    page("industries/index.html", "Industries We Serve | Sairaj Accounting Solutions",
         "Accounting, tax and compliance for real estate, traders, manufacturers, professionals, startups and retail.", industries_index, "industries", hero="industries")
    for i in INDUSTRIES:
        industry_page(i)
    page("about.html", "Why Sairaj | Sairaj Accounting Solutions",
         "ISO/IEC 9001:2015 certified accounting firm with offices in Badlapur (E) and Neral (W).", about, "about", hero="about")
    page("associates.html", "Our Associates | Sairaj Accounting Solutions",
         "The network of associate firms working with Sairaj Accounting Solutions.", associates, "about", hero="associates")
    page("careers.html", "Careers | Sairaj Accounting Solutions",
         "Career opportunities in accounts, GST and income tax at Sairaj Accounting Solutions, Badlapur and Neral.", careers, "careers", hero="careers")
    page("contact.html", "Contact Us | Sairaj Accounting Solutions",
         "Contact Sairaj Accounting Solutions – offices in Badlapur (E) and Neral (W). Call 0251-3504100.", contact, "", ORG_SCHEMA, hero="contact")
    page("faq.html", "FAQs | Sairaj Accounting Solutions",
         "Answers to common questions about our income tax, GST, accounting, RERA and registration services.", faq_page, "resources",
         faq_schema(FAQ_GENERAL), hero="faq")
    page("compliance-calendar.html", "Compliance Calendar – GST, TDS &amp; Income Tax Due Dates | Sairaj",
         "Key GST, TDS, advance tax and income tax due dates for individuals and businesses.", calendar_page, "resources", hero="calendar")
    page("blog/index.html", "Blog | Sairaj Accounting Solutions",
         "Guides on income tax, GST, business registration and bank finance.", blog_index, "resources", hero="blog")
    for post in POSTS:
        blog_post(post)

    # 404 uses root-absolute links because GitHub Pages serves it at any path.
    page("404.html", "Page not found | Sairaj Accounting Solutions", "Page not found.", not_found)
    fix = os.path.join(ROOT, "404.html")
    with open(fix, encoding="utf-8") as f:
        html = f.read()
    html = html.replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/')
    import re
    html = re.sub(r'href="(?!/|https?:|mailto:|tel:|#)([^"]+)"', r'href="/\1"', html)
    with open(fix, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)

    # sitemap & robots
    urls = [SITE["domain"] + "/" + (u[:-10] if u.endswith("index.html") else u) for u in PAGES if u != "404.html"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join("  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (u, date.today().isoformat()) for u in urls)
    sm += "</urlset>\n"
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write(sm)
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE["domain"])
    print("Built %d pages." % len(PAGES))


if __name__ == "__main__":
    main()
