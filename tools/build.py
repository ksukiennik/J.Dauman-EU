#!/usr/bin/env python3
"""Static site generator for dauman.co (J. Dauman & Co).

Usage:  python3 tools/build.py
Writes every page as <path>/index.html in the repository root, plus sitemap.xml,
robots.txt, _redirects and redirects.csv. Edit content in tools/content_*.py and rebuild.
"""
import html
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(__file__))
from content_services import SERVICE_GROUPS, SERVICES  # noqa: E402
from content_sectors import SECTOR_GROUPS, SECTORS, LOCATIONS  # noqa: E402
from content_blog import CATEGORIES, OLD_CATEGORY_REDIRECTS, POSTS, MENU_POSTS, HOME_POSTS  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = "https://dauman.co"
PHONE = "020 8992 6071"
PHONE_TEL = "+442089926071"
ADDRESS = ["9 Station Parade", "Uxbridge Road", "Ealing Common", "London W5 3LD"]
MAPS = "https://www.google.com/maps/search/?api=1&query=9+Station+Parade+Uxbridge+Road+Ealing+London+W5+3LD"
GROUP_URL = "https://jdaumangroup.com"  # audit item 10: one group address everywhere
SCHEDULE = "/schedule-a-meeting/"
# Staging on *.vercel.app: tell search engines not to index, so the copy does not compete with the
# current dauman.co. Set to False when the site moves to the dauman.co domain.
STAGING = True

# directories this script owns (wiped and regenerated on each build)
GENERATED_DIRS = ["about", "team", "services", "sectors", "locations", "blog", "contact",
                  "schedule-a-meeting", "thank-you", "privacy-policy", "cookie-policy", "complaints", "category"]

e = html.escape
SVC = {s["slug"]: s for s in SERVICES}
SEC = {s["slug"]: s for s in SECTORS}
POST = {p[0]: dict(slug=p[0], title=p[1], cat=p[2], date=p[3], summary=p[4], merge=p[5]) for p in POSTS}
CAT = dict(CATEGORIES)
LIVE_POSTS = [p for p in POST.values() if not p["merge"]]

pages = []      # (path, sitemap?)
redirects = []  # (from, to)


def svc_url(s):
    return s.get("external_path") or f"/services/{s['slug']}/"


def months(d):
    y, m = d.split("-")
    return ["January", "February", "March", "April", "May", "June", "July", "August", "September",
            "October", "November", "December"][int(m) - 1] + " " + y


# ------------------------------------------------------------------ layout
def mega(key, cols, all_link, all_text):
    col_html = "".join(
        f'<div><h4>{e(h)}</h4><ul>' + "".join(f'<li><a href="{u}">{e(t)}</a></li>' for t, u in links) + "</ul></div>"
        for h, links in cols)
    posts = "".join(f'<li><a href="/{s}/">{e(POST[s]["title"])}</a></li>' for s in MENU_POSTS[key])
    return (f'<div class="mega" id="mega-{key}"><div><div class="mega-cols">{col_html}</div>'
            f'<a class="all" href="{all_link}">{all_text} →</a></div>'
            f'<div class="mega-posts"><h4>From the blog</h4><ul>{posts}</ul></div></div>')


def header(current):
    svc_cols = [(name, [(s["name"], svc_url(s)) for s in SERVICES if s["group"] == g]) for g, name, _ in SERVICE_GROUPS]
    sec_cols = [(name, [(s["menu"], f"/sectors/{s['slug']}/") for s in SECTORS if s["group"] == g]) for g, name, _ in SECTOR_GROUPS]
    loc_cols = [("West London", [(l["name"], f"/locations/{l['slug']}/") for l in LOCATIONS] + [("See all locations", "/locations/")])]

    def item(label, href, key):
        cur = ' aria-current="page"' if current == key else ""
        return f'<li><a href="{href}"{cur}>{label}</a></li>'

    def drop(label, key, m):
        cur = ' style="color:var(--sky)"' if current == key else ""
        return (f'<li class="has-mega"><button class="mtoggle" aria-expanded="false" aria-controls="mega-{key}"{cur}>{label}</button>{m}</li>')

    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap hbar">
    <a class="brand" href="/" aria-label="J. Dauman &amp; Co home"><img src="/assets/img/logo.png" alt="J. Dauman &amp; Co Ltd" width="93" height="40"></a>
    <button class="burger" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav class="nav" id="nav" aria-label="Main">
      <ul>
        {item("About", "/about/", "about")}
        {drop("Services", "services", mega("services", svc_cols, "/services/", "All services"))}
        {drop("Sectors", "sectors", mega("sectors", sec_cols, "/sectors/", "All sectors"))}
        {drop("Locations", "locations", mega("locations", loc_cols, "/locations/", "All locations"))}
        {item("Contact", "/contact/", "contact")}
        {item("Blog", "/blog/", "blog")}
      </ul>
      <a class="hphone" href="tel:{PHONE_TEL}">{PHONE}</a>
      <a class="btn btn-light hcta" href="{SCHEDULE}">Schedule a meeting</a>
    </nav>
  </div>
</header>'''


def footer():
    locs = "".join(f'<li><a href="/locations/{l["slug"]}/">{l["name"]}</a></li>' for l in LOCATIONS)
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="fgrid">
      <div>
        <img src="/assets/img/logo.png" alt="J. Dauman &amp; Co Ltd" width="93" height="40" loading="lazy">
        <p>Chartered Certified Accountants in West London since 1948. Part of the J. Dauman Group.</p>
      </div>
      <div><h4>Information</h4><ul>
        <li><a href="/about/">About</a></li><li><a href="/team/">Our team</a></li><li><a href="/services/">Services</a></li>
        <li><a href="/sectors/">Sectors</a></li><li><a href="/blog/">Blog</a></li><li><a href="/contact/">Contact</a></li>
        <li><a href="{GROUP_URL}" rel="noopener">J. Dauman Group</a></li></ul></div>
      <div><h4>Locations</h4><ul>{locs}<li><a href="/locations/">See all locations</a></li></ul></div>
      <div><h4>Contact</h4><ul>
        <li><a href="tel:{PHONE_TEL}">{PHONE}</a></li><li><a href="/contact/">Contact us</a></li><li><a href="{SCHEDULE}">Schedule a meeting</a></li></ul>
        <address style="margin-top:12px"><a href="{MAPS}" rel="noopener">{"<br>".join(ADDRESS)}</a></address></div>
      <div><h4>Legal</h4><ul>
        <li><a href="/privacy-policy/">Privacy Policy</a></li><li><a href="/cookie-policy/">Cookie Policy</a></li><li><a href="/complaints/">Complaints</a></li></ul></div>
    </div>
    <div class="fbottom"><span>© 2026 J. Dauman &amp; Co Ltd. All rights reserved.</span><span>ACCA Chartered Certified Accountants</span></div>
  </div>
</footer>
<script src="/assets/js/site.js" defer></script>'''


