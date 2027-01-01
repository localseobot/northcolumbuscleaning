#!/usr/bin/env python3
"""Static SEO QA for the built site. Run after generate-pages.py:

    python3 scripts/qa-site.py

Checks every indexable page for: one <h1>, unique title and description,
self-referencing www canonical, parseable JSON-LD with resolvable @id refs,
FAQ schema that matches visible text, internal links that resolve to real
pages (not redirects), image alt text, files and
dimensions, heading order, sitemap integrity, redirect chains,
orphans, and click depth from the homepage. Exits non-zero on errors.
"""
import html
import json
import re
import sys
from collections import deque
from pathlib import Path

ROOT = Path(__file__).parent.parent
BASE = "https://www.northcolumbuscleaning.com"
errors, warnings = [], []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def path_to_file(p):
    p = p.split("#")[0].split("?")[0].rstrip("/") or "/"
    if p == "/":
        return ROOT / "index.html"
    f = ROOT / (p.lstrip("/") + ".html")
    if f.exists():
        return f
    idx = ROOT / p.lstrip("/") / "index.html"
    return idx if idx.exists() else None


def file_to_path(f):
    rel = f.relative_to(ROOT).as_posix()[:-5]
    if rel == "index":
        return "/"
    if rel.endswith("/index"):
        rel = rel[:-6]
    return "/" + rel


cfg = json.loads((ROOT / "vercel.json").read_text())
redirects = {r["source"]: r["destination"] for r in cfg["redirects"] if "has" not in r}

# Redirect sanity: no chains, every destination is a real page or file.
for src, dst in redirects.items():
    if dst in redirects:
        err(f"redirect chain: {src} -> {dst} -> {redirects[dst]}")
    if not path_to_file(dst) and not (ROOT / dst.lstrip("/")).is_file():
        err(f"redirect target missing: {src} -> {dst}")
    if path_to_file(src) and src != "/":
        warn(f"redirected URL still has a file (never served; safe to delete): {src}")

pages = {}
for f in sorted(ROOT.rglob("*.html")):
    rel = f.relative_to(ROOT).as_posix()
    if rel.startswith(("node_modules/", ".git/", "content/", "docs/", "api/", "mcp-ghl/")):
        continue
    t = f.read_text()
    robots = re.search(r'<meta name="robots" content="([^"]*)"', t)
    if file_to_path(f) in redirects:
        continue  # Vercel applies redirects before the filesystem: never served
    pages[file_to_path(f)] = {"file": rel, "text": t,
                               "index": not (robots and "noindex" in robots.group(1))}

indexable = {p: d for p, d in pages.items() if d["index"] and p not in redirects}
titles, descs = {}, {}
links_to = {p: set() for p in pages}

