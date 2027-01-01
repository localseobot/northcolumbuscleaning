#!/usr/bin/env python3
"""Build the public pages of northcolumbuscleaning.com.

Run from the project root:  python3 scripts/generate-pages.py

Writes:
  services/*.html, services/<service>/<town>.html  (only pages in COMBOS)
  locations/*.html, about.html, contact.html, book-now.html (when Jobber is on),
  blog/*.html (from content/blog/*.html)
  sitemap.xml (index) + sitemap-*.xml, robots.txt, vercel.json redirects
And updates the shared header nav, footer, structured data, and internal
links of the hand-written pages (index, quote, privacy, sms-terms, review).

Copy lives in scripts/site_data.py; article bodies live in content/blog/.
Edit those, not the generated HTML.
"""
import datetime
import html
import json
import re
import subprocess
from pathlib import Path

from site_data import (
    BASE, BUSINESS, COMBOS, EMAIL, FORM_OPTIONS, LOCATION_BY_SLUG, LOCATIONS,
    OLD_LOCATION_SLUGS, OLD_SERVICE_SLUGS, PHONE_DISPLAY, PHONE_E164, PHONE_SCHEMA,
    PRICE_SOURCES, SERVICE_BY_SLUG, SERVICES, TRUST, place_name,
    GA4_ID, GALLERY_PHOTOS, HERO_ALT, IMAGE_ALTS, IMAGE_RENAMES, MERGED_INTO, COMBO_TOWNS, BLOG_UNPUBLISHED, BLOCKED_LINK_DOMAINS,
    JOBBER_ENABLED, JOBBER_EMBED_ID, JOBBER_PUBLIC_FORM_URL, JOBBER_EMBED_FORM_URL,
    JOBBER_EMBED_CSS, JOBBER_EMBED_JS,
)
import hashlib

ROOT = Path(__file__).parent.parent
TODAY = datetime.date.today().isoformat()
BRAND = "North Columbus Cleaning"
BIZ_ID = f"{BASE}/#business"
SITE_ID = f"{BASE}/#website"

# Hand-written pages that share the generated nav, footer, and schema.
STATIC_PAGES = {
    "index.html": "/",
    "quote.html": "/quote",
    "privacy.html": "/privacy",
    "sms-terms.html": "/sms-terms",
}
# Pages whose links and domain get fixed but whose layout is their own.
LINK_FIX_ONLY = ["review.html", "lead-offer.html", "apply.html", "checklist.html"]

# Location groupings for the service-area hub.
REGIONS = [
    ("North: Delaware County and the I-71 corridor",
     ["westerville", "lewis-center", "polaris", "powell", "delaware", "sunbury", "galena", "worthington"]),
    ("Northwest and west", ["dublin", "upper-arlington", "grandview-heights", "hilliard", "plain-city"]),
    ("East and northeast", ["new-albany", "gahanna", "easton", "blacklick", "reynoldsburg", "pataskala", "bexley", "pickerington"]),
    ("Central Columbus neighborhoods", ["clintonville", "german-village", "brewery-district", "merion-village", "schumacher-place"]),
    ("South and southeast", ["grove-city", "urbancrest", "harrisburg", "obetz", "groveport", "lockbourne",
                             "canal-winchester", "lithopolis", "commercial-point", "ashville"]),
]
# Town pages that exist (merged areas redirect to their target).
KEPT = [n for n in LOCATIONS if n["slug"] not in MERGED_INTO]
KEPT_BY_SLUG = {n["slug"]: n for n in KEPT}
REGIONS = [(h, [s for s in slugs if s in KEPT_BY_SLUG]) for h, slugs in REGIONS]

FOOTER_AREAS = ["westerville", "dublin", "powell", "new-albany", "upper-arlington", "worthington",
                "sunbury", "lewis-center", "hilliard", "gahanna", "bexley", "grove-city"]
HOME_AREAS = [n["slug"] for n in KEPT if n["tier"] == 1]

MAIN_PHONE = {"e164": PHONE_E164, "display": PHONE_DISPLAY}


# ============ SMALL HELPERS ============

def url(path):
    return BASE + path


def esc(s):
    """Attribute-safe text that may already contain HTML entities."""
    return html.escape(html.unescape(s), quote=True)


def plain(s):
    """HTML fragment -> plain text for structured data."""
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def fit(text, limit):
    """Trim plain text to a word boundary within limit characters."""
    text = plain(text)
    if len(text) <= limit:
        return text
    cut = text[: limit - 1].rsplit(" ", 1)[0].rstrip(",;:&mdash;-")
    return cut + "…"


def title_with_brand(base):
    t = f"{base} | {BRAND}"
    return t if len(t) <= 60 else base


IMG_SIZES = {}


def img_size(src):
    if src not in IMG_SIZES:
        try:
            from PIL import Image
            with Image.open(ROOT / src.lstrip("/")) as im:
                IMG_SIZES[src] = im.size
        except Exception:
            IMG_SIZES[src] = None
    return IMG_SIZES[src]


def webp_for(src):
    """Path of the WebP twin of a JPG, creating it on first use."""
    if not src.lower().endswith((".jpg", ".jpeg")):
        return None
    webp = re.sub(r"\.jpe?g$", ".webp", src, flags=re.I)
    out = ROOT / webp.lstrip("/")
    if not out.exists():
        try:
            from PIL import Image
            with Image.open(ROOT / src.lstrip("/")) as im:
                im.convert("RGB").save(out, "WEBP", quality=80, method=6)
        except Exception:
            return None
    return webp


CARD_SIZES = "(max-width: 720px) 100vw, 400px"
HERO_SIZES = "(max-width: 900px) 100vw, 560px"
# The homepage gallery is two photos across on phones, so each is half width.
GALLERY_SIZES = "(max-width: 720px) 50vw, 400px"


def webp_source(src, sizes=CARD_SIZES):
    """<source> tag for a photo: the full WebP plus a 640px copy (created on
    first use) so small slots do not download the full-size file."""
    webp = webp_for(src)
    if not webp:
        return ""
    small = webp[:-5] + "-640.webp"
    out = ROOT / small.lstrip("/")
    if not out.exists():
        from PIL import Image
        with Image.open(ROOT / src.lstrip("/")) as im:
            im = im.convert("RGB")
            im.resize((640, round(im.height * 640 / im.width)), Image.LANCZOS).save(out, "WEBP", quality=80, method=6)
    return (f'<source srcset="{small} 640w, {webp} {img_size(src)[0]}w" '
            f'sizes="{sizes}" type="image/webp" />')


def img(src, alt, lazy=True, cls="", priority=False, sizes=CARD_SIZES):
    size = img_size(src)
    dims = f' width="{size[0]}" height="{size[1]}"' if size else ""
    load = ' loading="lazy" decoding="async"' if lazy else ""
    pri = ' fetchpriority="high"' if priority else ""
    c = f' class="{cls}"' if cls else ""
    tag = f'<img src="{src}" alt="{esc(alt)}"{dims}{load}{pri}{c} />'
    source = webp_source(src, sizes)
    return f'<picture>{source}{tag}</picture>' if source else tag


def photo_figure(src, priority=False):
    """A content photo with its own description from IMAGE_ALTS."""
    return (f'<figure class="content-photo">'
            f'{img(src, IMAGE_ALTS[src], lazy=not priority, priority=priority, sizes="(max-width: 800px) 100vw, 760px")}</figure>')


def service_href(s, n=None):
    if n and (s["slug"], n["slug"]) in COMBOS:
        return f"/services/{s['slug']}/{n['slug']}"
    return f"/services/{s['slug']}"


# ============ STRUCTURED DATA ============

def area_node(n):
    if n["kind"] in ("city", "village"):
        return {"@type": "City", "name": f"{n['name']}, OH"}
    return {"@type": "Place", "name": plain(place_name(n))}


def business_node():
    return {
        "@type": "HouseholdCleaningService",
        "@id": BIZ_ID,
        "name": BUSINESS["name"],
        "alternateName": BUSINESS["legal_name"],
        "url": url("/"),
        "telephone": PHONE_SCHEMA,
        "email": EMAIL,
        "logo": {"@type": "ImageObject", "url": f"{BASE}/images/logo.svg"},
        "image": f"{BASE}/images/clean-kitchen-breakfast-bar.jpg",
        "description": (
            "House and commercial cleaning service for Columbus, Ohio and nearby suburbs: "
            "standard and recurring house cleaning, deep cleaning, move-in/move-out cleaning, "
            "office cleaning, and Airbnb turnovers."
        ),
        "address": {
            "@type": "PostalAddress",
            "streetAddress": BUSINESS["street"],
            "addressLocality": BUSINESS["city"],
            "addressRegion": BUSINESS["region"],
            "postalCode": BUSINESS["zip"],
            "addressCountry": "US",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": BUSINESS["lat"], "longitude": BUSINESS["lng"]},
        "hasMap": BUSINESS["maps_url"],
        "sameAs": [BUSINESS["maps_url"]],
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": BUSINESS["open_days"],
            "opens": BUSINESS["opens"],
            "closes": BUSINESS["closes"],
        }],
        "foundingDate": BUSINESS["founding_date"],
        "areaServed": [{"@type": "City", "name": "Columbus, OH"}] + [area_node(n) for n in LOCATIONS],
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Cleaning services",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "@id": f"{BASE}/services/{s['slug']}#service",
                                                   "name": plain(s["label"])}}
                for s in SERVICES
            ],
        },
    }


def website_node():
    return {"@type": "WebSite", "@id": SITE_ID, "url": url("/"), "name": BRAND,
            "alternateName": BUSINESS["legal_name"], "publisher": {"@id": BIZ_ID}, "inLanguage": "en-US"}


def webpage_node(path, title, desc, kind="WebPage", crumbs=True, extra=None):
    node = {
        "@type": kind, "@id": url(path) + "#webpage", "url": url(path), "name": plain(title),
        "description": plain(desc), "isPartOf": {"@id": SITE_ID}, "about": {"@id": BIZ_ID},
        "inLanguage": "en-US",
    }
    if crumbs:
        node["breadcrumb"] = {"@id": url(path) + "#breadcrumb"}
    if extra:
        node.update(extra)
    return node


def breadcrumb_node(path, crumbs):
    items = []
    for i, (href, label) in enumerate(crumbs, start=1):
        item = {"@type": "ListItem", "position": i, "name": plain(label)}
        item["item"] = url(href if href else path)
        items.append(item)
    return {"@type": "BreadcrumbList", "@id": url(path) + "#breadcrumb", "itemListElement": items}


