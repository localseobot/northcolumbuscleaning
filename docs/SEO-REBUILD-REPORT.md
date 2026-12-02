# SEO rebuild report: northcolumbuscleaning.com

December 2, 2026. Branch `claude/happy-wozniak-k3tgm4`, [pull request #20](https://github.com/localseobot/northcolumbuscleaning/pull/20).

No ranking, traffic, or lead results are claimed here; nothing has been measured yet. Search Console data could not be read during this work (the AdLoop workspace is limited to one Search Console property), so page-consolidation decisions were made on search intent and site age, not on per-page traffic.

## 1. Changes implemented

- **Architecture:** three pillars (core services, service areas, service-in-town pages). Every sitemap URL is within 2 clicks of the homepage. Visible breadcrumbs with matching BreadcrumbList schema.
- **Canonical host:** all canonicals, sitemaps, schema, Open Graph tags, and robots.txt now use `https://www.northcolumbuscleaning.com`. The apex domain redirects to www on Vercel, so the old canonicals pointed at a redirect.
- **Business entity:** one `HouseholdCleaningService` node (`/#business`) on every page, with the Google Business Profile's name, address (832 Callaway Ln, Sunbury, OH 43074), phone, hours, map link, geo, service areas, and offer catalog. No per-city business entities. No ratings or review markup.
- **Footer:** every public page shows the business address (linked to the Google Business Profile), phone, hours, email, and the Google Maps embed. The Get a Quote page had none of these before.
- **Pricing:** no company prices. Service pages and guides show third-party market estimates (HomeAdvisor, Angi, HomeGuide, ISSA), each attributed and labelled. README rule updated.
- **Lead tracking:** leads now include the first landing page, referrer, and UTM/gclid tags. `phone_click` and `generate_lead` events are pushed to `window.dataLayer` (and `gtag` if installed). Existing GHL lead flow, tests (55 passing), and call tracking are unchanged.
- **Performance:** images recompressed from 4.4 MB to 2.9 MB in total, with width/height on generated images, lazy-loading below the fold, and `fetchpriority` on hero images. Blog inline CSS moved into styles.css.
- **Mobile:** fixed a pre-existing footer layout bug that made every page scroll sideways on phones. Tables scroll inside their own box.
- **QA tooling:** `scripts/qa-site.py` checks links, H1s, titles, descriptions, canonicals, JSON-LD, FAQ visibility, sitemaps, redirects, orphans, and click depth.

## 2. New pages created

- `/about`
- Service areas (10): `/locations/sunbury`, `/locations/galena`, `/locations/grandview-heights`, `/locations/bexley`, `/locations/plain-city`, `/locations/blacklick`, `/locations/pickerington`, `/locations/reynoldsburg`, `/locations/pataskala`, `/locations/easton`
- Service-in-town pages that did not exist before: `/services/commercial-cleaning/easton`, plus 10 recurring pages now under `/services/recurring-house-cleaning/`
- Guides (15):
  - `/blog/best-house-cleaning-companies-columbus-ohio` (Best House Cleaning Companies in Columbus, Ohio)
  - `/blog/commercial-cleaning-cost-columbus` (How Much Does Commercial Cleaning Cost in Columbus?)
  - `/blog/deep-cleaning-cost-columbus-ohio` (How Much Does Deep Cleaning Cost in Columbus, Ohio?)
  - `/blog/house-cleaning-cost-columbus-ohio` (How Much Does House Cleaning Cost in Columbus, Ohio?)
  - `/blog/how-often-should-you-have-your-house-cleaned` (How Often Should You Have Your House Professionally Cleaned?)
  - `/blog/how-to-choose-a-house-cleaner-columbus` (How to Choose a Trustworthy House Cleaner in Columbus)
  - `/blog/how-to-prepare-for-a-house-cleaning-service` (How to Prepare Your Home for a Professional Cleaning Service)
  - `/blog/independent-house-cleaner-vs-cleaning-company` (Independent House Cleaner vs. Professional Cleaning Company)
  - `/blog/is-hiring-a-house-cleaner-worth-it` (Is Hiring a House Cleaner Worth It?)
  - `/blog/move-out-cleaning-checklist-columbus-renters` (A Complete Move-Out Cleaning Checklist for Columbus Renters)
  - `/blog/move-out-cleaning-cost-columbus` (How Much Does Move-Out Cleaning Cost in Columbus?)
  - `/blog/recurring-house-cleaning-cost` (How Much Does Recurring House Cleaning Cost?)
  - `/blog/standard-cleaning-vs-deep-cleaning` (Standard Cleaning vs. Deep Cleaning: What's the Difference?)
  - `/blog/weekly-vs-biweekly-house-cleaning` (Weekly vs. Biweekly House Cleaning: Which Is Right for You?)
  - `/blog/what-is-included-in-deep-cleaning` (What Is Included in a Professional Deep Cleaning?)

## 3. Existing pages improved

- Homepage: title and description, service cards, priority service areas (including new towns), cost-guide links, About link, and a location FAQ.
- 6 service pages: checklists, best-for, pricing factors and market estimates, FAQs, service areas, related services, and guides. Retitled around commercial keywords.
- 26 existing service-area pages: rewritten around "House cleaning services in [town]", with local housing notes, common needs, local FAQs, nearby areas, and guides. Unverifiable per-town claims ("we clean here weekly") removed.
- 27 retained service-in-town pages, rewritten with unique local copy and FAQs.
- 8 older blog posts moved onto the shared template, with shorter titles and descriptions. This also fixes a stray `</script>` in each.
- Services hub (comparison table), service-areas hub (grouped by region), blog index (grouped by topic).
- Quote, privacy, and SMS-terms pages: shared nav, footer, structured data, and www URLs.

## 4. Pages consolidated or removed

| Removed | Merged into | Why |
|---|---|---|
| `/services/residential-cleaning` | `/services/house-cleaning` | "House cleaning" is the term searchers use; the site is young, so there is little equity at risk |
| `/services/recurring-service` | `/services/recurring-house-cleaning` | The old slug did not name the service |
| 26 `/services/residential-cleaning/<town>` | `/locations/<town>` | The same intent as the town page (house cleaning in that town) |
| 26 `/services/recurring-service/<town>` | 10 kept under the new slug; 16 to `/locations/<town>` | Kept only towns with recurring-cleaning demand and local copy |
| Thin deep, move-out, commercial, and Airbnb town pages (75) | `/locations/<town>` | Templated copy with only the city name changed |
| `/grove-city` | `/locations/grove-city` | Unstaffed "office" page that duplicated the town page |
| `/easton` | `/locations/easton` (new) | Unstaffed "office" page |

Kept on purpose: `/services/short-term-rental-cleaning`. The title and H1 target "Airbnb cleaning"; the URL still covers VRBO and mid-term rentals, so changing it would gain little.

## 5. Complete redirect map (141 rules, all 301)

Also: any request to `northcolumbuscleaning.vercel.app` redirects to the same path on www.

| From | To |
|---|---|
| `/book-now` | `/quote` |
| `/apply` | `/` |
| `/checklist` | `/` |
| `/onboard` | `/` |
| `/onboarding-guide` | `/` |
| `/manage` | `/quote` |
| `/login` | `/quote` |
| `/easton` | `/locations/easton` |
| `/grove-city` | `/locations/grove-city` |
| `/services/commercial-cleaning/ashville` | `/locations/ashville` |
| `/services/commercial-cleaning/brewery-district` | `/locations/brewery-district` |
| `/services/commercial-cleaning/canal-winchester` | `/locations/canal-winchester` |
| `/services/commercial-cleaning/clintonville` | `/locations/clintonville` |
| `/services/commercial-cleaning/commercial-point` | `/locations/commercial-point` |
| `/services/commercial-cleaning/delaware` | `/locations/delaware` |
| `/services/commercial-cleaning/gahanna` | `/locations/gahanna` |
| `/services/commercial-cleaning/german-village` | `/locations/german-village` |
| `/services/commercial-cleaning/groveport` | `/locations/groveport` |
| `/services/commercial-cleaning/harrisburg` | `/locations/harrisburg` |
| `/services/commercial-cleaning/lewis-center` | `/locations/lewis-center` |
| `/services/commercial-cleaning/lithopolis` | `/locations/lithopolis` |
| `/services/commercial-cleaning/lockbourne` | `/locations/lockbourne` |
| `/services/commercial-cleaning/merion-village` | `/locations/merion-village` |
| `/services/commercial-cleaning/obetz` | `/locations/obetz` |
| `/services/commercial-cleaning/powell` | `/locations/powell` |
| `/services/commercial-cleaning/schumacher-place` | `/locations/schumacher-place` |
| `/services/commercial-cleaning/upper-arlington` | `/locations/upper-arlington` |
| `/services/commercial-cleaning/urbancrest` | `/locations/urbancrest` |
| `/services/deep-cleaning/ashville` | `/locations/ashville` |
| `/services/deep-cleaning/brewery-district` | `/locations/brewery-district` |
| `/services/deep-cleaning/canal-winchester` | `/locations/canal-winchester` |
| `/services/deep-cleaning/commercial-point` | `/locations/commercial-point` |
| `/services/deep-cleaning/delaware` | `/locations/delaware` |
| `/services/deep-cleaning/gahanna` | `/locations/gahanna` |
| `/services/deep-cleaning/german-village` | `/locations/german-village` |
| `/services/deep-cleaning/groveport` | `/locations/groveport` |
| `/services/deep-cleaning/harrisburg` | `/locations/harrisburg` |
| `/services/deep-cleaning/lewis-center` | `/locations/lewis-center` |
| `/services/deep-cleaning/lithopolis` | `/locations/lithopolis` |
| `/services/deep-cleaning/lockbourne` | `/locations/lockbourne` |
| `/services/deep-cleaning/merion-village` | `/locations/merion-village` |
| `/services/deep-cleaning/obetz` | `/locations/obetz` |
| `/services/deep-cleaning/polaris` | `/locations/polaris` |
| `/services/deep-cleaning/schumacher-place` | `/locations/schumacher-place` |
| `/services/deep-cleaning/urbancrest` | `/locations/urbancrest` |
| `/services/move-in-move-out-cleaning/ashville` | `/locations/ashville` |
| `/services/move-in-move-out-cleaning/brewery-district` | `/locations/brewery-district` |
| `/services/move-in-move-out-cleaning/canal-winchester` | `/locations/canal-winchester` |
| `/services/move-in-move-out-cleaning/commercial-point` | `/locations/commercial-point` |
| `/services/move-in-move-out-cleaning/delaware` | `/locations/delaware` |
| `/services/move-in-move-out-cleaning/german-village` | `/locations/german-village` |
| `/services/move-in-move-out-cleaning/groveport` | `/locations/groveport` |
| `/services/move-in-move-out-cleaning/harrisburg` | `/locations/harrisburg` |
| `/services/move-in-move-out-cleaning/lewis-center` | `/locations/lewis-center` |
| `/services/move-in-move-out-cleaning/lithopolis` | `/locations/lithopolis` |
| `/services/move-in-move-out-cleaning/lockbourne` | `/locations/lockbourne` |
| `/services/move-in-move-out-cleaning/merion-village` | `/locations/merion-village` |
| `/services/move-in-move-out-cleaning/new-albany` | `/locations/new-albany` |
| `/services/move-in-move-out-cleaning/obetz` | `/locations/obetz` |
| `/services/move-in-move-out-cleaning/powell` | `/locations/powell` |
| `/services/move-in-move-out-cleaning/schumacher-place` | `/locations/schumacher-place` |
| `/services/move-in-move-out-cleaning/upper-arlington` | `/locations/upper-arlington` |
| `/services/move-in-move-out-cleaning/urbancrest` | `/locations/urbancrest` |
| `/services/move-in-move-out-cleaning/worthington` | `/locations/worthington` |
| `/services/recurring-service` | `/services/recurring-house-cleaning` |
| `/services/recurring-service/ashville` | `/locations/ashville` |
| `/services/recurring-service/brewery-district` | `/locations/brewery-district` |
| `/services/recurring-service/canal-winchester` | `/locations/canal-winchester` |
| `/services/recurring-service/clintonville` | `/locations/clintonville` |
| `/services/recurring-service/commercial-point` | `/locations/commercial-point` |
| `/services/recurring-service/delaware` | `/services/recurring-house-cleaning/delaware` |
| `/services/recurring-service/dublin` | `/services/recurring-house-cleaning/dublin` |
| `/services/recurring-service/gahanna` | `/services/recurring-house-cleaning/gahanna` |
| `/services/recurring-service/german-village` | `/locations/german-village` |
| `/services/recurring-service/grove-city` | `/locations/grove-city` |
| `/services/recurring-service/groveport` | `/locations/groveport` |
| `/services/recurring-service/harrisburg` | `/locations/harrisburg` |
| `/services/recurring-service/hilliard` | `/locations/hilliard` |
| `/services/recurring-service/lewis-center` | `/services/recurring-house-cleaning/lewis-center` |
| `/services/recurring-service/lithopolis` | `/locations/lithopolis` |
| `/services/recurring-service/lockbourne` | `/locations/lockbourne` |
| `/services/recurring-service/merion-village` | `/locations/merion-village` |
| `/services/recurring-service/new-albany` | `/services/recurring-house-cleaning/new-albany` |
| `/services/recurring-service/obetz` | `/locations/obetz` |
| `/services/recurring-service/polaris` | `/locations/polaris` |
| `/services/recurring-service/powell` | `/services/recurring-house-cleaning/powell` |
| `/services/recurring-service/schumacher-place` | `/locations/schumacher-place` |
| `/services/recurring-service/upper-arlington` | `/services/recurring-house-cleaning/upper-arlington` |
| `/services/recurring-service/urbancrest` | `/locations/urbancrest` |
| `/services/recurring-service/westerville` | `/services/recurring-house-cleaning/westerville` |
| `/services/recurring-service/worthington` | `/services/recurring-house-cleaning/worthington` |
| `/services/residential-cleaning` | `/services/house-cleaning` |
| `/services/residential-cleaning/ashville` | `/locations/ashville` |
| `/services/residential-cleaning/brewery-district` | `/locations/brewery-district` |
| `/services/residential-cleaning/canal-winchester` | `/locations/canal-winchester` |
| `/services/residential-cleaning/clintonville` | `/locations/clintonville` |
| `/services/residential-cleaning/commercial-point` | `/locations/commercial-point` |
| `/services/residential-cleaning/delaware` | `/locations/delaware` |
| `/services/residential-cleaning/dublin` | `/locations/dublin` |
| `/services/residential-cleaning/gahanna` | `/locations/gahanna` |
| `/services/residential-cleaning/german-village` | `/locations/german-village` |
| `/services/residential-cleaning/grove-city` | `/locations/grove-city` |
| `/services/residential-cleaning/groveport` | `/locations/groveport` |
| `/services/residential-cleaning/harrisburg` | `/locations/harrisburg` |
| `/services/residential-cleaning/hilliard` | `/locations/hilliard` |
| `/services/residential-cleaning/lewis-center` | `/locations/lewis-center` |
| `/services/residential-cleaning/lithopolis` | `/locations/lithopolis` |
| `/services/residential-cleaning/lockbourne` | `/locations/lockbourne` |
| `/services/residential-cleaning/merion-village` | `/locations/merion-village` |
| `/services/residential-cleaning/new-albany` | `/locations/new-albany` |
| `/services/residential-cleaning/obetz` | `/locations/obetz` |
| `/services/residential-cleaning/polaris` | `/locations/polaris` |
| `/services/residential-cleaning/powell` | `/locations/powell` |
| `/services/residential-cleaning/schumacher-place` | `/locations/schumacher-place` |
| `/services/residential-cleaning/upper-arlington` | `/locations/upper-arlington` |
| `/services/residential-cleaning/urbancrest` | `/locations/urbancrest` |
| `/services/residential-cleaning/westerville` | `/locations/westerville` |
| `/services/residential-cleaning/worthington` | `/locations/worthington` |
| `/services/short-term-rental-cleaning/ashville` | `/locations/ashville` |
| `/services/short-term-rental-cleaning/canal-winchester` | `/locations/canal-winchester` |
| `/services/short-term-rental-cleaning/commercial-point` | `/locations/commercial-point` |
| `/services/short-term-rental-cleaning/delaware` | `/locations/delaware` |
| `/services/short-term-rental-cleaning/dublin` | `/locations/dublin` |
| `/services/short-term-rental-cleaning/gahanna` | `/locations/gahanna` |
| `/services/short-term-rental-cleaning/grove-city` | `/locations/grove-city` |
| `/services/short-term-rental-cleaning/groveport` | `/locations/groveport` |
| `/services/short-term-rental-cleaning/harrisburg` | `/locations/harrisburg` |
| `/services/short-term-rental-cleaning/hilliard` | `/locations/hilliard` |
| `/services/short-term-rental-cleaning/lewis-center` | `/locations/lewis-center` |
| `/services/short-term-rental-cleaning/lithopolis` | `/locations/lithopolis` |
| `/services/short-term-rental-cleaning/lockbourne` | `/locations/lockbourne` |
| `/services/short-term-rental-cleaning/merion-village` | `/locations/merion-village` |
| `/services/short-term-rental-cleaning/new-albany` | `/locations/new-albany` |
| `/services/short-term-rental-cleaning/obetz` | `/locations/obetz` |
| `/services/short-term-rental-cleaning/polaris` | `/locations/polaris` |
| `/services/short-term-rental-cleaning/powell` | `/locations/powell` |
| `/services/short-term-rental-cleaning/schumacher-place` | `/locations/schumacher-place` |
| `/services/short-term-rental-cleaning/upper-arlington` | `/locations/upper-arlington` |
| `/services/short-term-rental-cleaning/urbancrest` | `/locations/urbancrest` |
| `/services/short-term-rental-cleaning/westerville` | `/locations/westerville` |
| `/services/short-term-rental-cleaning/worthington` | `/locations/worthington` |

## 6. Sitemap structure

`/sitemap.xml` is a sitemap index, referenced from robots.txt:

| Sitemap | URLs |
|---|---|
| `/sitemap-pages.xml` | 5 (home, about, quote, privacy, SMS terms) |
| `/sitemap-services.xml` | 7 (hub + 6 services) |
| `/sitemap-locations.xml` | 37 (hub + 36 areas) |
| `/sitemap-service-locations.xml` | 38 |
| `/sitemap-blog.xml` | 24 (index + 23 posts) |

Each file lists `loc` and `lastmod` only (no `priority` or `changefreq`). `lastmod` is the file's last commit date. Every URL returns 200, is indexable, and has a self-referencing canonical; the QA script enforces this.

## 7. Technical SEO issues resolved

- Canonicals, sitemaps, and schema pointed at the non-www host, which redirects.
- 156 templated service-in-town pages (doorway risk) cut to 38 with unique copy.
- Keyword cannibalization: town pages vs. residential-in-town pages, and `/grove-city` vs. `/locations/grove-city`.
- Business schema listed "Columbus" as the address, not matching the Google Business Profile (Sunbury). It now matches, everywhere.
- Footer NAP and map were missing on the quote page; the address now links to the Google Business Profile.
- A duplicate `</script>` tag in every blog post.
- Blog titles and descriptions too long to display in full in search results.
- Phone-width horizontal scrolling on every page (footer grid).
- The `vercel.app` duplicate host now redirects to the real domain.
- robots.txt now blocks `/api/` and points at the sitemap index.
- Footer reduced from 26 area links to 12 priority areas.

QA result: `python3 scripts/qa-site.py` reports 0 errors across 111 indexable pages. Max click depth 2, no orphans, no broken internal links, no redirect chains, unique titles and descriptions, one H1 per page, valid JSON-LD with resolvable IDs, and FAQ schema text visible on the page. Redirects and pages were spot-checked on the Vercel preview.

## 8. Remaining issues requiring owner input

1. **Grove City and Easton Google Business Profiles.** Their landing pages now redirect to service-area pages that say there is no office there. Google only allows a profile at a virtual or coworking address if it is staffed during business hours. Decide whether to remove those profiles or update their website links. Their numbers, (380) 233-6057 and (380) 227-3766, no longer appear on the site.
2. **Competitor guide.** `/blog/best-house-cleaning-companies-columbus-ohio` was researched through search-result text, because direct page fetches were blocked. Click each of the 7 company links once to confirm the details.
3. **Price sources.** The figures were confirmed through search-result quotes of each source page, not by loading the pages directly. Re-check them once a year, or replace them with partner-approved prices if you ever choose to publish your own.
4. **Authorship.** Guides are credited to North Columbus Cleaning (organization). Add a named author or reviewer only if a real person is willing to be named.
5. **Hours and profiles.** Confirm Mon–Sat 7am–7pm matches the Google Business Profile. Send any real social profiles to add to the schema `sameAs` list.
6. **Owner photo.** The homepage references `images/owner-placeholder.jpg`, which does not exist. Add a real photo or remove the block.
7. **Analytics.** No GA4 or Tag Manager is installed. The new `dataLayer` events start reporting as soon as one is added.
8. **Search Console.** Not readable here (see the note at the top). Submit the new `/sitemap.xml` after merge.
9. **Legacy files.** `apply.html`, `book-now.html`, `checklist.html`, `login.html`, `manage.html`, `onboard.html`, and `onboarding-guide.html` are never served (already redirected) and are safe to delete.
10. **Off-topic posts.** The siding, paver patio, deck, and pool posts are off-topic for a cleaning site. They are kept, unchanged in substance.

## 9. Recommended next steps

1. Merge, then submit `https://www.northcolumbuscleaning.com/sitemap.xml` in Search Console and request indexing for the homepage, 6 service pages, and priority towns.
2. Resolve the Grove City and Easton profiles (item 8.1). Make sure the Sunbury profile's website link is the www homepage.
3. Keep earning real Google reviews and photos of real jobs on the Sunbury profile.
4. Build consistent citations (name, address, and phone exactly as in the footer) on the major directories.
5. After 6–8 weeks of Search Console data, add service-in-town pages only where queries show demand, with new local copy (add them to `COMBOS` in `scripts/site_data.py`).
6. Install GA4 or Tag Manager to turn the new `phone_click` and `generate_lead` events into landing-page conversion reports.