ORG_LD = {
    "@context": "https://schema.org", "@type": "AccountingService", "name": "J. Dauman & Co",
    "url": SITE + "/", "telephone": "+44 20 8992 6071", "foundingDate": "1948",
    "logo": SITE + "/assets/img/logo.png",
    "address": {"@type": "PostalAddress", "streetAddress": "9 Station Parade, Uxbridge Road",
                "addressLocality": "London", "postalCode": "W5 3LD", "addressCountry": "GB"},
    "areaServed": ["Ealing", "Chiswick", "Hammersmith", "Fulham", "Kensington", "Paddington", "London"],
    "parentOrganization": {"@type": "Organization", "name": "J. Dauman Group", "url": GROUP_URL},
}


def page(path, title, desc, body, current=None, noindex=False, crumbs=None, ld=None, sitemap=True, full_title=False):
    t = title if full_title else f"{title} | J. Dauman & Co"
    lds = [ORG_LD] if path == "/" else []
    if crumbs:
        lds.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(crumbs)]})
    if ld:
        lds.append(ld)
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in lds)
    robots = '<meta name="robots" content="noindex, follow">\n' if noindex else ""
    doc = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t)}</title>
<meta name="description" content="{e(desc)}">
{robots}<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="J. Dauman &amp; Co">
<meta property="og:title" content="{e(t)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta name="theme-color" content="#16232A">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/neuzeit-grotesk-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/neuzeit-grotesk-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css">
{ld_html}</head>
<body>
{header(current)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
'''
    write(path, doc)
    pages.append((path, sitemap and not noindex))


def write(path, doc):
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/404" else os.path.join(ROOT, "404.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)


def redirect(old, new):
    """301 via host config (_redirects) + meta-refresh fallback page for hosts without redirect support."""
    redirects.append((old, new))
    write(old, f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="UTF-8"><title>Moved</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{new}">
<meta http-equiv="refresh" content="0; url={new}"></head>
<body><p>This page has moved to <a href="{new}">{SITE}{new}</a>.</p></body></html>
''')


# ------------------------------------------------------------------ components
SKYLINE = '''<svg class="skyline" viewBox="0 0 600 400" preserveAspectRatio="xMaxYMax meet" aria-hidden="true"><g fill="currentColor">
<rect x="20" y="250" width="60" height="150"/><rect x="95" y="200" width="45" height="200"/><polygon points="300,20 304,120 296,120"/>
<rect x="292" y="120" width="16" height="30"/><rect x="280" y="150" width="40" height="40"/><rect x="268" y="190" width="64" height="40"/>
<rect x="250" y="230" width="100" height="40"/><rect x="225" y="270" width="150" height="130"/><rect x="180" y="300" width="45" height="100"/>
<rect x="375" y="300" width="45" height="100"/><polygon points="450,110 500,95 500,400 450,400"/><rect x="515" y="170" width="50" height="230"/></g></svg>'''


def hero(label, h1, lead, crumbs=None, ctas=True, big=False, cta_html=None):
    cr = ""
    if crumbs:
        cr = '<nav class="crumbs" aria-label="Breadcrumb"><ol>' + "".join(
            f'<li><a href="{u}">{e(n)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{e(n)}</li>'
            for i, (n, u) in enumerate(crumbs)) + "</ol></nav>"
    c = (f'<div class="cta"><a class="btn btn-light" href="{SCHEDULE}">Schedule a meeting</a>'
         f'<a class="btn btn-ghost" href="tel:{PHONE_TEL}">Call {PHONE}</a></div>') if ctas else ""
    if cta_html:
        c = cta_html
    return f'''<section class="hero{'' if big else ' page-hero'}">{SKYLINE}
  <div class="wrap">{cr}
    <div class="label">{e(label)}</div>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>{c}
  </div>
</section>'''


def faq_section(faqs, title="Questions <em>answered</em>", cls="", extra=""):
    if not faqs:
        return ""
    items = "".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in faqs)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(
            a.replace('<a href="', "").replace("</a>", ""))}} for q, a in faqs]}
    return f'''<section class="{cls}"><div class="wrap narrow">
  <div class="label">FAQ</div><h2>{title}</h2>
  <div class="faq">{items}</div>{extra}
</div></section>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'''


def post_cards(slugs):
    return '<div class="post-list">' + "".join(
        f'''<a class="card post-card" href="/{POST[s]['slug']}/"><div class="meta">{e(CAT[POST[s]['cat']])} · Updated {months(POST[s]['date'])}</div>
<h3>{e(POST[s]['title'])}</h3><p>{e(POST[s]['summary'])}</p><span class="go">Read article →</span></a>''' for s in slugs) + "</div>"


def cta_band(title="Let's talk about <em>your numbers.</em>",
             text="Book a free, no-obligation meeting with one of our accountants, in person in Ealing or by video."):
    return f'''<section class="band"><div class="wrap band-inner">
  <div><h2>{title}</h2><p>{text}</p></div>
  <div class="cta" style="margin-top:0"><a class="btn btn-light" href="{SCHEDULE}">Schedule a meeting</a>
  <a class="btn btn-ghost" href="tel:{PHONE_TEL}">{PHONE}</a></div>
</div></section>'''