for p, d in pages.items():
    t = d["text"]
    for href in re.findall(r'href="(/[^"#?]*)', t):
        href = href.rstrip("/") or "/"
        if href.startswith(("/api/", "/images/", "/styles", "/script", "/site.web")) or href.endswith((".xml", ".txt", ".pdf", ".svg", ".png", ".jpg", ".ico")):
            continue
        if href in redirects:
            err(f"{d['file']}: links to redirected URL {href} (-> {redirects[href]})")
        elif not path_to_file(href):
            err(f"{d['file']}: broken internal link {href}")
        else:
            links_to.setdefault(href, set()).add(p)
    # Jump links must land on a real section (a "#" that goes nowhere is a dead link).
    # A bare "#" on a link with its own id is a button wired up by script.
    for tag, path, frag in set(re.findall(r'(<a\b[^>]*href="(/[^"#?]*)?#([^"]*)"[^>]*>)', t)):
        if not frag and re.search(r'\bid="', tag):
            continue
        target = pages.get((path.rstrip("/") or "/") if path else p)
        if target and (not frag or not re.search(rf'\bid="{re.escape(frag)}"', target["text"])):
            err(f"{d['file']}: jump link {path}#{frag} goes nowhere")

    if not d["index"]:
        continue
    h1s = re.findall(r"<h1[\s>]", t)
    if len(h1s) != 1:
        err(f"{d['file']}: {len(h1s)} <h1> tags")
    title = html.unescape(re.search(r"<title>(.*?)</title>", t, re.S).group(1)).strip()
    desc_m = re.search(r'<meta name="description" content="([^"]*)"', t)
    desc = html.unescape(desc_m.group(1)) if desc_m else ""
    if not desc:
        err(f"{d['file']}: missing meta description")
    if len(title) > 65:
        warn(f"{d['file']}: title {len(title)} chars: {title}")
    if len(desc) > 165:
        warn(f"{d['file']}: description {len(desc)} chars")
    titles.setdefault(title, []).append(d["file"])
    descs.setdefault(desc, []).append(d["file"])
    canon = re.search(r'<link rel="canonical" href="([^"]*)"', t)
    want = BASE + p if p != "/" else BASE + "/"
    if not canon or canon.group(1) != want:
        err(f"{d['file']}: canonical {canon.group(1) if canon else None} != {want}")
    if re.search(r"https://northcolumbuscleaning\.com", t):
        err(f"{d['file']}: non-www absolute URL present")
    for im in re.findall(r"<img\b[^>]*>", t):
        if not re.search(r'alt="[^"]+"', im):
            err(f"{d['file']}: image without alt: {im[:80]}")
        src = re.search(r'src="([^"]+)"', im).group(1)
        if not src.startswith(("http", "data:")) and not (ROOT / src.lstrip("/")).exists():
            err(f"{d['file']}: image file missing: {src}")
        if not (re.search(r'\bwidth="\d+"', im) and re.search(r'\bheight="\d+"', im)):
            err(f"{d['file']}: image without width/height: {src}")
    for srcset in re.findall(r'srcset="([^"]+)"', t):
        for part in srcset.split(","):
            if not (ROOT / part.split()[0].lstrip("/")).exists():
                err(f"{d['file']}: image file missing: {part.split()[0]}")
    # Heading levels never skip down (footer column titles are H6 by design).
    levels = [int(x) for x in re.findall(r"<h([1-6])[\s>]", t[:t.find('<footer class="site-footer"')])]
    if any(b - a > 1 for a, b in zip(levels, levels[1:])):
        err(f"{d['file']}: heading level skipped: {levels}")
    # Structured data
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)
    if not blocks:
        err(f"{d['file']}: no JSON-LD")
    ids, refs, types = set(), set(), []
    for b in blocks:
        try:
            data = json.loads(b)
        except ValueError as e:
            err(f"{d['file']}: JSON-LD parse error {e}")
            continue

        def walk(o):
            if isinstance(o, dict):
                if "@id" in o and len(o) > 1:
                    ids.add(o["@id"])
                elif "@id" in o:
                    refs.add(o["@id"])
                if "@type" in o:
                    types.append(o["@type"])
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(data)
        for node in data.get("@graph", [data]):
            if node.get("@type") == "FAQPage":
                visible = html.unescape(re.sub(r"<[^>]+>", "", t))
                visible = re.sub(r"\s+", " ", visible)
                for q in node["mainEntity"]:
                    if q["name"] not in visible:
                        err(f"{d['file']}: FAQ question not visible: {q['name'][:60]}")
                    if q["acceptedAnswer"]["text"][:60] not in visible:
                        err(f"{d['file']}: FAQ answer not visible: {q['acceptedAnswer']['text'][:60]}")
    page_url = want
    for r in refs - ids:
        # Same-page and site-level nodes must resolve; refs to other pages are fine.
        if r.split("#")[0] in (page_url, BASE + "/") or r.startswith(page_url + "#"):
            err(f"{d['file']}: unresolved @id {r}")
    if "HouseholdCleaningService" not in str(types):
        err(f"{d['file']}: no LocalBusiness (HouseholdCleaningService) schema")
    h2s = [re.sub(r"<[^>]+>", "", x).strip().lower() for x in re.findall(r"<h2[^>]*>(.*?)</h2>", t, re.S)]
    dup = {x for x in h2s if h2s.count(x) > 1}
    if dup:
        err(f"{d['file']}: duplicate H2 {sorted(dup)}")
    if "googletagmanager.com/gtag/js" not in t:
        warn(f"{d['file']}: no GA4 tag")
    if "google.com/maps/embed" not in t:
        err(f"{d['file']}: footer map embed missing")
    if "832 Callaway Ln" not in t:
        err(f"{d['file']}: business address missing")