def faq_node(path, faqs):
    return {
        "@type": "FAQPage", "@id": url(path) + "#faq",
        "mainEntity": [
            {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
            for q, a in faqs
        ],
    }


def service_node(path, name, service_type, desc, areas):
    return {
        "@type": "Service", "@id": url(path) + "#service", "name": plain(name),
        "serviceType": plain(service_type), "description": plain(desc), "url": url(path),
        "provider": {"@id": BIZ_ID}, "areaServed": areas,
    }


def graph(*nodes):
    data = {"@context": "https://schema.org", "@graph": [website_node(), business_node(), *nodes]}
    body = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return f'  <script type="application/ld+json">{body}</script>'


# ============ SHARED HTML ============

def ga_snippet():
    """GA4, loaded async so it never blocks rendering. Events are sent from
    script.js (phone_click, quote_click, generate_lead)."""
    if not GA4_ID:
        return ""
    return f"""  <!-- GA4 -->
  <script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA4_ID}');</script>
  <!-- /GA4 -->"""


def head(title, desc, path, og_image="/images/clean-kitchen-breakfast-bar.jpg", schema="", robots="index, follow", og_type="website", extra_head=""):
    canonical = url(path)
    t, d = esc(title), esc(desc)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
{ga_snippet()}
  <title>{t}</title>
  <meta name="description" content="{d}" />
  <meta name="robots" content="{robots}" />
  <link rel="canonical" href="{canonical}" />
  <meta name="theme-color" content="#1a4d2e" />
  <link rel="icon" href="/images/favicon.ico" sizes="any" />
  <link rel="icon" type="image/svg+xml" href="/images/logo.svg" />
  <link rel="icon" type="image/png" sizes="32x32" href="/images/favicon-32.png" />
  <link rel="icon" type="image/png" sizes="16x16" href="/images/favicon-16.png" />
  <link rel="apple-touch-icon" sizes="180x180" href="/images/apple-touch-icon.png" />
  <link rel="manifest" href="/site.webmanifest" />
  <meta property="og:type" content="{og_type}" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:title" content="{t}" />
  <meta property="og:description" content="{d}" />
  <meta property="og:image" content="{BASE}{og_image}" />
  <meta property="og:site_name" content="{BRAND}" />
  <meta property="og:locale" content="en_US" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{t}" />
  <meta name="twitter:description" content="{d}" />
  <meta name="twitter:image" content="{BASE}{og_image}" />
{schema}
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;900&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/styles.css" />
{extra_head}</head>
<body class="site-public">"""


def topbar():
    return f"""  <div class="topbar">
    <div class="container topbar-inner">
      <span class="topbar-item">House cleaning across Columbus, OH and nearby suburbs</span>
      <span class="topbar-item"><a href="tel:{PHONE_E164}">{PHONE_DISPLAY}</a></span>
    </div>
  </div>"""


PHONE_SVG_22 = """<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true">
            <path d="M6.6 10.8c1.4 2.8 3.7 5.1 6.5 6.5l2.2-2.2c.3-.3.7-.4 1.1-.3 1.2.4 2.5.6 3.8.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1-9.4 0-17-7.6-17-17 0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.6.6 3.8.1.4 0 .8-.3 1.1l-2.4 2.4z"/>
          </svg>"""
PHONE_SVG_26 = PHONE_SVG_22.replace('width="22" height="22"', 'width="26" height="26"')


def book_online_nav():
    if not JOBBER_ENABLED:
        return ""
    return '        <a href="/book-now" class="btn btn-secondary nav-cta nav-cta-book">Book Online</a>\n'


def book_online_hero():
    if not JOBBER_ENABLED:
        return ""
    return '          <a href="/book-now" class="btn btn-outline">Book Online</a>\n'


def book_online_quote():
    if not JOBBER_ENABLED:
        return ""
    return f"""        <p class="book-online-cta"><a href="/book-now" class="btn btn-secondary">Book Online</a></p>
        <p class="call-meta">Send a request online and we&rsquo;ll reach out to confirm.</p>
"""


def nav(quote_href="#quote"):
    return f"""<nav class="nav" id="nav" aria-label="Primary">
        <a href="/">Home</a>
        <a href="/about">About</a>
        <a href="/services">Services</a>
        <a href="/locations">Areas</a>
        <a href="/blog">Blog</a>
        <a href="/#faq">FAQ</a>
        <a href="/contact">Contact</a>
        <a href="tel:{PHONE_E164}" class="nav-call">{PHONE_DISPLAY}</a>
{book_online_nav()}        <a href="{quote_href}" class="btn btn-primary nav-cta">Get a free quote</a>
      </nav>"""


def header(quote_href="#quote"):
    return f"""  <header class="site-header">
    <div class="container header-inner">
      <a href="/" class="logo-link" aria-label="North Columbus Cleaning home">
        <img src="/images/logo-horizontal.svg" alt="North Columbus Cleaning" width="180" height="52" />
      </a>

      <div class="header-mobile-actions">
        <a href="tel:{PHONE_E164}" class="header-call-btn" aria-label="Call {PHONE_DISPLAY}">
          {PHONE_SVG_22}
        </a>
        <button class="nav-toggle" id="nav-toggle" aria-label="Open menu" aria-expanded="false">
          <span></span><span></span><span></span>
        </button>
      </div>

      {nav(quote_href)}
    </div>
  </header>"""


def breadcrumb(crumbs):
    parts = []
    for i, (href, label) in enumerate(crumbs):
        sep = ' <span class="bc-sep" aria-hidden="true">&rsaquo;</span> ' if i < len(crumbs) - 1 else ""
        if href:
            parts.append(f'<a href="{href}">{label}</a>{sep}')
        else:
            parts.append(f'<span aria-current="page">{label}</span>')
    return f"""  <nav class="breadcrumb" aria-label="Breadcrumb">
    <div class="container">
      {"".join(parts)}
    </div>
  </nav>"""


def reviews_html(alt=False):
    """The live Google reviews block, same widget and settings as the homepage."""
    return f"""  <section class="section{' section-alt' if alt else ''}" id="reviews">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Google reviews</span>
        <h2>What customers in Columbus, Ohio are saying</h2>
      </div>
      <div id="lsb-reviews"></div>
      <script src="https://app.localseobot.com/api/embed/widget.js"
        data-location="02dc39e2-a20a-418e-9b46-5db01636cbd0"
        data-limit="4"
        data-min-rating="5"
        data-theme="light"
        data-layout="grid"
        data-columns="4"
        data-show-photos="true"
        data-reviewer-name="hidden"
        data-header="true"
        data-target="#lsb-reviews"
        async></script>
    </div>
  </section>"""


def link_chips(links):
    items = "\n".join(f'        <a href="{h}">{label}</a>' for h, label in links)
    return f'      <div class="related-links">\n{items}\n      </div>'


def footer_element():
    b = BUSINESS
    services = "\n".join(
        f'          <li><a href="/services/{s["slug"]}">{s["label"]}</a></li>' for s in SERVICES)
    areas = "\n".join(
        f'          <li><a href="/locations/{slug}">{LOCATION_BY_SLUG[slug]["name"]}</a></li>'
        for slug in FOOTER_AREAS)
    return f"""<footer class="site-footer">
    <section class="footer-location" aria-label="Business location">
      <div class="container footer-location-inner">
        <div class="footer-location-info">
          <span class="eyebrow light">Our business</span>
          <p class="footer-location-name">{BRAND}</p>
          <address>
            <a href="{b['maps_url']}" rel="noopener">{b['street']}<br />{b['city']}, {b['region']} {b['zip']}</a>
          </address>
          <p><strong>Phone</strong> <a href="tel:{PHONE_E164}">{PHONE_DISPLAY}</a></p>
          <p><strong>Hours</strong> {b['hours_text']}</p>
          <p><strong>Email</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
          <p class="footer-location-description">House and commercial cleaning for Columbus, Ohio and nearby suburbs. Crews travel to you; this is our business address, not a storefront. <a href="{b['maps_url']}" rel="noopener">View on Google Maps</a></p>
        </div>
        <div class="footer-location-map">
          <iframe
            src="{b['map_embed']}"
            title="{BRAND} on Google Maps"
            loading="lazy"
            referrerpolicy="no-referrer-when-downgrade"
            allowfullscreen
          ></iframe>
        </div>
      </div>
    </section>
    <div class="container footer-inner">
      <div class="footer-col">
        <a href="/"><img src="/images/logo-horizontal-light.svg" alt="North Columbus Cleaning" width="180" height="52" loading="lazy" /></a>
        <p class="footer-tag">Residential and commercial cleaning serving Columbus, Ohio and nearby communities.</p>
      </div>
      <div class="footer-col">
        <h6 class="footer-heading">Services</h6>
        <ul>
{services}
        </ul>
      </div>
      <div class="footer-col footer-areas">
        <h6 class="footer-heading">Popular areas</h6>
        <ul>
{areas}
          <li><a href="/locations">All service areas &rarr;</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h6 class="footer-heading">Company</h6>
        <ul>
          <li><a href="/about">About us</a></li>
          <li><a href="/contact">Contact us</a></li>
          <li><a href="/blog">Cleaning guides</a></li>
          <li><a href="/quote">Get a free quote</a></li>
          {('<li><a href="/book-now">Book Online</a></li>' if JOBBER_ENABLED else '')}
          <li><a href="/#faq">FAQ</a></li>
          <li><a href="/privacy">Privacy policy</a></li>
          <li><a href="/sms-terms">SMS terms</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <div class="container">
        <p>&copy; <span id="year"></span> {BUSINESS['legal_name']} &middot; {b['street']}, {b['city']}, {b['region']} {b['zip']} &middot; <a href="tel:{PHONE_E164}">{PHONE_DISPLAY}</a></p>
        <p><a href="/privacy">Privacy policy</a> &middot; <a href="/sms-terms">SMS terms</a> &middot; <a href="/sitemap.xml">Sitemap</a></p>
      </div>
    </div>
  </footer>"""


def footer(quote_href="#quote"):
    return f"""  {footer_element()}
  <script src="/script.js" defer></script>
  <div class="sticky-cta" id="sticky-cta" aria-label="Quick actions"><a class="sticky-cta-call" href="tel:{PHONE_E164}">&#128222; Call {PHONE_DISPLAY}</a><a class="sticky-cta-quote" href="{quote_href}">Get a free quote</a></div>
</body>
</html>
"""


def service_options(selected=None):
    out = ['            <option value="">Select a service</option>']
    for o in FORM_OPTIONS:
        mark = " selected" if selected and o.lower() == selected.lower() else ""
        out.append(f"            <option{mark}>{o}</option>")
    return "\n".join(out)


def cta_block(where="", service=None, source="Page"):
    place = f" in {where}" if where else ""
    return f"""  <section id="quote" class="section section-cta">
    <div class="container quote-inner">
      <div class="quote-copy">
        <span class="eyebrow light">Fastest way to get started</span>
        <h2>Call now or get a free quote</h2>
        <p class="lead">One short call is all it takes &mdash; tell us about the space{place} and we&rsquo;ll talk through what it needs and when we can be there. Free, and no obligation.</p>
        <a class="call-cta" href="tel:{PHONE_E164}">
          {PHONE_SVG_26}
          <span>
            <span class="call-cta-label">Call now</span>
            <span class="call-cta-number">{PHONE_DISPLAY}</span>
          </span>
        </a>
        <p class="call-meta">A real local person answers, Mon&ndash;Sat 7am&ndash;7pm.</p>
{book_online_quote()}        <ul class="next-steps">
          <li><strong>1.</strong> Call or send the form</li>
          <li><strong>2.</strong> Get a quote for your space &mdash; nothing is booked until you agree</li>
          <li><strong>3.</strong> Pick a one-time visit or a weekly, biweekly, or monthly schedule</li>
        </ul>
      </div>

      <form class="quote-form lead-form" data-source="{esc(source)}" novalidate>
        <p class="form-lede">Can&rsquo;t talk right now? Leave your details and we&rsquo;ll call you back.</p>
        <div class="form-row">
          <label for="lf-name">Name</label>
          <input type="text" id="lf-name" name="name" required autocomplete="name" />
        </div>
        <div class="form-row">
          <label for="lf-phone">Phone</label>
          <input type="tel" id="lf-phone" name="phone" required autocomplete="tel" />
        </div>
        <div class="form-row">
          <label for="lf-service">What do you need cleaned?</label>
          <select id="lf-service" name="service" required>
{service_options(service)}
          </select>
        </div>
        <div class="form-row">
          <label for="lf-email">Email <span class="opt">(optional)</span></label>
          <input type="email" id="lf-email" name="email" autocomplete="email" />
        </div>
        <div class="hp-field" aria-hidden="true">
          <label for="lf-website">Website</label>
          <input type="text" id="lf-website" name="website" tabindex="-1" autocomplete="off" />
        </div>
        <button type="submit" class="btn btn-secondary btn-block">Request my free quote</button>
        <p class="form-note" role="status" aria-live="polite"></p>
        <p class="form-fine">No obligation. We only use your number to talk about your clean.</p>
      </form>
    </div>
  </section>"""


TRUST_LIST = f"""      <ul class="hero-trust">
        <li><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="3 8 6.5 11.5 13 5"/></svg> {TRUST['insurance']}</li>
        <li><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="3 8 6.5 11.5 13 5"/></svg> {TRUST['crews']}</li>
        <li><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="3 8 6.5 11.5 13 5"/></svg> 24-hour satisfaction guarantee</li>
      </ul>"""


def hero_cta():
    return f"""        <div class="hero-cta">
          <a href="tel:{PHONE_E164}" class="btn btn-primary">Call {PHONE_DISPLAY}</a>
{book_online_hero()}          <a href="#quote" class="btn btn-outline">Get a free quote</a>
        </div>"""


def faq_html(faqs, heading, sub="", alt=True):
    items = "\n".join(
        f"""        <details>
          <summary><h3>{q}</h3></summary>
          <p>{a}</p>
        </details>""" for q, a in faqs)
    sub_html = f'\n        <p class="section-sub">{sub}</p>' if sub else ""
    return f"""  <section class="section{' section-alt' if alt else ''}" id="faq">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Questions</span>
        <h2>{heading}</h2>{sub_html}
      </div>
      <div class="faq">
{items}
      </div>
    </div>
  </section>"""


def source_link(key):
    pub, title, href = PRICE_SOURCES[key]
    return f'<a href="{href}" rel="noopener">{pub}</a>'


def pricing_table(rows):
    body = "\n".join(
        f"          <tr><th scope=\"row\">{label}</th><td>{rng}</td><td>{source_link(key)}</td></tr>"
        for label, rng, key in rows)
    return f"""      <div class="table-wrap">
        <table class="data-table">
          <caption>Published market estimates (checked December 2026). Not North Columbus Cleaning prices.</caption>
          <thead><tr><th scope="col">Estimate</th><th scope="col">Range</th><th scope="col">Source</th></tr></thead>
          <tbody>
{body}
          </tbody>
        </table>
      </div>"""


# ============ BLOG CONTENT ============

def load_posts():
    posts = []
    for f in sorted((ROOT / "content" / "blog").glob("*.html")):
        if f.stem in BLOG_UNPUBLISHED:
            continue
        raw = f.read_text()
        m = re.match(r"\s*<!--meta\s*(\{.*?\})\s*-->\s*(.*)", raw, re.S)
        if not m:
            raise SystemExit(f"{f}: missing <!--meta --> block")
        meta = json.loads(m.group(1))
        meta["slug"] = f.stem
        body = m.group(2).strip()
        for dom in BLOCKED_LINK_DOMAINS:
            # Keep the words, drop the link.
            body = re.sub(r'<a [^>]*href="https?://(?:www\.)?' + re.escape(dom) + r'[^"]*"[^>]*>(.*?)</a>', r"\1", body, flags=re.S)
        meta["body"] = body
        meta.setdefault("date_modified", meta["date_published"])
        meta.setdefault("faq", [])
        meta.setdefault("legacy", False)
        posts.append(meta)
    # Newest first; within a day, guides before legacy home-care posts.
    posts.sort(key=lambda p: (p["date_published"], not p["legacy"], p["title"]), reverse=True)
    return posts


SERVICE_FOR_FORM = {s["form"]: s for s in SERVICES}


# ============ PAGES ============

def service_page(s, posts_by_slug):
    path = f"/services/{s['slug']}"
    crumbs = [("/", "Home"), ("/services", "Services"), (None, s["label"])]
    title = s["title"] if len(s["title"]) <= 60 else s["title"][:60]
    areas = [area_node(n) for n in LOCATIONS]

    checklist = "\n".join(f"""        <div class="checklist-card">
          <h3>{group}</h3>
          <ul class="included-list">
{chr(10).join(f'            <li>{item}</li>' for item in items)}
          </ul>
        </div>""" for group, items in s["checklist"])

    best = "\n".join(f"          <li>{x}</li>" for x in s["best_for"])
    factors = "\n".join(f"        <li>{x}</li>" for x in s["pricing_factors"])

    freq = ""
    if s.get("frequency_table"):
        rows = "\n".join(f'          <tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in s["frequency_table"])
        freq = f"""
  <section class="section">
    <div class="container narrow">
      <div class="section-head">
        <span class="eyebrow">Weekly, biweekly, or monthly</span>
        <h2>Choosing a cleaning frequency</h2>
      </div>
      <div class="table-wrap">
        <table class="data-table">
          <thead><tr><th scope="col">Schedule</th><th scope="col">Best for</th></tr></thead>
          <tbody>
{rows}
          </tbody>
        </table>
      </div>
      <p>Not sure? Read <a href="/blog/weekly-vs-biweekly-house-cleaning">weekly vs. biweekly house cleaning</a> or ask on your quote call.</p>
    </div>
  </section>"""

    combos_here = [LOCATION_BY_SLUG[loc] for (svc, loc) in COMBOS if svc == s["slug"]]
    combo_links = ""
    if combos_here:
        combo_links = f"""
      <h3 class="subhead">{s['label']} by town</h3>
{link_chips([(f'/services/{s["slug"]}/{n["slug"]}', f'{s["label"]} in {n["name"]}') for n in combos_here])}"""
    all_areas = "\n".join(
        f'        <li><a href="/locations/{n["slug"]}">{n["name"]}</a></li>' for n in KEPT)

    related_cards = "\n".join(f"""        <a class="service-card service-card-link" href="/services/{x['slug']}">
          <div class="service-img">{img(x['hero_img'], x['img_alt'])}</div>
          <div class="service-body">
            <h3>{x['label']}</h3>
            <p>{x['short']}</p>
            <span class="area-link">See details &rarr;</span>
          </div>
        </a>""" for x in (SERVICE_BY_SLUG[r] for r in s["related"]))

    guides = [posts_by_slug[p] for p in s["posts"] if p in posts_by_slug]
    guide_links = link_chips([(f"/blog/{p['slug']}", p["title"]) for p in guides]) if guides else ""

    cost_post = next((p for p in guides if p.get("category") == "Pricing"), None)
    cost_line = (f' For a deeper look at prices, read <a href="/blog/{cost_post["slug"]}">{cost_post["title"]}</a>'
                 if cost_post else "")

    schema = graph(
        webpage_node(path, title, s["desc"]),
        breadcrumb_node(path, crumbs),
        service_node(path, s["label"], s["label"], s["intro"], areas),
        faq_node(path, s["faqs"]),
    )

    return f"""{head(title, s['desc'], path, og_image=s['hero_img'], schema=schema)}
{topbar()}
{header()}

{breadcrumb(crumbs)}

  <section class="hero hero-compact">
    <div class="container hero-inner">
      <div class="hero-text">
        <span class="eyebrow">{s['eyebrow']}</span>
        <h1>{s['h1']}</h1>
        <p class="lead">{s['intro']}</p>
        <p class="hero-local-link">Available across Columbus and nearby suburbs. <a href="#areas">See where we clean</a> or <a href="#pricing">how pricing works</a>.</p>
{hero_cta()}
{TRUST_LIST}
      </div>
      <div class="hero-visual">
        {img(s['hero_img'], s['img_alt'], lazy=False, priority=True, sizes=HERO_SIZES)}
      </div>
    </div>
  </section>

  <section class="section section-alt" id="checklist">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Checklist</span>
        <h2>What&rsquo;s included in {s['label'].lower()}</h2>
        <p class="section-sub">{s['overview']}</p>
      </div>
      <div class="grid checklist-grid">
{checklist}
      </div>
      <p class="note">{s['not_included']}</p>
    </div>
  </section>

  <section class="section">
    <div class="container narrow">
      <div class="section-head">
        <span class="eyebrow">Good fit</span>
        <h2>Who {s['label'].lower()} is best for</h2>
      </div>
      <div class="fit-panel">
        <ul class="checklist">
{best}
        </ul>
      </div>
    </div>
  </section>
{freq}
  <section class="section section-alt" id="pricing">
    <div class="container narrow">
      <div class="section-head">
        <span class="eyebrow">Pricing</span>
        <h2>How {s['label'].lower()} is priced</h2>
        <p class="section-sub">We don&rsquo;t publish a price list, because size, condition, and add-ons change the work too much for one number to be honest. Every job gets its own free quote after a short call. These are the things that move the price:</p>
      </div>
      <ul class="checklist">
{factors}
      </ul>
      <p>For a sense of the market, here is what independent cost guides publish.{cost_line}.</p>
{pricing_table(s['pricing_rows'])}
{hero_cta()}
    </div>
  </section>

  <section class="section" id="areas">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Service area</span>
        <h2>{s['label']} across the Columbus, OH area</h2>
        <p class="section-sub">Available in Columbus and the suburbs below, across Franklin, Delaware, Fairfield, Licking, Madison, Union, and Pickaway counties. Not listed? <a href="tel:{PHONE_E164}">Call to check your address</a>.</p>
      </div>{combo_links}
      <h3 class="subhead">All service areas</h3>
      <ul class="areas-list">
{all_areas}
      </ul>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Related</span>
        <h2>Related cleaning services</h2>
      </div>
      <div class="grid services-grid">
{related_cards}
      </div>
      <h3 class="subhead">Helpful guides</h3>
{guide_links}
    </div>
  </section>

{reviews_html()}

{faq_html(s['faqs'], s['label'] + ' FAQs')}

{cta_block(service=s['form'], source=f"{s['label']} page")}

{footer()}"""


def load_json(rel):
    f = ROOT / rel
    return json.loads(f.read_text()) if f.exists() else None


def town_content(n):
    """Town-specific copy from content/towns/<slug>.json (falls back to the
    short copy in site_data.py so a build never breaks mid-edit)."""
    t = load_json(f"content/towns/{n['slug']}.json")
    if t:
        return t
    return {
        "intro": n["blurb"], "neighborhoods_intro": "", "neighborhoods": [],
        "homes": [n["homes"]], "issues": [], "services_note": "", "pricing_note": "",
        "nearby_note": "", "nearby": [x for x in n["nearby"] if x in KEPT_BY_SLUG],
        "faqs": [{"q": q, "a": a} for q, a in n["faqs"]], "sources": [],
    }


def merged_names(n):
    return [LOCATION_BY_SLUG[s]["name"] for s, target in MERGED_INTO.items() if target == n["slug"]]


def esc_text(s):
    """Plain-text content field -> safe HTML text."""
    return html.escape(html.unescape(s), quote=False)


def sources_html(sources):
    if not sources:
        return ""
    items = "\n".join(f'          <li><a href="{esc(s["url"])}" rel="noopener">{esc_text(s["label"])}</a></li>' for s in sources)
    return f"""      <div class="town-sources">
        <h3 class="subhead">Sources</h3>
        <ul class="sources">
{items}
        </ul>
      </div>"""


def spell_state(place):
    return re.sub(r", OH$", ", Ohio", place)


def location_page(n, posts_by_slug):
    path = f"/locations/{n['slug']}"
    tc = town_content(n)
    pname = place_name(n)
    h1 = f"House Cleaning Services in {spell_state(pname)}"
    title = title_with_brand(f"House Cleaning in {pname}")
    desc = fit(f"House cleaning services in {pname}. {tc['intro']}", 158)
    crumbs = [("/", "Home"), ("/locations", "Service areas"), (None, n["name"])]
    zips = ", ".join(n["zips"])
    merged = merged_names(n)

    def card(s):
        href = service_href(s, n)
        local = href != f"/services/{s['slug']}"
        label = f"{s['label']} in {n['name']}" if local else s["label"]
        return f"""        <a class="service-card service-card-link" href="{href}">
          <div class="service-img">{img(s['hero_img'], s['img_alt'])}</div>
          <div class="service-body">
            <h3>{label}</h3>
            <p>{s['short']}</p>
            <span class="area-link">See details &rarr;</span>
          </div>
        </a>"""
    cards = "\n".join(card(s) for s in SERVICES)

    hoods = ""
    if tc.get("neighborhoods"):
        lis = "\n".join(f"          <li>{esc_text(x)}</li>" for x in tc["neighborhoods"])
        hoods = f"""
  <section class="section">
    <div class="container narrow">
      <div class="section-head">
        <span class="eyebrow">Neighborhoods</span>
        <h2>{n['name']} neighborhoods we clean</h2>
      </div>
      <p>{esc_text(tc['neighborhoods_intro'])}</p>
      <ul class="checklist cols-2">
{lis}
      </ul>
    </div>
  </section>"""

    also = ""
    if tc.get("also_serving_note") and merged:
        also = f"""
      <div class="fit-panel">
        <h3>Also serving {", ".join(merged[:-1]) + " and " + merged[-1] if len(merged) > 1 else merged[0]}</h3>
        <p>{esc_text(tc['also_serving_note'])}</p>
      </div>"""

    homes = "\n".join(f"      <p>{esc_text(x)}</p>" for x in tc["homes"])
    issues = ""
    if tc.get("issues"):
        cards_i = "\n".join(f'        <div class="benefit"><h3>{esc_text(i["title"])}</h3><p>{esc_text(i["text"])}</p></div>'
                            for i in tc["issues"])
        issues = f"""
  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Local cleaning issues</span>
        <h2>What makes cleaning in {n['name']} different</h2>
      </div>
      <div class="grid benefits-grid">
{cards_i}
      </div>
    </div>
  </section>"""

    services_note = f'<p class="section-sub">{esc_text(tc["services_note"])}</p>' if tc.get("services_note") else ""
    pricing_note = f"<p>{esc_text(tc['pricing_note'])}</p>" if tc.get("pricing_note") else ""
    nearby = [x for x in tc.get("nearby", []) if x in KEPT_BY_SLUG and x != n["slug"]]
    nearby_note = f"<p class=\"section-sub\">{esc_text(tc['nearby_note'])}</p>" if tc.get("nearby_note") else ""
    faqs = [(esc_text(f["q"]), esc_text(f["a"])) for f in tc["faqs"]]
    guides = [posts_by_slug[p] for p in ("house-cleaning-cost-columbus-ohio", "how-to-choose-a-house-cleaner-columbus")
              if p in posts_by_slug]

    schema = graph(
        webpage_node(path, title, desc),
        breadcrumb_node(path, crumbs),
        service_node(path, f"House cleaning in {plain(pname)}", "House cleaning", tc["intro"],
                     [area_node(n)] + [area_node(LOCATION_BY_SLUG[s]) for s, tg in MERGED_INTO.items() if tg == n["slug"]]),
        faq_node(path, faqs),
    )

    return f"""{head(title, desc, path, schema=schema)}
{topbar()}
{header()}

{breadcrumb(crumbs)}

  <section class="hero hero-compact">
    <div class="container hero-inner">
      <div class="hero-text">
        <span class="eyebrow">{n['county']} &middot; {zips}</span>
        <h1>{h1}</h1>
        <p class="lead">{esc_text(tc['intro'])}</p>
        <p class="hero-local-link">Standard and <a href="{service_href(SERVICE_BY_SLUG['recurring-house-cleaning'], n)}">recurring house cleaning</a>, <a href="{service_href(SERVICE_BY_SLUG['deep-cleaning'], n)}">deep cleaning</a>, and <a href="{service_href(SERVICE_BY_SLUG['move-in-move-out-cleaning'], n)}">move-out cleaning</a> in {n['name']}.</p>
{hero_cta()}
{TRUST_LIST}
      </div>
      <div class="hero-visual">
        {img('/images/clean-kitchen-breakfast-bar.jpg', HERO_ALT, lazy=False, priority=True, sizes=HERO_SIZES)}
      </div>
    </div>
  </section>
{hoods}
  <section class="section section-alt">
    <div class="container narrow">
      <div class="section-head">
        <span class="eyebrow">Local homes</span>
        <h2>Homes in {n['name']} and what they need</h2>
      </div>
{homes}{also}
    </div>
  </section>
{issues}
  <section class="section section-alt">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Services</span>
        <h2>Cleaning services available in {n['name']}</h2>
        {services_note}
      </div>
      <div class="grid services-grid">
{cards}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container narrow">
      <div class="section-head">
        <span class="eyebrow">Pricing</span>
        <h2>What affects cleaning prices in {n['name']}</h2>
      </div>
      {pricing_note}
      <p>Every home gets its own free quote. For a market reference, {source_link('P1')}&rsquo;s Columbus cost page puts a one-time cleaning at an average of $164, typically $116&ndash;$225 &mdash; a published estimate, not our price. See our <a href="/blog/house-cleaning-cost-columbus-ohio">Columbus house cleaning cost guide</a>.</p>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Nearby</span>
        <h2>Nearby towns we also serve</h2>
        {nearby_note}
      </div>
{link_chips([(f"/locations/{x}", f"House cleaning in {LOCATION_BY_SLUG[x]['name']}") for x in nearby])}
      <h3 class="subhead">Helpful guides</h3>
{link_chips([(f"/blog/{p['slug']}", p['title']) for p in guides])}
{sources_html(tc.get('sources'))}
    </div>
  </section>

{faq_html(faqs, f"House cleaning in {n['name']}: common questions", alt=False)}

{cta_block(where=n['name'], source=f"{n['name']} location page")}

{footer()}"""


def combo_content(s, n, legacy):
    c = load_json(f"content/combos/{s['slug']}__{n['slug']}.json")
    if c:
        return c
    return {"local": legacy["local"], "when": legacy["when"], "homes_fit": "", "focus": [], "planning": "",
            "faqs": [{"q": q, "a": a} for q, a in legacy["faqs"]]}


def combo_page(s, n, legacy, posts_by_slug):
    path = f"/services/{s['slug']}/{n['slug']}"
    c = combo_content(s, n, legacy)
    pname = place_name(n)
    label = s["label"]
    h1 = f"{label} in {spell_state(pname)}"
    title = title_with_brand(f"{s['title_label']} in {pname}")
    desc = fit(f"{label} in {pname}. {c['local']}", 156)
    crumbs = [("/", "Home"), ("/services", "Services"), (f"/services/{s['slug']}", label), (None, n["name"])]

    focus = "\n".join(f"          <li>{esc_text(x)}</li>" for x in c.get("focus", []))
    fit_section = ""
    if c.get("homes_fit"):
        fit_section = f"""
  <section class="section">
    <div class="container narrow">
      <div class="section-head">
        <span class="eyebrow">Local focus</span>
        <h2>{label} for {n['name']} {'businesses' if s['slug'] == 'commercial-cleaning' else 'homes'}</h2>
      </div>
      <p>{esc_text(c['homes_fit'])}</p>
      <div class="fit-panel">
        <h3>Where {n['name']} cleans usually need the most time</h3>
        <ul class="checklist">
{focus}
        </ul>
      </div>
    </div>
  </section>"""
    planning = ""
    if c.get("planning"):
        planning = f"""
  <section class="section">
    <div class="container narrow">
      <div class="section-head">
        <span class="eyebrow">Planning</span>
        <h2>Scheduling {label.lower()} in {n['name']}</h2>
      </div>
      <p>{esc_text(c['planning'])}</p>
      <p>Every job is quoted for your space after a short call. See <a href="/services/{s['slug']}#pricing">how {label.lower()} is priced</a>.</p>
    </div>
  </section>"""

    faqs = [(esc_text(f["q"]), esc_text(f["a"])) for f in c["faqs"]]
    siblings = [(f"/services/{s['slug']}/{x}", f"{label} in {LOCATION_BY_SLUG[x]['name']}")
                for x in COMBO_TOWNS if x != n["slug"] and (s["slug"], x) in COMBOS]
    others = [(service_href(x, n), (f"{x['label']} in {n['name']}" if service_href(x, n) != f"/services/{x['slug']}" else x["label"]))
              for x in SERVICES if x["slug"] != s["slug"]]
    guides = [posts_by_slug[p] for p in s["posts"] if p in posts_by_slug]
    groups = ", ".join(g.lower() for g, _ in s["checklist"])

    schema = graph(
        webpage_node(path, title, desc),
        breadcrumb_node(path, crumbs),
        service_node(path, h1, label, c["local"], [area_node(n)]),
        faq_node(path, faqs),
    )

    return f"""{head(title, desc, path, og_image=s['hero_img'], schema=schema)}
{topbar()}
{header()}

{breadcrumb(crumbs)}

  <section class="hero hero-compact">
    <div class="container hero-inner">
      <div class="hero-text">
        <span class="eyebrow">{n['county']} &middot; {", ".join(n['zips'])}</span>
        <h1>{h1}</h1>
        <p class="lead">{esc_text(c['local'])}</p>
        <p>{esc_text(c['when'])}</p>
        <p class="hero-local-link">Part of our <a href="/services/{s['slug']}">{label.lower()}</a> service. See everything we offer for <a href="/locations/{n['slug']}">house cleaning in {n['name']}</a>.</p>
{hero_cta()}
{TRUST_LIST}
      </div>
      <div class="hero-visual">
        {img(s['hero_img'], s['img_alt'], lazy=False, priority=True, sizes=HERO_SIZES)}
      </div>
    </div>
  </section>
{fit_section}
  <section class="section section-alt">
    <div class="container narrow">
      <div class="section-head">
        <span class="eyebrow">Checklist</span>
        <h2>What&rsquo;s included</h2>
      </div>
      <p>Every {label.lower()} visit in {n['name']} follows the same written checklist ({groups}). <a href="/services/{s['slug']}#checklist">See the full room-by-room checklist</a>.</p>
    </div>
  </section>
{planning}
  <section class="section section-alt">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Keep exploring</span>
        <h2>More cleaning services in and around {n['name']}</h2>
      </div>
      <h3 class="subhead">Other services in {n['name']}</h3>
{link_chips(others)}
{f'      <h3 class="subhead">{label} in other towns</h3>{chr(10)}{link_chips(siblings)}' if siblings else ''}
      <h3 class="subhead">Helpful guides</h3>
{link_chips([(f"/blog/{p['slug']}", p['title']) for p in guides])}
    </div>
  </section>

{faq_html(faqs, f"{label} in {n['name']}: questions", alt=False)}

{cta_block(where=n['name'], service=s['form'], source=f"{label} in {n['name']} page")}

{footer()}"""


def services_hub(posts_by_slug):
    path = "/services"
    title = "Cleaning Services in Columbus, OH | North Columbus Cleaning"
    desc = ("House cleaning, recurring, deep, move-out, office, and Airbnb cleaning in Columbus, OH. "
            f"Compare services and get a free quote: {PHONE_DISPLAY}.")
    crumbs = [("/", "Home"), (None, "Services")]
    cards = "\n".join(f"""        <a class="service-card service-card-link" href="/services/{s['slug']}">
          <div class="service-img">{img(s['hero_img'], s['img_alt'])}</div>
          <div class="service-body">
            <h3>{s['label']}</h3>
            <p>{s['short']}</p>
            <span class="area-link">See details &rarr;</span>
          </div>
        </a>""" for s in SERVICES)
    compare = "\n".join(
        f'          <tr><th scope="row"><a href="/services/{s["slug"]}">{s["label"]}</a></th><td>{s["short"]}</td><td>{s["best_for"][0]}</td></tr>'
        for s in SERVICES)
    schema = graph(
        webpage_node(path, title, desc, kind="CollectionPage"),
        breadcrumb_node(path, crumbs),
        {"@type": "ItemList", "@id": url(path) + "#list", "itemListElement": [
            {"@type": "ListItem", "position": i, "url": url(f"/services/{s['slug']}"), "name": plain(s["label"])}
            for i, s in enumerate(SERVICES, 1)]},
    )
    return f"""{head(title, desc, path, schema=schema)}
{topbar()}
{header()}

{breadcrumb(crumbs)}

  <section class="hub-hero">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Our house cleaning services</span>
        <h1>Cleaning Services in Columbus, Ohio</h1>
        <p class="section-sub">Six services, one standard: background-checked, bonded crews, {TRUST['insurance']}, and a 24-hour satisfaction guarantee. <a href="/quote">Get a free quote</a> or <a href="/locations">see where we clean</a>.</p>
      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">What we clean</span>
        <h2>House and commercial cleaning services</h2>
      </div>
      <div class="grid services-grid">
{cards}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container narrow">
      <div class="section-head">
        <span class="eyebrow">Compare</span>
        <h2>Which cleaning service do you need?</h2>
      </div>
      <div class="table-wrap">
        <table class="data-table">
          <thead><tr><th scope="col">Service</th><th scope="col">What it is</th><th scope="col">Best for</th></tr></thead>
          <tbody>
{compare}
          </tbody>
        </table>
      </div>
      <p>Still deciding? <a href="/blog/standard-cleaning-vs-deep-cleaning">Standard vs. deep cleaning</a> and <a href="/blog/how-often-should-you-have-your-house-cleaned">how often to schedule a cleaning</a> walk through the choice.</p>
    </div>
  </section>

{cta_block(source="Services hub")}

{footer()}"""


def also_line(n):
    m = merged_names(n)
    return f'\n          <p class="area-meta">Also covers {", ".join(m)}</p>' if m else ""


def locations_hub():
    path = "/locations"
    title = "Cleaning Service Areas Around Columbus, OH"
    desc = (f"House cleaning across {len(LOCATIONS)} Columbus-area communities, from Westerville, Dublin, "
            "and Powell to Bexley, Grove City, and Pickerington. Call (614) 352-2588.")
    crumbs = [("/", "Home"), (None, "Service areas")]
    groups = []
    for heading, slugs in REGIONS:
        cards = "\n".join(f"""        <a class="area-card" href="/locations/{s}">
          <h3>{LOCATION_BY_SLUG[s]['name']}</h3>
          <p class="area-meta">{LOCATION_BY_SLUG[s]['county']}</p>
          <p>{fit(LOCATION_BY_SLUG[s]['blurb'], 130)}</p>{also_line(LOCATION_BY_SLUG[s])}
          <span class="area-link">House cleaning in {LOCATION_BY_SLUG[s]['name']} &rarr;</span>
        </a>""" for s in slugs)
        groups.append(f"""      <h2 class="region-head">{heading}</h2>
      <div class="grid areas-grid">
{cards}
      </div>""")
    assert sorted(s for _, sl in REGIONS for s in sl) == sorted(n["slug"] for n in KEPT), "REGIONS out of sync"
    schema = graph(
        webpage_node(path, title, desc, kind="CollectionPage"),
        breadcrumb_node(path, crumbs),
        {"@type": "ItemList", "@id": url(path) + "#list", "itemListElement": [
            {"@type": "ListItem", "position": i, "url": url(f"/locations/{n['slug']}"), "name": n["name"]}
            for i, n in enumerate(KEPT, 1)]},
    )
    return f"""{head(title, desc, path, schema=schema)}
{topbar()}
{header()}

{breadcrumb(crumbs)}

  <section class="hub-hero">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Where we clean</span>
        <h1>Cleaning Service Areas Around Columbus, Ohio</h1>
        <p class="section-sub">House and commercial cleaning across Columbus and {len(LOCATIONS)} nearby communities in Franklin, Delaware, Fairfield, Licking, Madison, Union, and Pickaway counties. Our business address is in Sunbury; crews travel to you. Don&rsquo;t see your town? <a href="tel:{PHONE_E164}">Call to check your address</a>.</p>
      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
{chr(10).join(groups)}
    </div>
  </section>

  <section class="section section-tight">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Services</span>
        <h2>Cleaning services in every area</h2>
      </div>
{link_chips([(f"/services/{s['slug']}", s['label']) for s in SERVICES])}
    </div>
  </section>

{cta_block(source="Locations hub")}

{footer()}"""


def about_page():
    path = "/about"
    title = "About North Columbus Cleaning | Columbus, OH Cleaning"
    desc = ("North Columbus Cleaning is a Columbus, OH house and commercial cleaning service based in Sunbury. "
            "How we work, who cleans, our standards, and how to reach us.")
    crumbs = [("/", "Home"), (None, "About")]
    b = BUSINESS
    services = "\n".join(f'          <li><a href="/services/{s["slug"]}">{s["label"]}</a> &mdash; {s["short"]}</li>' for s in SERVICES)
    faqs = [
        ("Who actually cleans my home?",
         "Cleanings are carried out by a vetted local cleaning team that works to our checklists. Crews are background-checked and bonded, and covered by $1M general-liability insurance."),
        ("Where is North Columbus Cleaning located?",
         f"Our business address is {b['street']}, {b['city']}, {b['region']} {b['zip']}. It is not a storefront; crews travel to homes and businesses across the Columbus area."),
        ("Why don&rsquo;t you list prices?",
         "Size, condition, and add-ons change the work too much for a flat price list to be accurate. Every job gets a free quote after a short call, and nothing is booked until you agree."),
        ("What if I&rsquo;m not happy with a cleaning?",
         "Tell us within 24 hours and we&rsquo;ll send a crew back to re-clean the areas you&rsquo;re not happy with, at no charge."),
    ]
    schema = graph(
        webpage_node(path, title, desc, kind="AboutPage", extra={"mainEntity": {"@id": BIZ_ID}}),
        breadcrumb_node(path, crumbs),
        faq_node(path, faqs),
    )
    return f"""{head(title, desc, path, schema=schema)}
{topbar()}
{header()}

{breadcrumb(crumbs)}

  <section class="hub-hero">
    <div class="container narrow">
      <div class="section-head">
        <span class="eyebrow">About us</span>
        <h1>About North Columbus Cleaning in Columbus, Ohio</h1>
        <p class="section-sub">{BRAND} is a house and commercial cleaning service for Columbus, Ohio and its suburbs. We handle standard and recurring house cleaning, deep cleaning, move-in and move-out cleaning, office cleaning, and Airbnb turnovers, from Sunbury and Westerville to Grove City and Pickerington.</p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container narrow prose">
      {photo_figure('/images/recurring-house-cleaning-columbus-ohio-living-room.jpg', priority=True)}
      <h2>How we work</h2>
      <p>You call or send a short form. We talk through your space, what it needs, and how often you want cleaning, then give you a quote. Nothing is booked until you agree. After that, a crew arrives at the scheduled time with its own supplies and works through the checklist for your service.</p>
      <p>We&rsquo;re upfront about who does the work: cleanings are carried out by a vetted local cleaning team that works to our checklists and standards. Recurring customers get the same crew whenever possible, so the people in your home get to know it.</p>

      <h2>Our standards</h2>
      <ul class="checklist">
        <li>Background-checked, bonded crews</li>
        <li>{TRUST['insurance']}</li>
        <li>{TRUST['guarantee']}</li>
        <li>Written, room-by-room checklists for every service</li>
        <li>Crews bring their own supplies; eco-friendly products on request</li>
        <li>Card on file, charged after each clean; reschedule with 24 hours&rsquo; notice at no charge</li>
      </ul>

      <h2>What we clean</h2>
      <ul>
{services}
      </ul>

      <h2>Where we clean</h2>
      <p>Columbus and {len(LOCATIONS)} nearby communities across Franklin, Delaware, Fairfield, Licking, Madison, Union, and Pickaway counties. Our business address is in Sunbury; we don&rsquo;t operate storefronts or branch offices, and crews travel to you. See <a href="/locations">all service areas</a>.</p>

      <h2>How we publish information</h2>
      <p>Our <a href="/blog">cleaning guides</a> are written and published by {BRAND}. We don&rsquo;t publish our own prices. Where a page shows dollar figures, they are published market estimates from named third-party sources such as HomeAdvisor, Angi, HomeGuide, and ISSA, labeled as such and dated, so you can check them yourself.</p>

      <h2>Contact</h2>
      <p>
        <strong>{BRAND}</strong><br />
        <a href="{b['maps_url']}" rel="noopener">{b['street']}, {b['city']}, {b['region']} {b['zip']}</a><br />
        Phone: <a href="tel:{PHONE_E164}">{PHONE_DISPLAY}</a><br />
        Email: <a href="mailto:{EMAIL}">{EMAIL}</a><br />
        Hours: {b['hours_text']}
      </p>
    </div>
  </section>

{reviews_html(alt=True)}

{faq_html(faqs, 'About us: common questions', alt=False)}

{cta_block(source="About page")}

{footer()}"""


def book_now_page():
    path = "/book-now"
    title = "Book Online | North Columbus Cleaning"
    desc = ("Pick a day and time that works for you. We'll give you a quick call with your price "
            f"and confirm your cleaning. Or call {PHONE_DISPLAY}.")
    crumbs = [("/", "Home"), (None, "Book Online")]
    schema = graph(
        webpage_node(path, title, desc),
        breadcrumb_node(path, crumbs),
    )
    extra_head = (
        f'  <link rel="stylesheet" href="{JOBBER_EMBED_CSS}" media="screen" />\n'
    )
    return f"""{head(title, desc, path, schema=schema, extra_head=extra_head)}
{topbar()}
{header("/quote")}

{breadcrumb(crumbs)}

  <section class="booking-section">
    <div class="container">
      <div class="booking-head">
        <span class="eyebrow">Request a cleaning</span>
        <h1>Book online</h1>
        <p>Pick a day and time that works for you. We&rsquo;ll give you a quick call with your price and confirm your cleaning.</p>
      </div>

      <div class="booking-frame">
        <div id="{JOBBER_EMBED_ID}"></div>
      </div>

      <p class="booking-fallback">
        If the form does not load, <a href="{JOBBER_PUBLIC_FORM_URL}" rel="noopener">open the request form</a>
        or call <a href="tel:{PHONE_E164}">{PHONE_DISPLAY}</a>.
        You can also <a href="/quote">get a free quote</a> with the short form.
      </p>
    </div>
  </section>

  <script src="{JOBBER_EMBED_JS}" clienthub_id="{JOBBER_EMBED_ID}" form_url="{JOBBER_EMBED_FORM_URL}"></script>

{footer("/quote")}"""


def contact_page():
    path = "/contact"
    title = "Contact North Columbus Cleaning | Columbus, OH"
    desc = (f"Contact North Columbus Cleaning for house and office cleaning in Columbus, OH. Call {PHONE_DISPLAY}, "
            "email, or send a short form for a free quote.")
    crumbs = [("/", "Home"), (None, "Contact")]
    b = BUSINESS
    faqs = [
        ("How quickly will I hear back?",
         "If you call during business hours, a real local person answers. If you send the form, we usually call back within minutes during business hours."),
        ("Do I need to be home during the cleaning?",
         "Up to you. Many clients give us access through a door code or lockbox. We treat your space like our own whether you&rsquo;re there or not."),
        ("Are you pet-friendly?",
         "Absolutely. Tell us about your pets when you book and we&rsquo;ll work around them. Eco-friendly products are available if you&rsquo;d rather keep harsher chemicals away from animals."),
        ("How do I reschedule or cancel?",
         f'Give us at least 24 hours notice by <a href="tel:{PHONE_E164}">phone</a> or <a href="mailto:{EMAIL}">email</a>. We reschedule at no charge. Inside 24 hours, there&rsquo;s a small fee to cover the crew&rsquo;s blocked time, and we&rsquo;ll explain the specifics when you book.'),
        ("How do I pay?",
         "Card on file, charged after each clean. No cash, no checks, no awkward end-of-job moments."),
    ]
    schema = graph(
        webpage_node(path, title, desc, kind="ContactPage", extra={"mainEntity": {"@id": BIZ_ID}}),
        breadcrumb_node(path, crumbs),
        faq_node(path, faqs),
    )
    return f"""{head(title, desc, path, schema=schema)}
{topbar()}
{header()}

{breadcrumb(crumbs)}

  <section class="hub-hero">
    <div class="container narrow">
      <div class="section-head">
        <span class="eyebrow">Contact us</span>
        <h1>Contact North Columbus Cleaning in Columbus, Ohio</h1>
        <p class="section-sub">Call, email, or send the short form below. We clean homes and offices in Columbus and the surrounding suburbs, and every quote is free.</p>
{hero_cta()}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container narrow">
      <div class="section-head">
        <span class="eyebrow">Get in touch</span>
        <h2>Phone, email, and business hours</h2>
      </div>
      <div class="table-wrap">
        <table class="data-table">
          <tbody>
            <tr><th scope="row">Business</th><td>{BRAND}</td></tr>
            <tr><th scope="row">Phone</th><td><a href="tel:{PHONE_E164}">{PHONE_DISPLAY}</a></td></tr>
            <tr><th scope="row">Email</th><td><a href="mailto:{EMAIL}">{EMAIL}</a></td></tr>
            <tr><th scope="row">Hours</th><td>{b['hours_text']}</td></tr>
            <tr><th scope="row">Address</th><td><a href="{b['maps_url']}" rel="noopener">{b['street']}, {b['city']}, {b['region']} {b['zip']}</a></td></tr>
          </tbody>
        </table>
      </div>
      <p>This is our business address, not a storefront. Crews travel to you. Check <a href="/locations">the areas we serve</a> or browse <a href="/services">our cleaning services</a>.</p>
    </div>
  </section>

{faq_html(faqs, 'Before you book: common questions')}

{cta_block(source="Contact page")}

{footer()}"""


def read_minutes(body):
    words = len(plain(body).split())
    return max(1, round(words / 230))


def nice_date(d):
    dt = datetime.date.fromisoformat(d)
    return dt.strftime("%B ") + str(dt.day) + dt.strftime(", %Y")


def blog_post(p, posts):
    path = f"/blog/{p['slug']}"
    title = p.get("seo_title") or p["title"]
    title = title_with_brand(title) if len(title) < 45 else title
    crumbs = [("/", "Home"), ("/blog", "Blog"), (None, p["title"])]
    svc = SERVICE_FOR_FORM.get(p.get("service"))
    faqs = [(f["q"], f["a"]) for f in p["faq"]]

    related = [x for x in posts if x["slug"] != p["slug"] and x.get("category") == p.get("category") and not x["legacy"]][:3]
    if len(related) < 3:
        related += [x for x in posts if x["slug"] != p["slug"] and x not in related and not x["legacy"]][: 3 - len(related)]

    updated = p["date_modified"]
    dates = (f"Published {nice_date(p['date_published'])}"
             + (f" &middot; Updated {nice_date(updated)}" if updated != p["date_published"] else ""))

    faq_section = faq_html(faqs, "Frequently asked questions") if faqs else ""
    nodes = [
        webpage_node(path, title, p["description"]),
        breadcrumb_node(path, crumbs),
        {
            "@type": "BlogPosting", "@id": url(path) + "#article", "headline": plain(p["title"])[:110],
            "description": plain(p["description"]), "datePublished": p["date_published"],
            "dateModified": updated, "image": BASE + p.get("image", "/images/clean-kitchen-breakfast-bar.jpg"),
            "author": {"@id": BIZ_ID}, "publisher": {"@id": BIZ_ID},
            "mainEntityOfPage": {"@id": url(path) + "#webpage"}, "inLanguage": "en-US",
            "articleSection": p.get("category", "Guides"),
        },
    ]
    if faqs:
        nodes.append(faq_node(path, faqs))

    svc_line = ""
    if svc:
        svc_line = f'<p>Want it handled for you? See our <a href="/services/{svc["slug"]}">{svc["label"].lower()} service</a> or <a href="/locations">find your town</a>.</p>'

    return f"""{head(title, p['description'], path, og_image=p.get('image', '/images/clean-kitchen-breakfast-bar.jpg'), schema=graph(*nodes), og_type='article')}
{topbar()}
{header()}

{breadcrumb(crumbs)}

  <section class="section">
    <div class="container">
      <article class="blog-article">
        <span class="eyebrow">{p.get('category', 'Guides')}</span>
        <h1>{p['title']}</h1>
        <p class="blog-meta">By <a href="/about">{BRAND}</a> &middot; {dates} &middot; {read_minutes(p['body'])} min read</p>
        {photo_figure(p.get('image', '/images/clean-kitchen-breakfast-bar.jpg'), priority=True)}
{p['body']}
        <aside class="about-guide">
          <h2>About this guide</h2>
          <p>Written and published by <a href="/about">{BRAND}</a>, a house and commercial cleaning service serving Columbus, Ohio and nearby suburbs. We don&rsquo;t publish our own prices; any dollar figures above are third-party market estimates, cited where they appear.</p>
          {svc_line}
        </aside>
      </article>
    </div>
  </section>

{faq_section}

  <section class="section">
    <div class="container narrow">
      <div class="section-head">
        <span class="eyebrow">Keep reading</span>
        <h2>Related guides</h2>
      </div>
{link_chips([(f"/blog/{x['slug']}", x['title']) for x in related])}
    </div>
  </section>

{cta_block(service=p.get('service'), source='Blog: ' + plain(p['title']))}

{footer()}"""


def blog_index(posts):
    path = "/blog"
    title = "Cleaning Guides & Cost Tips for Columbus, OH Homes"
    desc = ("Columbus, OH house cleaning guides: what cleaning costs, weekly vs. biweekly schedules, deep "
            "cleaning checklists, move-out tips, and how to hire a cleaner.")
    crumbs = [("/", "Home"), (None, "Blog")]
    order = ["Pricing", "Hiring a cleaner", "Scheduling", "Cleaning guides", "Home care tips"]
    sections = []
    for cat in order:
        items = [p for p in posts if p.get("category") == cat]
        if not items:
            continue
        lis = "\n".join(
            f'        <li><h3><a href="/blog/{p["slug"]}">{p["title"]}</a></h3><p>{p.get("summary") or p["description"]}</p></li>'
            for p in items)
        sections.append(f"""      <h2 class="region-head">{cat}</h2>
      <ul class="blog-list">
{lis}
      </ul>""")
    schema = graph(
        webpage_node(path, title, desc, kind="CollectionPage"),
        breadcrumb_node(path, crumbs),
        {"@type": "Blog", "@id": url(path) + "#blog", "name": f"{BRAND} cleaning guides", "url": url(path),
         "publisher": {"@id": BIZ_ID},
         "blogPost": [{"@id": url(f"/blog/{p['slug']}") + "#article"} for p in posts]},
    )
    return f"""{head(title, desc, path, schema=schema)}
{topbar()}
{header()}

{breadcrumb(crumbs)}

  <section class="section">
    <div class="container narrow">
      <div class="section-head">
        <span class="eyebrow">Blog</span>
        <h1>Cleaning Guides for Columbus, Ohio Homeowners</h1>
        <p class="section-sub">Straight answers on what cleaning costs, how often to book it, and how to hire well &mdash; written by {BRAND}. Prices quoted in these guides are published market estimates, not our prices.</p>
      </div>
{chr(10).join(sections)}
    </div>
  </section>

{cta_block(source="Blog index")}

{footer()}"""


# ============ LEGACY BLOG MIGRATION ============

def migrate_legacy_posts():
    """One-time: move hand-written blog posts into content/blog/ so the
    template renders them. Skips any post already migrated."""
    out_dir = ROOT / "content" / "blog"
    out_dir.mkdir(parents=True, exist_ok=True)
    for f in sorted((ROOT / "blog").glob("*.html")):
        if f.stem == "index" or (out_dir / f.name).exists():
            continue
        raw = f.read_text()
        data = {}
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S):
            try:
                d = json.loads(block)
            except ValueError:
                continue
            if isinstance(d, dict) and d.get("@type") == "Article":
                data = d
        h1 = re.search(r"<h1>(.*?)</h1>", raw, re.S).group(1)
        body = re.search(r"</h1>(.*?)</article>", raw, re.S).group(1).strip()
        desc = html.unescape(re.search(r'<meta name="description" content="(.*?)"', raw).group(1))
        sel = re.search(r"<option selected>(.*?)</option>", raw)
        old = sel.group(1) if sel else "Not sure yet"
        service = {"Deep cleaning": "Deep cleaning", "Residential cleaning": "House cleaning",
                   "Recurring service": "Recurring house cleaning"}.get(old, "Not sure yet")
        meta = {
            "title": html.unescape(h1),
            "seo_title": html.unescape(h1),
            "description": desc,
            "date_published": data.get("datePublished", "2026-10-21"),
            "category": "Home care tips",
            "service": service,
            "image": data.get("image", BASE + "/images/clean-kitchen-breakfast-bar.jpg").replace("https://northcolumbuscleaning.com", "").replace(BASE, ""),
            "summary": desc,
            "legacy": True,
            "faq": [],
        }
        (out_dir / f.name).write_text("<!--meta\n" + json.dumps(meta, indent=2, ensure_ascii=False) + "\n-->\n" + body + "\n")
        print(f"  migrated blog/{f.name} -> content/blog/{f.name}")


# ============ REDIRECTS ============

def redirect_map():
    """old path -> final path for every URL a rebuild has retired. Targets are
    always live pages, so there are no chains."""
    rename = {s["old_slug"]: s["slug"] for s in SERVICES if s.get("old_slug")}

    def town(slug):
        return f"/locations/{MERGED_INTO.get(slug, slug)}"

    m = {}
    # 1. Service slugs renamed in the first rebuild.
    for old, new in rename.items():
        m[f"/services/{old}"] = f"/services/{new}"
    # 2. Every service-in-town URL that ever existed. Kept ones stay; pages
    #    retired in December 2026 go to the main service page (owner's rule);
    #    pages retired earlier keep pointing at the town page.
    current_slugs = [s["slug"] for s in SERVICES]
    for old_svc in sorted(set(OLD_SERVICE_SLUGS) | set(current_slugs)):
        new_svc = rename.get(old_svc, old_svc)
        for loc in sorted(set(OLD_LOCATION_SLUGS) | {n["slug"] for n in LOCATIONS}):
            old = f"/services/{old_svc}/{loc}"
            if (new_svc, loc) in COMBOS:
                new = f"/services/{new_svc}/{loc}"
            elif (new_svc, loc) in LIVE_COMBOS_2026_12_02:
                new = f"/services/{new_svc}"
            elif old_svc in rename or (old_svc, loc) not in LIVE_COMBOS_2026_12_02:
                if (old_svc, loc) in OLD_COMBO_PAIRS:
                    new = town(loc)
                else:
                    continue  # never existed
            else:
                continue
            if new != old:
                m[old] = new
    # 3. Town pages merged into a neighbour, and the former office pages.
    for slug, target in MERGED_INTO.items():
        m[f"/locations/{slug}"] = f"/locations/{target}"
    m["/grove-city"] = town("grove-city")
    m["/easton"] = town("easton")
    # 4. Unpublished off-topic posts.
    for slug in BLOG_UNPUBLISHED:
        m[f"/blog/{slug}"] = "/blog"
    return m


# Service-in-town pages that were live before the December 3 consolidation.
LIVE_COMBOS_2026_12_02 = {
    ("deep-cleaning", x) for x in ["westerville", "dublin", "powell", "upper-arlington", "worthington", "new-albany", "hilliard", "clintonville", "grove-city", "bexley"]
} | {
    ("recurring-house-cleaning", x) for x in ["westerville", "dublin", "powell", "new-albany", "upper-arlington", "worthington", "lewis-center", "sunbury", "delaware", "gahanna"]
} | {
    ("move-in-move-out-cleaning", x) for x in ["dublin", "westerville", "hilliard", "grove-city", "clintonville", "gahanna", "polaris"]
} | {
    ("commercial-cleaning", x) for x in ["dublin", "polaris", "easton", "new-albany", "westerville", "worthington", "grove-city", "hilliard"]
} | {
    ("short-term-rental-cleaning", x) for x in ["german-village", "brewery-district", "clintonville"]
}
# Every (old service slug, town) page that existed before the first rebuild.
OLD_COMBO_PAIRS = {(s, loc) for s in OLD_SERVICE_SLUGS for loc in OLD_LOCATION_SLUGS}


MANUAL_REDIRECTS = [
    *([] if JOBBER_ENABLED else [("/book-now", "/quote")]),
    ("/manage", "/quote"), ("/login", "/quote"),
]


def write_vercel_json(rmap):
    p = ROOT / "vercel.json"
    cfg = json.loads(p.read_text())
    redirects = [
        # The vercel.app alias serves the same site; send it to the real domain.
        {"source": "/:path*", "has": [{"type": "host", "value": "northcolumbuscleaning.vercel.app"}],
         "destination": f"{BASE}/:path*", "statusCode": 301},
    ]
    redirects += [{"source": s, "destination": d, "statusCode": 301} for s, d in MANUAL_REDIRECTS]
    redirects += [{"source": s, "destination": d, "statusCode": 301} for s, d in sorted(rmap.items())]
    redirects += [{"source": f"/images/{old}{ext}", "destination": f"/images/{new}{ext}", "statusCode": 301}
                  for old, new in IMAGE_RENAMES.items() for ext in (".jpg", ".webp", "-640.webp")]
    cfg["redirects"] = redirects
    p.write_text(json.dumps(cfg, indent=2) + "\n")
    print(f"  wrote vercel.json ({len(redirects)} redirects)")


def rewrite_links(text, rmap):
    def sub(m):
        href = m.group(2)
        path, frag = (href.split("#", 1) + [""])[:2]
        if path in rmap:
            return f'{m.group(1)}"{rmap[path]}{"#" + frag if frag else ""}"'
        return m.group(0)
    return re.sub(r'(href=)"(/[^"]*)"', sub, text)


# ============ STATIC PAGES ============

def wrap_main(page):
    """Put the page's own content in <main id="main">: after the breadcrumb
    (or header) and before the footer. Idempotent."""
    if '<main id="main">' in page:
        return page
    bc = page.find('<nav class="breadcrumb"')
    anchor = page.find("</nav>", bc) + len("</nav>") if bc != -1 else page.find("</header>") + len("</header>")
    end = page.find("<footer")
    if anchor < len("</nav>") or end == -1:
        return page
    end = page.rfind("\n", 0, end) + 1
    return page[:anchor] + '\n\n  <main id="main">' + page[anchor:end] + "  </main>\n\n  " + page[end:].lstrip()


def picture_static(page):
    """<img src="...jpg"> -> <picture> with a WebP source, keeping the JPG
    as fallback. Adds width/height when missing. Idempotent."""
    def sub(m):
        tag, src = m.group(0), m.group(1)
        norm = "/" + src.lstrip("/")
        webp = webp_for(norm)
        if not webp:
            return tag
        if "width=" not in tag:
            size = img_size(norm)
            if size:
                tag = tag.replace(f'src="{src}"', f'src="{src}" width="{size[0]}" height="{size[1]}"', 1)
        return f'<picture>{webp_source(norm)}{tag}</picture>'
    return re.sub(r'<img src="([^"]+\.jpe?g)"[^>]*>', sub, page)


def refresh_sources(page):
    """Rewrite the WebP <source> in front of each photo to the current format."""
    def sub(m):
        src = "/" + m.group(2).lstrip("/")
        sizes = GALLERY_SIZES if src in GALLERY_PHOTOS else CARD_SIZES
        return (webp_source(src, sizes) or m.group(1)) + m.group(0)[len(m.group(1)):]
    return re.sub(r'(<source [^>]*type="image/webp" />)<img src="([^"]+\.jpe?g)"', sub, page)


def homepage_faqs(text):
    sec = re.search(r'<section id="faq".*?</section>', text, re.S)
    if not sec:
        return []
    return [(q.strip(), a.strip()) for q, a in
            re.findall(r"<summary>\s*<h3>(.*?)</h3>\s*</summary>\s*<p>(.*?)</p>", sec.group(0), re.S)]


def update_static_page(fname, path, rmap):
    f = ROOT / fname
    t = f.read_text()
    t = re.sub(r"https://northcolumbuscleaning\.com", BASE, t)
    t = rewrite_links(t, rmap)
    t = refresh_sources(t)
    t = re.sub(r'<nav class="nav" id="nav" aria-label="Primary">.*?</nav>', nav(), t, flags=re.S)
    if 'id="quote"' not in t:  # no form on this page: send quote links to /quote
        t = t.replace('href="#quote"', 'href="/quote"')
    t = re.sub(r'<footer class="site-footer">.*?</footer>', footer_element(), t, flags=re.S)
    # Replace every JSON-LD block with the shared graph for this page.
    t = re.sub(r'\s*<script type="application/ld\+json">.*?</script>', "", t, flags=re.S)
    title = plain(re.search(r"<title>(.*?)</title>", t, re.S).group(1))
    desc = plain(re.search(r'<meta name="description" content="(.*?)"', t).group(1))
    nodes = []
    if path == "/":
        nodes.append(webpage_node("/", title, desc, crumbs=False))
        faqs = homepage_faqs(t)
        if faqs:
            nodes.append(faq_node("/", faqs))
    else:
        label = {"/quote": "Get a free quote", "/privacy": "Privacy policy", "/sms-terms": "SMS terms"}.get(path, title)
        crumbs = [("/", "Home"), (None, label)]
        nodes.append(webpage_node(path, title, desc, kind="WebPage"))
        nodes.append(breadcrumb_node(path, crumbs))
    t = t.replace("</head>", graph(*nodes) + "\n</head>", 1)
    # GA4 (replaced wholesale so an ID change propagates).
    t = re.sub(r"\s*<!-- GA4 -->.*?<!-- /GA4 -->", "", t, flags=re.S)
    if GA4_ID:
        t = t.replace('<meta name="viewport" content="width=device-width, initial-scale=1.0" />',
                      '<meta name="viewport" content="width=device-width, initial-scale=1.0" />\n' + ga_snippet(), 1)
    if "<picture>" not in t:
        t = picture_static(t)
    t = wrap_main(t)
    if path == "/":
        # Popular areas list follows the kept town pages.
        areas = "\n".join(f'        <li><a href="/locations/{s}">{KEPT_BY_SLUG[s]["name"]}</a></li>' for s in HOME_AREAS)
        t = re.sub(r'(<section id="areas".*?<ul class="areas-list">\n).*?(      </ul>)',
                   lambda m: m.group(1) + areas + "\n" + m.group(2), t, count=1, flags=re.S)
        t = re.sub(r'see all \d+ service areas', f'see all {len(KEPT)} service-area pages', t)
    # Lead-form service options follow the current service names.
    t = re.sub(r'(<select id="[^"]*service[^"]*" name="service"[^>]*>)(.*?)(</select>)',
               lambda m: m.group(1) + "\n" + service_options(
                   (re.search(r"<option selected>(.*?)</option>", m.group(2)) or [None, None])[1]) + "\n          " + m.group(3),
               t, flags=re.S)
    f.write_text(t)
    print(f"  updated {fname}")


def fix_links_only(fname, rmap):
    f = ROOT / fname
    if not f.exists():
        return
    t = f.read_text()
    t2 = rewrite_links(re.sub(r"https://northcolumbuscleaning\.com", BASE, t), rmap)
    if t2 != t:
        f.write_text(t2)
        print(f"  fixed links in {fname}")


# ============ SITEMAPS + ROBOTS ============

MANIFEST = ROOT / "content" / "lastmod.json"


def content_text(page):
    """The words a visitor reads in the page's own content: no head, header,
    nav, footer, shared quote block, scripts, or markup. Template and footer
    changes therefore never move lastmod."""
    m = re.search(r'<main id="main">(.*?)</main>', page, re.S)
    if m:
        body = m.group(1)
    else:
        bc = page.find('<nav class="breadcrumb"')
        start = page.find("</nav>", bc) if bc != -1 else page.find("</header>")
        body = page[start:page.find("<footer")]
    body = re.sub(r'<section id="quote".*?</section>', " ", body, flags=re.S)
    body = re.sub(r"<(script|style)\b.*?</\1>", " ", body, flags=re.S)
    body = re.sub(r"<[^>]+>", " ", body)
    return re.sub(r"\s+", " ", html.unescape(body)).strip()


def content_hash(page):
    return hashlib.sha1(content_text(page).encode()).hexdigest()


def first_seen_date(rel, h):
    """Commit date when this exact content first appeared (walking back while
    the committed content still matches), or None if it was never committed."""
    log = subprocess.run(["git", "log", "--format=%H %cs", "--", rel], cwd=ROOT,
                         capture_output=True, text=True).stdout.split("\n")
    date = None
    for line in filter(None, log):
        sha, d = line.split()
        old = subprocess.run(["git", "show", f"{sha}:{rel}"], cwd=ROOT, capture_output=True, text=True)
        if old.returncode or content_hash(old.stdout) != h:
            break
        date = d
    return date


_manifest = None


def lastmod(rel):
    """Date this page's content last actually changed (see content_text)."""
    global _manifest
    if _manifest is None:
        _manifest = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    page = (ROOT / rel).read_text()
    h = content_hash(page)
    entry = _manifest.get(rel)
    if entry and entry["hash"] == h:
        return entry["lastmod"]
    if not entry:
        d = first_seen_date(rel, h) or TODAY
    else:
        d = TODAY
    _manifest[rel] = {"hash": h, "lastmod": d}
    return d


def save_manifest():
    if _manifest is not None:
        MANIFEST.write_text(json.dumps(dict(sorted(_manifest.items())), indent=1) + "\n")


def urlset(entries):
    rows = "\n".join(f"  <url>\n    <loc>{url(p)}</loc>\n    <lastmod>{lastmod(f)}</lastmod>\n  </url>"
                     for p, f in entries)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{rows}
</urlset>
"""


def write_sitemaps(posts):
    maps = {
        "sitemap-pages.xml": [("/", "index.html"), ("/about", "about.html"), ("/contact", "contact.html"), ("/quote", "quote.html"),
                              ("/privacy", "privacy.html"), ("/sms-terms", "sms-terms.html")]
                             + ([("/book-now", "book-now.html")] if JOBBER_ENABLED else []),
        "sitemap-services.xml": [("/services", "services/index.html")] +
                                [(f"/services/{s['slug']}", f"services/{s['slug']}.html") for s in SERVICES],
        "sitemap-locations.xml": [("/locations", "locations/index.html")] +
                                 [(f"/locations/{n['slug']}", f"locations/{n['slug']}.html") for n in KEPT],
        "sitemap-service-locations.xml": [(f"/services/{s}/{n}", f"services/{s}/{n}.html") for s, n in COMBOS],
        "sitemap-blog.xml": [("/blog", "blog/index.html")] +
                            [(f"/blog/{p['slug']}", f"blog/{p['slug']}.html") for p in posts],
    }
    for name, entries in maps.items():
        write(name, urlset(entries))
    index_rows = "\n".join(
        f"  <sitemap>\n    <loc>{BASE}/{name}</loc>\n    <lastmod>{max(lastmod(f) for _, f in entries)}</lastmod>\n  </sitemap>"
        for name, entries in maps.items())
    write("sitemap.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{index_rows}
</sitemapindex>
""")
    return maps