def visit_us():
    return f'''<section class="alt"><div class="wrap split">
  <div><div class="label">Visit us in person</div><h2>Our office in <em>Ealing.</em></h2>
  <p class="sub">Meet your accountant face to face. We are opposite Ealing Common station on the District and Piccadilly lines.</p>
  <ul class="contact-list">
    <li><b>Address</b><a href="{MAPS}" rel="noopener">{", ".join(ADDRESS)}</a></li>
    <li><b>Phone</b><a href="tel:{PHONE_TEL}">{PHONE}</a></li>
    <li><b>Meetings</b>By appointment, in person or by video</li>
  </ul></div>
  <div class="quote-block"><p>I have been a client of Dauman and Co for over 25 years and my father was a client for 15 years prior to me. Throughout this period I have been the recipient of an excellent professional and courteous service.</p>
  <cite>Sepehr Arkani · Managing Director, CG&amp;A Ltd</cite></div>
</div></section>'''


def service_groups_html():
    out = []
    for g, name, desc in SERVICE_GROUPS:
        links = "".join(f'<li><a href="{svc_url(s)}">{e(s["name"])}</a></li>' for s in SERVICES if s["group"] == g)
        out.append(f'<div class="svc-group"><div class="tag" style="font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-light);margin-bottom:8px">{len([s for s in SERVICES if s["group"]==g])} services</div><h3>{e(name)}</h3><p>{e(desc)}</p><ul>{links}</ul></div>')
    return '<div class="svc-groups">' + "".join(out) + "</div>"


def sector_groups_html():
    out = []
    for g, name, desc in SECTOR_GROUPS:
        chips = "".join(f'<li><a href="/sectors/{s["slug"]}/">{e(s["name"])}</a></li>' for s in SECTORS if s["group"] == g)
        out.append(f'<div class="wgroup"><h3>{e(name)}</h3><p>{e(desc)}</p><ul class="chips">{chips}</ul></div>')
    return '<div class="wgroups">' + "".join(out) + "</div>"


def aside(title, links, extra=""):
    lis = "".join(f'<li><a href="{u}">{e(t)}</a></li>' for t, u in links)
    return f'''<aside class="aside">
  <div class="card" style="background:var(--brand-dark);border-color:var(--brand-dark)">
    <h3 style="color:#fff">Talk to an accountant</h3>
    <p style="color:var(--steel-200);margin-bottom:16px">Free initial meeting, in person or by video.</p>
    <a class="btn btn-light" href="{SCHEDULE}" style="text-align:center">Schedule a meeting</a>
    <a href="tel:{PHONE_TEL}" style="color:var(--sky);text-decoration:none;font-weight:700;margin-top:14px;text-align:center">{PHONE}</a>
  </div>
  <div class="card"><h3>{e(title)}</h3><ul>{lis}</ul></div>{extra}
</aside>'''


WHY = [
    ("Established 1948", "Over 75 years of looking after West London businesses and families, often across generations."),
    ("ACCA chartered practice", "Regulated by the Association of Chartered Certified Accountants and held to its professional standards."),
    ("A named accountant", "You deal with the same person who knows your business, not a call centre or a rotating team."),
    ("Proactive, not just compliant", "We plan ahead of deadlines and year ends, so you hear about savings before it is too late to act."),
    ("UK and international", "Part of the J. Dauman Group, with our own teams in Warsaw and Kraków for clients trading in the EU."),
    ("Digital or face to face", "Cloud software and online meetings, with an office in Ealing whenever you want to sit down together."),
]

# ------------------------------------------------------------------ pages
HOME_CTA = ('<div class="cta"><a class="btn btn-light" href="#talk">Let\'s talk</a><a class="btn btn-ghost" href="#more">Find out more</a></div>'
            '<div class="stats"><div><b>1948</b><span>Established</span></div><div><b>3,000+</b><span>Clients supported</span></div>'
            '<div><b>ACCA</b><span>Chartered practice</span></div></div>')