for title, files in titles.items():
    if len(files) > 1:
        err(f"duplicate title '{title}': {files}")
for desc, files in descs.items():
    if len(files) > 1:
        err(f"duplicate description: {files}")

# Sitemaps: well-formed XML in the sitemaps.org schema, W3C dates, < 50k URLs.
import xml.etree.ElementTree as ET
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
try:
    root = ET.parse(ROOT / "sitemap.xml").getroot()
    if root.tag != NS + "sitemapindex":
        err("sitemap.xml is not a <sitemapindex> in the sitemaps.org namespace")
    for sm in root.findall(NS + "sitemap"):
        loc = sm.findtext(NS + "loc")
        child = ET.parse(ROOT / loc.replace(BASE + "/", "")).getroot()
        if child.tag != NS + "urlset":
            err(f"{loc}: not a <urlset>")
        urls = child.findall(NS + "url")
        if len(urls) > 50000:
            err(f"{loc}: over 50,000 URLs")
        for u in urls:
            for tag in u:
                if tag.tag not in (NS + "loc", NS + "lastmod"):
                    err(f"{loc}: unexpected <{tag.tag.replace(NS, '')}>")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", u.findtext(NS + "lastmod") or ""):
                err(f"{loc}: bad lastmod for {u.findtext(NS + 'loc')}")
            if not (u.findtext(NS + "loc") or "").startswith(BASE + "/"):
                err(f"{loc}: loc not on {BASE}")
except ET.ParseError as e:
    err(f"sitemap XML parse error: {e}")

idx = (ROOT / "sitemap.xml").read_text()
sitemap_urls = set()
for sm in re.findall(r"<loc>(.*?)</loc>", idx):
    f = ROOT / sm.replace(BASE + "/", "")
    if not f.exists():
        err(f"sitemap index points at missing {sm}")
        continue
    body = f.read_text()
    if "<priority>" in body or "<changefreq>" in body:
        err(f"{f.name}: has priority/changefreq")
    for loc in re.findall(r"<loc>(.*?)</loc>", body):
        p = loc.replace(BASE, "") or "/"
        sitemap_urls.add(p)
        if p in redirects:
            err(f"{f.name}: redirected URL in sitemap {loc}")
        elif p not in pages:
            err(f"{f.name}: URL without a page {loc}")
        elif not pages[p]["index"]:
            err(f"{f.name}: noindex URL in sitemap {loc}")
for p in indexable:
    if p not in sitemap_urls:
        warn(f"indexable page not in sitemap: {p}")

# Orphans and click depth (BFS over internal links from the homepage)
graph = {p: set() for p in pages}
for p, d in pages.items():
    for href in re.findall(r'href="(/[^"#?]*)', d["text"]):
        href = href.rstrip("/") or "/"
        if href in pages:
            graph[p].add(href)
depth = {"/": 0}
q = deque(["/"])
while q:
    cur = q.popleft()
    for nxt in graph[cur]:
        if nxt not in depth:
            depth[nxt] = depth[cur] + 1
            q.append(nxt)
for p in sitemap_urls:
    if p not in depth:
        err(f"orphan (unreachable from homepage): {p}")
    elif depth[p] > 3:
        warn(f"click depth {depth[p]}: {p}")
    if p != "/" and not (links_to.get(p, set()) - {p}):
        err(f"no internal links point to {p}")

print(f"Pages scanned: {len(pages)} ({len(indexable)} indexable); sitemap URLs: {len(sitemap_urls)}; redirects: {len(redirects)}")
print(f"Max click depth: {max(depth[p] for p in sitemap_urls if p in depth)}")
for w in warnings:
    print("WARN ", w)
for e in errors:
    print("ERROR", e)
print(f"\n{len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