def robots():
    return f"""# North Columbus Cleaning
# Public pages are open to all search and AI crawlers (Googlebot, Bingbot,
# OAI-SearchBot, GPTBot, PerplexityBot, ClaudeBot, and others).
User-agent: *
Allow: /

# Private: the buyer's dashboard and the serverless API.
Disallow: /dashboard
Disallow: /api/

# Cleaner recruiting and onboarding. These pages are noindex; keep crawlers off them.
Disallow: /apply
Disallow: /checklist
Disallow: /onboard
Disallow: /onboarding-guide

Sitemap: {BASE}/sitemap.xml
"""


# ============ WRITE OUT ============

def write(rel, content):
    full = ROOT / rel
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(content)


def prune(keep):
    """Delete generated pages that no longer exist (they are redirected)."""
    removed = 0
    for base in ("services", "locations", "blog"):
        for f in (ROOT / base).rglob("*.html"):
            rel = f.relative_to(ROOT).as_posix()
            if rel not in keep:
                f.unlink()
                removed += 1
        for d in sorted((ROOT / base).glob("*/"), reverse=True):
            if d.is_dir() and not any(d.iterdir()):
                d.rmdir()
    for rel in ("grove-city.html", "easton.html"):
        if (ROOT / rel).exists():
            (ROOT / rel).unlink()
            removed += 1
    print(f"  removed {removed} retired pages")