def build_home():
    who = sector_groups_html()
    why = "".join(f'<div class="card"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in WHY)
    faqs = [
        ("How much do your services cost?", f'Fees depend on the size and complexity of your business. We agree a fixed monthly fee after an initial meeting, so there are no surprises. <a href="{SCHEDULE}">Schedule a meeting</a> for a quote.'),
        ("Can you take over from my current accountant?", "Yes. We contact your previous accountant for professional clearance and handle the handover, including any outstanding returns. It is straightforward and you do not need to manage it."),
        ("Do I need to come to your office?", "No. Most clients work with us online and by phone. Our Ealing office is available for meetings whenever you prefer to meet in person."),
        ("Do you only work with businesses in West London?", "Our roots are in West London, but we act for clients across the UK and, through the J. Dauman Group, for businesses trading internationally."),
        ("What is the J. Dauman Group?", f'J. Dauman & Co is part of the <a href="{GROUP_URL}" rel="noopener">J. Dauman Group</a>, which provides accounting, finance and cross-border services from London, Warsaw and Kraków.'),
        ("Where are you based?", f'At <a href="{MAPS}" rel="noopener">{", ".join(ADDRESS)}</a>, opposite Ealing Common station.'),
    ]
    body = f'''{hero("Chartered Certified Accountants · West London · Est. 1948",
        "Accountants who know <em>your business.</em>",
        "Accounting, tax and payroll for sole traders, limited companies and landlords across West London, from a family of accountants trusted since 1948.",
        big=True, cta_html=HOME_CTA)}
<div class="trust"><div class="wrap"><ul><li>ACCA Chartered Certified Accountants</li><li>Established 1948</li><li>Office in Ealing, W5</li><li>Part of the J. Dauman Group</li></ul></div></div>

<section id="more"><div class="wrap">
  <div class="label">Who we work with</div>
  <h2>Accounting for <em>every kind of business.</em></h2>
  <p class="sub">From a freelancer filing a first tax return to a company with a payroll of fifty, we tailor the service to how you work.</p>
  {who}
</div></section>

<section class="alt"><div class="wrap">
  <div class="label">Why choose us</div>
  <h2>Experience you can <em>rely on.</em></h2>
  <p class="sub">Three generations of clients have trusted us with their finances. Here is why they stay.</p>
  <div class="grid-3">{why}</div>
</div></section>

<section><div class="wrap split">
  <div><div class="label">Reviews</div><h2>What our clients <em>say.</em></h2>
  <p class="sub">Many of our clients have been with us for decades, and many came to us through a recommendation.</p></div>
  <div class="quote-block"><p>I have been a client of Dauman and Co for over 25 years and my father was a client for 15 years prior to me. Throughout this period I have been the recipient of an excellent professional and courteous service.</p>
  <cite>Sepehr Arkani · Managing Director, CG&amp;A Ltd</cite></div>
</div></section>

<section class="band"><div class="wrap band-inner">
  <div><div class="label" style="color:var(--steel-300)">Switch to us</div><h2>Changing accountant is <em>easier than you think.</em></h2>
  <p>We contact your current accountant, collect your records and take over any outstanding work. You will not miss a deadline in the switch.</p></div>
  <div class="cta" style="margin-top:0"><a class="btn btn-light" href="{SCHEDULE}">Switch to us today</a></div>
</div></section>

<section><div class="wrap">
  <div class="label">Our services</div>
  <h2>Everything your business needs, <em>in one place.</em></h2>
  <p class="sub">Accounting, tax and advisory services that fit together, so nothing falls between the cracks.</p>
  {service_groups_html()}
  <div class="cta"><a class="btn btn-line" href="/services/">All services</a></div>
</div></section>

{faq_section(faqs, "Frequently asked <em>questions.</em>", "alt", f'<div class="cta"><a class="btn btn-dark" href="{SCHEDULE}">Talk with an expert</a><a class="btn btn-line" href="/contact/">Contact us</a></div>')}

<section><div class="wrap">
  <div class="label">Knowledge bank</div>
  <h2>Latest tax <em>news and guides.</em></h2>
  <p class="sub">Practical articles on the changes that affect UK businesses and landlords.</p>
  {post_cards(HOME_POSTS)}
  <div class="cta"><a class="btn btn-line" href="/blog/">Visit the blog</a></div>
</div></section>

<section id="talk" class="mid"><div class="wrap split">
  <div><div class="label">Contact us</div><h2>Let's <em>talk.</em></h2>
  <p class="sub">Tell us a little about your business and we will arrange a free initial meeting, in person or by video.</p>
  <ul class="contact-list">
    <li><b>Phone</b><a href="tel:{PHONE_TEL}">{PHONE}</a></li>
    <li><b>Office</b><a href="{MAPS}" rel="noopener">{", ".join(ADDRESS)}</a></li>
  </ul></div>
  {meeting_form(compact=True)}
</div></section>'''
    page("/", "J. Dauman & Co | Chartered Accountants in West London",
         "Chartered Certified Accountants in Ealing, West London since 1948. Accounting, tax, payroll and VAT for sole traders, limited companies and landlords.",
         body, full_title=True)


def meeting_form(compact=False):
    biz = "".join(f"<option>{x}</option>" for x in ["Sole trader / self-employed", "Limited company", "Contractor", "Landlord", "Startup (not yet trading)", "Other"])
    needs = "".join(f'<label><input type="checkbox" name="Interested in" value="{x}">{x}</label>' for x in
                    ["Accounts & tax return", "Bookkeeping", "Payroll", "VAT", "Company formation", "Switching accountant", "EU expansion"])
    extra = "" if compact else f'''
  <div><label style="margin-bottom:8px">What can we help with?</label><div class="checks">{needs}</div></div>
  <div class="row"><label>Preferred meeting<select name="Meeting"><option>Video call</option><option>At your Ealing office</option><option>Phone call</option></select></label>
  <label>Best time to call<select name="Best time"><option>Any time</option><option>Morning</option><option>Afternoon</option></select></label></div>'''
    return f'''<form class="form" data-lead="{'Meeting request' if not compact else 'Website enquiry'}">
  <div class="row"><label>Name<input name="Name" required autocomplete="name"></label>
  <label>Company (optional)<input name="Company" autocomplete="organization"></label></div>
  <div class="row"><label>Email<input type="email" name="Email" required autocomplete="email"></label>
  <label>Phone<input type="tel" name="Phone" autocomplete="tel"></label></div>
  <label>Your business<select name="Business type">{biz}</select></label>{extra}
  <label>How can we help?<textarea name="Message"></textarea></label>
  <label class="consent"><input type="checkbox" name="consent" required>I agree to J. Dauman &amp; Co contacting me about my enquiry, as described in the <a href="/privacy-policy/">Privacy Policy</a>.</label>
  <button class="btn btn-dark" type="submit">{'Request a meeting' if not compact else 'Send'}</button>
  <p class="note">We reply within one working day.</p>
</form>'''


def build_services():
    crumbs = [("Home", "/"), ("Services", "/services/")]
    menu_posts = MENU_POSTS["services"]
    body = f'''{hero("Our services", "Accounting services <em>in West London</em>",
        "Accounting, tax and business advisory services for sole traders, limited companies and landlords, delivered by ACCA chartered accountants.", crumbs)}
<section><div class="wrap">
  <div class="label">Our diverse service offerings</div>
  <h2>Accounting, tax <em>and advisory.</em></h2>
  <p class="sub">Choose a single service or let us look after everything. Each engagement starts with a free meeting and a fixed fee.</p>
  {service_groups_html()}
</div></section>
<section class="alt"><div class="wrap">
  <div class="label">Knowledge bank</div><h2>Guides for <em>business owners.</em></h2>
  {post_cards(menu_posts)}
  <div class="cta"><a class="btn btn-line" href="/blog/">Visit the blog</a></div>
</div></section>
{cta_band("Let's ignite your <em>financial growth.</em>")}
{visit_us()}'''
    page("/services/", "Accounting Services in West London",
         "Bookkeeping, Self Assessment, payroll, VAT, Corporation Tax, CGT and company formation for West London businesses from J. Dauman & Co.",
         body, "services", crumbs=crumbs)

    for s in SERVICES:
        if s.get("external_path"):
            continue
        group_name = dict((g, n) for g, n, _ in SERVICE_GROUPS)[s["group"]]
        c = crumbs + [(s["name"], f"/services/{s['slug']}/")]
        intro = "".join(f"<p>{e(p)}</p>" for p in s["intro"])
        inc = "".join(f"<li>{e(x)}</li>" for x in s["includes"])
        who = "".join(f"<li>{e(x)}</li>" for x in s["who"])
        related = [(x["name"], svc_url(x)) for x in SERVICES if x["group"] == s["group"] and x["slug"] != s["slug"]]
        sectors = [(x["name"], f"/sectors/{x['slug']}/") for x in SECTORS if s["slug"] in x["services"]]
        sec_box = f'<div class="card"><h3>Sectors</h3><ul>' + "".join(f'<li><a href="{u}">{e(t)}</a></li>' for t, u in sectors) + "</ul></div>" if sectors else ""
        posts = f'''<section class="alt"><div class="wrap"><div class="label">From the blog</div><h2>Further <em>reading.</em></h2>{post_cards(s["posts"])}</div></section>''' if s["posts"] else ""
        body = f'''{hero(group_name, s["h1"], e(s["lead"]), c)}
<section><div class="wrap with-aside">
  <div class="prose">
    {intro}
    <h2>What's included</h2><ul class="ticks">{inc}</ul>
    <h2>Who it's for</h2><ul>{who}</ul>
  </div>
  {aside(f"More {group_name.lower()} services", related, sec_box)}
</div></section>
{faq_section(s["faqs"], cls="mid")}
{posts}
{cta_band()}'''
        ld = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"],
              "provider": {"@type": "AccountingService", "name": "J. Dauman & Co", "url": SITE + "/"},
              "areaServed": "London", "description": s["meta"]}
        page(f"/services/{s['slug']}/", f"{s['name']} | Accountants in West London", s["meta"], body, "services", crumbs=c, ld=ld)


