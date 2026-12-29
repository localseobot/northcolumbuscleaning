#!/usr/bin/env python3
"""Measure how much of each town page's body text is specific to that page.

Body text = visible text in the page between the breadcrumb and the footer,
excluding the shared quote/CTA block. A text block (paragraph, list item,
heading, FAQ question/answer, table cell) counts as shared when the same
block, with the town's name replaced by a placeholder, appears on at least
two other pages of the same kind.

    python3 scripts/uniqueness.py [locations|combos] [--json]
"""
import html, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent.parent


def body_blocks(t):
    m = re.search(r'</nav>\s*(?:</div>\s*</nav>)?(.*?)<footer', t, re.S)
    body = t
    bc = t.find('class="breadcrumb"')
    start = t.find("</nav>", bc) if bc != -1 else t.find("</header>")
    end = t.find('<footer')
    body = t[start:end]
    body = re.sub(r'<section id="quote".*?</section>', " ", body, flags=re.S)
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
    blocks = re.findall(r"<(p|li|h1|h2|h3|summary|td|th|span class=\"eyebrow\"|a class=\"[^\"]*\")[^>]*>(.*?)</(?:p|li|h1|h2|h3|summary|td|th|span|a)>", body, re.S)
    out = []
    for _, inner in blocks:
        txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", inner))).strip()
        if txt:
            out.append(txt)
    return out


def norm(txt, names):
    t = txt
    for n in names:
        t = re.sub(re.escape(n), "{T}", t, flags=re.I)
    return t.lower()


def analyse(kind):
    if kind == "locations":
        files = sorted(f for f in (ROOT / "locations").glob("*.html") if f.name != "index.html")
    else:
        files = sorted((ROOT / "services").glob("*/*.html"))
    pages = {}
    for f in files:
        t = f.read_text()
        h1 = re.search(r"<h1>(.*?)</h1>", t, re.S).group(1)
        town = re.search(r"in ([A-Z][A-Za-z .'-]+?)(?:, Columbus)?, (?:OH|Ohio)", html.unescape(h1))
        name = town.group(1) if town else f.stem.replace("-", " ").title()
        pages[f.relative_to(ROOT).as_posix()] = (name, body_blocks(t))
    counts = Counter()
    normed = {}
    for p, (name, blocks) in pages.items():
        nb = [norm(b, [name]) for b in blocks]
        normed[p] = nb
        for b in set(nb):
            counts[b] += 1
    result = {}
    for p, (name, blocks) in pages.items():
        total = uniq = 0
        for b, nbk in zip(blocks, normed[p]):
            w = len(b.split())
            total += w
            if counts[nbk] < 3:  # appears on this page and at most one other
                uniq += w
        result[p] = {"town": name, "words": total, "unique_words": uniq,
                     "unique_pct": round(100 * uniq / total) if total else 0}
    return result


if __name__ == "__main__":
    kind = sys.argv[1] if len(sys.argv) > 1 else "locations"
    r = analyse(kind)
    if "--json" in sys.argv:
        print(json.dumps(r, indent=1))
    else:
        for p, d in sorted(r.items(), key=lambda x: x[1]["unique_pct"]):
            print(f"{d['unique_pct']:3d}% unique  {d['words']:5d} words  {p}")
        avg = sum(d["unique_pct"] for d in r.values()) / len(r)
        print(f"average unique: {avg:.0f}% across {len(r)} pages")