def main():
    migrate_legacy_posts()
    posts = load_posts()
    posts_by_slug = {p["slug"]: p for p in posts}
    rmap = redirect_map()

    for p in posts:
        p["body"] = rewrite_links(p["body"], rmap)
        # Tables scroll inside their own box on phones instead of widening the page.
        p["body"] = re.sub(r'(<table class="data-table">.*?</table>)', r'<div class="table-wrap">\1</div>', p["body"], flags=re.S)

    keep = set()

    def out(rel, content):
        write(rel, wrap_main(content))
        keep.add(rel)

    for s in SERVICES:
        out(f"services/{s['slug']}.html", service_page(s, posts_by_slug))
    out("services/index.html", services_hub(posts_by_slug))
    for n in KEPT:
        out(f"locations/{n['slug']}.html", location_page(n, posts_by_slug))
    out("locations/index.html", locations_hub())
    for (svc, loc), c in COMBOS.items():
        out(f"services/{svc}/{loc}.html", combo_page(SERVICE_BY_SLUG[svc], LOCATION_BY_SLUG[loc], c, posts_by_slug))
    out("about.html", about_page())
    out("contact.html", contact_page())
    if JOBBER_ENABLED:
        out("book-now.html", book_now_page())
    elif (ROOT / "book-now.html").exists():
        (ROOT / "book-now.html").unlink()
        print("  removed book-now.html (Jobber booking is off)")
    for p in posts:
        out(f"blog/{p['slug']}.html", blog_post(p, posts))
    out("blog/index.html", blog_index(posts))

    prune(keep)

    for fname, path in STATIC_PAGES.items():
        update_static_page(fname, path, rmap)
    for fname in LINK_FIX_ONLY:
        fix_links_only(fname, rmap)

    write_vercel_json(rmap)
    write("robots.txt", robots())
    maps = write_sitemaps(posts)
    save_manifest()

    print(f"\nGenerated {len(SERVICES)} service pages, {len(KEPT)} location pages, "
          f"{len(COMBOS)} service-location pages, {len(posts)} blog posts, about, contact, 3 hubs; "
          f"{sum(len(v) for v in maps.values())} URLs across {len(maps)} sitemaps; {len(rmap)} redirects.")


if __name__ == "__main__":
    main()