def build_sectors():
    crumbs = [("Home", "/"), ("Sectors", "/sectors/")]
    cards = ""
    for g, name, desc in SECTOR_GROUPS:
        cs = "".join(f'<a class="card" href="/sectors/{s["slug"]}/"><h3>{e(s["name"])}</h3><p>{e(s["lead"])}</p><span class="go">Learn more →</span></a>'
                     for s in SECTORS if s["group"] == g)
        cards += f'<div class="label" style="margin-top:36px">{e(name)}</div><p class="sub">{e(desc)}</p><div class="grid-3">{cs}</div>'
    body = f'''{hero("Sectors", "Accountants who know <em>your industry</em>",
        "Every business type and sector has its own rules, reliefs and deadlines. We bring specialist knowledge to each.", crumbs)}
<section><div class="wrap">{cards}</div></section>
{cta_band()}'''
    page("/sectors/", "Sectors We Serve", "Specialist accountants for contractors, freelancers, limited companies, startups, landlords, doctors and dentists, e-commerce and restaurants.",
         body, "sectors", crumbs=crumbs)
    for s in SECTORS:
        c = crumbs + [(s["name"], f"/sectors/{s['slug']}/")]
        b = "".join(f"<p>{e(p)}</p>" for p in s["body"])
        pts = "".join(f"<li>{e(x)}</li>" for x in s["points"])
        svc_cards = "".join(f'<a class="card" href="{svc_url(SVC[x])}"><h3>{e(SVC[x]["name"])}</h3><p>{e(SVC[x]["lead"])}</p><span class="go">Learn more →</span></a>' for x in s["services"])
        others = [(x["name"], f"/sectors/{x['slug']}/") for x in SECTORS if x["slug"] != s["slug"]]
        body = f'''{hero("Sectors", s["h1"], e(s["lead"]), c)}
<section><div class="wrap with-aside">
  <div class="prose">{b}<h2>How we help</h2><ul class="ticks">{pts}</ul></div>
  {aside("Other sectors", others)}
</div></section>
<section class="alt"><div class="wrap"><div class="label">Relevant services</div><h2>Services for <em>{e(s["name"].lower() if s["group"]=="form" else s["name"])}.</em></h2><div class="grid-3">{svc_cards}</div></div></section>
<section><div class="wrap"><div class="label">From the blog</div><h2>Further <em>reading.</em></h2>{post_cards(s["posts"])}</div></section>
{cta_band()}'''
        page(f"/sectors/{s['slug']}/", f"Accountants for {s['name']} in London" if s["group"] == "form" else f"{s['name']} Accountants in London",
             s["meta"], body, "sectors", crumbs=c)
    # audit item 1: duplicate Ltd page -> 301 to the main one
    redirect("/sectors/accountants-for-limited-companies-in-west-london/", "/sectors/accountants-for-limited-companies/")


def build_locations():
    crumbs = [("Home", "/"), ("Locations", "/locations/")]
    cards = "".join(f'<a class="card" href="/locations/{l["slug"]}/"><div class="tag">West London</div><h3>Accountants in {e(l["name"])}</h3><p>{e(l["lead"])}</p><span class="go">Learn more →</span></a>' for l in LOCATIONS)
    body = f'''{hero("Locations", "Supporting West London businesses <em>with accountancy expertise</em>",
        "From our office at Ealing Common we look after businesses, professionals and landlords across West London.", crumbs)}
<section><div class="wrap"><div class="label">West London areas we support</div><h2>Close to <em>your business.</em></h2>
<p class="sub">Meet us at our Ealing office or work with us online. Either way, you have a named accountant who knows your affairs.</p>
<div class="grid-3">{cards}</div></div></section>
{cta_band("Let's ignite your <em>financial growth.</em>")}
{visit_us()}'''
    page("/locations/", "Accountants in West London", "J. Dauman & Co supports businesses in Ealing, Chiswick, Hammersmith, Fulham, Kensington and Paddington from our Ealing Common office.",
         body, "locations", crumbs=crumbs)
    core = ["self-assessment", "corporation-tax", "bookkeeping", "payroll", "vat", "company-formation"]
    for l in LOCATIONS:
        c = crumbs + [(l["name"], f"/locations/{l['slug']}/")]
        b = "".join(f"<p>{e(p)}</p>" for p in l["body"])
        loc = "".join(f"<li>{e(x)}</li>" for x in l["local"])
        svc_cards = "".join(f'<a class="card" href="{svc_url(SVC[x])}"><h3>{e(SVC[x]["name"])}</h3><span class="go">Learn more →</span></a>' for x in core)
        others = [(f"Accountants in {x['name']}", f"/locations/{x['slug']}/") for x in LOCATIONS if x["slug"] != l["slug"]]
        body = f'''{hero(f"Accountants in {l['name']}", f"Accountants in <em>{e(l['name'])}</em>", e(l["lead"]), c)}
<section><div class="wrap with-aside">
  <div class="prose">{b}<h2>Working with us in {e(l["name"])}</h2><ul class="ticks">{loc}</ul>
  <h2>Who we work with</h2>{sector_groups_html()}</div>
  {aside("Other areas", others)}
</div></section>
<section class="alt"><div class="wrap"><div class="label">Services</div><h2>Our services in <em>{e(l["name"])}.</em></h2><div class="grid-3">{svc_cards}</div></div></section>
{cta_band()}
{visit_us()}'''
        page(f"/locations/{l['slug']}/", f"Accountants in {l['name']}",
             f"Chartered accountants for {l['name']} businesses, landlords and the self-employed. Accounts, tax, payroll and VAT from J. Dauman & Co, Ealing Common.",
             body, "locations", crumbs=c)


def cat_nav(current=None):
    items = [("All articles", "/blog/", current is None)] + [(n, f"/blog/category/{k}/", current == k) for k, n in CATEGORIES]
    return '<ul class="cats">' + "".join(f'<li><a href="{u}"{" aria-current=\"page\"" if cur else ""}>{e(n)}</a></li>' for n, u, cur in items) + "</ul>"


def build_blog():
    crumbs = [("Home", "/"), ("Blog", "/blog/")]
    srt = sorted(LIVE_POSTS, key=lambda p: p["date"], reverse=True)
    body = f'''{hero("Knowledge bank", "Tax news <em>and guides</em>", "Practical articles on tax, VAT, payroll and company law for UK business owners and landlords.", crumbs, ctas=False)}
<section><div class="wrap">{cat_nav()}{post_cards([p["slug"] for p in srt])}</div></section>
{cta_band()}'''
    page("/blog/", "Blog: Tax News and Guides", "Tax, VAT, payroll, Making Tax Digital and company law guides for UK businesses and landlords from J. Dauman & Co.", body, "blog", crumbs=crumbs)
    for k, n in CATEGORIES:
        c = crumbs + [(n, f"/blog/category/{k}/")]
        ps = [p["slug"] for p in srt if p["cat"] == k]
        body = f'''{hero("Knowledge bank", f"{e(n)} <em>articles</em>", f"Our guides on {e(n.lower() if k != 'vat' else 'VAT')}.", c, ctas=False)}
<section><div class="wrap">{cat_nav(k)}{post_cards(ps)}</div></section>
{cta_band()}'''
        page(f"/blog/category/{k}/", f"{n} Articles", f"{n} guides and news for UK businesses from J. Dauman & Co.", body, "blog", crumbs=c)
    for old, new in OLD_CATEGORY_REDIRECTS.items():
        redirect(old, new)

    for p in POST.values():
        if p["merge"]:
            redirect(f"/{p['slug']}/", f"/{p['merge']}/")
            continue
        c = crumbs + [(CAT[p["cat"]], f"/blog/category/{p['cat']}/"), (p["title"], f"/{p['slug']}/")]
        related = [x["slug"] for x in srt if x["cat"] == p["cat"] and x["slug"] != p["slug"]][:3]
        svc_links = [(s["name"], svc_url(s)) for s in SERVICES if p["slug"] in s.get("posts", [])]
        merged = [x for x in POST.values() if x["merge"] == p["slug"]]
        body = f'''<section class="hero page-hero">{SKYLINE}<div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/blog/">Blog</a></li><li><a href="/blog/category/{p["cat"]}/">{e(CAT[p["cat"]])}</a></li></ol></nav>
  <div class="label">{e(CAT[p["cat"]])} · Updated {months(p["date"])}</div>
  <h1 style="font-size:clamp(30px,4.6vw,46px)">{e(p["title"])}</h1>
  <p class="lead">{e(p["summary"])}</p>
</div></section>
<section><div class="wrap with-aside">
  <article class="prose">
    <!-- ARTICLE BODY: migrate from WordPress (dauman.co/{p["slug"]}/), then remove noindex in tools/build.py -->
    <div class="note-box"><b>Article content migration pending.</b> The full text of this article will be moved here from the current site.{(" It will also absorb: " + "; ".join(e(m["title"]) for m in merged) + ".") if merged else ""}</div>
  </article>
  {aside("Related services", svc_links or [("All services", "/services/")])}
</div></section>
{f'<section class="alt"><div class="wrap"><div class="label">Related articles</div><h2>Keep <em>reading.</em></h2>{post_cards(related)}</div></section>' if related else ""}
{cta_band()}'''
        ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "dateModified": p["date"],
              "publisher": {"@type": "Organization", "name": "J. Dauman & Co"}, "mainEntityOfPage": SITE + f"/{p['slug']}/"}
        page(f"/{p['slug']}/", p["title"], p["summary"], body, "blog", crumbs=c, ld=ld, noindex=True)


def build_about_team():
    crumbs = [("Home", "/"), ("About", "/about/")]
    why = "".join(f'<div class="card"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in WHY)
    body = f'''{hero("About us", "A West London practice <em>since 1948</em>",
        "J. Dauman &amp; Co has looked after the finances of West London businesses and families for more than 75 years. Today we combine that experience with modern, digital accounting.", crumbs)}
<section><div class="wrap split">
  <div class="prose">
    <p>J. Dauman &amp; Co was founded in 1948 and has served clients from West London ever since. Many of the businesses we work with today have been with us for decades, and some families for three generations.</p>
    <p>We are an ACCA chartered practice, regulated by the Association of Chartered Certified Accountants. Our work covers the full range of accounting and tax services that small and medium-sized businesses, the self-employed and landlords need, from bookkeeping and payroll to Corporation Tax planning and company formation.</p>
    <p>We are part of the <a href="{GROUP_URL}" rel="noopener">J. Dauman Group</a>, which has operations in London, Warsaw and Kraków. That gives our clients access to cross-border expertise when their business grows beyond the UK, including <a href="/eu-expansion/">structured support for expansion into the EU</a>.</p>
  </div>
  <div class="quote-block"><p>Our role is to give every client a clear, accountable point of contact, someone who knows their affairs and plans ahead with them, not just a set of filed returns.</p><cite>J. Dauman &amp; Co, our approach</cite></div>
</div></section>
<section class="alt"><div class="wrap"><div class="label">Why choose us</div><h2>What makes us <em>different.</em></h2><div class="grid-3">{why}</div>
<div class="cta"><a class="btn btn-line" href="/team/">Meet the team</a></div></div></section>
{cta_band()}
{visit_us()}'''
    page("/about/", "About Us", "J. Dauman & Co: ACCA Chartered Certified Accountants in Ealing, West London since 1948, part of the J. Dauman Group.", body, "about", crumbs=crumbs)

    crumbs = [("Home", "/"), ("Our team", "/team/")]
    body = f'''{hero("Our team", "The people <em>behind your accounts</em>", "Experienced, qualified accountants who know your business and stay with you year after year.", crumbs)}
<section><div class="wrap">
  <div class="label">Leadership</div><h2>Led by <em>chartered accountants.</em></h2>
  <div class="people">
    <div class="person"><div class="ph"><img src="/assets/img/piotr-kubalka.jpg" alt="Piotr Kubalka" width="72" height="72"><div><div class="name">Piotr Kubalka FCCA</div><div class="role">Founder &amp; Managing Director, J. Dauman Group</div></div></div>
      <p>A Fellow of the Association of Chartered Certified Accountants, Piotr leads the J. Dauman Group across London, Warsaw and Kraków, with particular expertise in cross-border structuring and international tax.</p></div>
    <div class="person"><div class="ph"><img src="/assets/img/grazyna-jaworska.jpg" alt="Grażyna Jaworska" width="72" height="72"><div><div class="name">Grażyna Jaworska</div><div class="role">Managing Director, J. Dauman &amp; Co</div></div></div>
      <p>Grażyna runs J. Dauman &amp; Co day to day, overseeing client service, compliance and accounting continuity for our UK clients.</p></div>
  </div>
  <!-- TEAM: add accountants with name, role, qualifications (ACCA, ATT, CTA) and photo (audit item 13) -->
</div></section>
{cta_band()}'''
    page("/team/", "Our Team", "Meet the chartered accountants at J. Dauman & Co in Ealing, West London.", body, "about", crumbs=crumbs)


def build_contact():
    crumbs = [("Home", "/"), ("Contact", "/contact/")]
    body = f'''{hero("Contact", "Get in <em>touch</em>", "Call us, visit our Ealing office or send us a message. We reply within one working day.", crumbs, ctas=False)}
<section><div class="wrap split">
  <div><div class="label">Contact details</div><h2>J. Dauman <em>&amp; Co.</em></h2>
  <ul class="contact-list" style="margin-top:20px">
    <li><b>Phone</b><a href="tel:{PHONE_TEL}">{PHONE}</a></li>
    <li><b>Office</b><a href="{MAPS}" rel="noopener">{"<br>".join(ADDRESS)}</a></li>
    <li><b>Getting here</b>Opposite Ealing Common station (District and Piccadilly lines)</li>
    <li><b>Meetings</b>By appointment. <a href="{SCHEDULE}">Schedule a meeting</a></li>
    <li><b>J. Dauman Group</b><a href="{GROUP_URL}" rel="noopener">jdaumangroup.com</a></li>
  </ul></div>
  {meeting_form(compact=True)}
</div></section>'''
    page("/contact/", "Contact Us", "Contact J. Dauman & Co, chartered accountants at 9 Station Parade, Uxbridge Road, Ealing Common, London W5 3LD. Phone 020 8992 6071.",
         body, "contact", crumbs=crumbs)

    crumbs = [("Home", "/"), ("Schedule a meeting", SCHEDULE)]
    steps = [("Tell us about your business", "Complete the form or call us. It takes two minutes."),
             ("Free initial meeting", "We discuss your situation in person or by video, with no obligation."),
             ("Fixed-fee proposal", "You receive a clear written proposal with a fixed monthly fee."),
             ("We take it from here", "We handle the switch from your current accountant and set up your systems.")]
    st = "".join(f"<div><div><h3>{e(t)}</h3><p>{e(d)}</p></div></div>" for t, d in steps)
    body = f'''{hero("Schedule a meeting", "Book a free <em>initial meeting</em>", "Meet one of our accountants at our Ealing office or by video. No fee, no obligation.", crumbs, ctas=False)}
<section><div class="wrap split">
  <div>{meeting_form()}</div>
  <div><div class="label">What happens next</div><h2>Four simple <em>steps.</em></h2><div class="numbered">{st}</div>
  <p class="sub" style="margin-top:24px">Prefer to talk now? Call <a href="tel:{PHONE_TEL}" style="font-weight:700">{PHONE}</a>.</p></div>
</div></section>'''
    page(SCHEDULE, "Schedule a Meeting", "Book a free initial meeting with a chartered accountant at J. Dauman & Co, in person in Ealing or by video.",
         body, None, crumbs=crumbs)

    body = f'''{hero("Thank you", "Thank you. <em>We'll be in touch.</em>", "We have received your enquiry and will reply within one working day. If it is urgent, call us on {PHONE}.", ctas=False)}
<section><div class="wrap"><div class="label">In the meantime</div><h2>Latest <em>guides.</em></h2>{post_cards(HOME_POSTS[:3])}</div></section>'''
    page("/thank-you/", "Thank You", "Thank you for contacting J. Dauman & Co.", body, None, noindex=True)  # audit item 11


def legal(path, title, label, sections, updated="December 2026"):
    crumbs = [("Home", "/"), (title, path)]
    secs = "".join(f"<h2>{e(h)}</h2>" + "".join(f"<p>{p}</p>" for p in ps) for h, ps in sections)
    body = f'''{hero(label, title, f"Last updated {updated}.", crumbs, ctas=False)}
<section><div class="wrap"><div class="prose">{secs}</div></div></section>'''
    page(path, title, f"{title} for dauman.co, the website of J. Dauman & Co Ltd.", body, None, crumbs=crumbs)


def build_legal():
    contact = f'J. Dauman &amp; Co Ltd, {", ".join(ADDRESS)}. Telephone <a href="tel:{PHONE_TEL}">{PHONE}</a>.'
    legal("/privacy-policy/", "Privacy Policy", "Legal", [
        ("Who we are", [f"This website is operated by J. Dauman &amp; Co Ltd (\"we\", \"us\"), the data controller for personal data collected through it. Contact: {contact}"]),
        ("What we collect", ["When you contact us or request a meeting, we collect the details you provide: your name, email address, telephone number, company name and the content of your message.",
                             "When you become a client, we collect the information needed to provide accounting and tax services and to meet our legal obligations, including anti-money-laundering identity checks."]),
        ("How we use it", ["To respond to your enquiry and arrange meetings (legitimate interests or steps prior to a contract).",
                           "To provide our services (performance of a contract).",
                           "To meet our legal and regulatory obligations, including anti-money-laundering rules and ACCA requirements (legal obligation)."]),
        ("Sharing", ["We share personal data only where necessary: with HMRC, Companies House and other authorities when acting on your behalf; with software and IT providers who process data for us under contract; with other companies in the J. Dauman Group where needed to provide a service you have asked for; and where required by law. We do not sell personal data."]),
        ("How long we keep it", ["Enquiries that do not lead to an engagement are deleted after 12 months. Client records are kept for the periods required by law and our professional body, normally at least six years after the end of the engagement."]),
        ("Your rights", ["You can ask for access to, correction or deletion of your personal data, ask us to restrict or stop processing it, and request a portable copy. To exercise these rights, contact us using the details above.",
                         'If you are unhappy with how we handle your data, you can complain to the Information Commissioner\'s Office at <a href="https://ico.org.uk" rel="noopener">ico.org.uk</a>.']),
        ("Cookies", ['See our <a href="/cookie-policy/">Cookie Policy</a>.']),
    ])
    legal("/cookie-policy/", "Cookie Policy", "Legal", [
        ("About cookies", ["Cookies are small text files stored on your device when you visit a website."]),
        ("Cookies we use", ["This website does not currently set any cookies or use analytics or advertising tracking. Fonts, styles and scripts are served from our own domain.",
                            "If we introduce analytics or other non-essential cookies in future, we will update this policy and ask for your consent before setting them."]),
        ("External links", ["Links to other websites, such as Google Maps or the J. Dauman Group website, are governed by those sites' own cookie policies."]),
        ("Contact", [f"Questions about this policy: {contact}"]),
    ])
    legal("/complaints/", "Complaints", "Legal", [
        ("Our commitment", ["We aim to provide an excellent service to every client. If something has gone wrong, we want to know so that we can put it right."]),
        ("How to complain", [f"Please contact the director responsible for your affairs, or write to the Managing Director at {contact} Tell us what went wrong and what you would like us to do."]),
        ("What happens next", ["We will acknowledge your complaint within 5 working days and aim to give you a full response within 8 weeks. If we need longer, we will explain why and keep you informed."]),
        ("If you are not satisfied", ['We are regulated by the Association of Chartered Certified Accountants (ACCA). If you are not satisfied with our response, you may refer your complaint to the ACCA. Details are available at <a href="https://www.accaglobal.com" rel="noopener">accaglobal.com</a>.']),
    ])


def build_404():
    body = f'''{hero("Page not found", "We couldn't find <em>that page.</em>", "It may have moved during our website update. Try one of these instead.", ctas=False)}
<section><div class="wrap">{service_groups_html()}<div class="cta"><a class="btn btn-dark" href="/">Home</a><a class="btn btn-line" href="/blog/">Blog</a><a class="btn btn-line" href="/contact/">Contact</a></div></div></section>'''
    page("/404", "Page Not Found", "Page not found.", body, noindex=True)


def build_meta():
    urls = [p for p, s in pages if s]
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml += [f"  <url><loc>{SITE}{u}</loc></url>" for u in urls] + ["</urlset>", ""]
    open(os.path.join(ROOT, "sitemap.xml"), "w").write("\n".join(xml))
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    # Netlify / Cloudflare Pages format
    open(os.path.join(ROOT, "_redirects"), "w").write("# Generated by tools/build.py\n" + "".join(f"{a} {b} 301\n" for a, b in redirects))
    # Vercel
    vercel = {"$schema": "https://openapi.vercel.sh/vercel.json", "trailingSlash": True,
              "redirects": [{"source": a, "destination": b, "permanent": True} for a, b in redirects]}
    if STAGING:
        vercel["headers"] = [{"source": "/(.*)", "headers": [{"key": "X-Robots-Tag", "value": "noindex, nofollow"}]}]
    open(os.path.join(ROOT, "vercel.json"), "w").write(json.dumps(vercel, indent=2) + "\n")
    # Full URL map: every old dauman.co URL and where it goes on the new site
    rows = ["old_url,new_url,status"]
    kept = [p for p, _ in pages if p not in ("/404",)]
    rows += [f"{SITE}{p},{SITE}{p},200" for p in kept]
    rows += [f"{SITE}{a},{SITE}{b},301" for a, b in redirects]
    open(os.path.join(ROOT, "redirects.csv"), "w").write("\n".join(rows) + "\n")


def clean():
    for d in GENERATED_DIRS:
        shutil.rmtree(os.path.join(ROOT, d), ignore_errors=True)
    for p in POST.values():
        shutil.rmtree(os.path.join(ROOT, p["slug"]), ignore_errors=True)


if __name__ == "__main__":
    clean()
    build_home()
    build_about_team()
    build_services()
    build_sectors()
    build_locations()
    build_blog()
    build_contact()
    build_legal()
    build_404()
    build_meta()
    print(f"{len(pages)} pages ({sum(1 for _, s in pages if s)} in sitemap), {len(redirects)} redirects")
