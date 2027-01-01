# North Columbus Cleaning

A local lead-generation business. The site and the phone number produce
cleaning leads in the North Columbus, OH suburbs, and those leads are sold —
exclusively — to one cleaning company.

We do not perform cleanings. The public site still presents as a cleaning
company, because that is what makes a homeowner call or fill in the form.
Everything behind it exists to capture that enquiry, hand it to the buyer
within seconds, and prove what was delivered.

## The public site quotes no prices

Because we do not do the work, we cannot promise what it costs. No page,
form, popup, or meta description may show **our** price, a discount
percentage, or an "instant price" to a homeowner.

The one exception (owner decision, December 2026): service pages and cost
guides may show **published third-party market estimates** (HomeAdvisor,
Angi, HomeGuide, ISSA) so the site can answer "how much does it cost"
searches. Every such figure must come from `PRICE_SOURCES` in
`scripts/site_data.py` (or the cited sources section of a guide), be
attributed where it appears, and be labelled as a market estimate, not a
North Columbus Cleaning price. The site's only job is to
produce **a phone call or a short form fill**; the buyer quotes the job on
the call back.

That rule shapes the front end:

- Every page ends in `#quote` — a tap-to-call block plus a three-field form
  (name, phone, service). No page sends a visitor elsewhere to convert.
- Every form carries `class="lead-form"`, so `script.js` wires them all the
  same way and posts to `/api/lead`. Name plus a phone number (or email) is
  all that is required; a longer form is a lost lead.
- Tap-to-call appears in the header on mobile, in the hero, in the `#quote`
  block, and in the sticky bottom bar.
- The pricing engine (`api/_lib/pricing.js`) is still there for the buyer's
  own use behind the token-gated `/api/admin/quote`. It is no longer exposed
  to the public — the old `/api/public-quote` endpoint and the `/quote`
  price calculator that used it have been removed.

## How a lead flows

```
Website form ─┐                        ┌─→ SMS to the buyer (seconds)
              ├─→ record in the ledger ─┼─→ Email with full detail
Phone call ───┘        (GHL)            └─→ Row on the buyer's dashboard
```

| Source | Entry point | Recorded by |
|---|---|---|
| Short lead form on any page | `POST /api/lead` | `api/lead.js` |
| Call-back popup (exit intent / 25s) | `POST /api/lead` | `api/lead.js` |
| Inbound call (GHL → buyer phone) | GHL inbound-call / call-status webhook | `api/ghl-call-webhook.js` |

Both paths converge on `recordLead()` in `api/_lib/lead-ledger.js` and then
`deliverLead()` in `api/_lib/lead-delivery.js`.

Calls are **not answered by us**. A homeowner dials the tracking number on the
site, GoHighLevel forwards that call straight to the buyer's phone, and the
buyer answers it as their own company. This app never joins the call — it
learns the call happened when GHL posts the webhook, and that is what makes it
a tracked, billable lead.

There is no AI receptionist. The previous Retell voice agent ("Taylor") and
its `/api/voice-agent/*` tool endpoints have been removed.

### Phone leads: what is billable

Forwarded calls are sold when they were **connected / answered**. That is
deliberate: a ring that nobody picked up is not a lead the buyer can work.

| GHL / Twilio status | Recorded as a sold lead? |
|---|---|
| `answered`, `completed`, `connected`, `in-progress` | Yes (subject to the 30-day dedupe window) |
| Duration > 0 with no conflicting status | Yes |
| `missed`, `no-answer`, `busy`, `failed`, `canceled`, `voicemail` | No |
| `ringing`, `initiated`, `queued` | No — wait for a terminal event |
| Completed with duration `0` | No |
| Workflow "Inbound Call" payload with **no** status | Yes, so tracking is live once forwarding is on. Set `GHL_CALL_REQUIRE_ANSWERED=1` to skip these, and filter the GHL workflow to Call Status = completed / answered. |

Outbound calls and SMS/email conversation events posted at this URL are ignored.

The click-to-call number on the site is env-driven: `GET /api/site-config`
returns `TRACKING_NUMBER` (else `GHL_FROM_NUMBER`, else the number already
printed in the HTML). `script.js` rewrites every `tel:` link to match. That
number is the GHL tracking line homeowners dial — never the buyer's personal
phone.

## The ledger

There is no database. GoHighLevel is the system of record, and each fact is
stored at the grain it belongs to:

- **A lead** is an opportunity in the Sales Pipeline. One call or one form
  submission = one opportunity = one row on the dashboard.
- **The outcome** the buyer picks is the opportunity's native status and
  stage, so GHL's own reporting stays correct. There are six choices: New,
  Residential, Commercial, Closed (won), Lost, and Spam (abandoned). Spam is
  only a label; a credit still needs a dispute.
- **Billing state** (repeat caller? credited?) lives in contact tags, because
  "have we already charged for this person" is a fact about a person, not
  about one enquiry.

Tags rather than custom fields is deliberate — tags need no provisioning in
the GHL UI, so nothing has to be clicked through settings before this works.

| Tag | Meaning |
|---|---|
| `lead:delivered` | We sold this contact as a lead. Only these appear on the dashboard. |
| `lead:web` / `lead:phone` | Which channel produced it |
| `lead:duplicate` | Repeat contact inside the dedupe window — delivered, not billed |
| `lead:credited` | We approved a dispute; not billed |
| `dispute:open` / `:approved` / `:denied` | Dispute state |
| `lead:type:residential` / `lead:type:commercial` | The kind of job the buyer marked. Kept when the lead is later Closed or Lost. |

## The buyer dashboard

`/dashboard` — the buyer sees every lead, what it cost, what they marked it,
and a month-by-month split of website vs phone volume. They can set an outcome
on each lead and report a bad one.

### Signing in

There is no password. Open `/dashboard`, enter your email, and
`POST /api/buyer/login` emails you a sign-in link. Opening the link signs that
browser in for 30 days; after that the page asks for your email again. "Sign
out" in the header forgets the link on that device.

Only these addresses get a link (anything else gets the same "if that address
is on the account" reply and no email): `BUYER_EMAIL`, `OWNER_EMAIL`, and any
address in `DASHBOARD_EMAILS` (comma-separated). That list is the whole access
policy for the dashboard.

Under the hood the link is the credential: `/dashboard?t=<token>`, the same
model as a private calendar feed. It is unforgeable (HMAC-SHA256,
`BUYER_SECRET`, falling back to `ONBOARDING_SECRET`) and revocable (change
`BUYER_ACCESS_NONCE` and every link ever issued, emailed or minted, dies). It
is a link rather than a six-digit code because a code needs somewhere to count
wrong guesses, and this app has no database.

The dashboard says "please sign in again" for any link it cannot verify:
expired, revoked, or one the browser saved under an older secret. Enter your
email and a fresh one arrives.

The admin can still mint a standing one-year link by hand:

```sh
curl "https://www.northcolumbuscleaning.com/api/admin/buyer-link?token=$ADMIN_TOKEN"
curl "https://www.northcolumbuscleaning.com/api/admin/buyer-link?token=$ADMIN_TOKEN&send=1"  # and email it
```

### Disputes

The buyer files a dispute from the dashboard; that *opens* it, it does not
credit it. Review and resolve from the admin side — a buyer who could approve
their own refunds isn't disputing, they're just not paying.

```sh
curl "https://www.northcolumbuscleaning.com/api/admin/resolve-dispute?token=$ADMIN_TOKEN"
curl -X POST "https://www.northcolumbuscleaning.com/api/admin/resolve-dispute?token=$ADMIN_TOKEN" \
  -H 'Content-Type: application/json' \
  -d '{"id":"<leadId>","decision":"approved","note":"wrong number"}'
```

Approving credits the lead: it drops out of the month's total and out of the
cost-per-lead figure the buyer sees.

## Pricing

Currently **per lead**, moving to a flat monthly rate later. That is a config
change, not a code change — set `LEAD_PRICING_MODE=flat` and the dashboard,
the invoicing arithmetic and the weekly digest all follow.

- `per_lead` — every billable lead × `LEAD_PRICE`.
- `flat` — `LEAD_FLAT_MONTHLY` covers `LEAD_MONTHLY_INCLUDED` leads; extras
  bill at `LEAD_PRICE`.

A contact who comes back inside `LEAD_DEDUPE_DAYS` is delivered again but not
billed again.

## Environment variables

Set in Vercel → Settings → Environment Variables.

| Var | Purpose |
|---|---|
| `BUYER_NAME` | Shown on the dashboard. Confirmed: All Clean Sol |
| `BUYER_EMAIL` | Lead alert emails (forms + calls) and the Monday digest buyer copy. Confirmed: `contact@allcleansol.com` |
| `BUYER_PHONE` | Lead alert texts + GHL call forward-to. Confirmed: `+17409712907` |
| `BUYER_SECRET` | Signs dashboard links. Falls back to `ONBOARDING_SECRET` |
| `BUYER_ACCESS_NONCE` | Change to revoke every issued dashboard link |
| `DASHBOARD_EMAILS` | Optional. Extra comma-separated addresses that may sign in to `/dashboard`. `BUYER_EMAIL` and `OWNER_EMAIL` always can. |
| `LEAD_PRICING_MODE` | `per_lead` (default) or `flat` |
| `LEAD_PRICE` | Per-lead price in dollars (default 35) |
| `LEAD_FLAT_MONTHLY` | Flat monthly price (default 200) |
| `LEAD_MONTHLY_INCLUDED` | Leads included in the flat rate (default 10) |
| `LEAD_DEDUPE_DAYS` | Repeat-contact grace window (default 30) |
| `OWNER_EMAIL` | Gets a copy of every website form lead, plus the owner copy of the weekly digest. Set to `devyn@localseobot.com` |
| `DIGEST_EMAILS` | Optional comma-separated override of digest recipients. `OWNER_EMAIL` + `BUYER_EMAIL` work without this. |
| `ADMIN_TOKEN` | Gates every `/api/admin/*` endpoint |
| `GHL_PIT`, `GHL_LOCATION_ID` | GoHighLevel API. Sub-account id is `XIA5AmegWaylDoPVe3r8`. |
| `TRACKING_NUMBER` | Public click-to-call number in E.164. Confirmed GHL LC line: `+16143522588` |
| `GHL_FROM_NUMBER` | Fallback for `TRACKING_NUMBER` if unset; also the SMS from-number. |
| `GHL_CALL_WEBHOOK_SECRET` | Optional. If set, GHL must send it as `X-Webhook-Secret`. |
| `GHL_CALL_REQUIRE_ANSWERED` | If `1`, skip inbound-call payloads that have no connected/answered signal. |
| `GHL_CALL_MIN_DURATION` | Optional minimum connected seconds (default 0). |
| `RESEND_API_KEY`, `RESEND_FROM` | Transactional email |
| `SITE_BASE_URL` | Canonical origin; used for CORS and link building |
| `CRON_SECRET` | Optional. If set, crons require `Authorization: Bearer` |

Nothing here is required for the site to serve. Missing config degrades
rather than breaks: with no `RESEND_API_KEY` the alert email is skipped, with
no `BUYER_PHONE` the text is skipped, and the lead is still recorded.

## Go-live checklist (phone tracking)

**Forwarding is live.** Customer line `+16143522588` Connect-Calls to
`+17409712907` on published workflow **After-Hours Call Routing**. The only
GHL step left is attaching the webhook so those calls appear on `/dashboard`.

| | Value |
|---|---|
| GHL location | `XIA5AmegWaylDoPVe3r8` |
| Tracking number (on the site) | `+16143522588` / `(614) 352-2588` |
| Forward-to (done) | `+17409712907` / `(740) 971-2907` |
| Buyer email (forms + alerts) | `contact@allcleansol.com` |
| Buyer SMS | `+17409712907` |

### Add this webhook (copy-paste)

On **After-Hours Call Routing**, add a **Webhook** action alongside Connect Call.

```
URL:     https://www.northcolumbuscleaning.com/api/ghl-call-webhook
Method:  POST
Event:   Incoming Call  (the workflow's existing trigger — no extra trigger)
```

Optional shared secret (only if `GHL_CALL_WEBHOOK_SECRET` is set in Vercel):

```
Header:  X-Webhook-Secret: <same value as GHL_CALL_WEBHOOK_SECRET>
```

**Body:** leave GHL's default contact payload. We read `contact.id` /
`contact_id`, `contact.phone` / `phone`, `first_name`, `last_name`, `email`,
and when present `callStatus` / `callDuration`. Caller ID is the homeowner
(`contact.phone`), not the tracking line or `+17409712907`.

**Events we handle** (same URL for all of them):

| GHL sends | What we do |
|---|---|
| Incoming Call (workflow default, often no status) | Record + deliver a phone lead on `/dashboard` |
| Inbound Message `messageType=CALL` with `callStatus=completed` / `answered` | Same, and marked **billable** (preferred) |
| `missed` / `no-answer` / `voicemail` / `busy` / `failed` / ringing | 200 OK, **not** a dashboard lead |
| SMS / email / outbound | Ignored |

Do **not** also create an opportunity in the workflow — `recordLead()` does
that. GHL call logs alone do not show on `/dashboard`.

Confirm the endpoint is up: open
`https://www.northcolumbuscleaning.com/api/ghl-call-webhook` — it should
return `{ "ok": true, "endpoint": "ghl-call-webhook" }`.

**Billable on the dashboard:** answered / completed / connected / duration > 0.
Not billed: missed, voicemail, hang-up before answer. Incoming Call with no
status still creates a row so tracking works the moment you add the action.

### Vercel env (then redeploy)

```
BUYER_NAME=All Clean Sol
BUYER_EMAIL=contact@allcleansol.com
BUYER_PHONE=+17409712907
BUYER_SECRET=<generate a long random string>
BUYER_ACCESS_NONCE=v1
OWNER_EMAIL=devyn@localseobot.com
GHL_PIT=<Private Integration Token>
GHL_LOCATION_ID=XIA5AmegWaylDoPVe3r8
TRACKING_NUMBER=+16143522588
```

Optional: `GHL_CALL_WEBHOOK_SECRET`, `RESEND_API_KEY`, `RESEND_FROM`.
The Monday digest (`/api/cron/lead-digest`, 13:00 UTC) emails both
`OWNER_EMAIL` and `BUYER_EMAIL` as separate To: sends when those vars are set.

Website quote forms already `POST /api/lead` and email `BUYER_EMAIL`.

### Smoke test

Call `+16143522588` from a cell that is not the buyer's. All Clean Sol rings
at `740-971-2907`. Within a minute: phone-lead row on `/dashboard`, SMS to
`+17409712907`, email to `contact@allcleansol.com`.

Once forwarding is live, cancel the Retell subscription — nothing in this repo
calls it any more.

## Scheduled jobs

| Cron | Schedule | What it does |
|---|---|---|
| `/api/cron/lead-digest` | Mon 13:00 UTC | Weekly summary to `OWNER_EMAIL` (`devyn@localseobot.com`) and `BUYER_EMAIL` (`contact@allcleansol.com`): leads by channel, owed month-to-date, open disputes (owner copy) |

The weekly AI call-quality audit was removed along with the voice agent — with
the buyer answering the calls, there is no transcript of ours to audit.

## Tests

```sh
node scripts/test-lead-model.mjs
node scripts/test-onboarding.mjs
```

Covers the billing arithmetic in both pricing modes, month grouping, the
outcome vocabulary shared between the ledger and the dashboard, dashboard
token signing, expiry and revocation, GHL call-webhook parsing / billable
rules, tracking-number formatting, and Monday digest recipient resolution
(`OWNER_EMAIL` + `BUYER_EMAIL`, de-dupe, `DIGEST_EMAILS` override). No live
GoHighLevel account is required.

## Stack

Static HTML/CSS/JS with Vercel serverless functions under `api/`. No build
step. Node 24.

```sh
python3 -m http.server 8000   # serve the static site locally
```

### How the public pages are built

Almost every public page is generated. Edit the sources, then rebuild:

```sh
python3 scripts/generate-pages.py   # writes pages, sitemaps, robots.txt, vercel.json redirects
python3 scripts/qa-site.py          # SEO checks: links, titles, canonicals, schema, sitemaps
```

| Source | What it controls |
|---|---|
| `scripts/site_data.py` | Business NAP (must match the Google Business Profile), services, service areas, which service-in-town pages exist (`COMBOS`), price sources |
| `content/blog/*.html` | Blog articles: a JSON `<!--meta -->` block (title, SEO title, description, FAQ) plus the article body |
| `scripts/generate-pages.py` | Templates, structured data, sitemaps, redirects |

Generated: `services/`, `locations/`, `blog/`, `about.html`, `sitemap*.xml`,
`robots.txt`, and the `redirects` list in `vercel.json`. The hand-written
pages (`index.html`, `quote.html`, `privacy.html`, `sms-terms.html`) keep
their own content, but the generator rewrites their nav, footer, structured
data, and any internal links that point at retired URLs.

Rules the generator enforces:

- **One canonical host:** `https://www.northcolumbuscleaning.com` (the apex
  domain redirects there on Vercel).
- **One business entity:** a single `HouseholdCleaningService` node
  (`/#business`) with the Sunbury address, used on every page. Town pages
  are service areas, never offices.
- **Service-in-town pages only where they add something:** add a
  `(service, town)` entry to `COMBOS` with its own local copy. Anything not
  listed redirects (301) to the town page.
- **Retired URLs always redirect:** `redirect_map()` builds them; the QA
  script fails on redirect chains, links to redirected URLs, and broken links.

## Cleaner recruiting and onboarding

These pages are live again so 1099 cleaners can apply and finish paperwork.
They are `noindex`, disallowed in `robots.txt`, and omitted from the sitemaps.
The public marketing pages do not link to them.

| URL | What it is |
|---|---|
| `/apply` | Public job application. Posts to `/api/apply`. |
| `/onboard` | Contractor onboarding. Token link `/onboard?t=…`, or email + one-time code. |
| `/onboarding-guide` | Cleaner guide linked from the invite email and the onboarding page. |
| `/checklist` | Room-by-room cleaning checklist the guide asks the cleaner to review. |

A cleaner gets the onboarding link from GoHighLevel + this app:

1. The contact must already exist in GHL (from `/apply`, or added by hand).
2. `GET` or `POST /api/admin/onboard-invite?token=$ADMIN_TOKEN` with
   `contactId`, `email`, or `phone`. That mints `/onboard?t=<token>`, texts it
   from the internal cleaner line `(614) 714-3794`, and emails it through
   Resend. The token lasts 14 days.
3. The cleaner completes a W-9, uploads a current certificate of insurance,
   signs the contractor agreement, and confirms they reviewed the checklist.
   Those steps post to `/api/onboarding/w9`, `/api/onboarding/coi`,
   `/api/onboarding/agreement`, and `/api/onboarding/checklist`. Onboarding
   does not complete until the certificate is on file. The GHL contact
   record stores the same kind of status the W-9 uses: a done flag, the
   Drive link, insurer name, policy expiration, and a verification flag.

Before deploying the insurance step, create the GHL contact custom fields
and set `GDRIVE_COI_FOLDER_ID` (see `scripts/setup-onboarding-coi.mjs`).

Self-serve on `/onboard` (email + 6-digit code) only works when the contact is
tagged `onboarding:eligible`. That tag used to be set by `api/provider-sync.js`
when a provider was added in Booking Koala. That endpoint was deleted on
September 17, 2026, so new cleaners need an admin invite unless something else
applies the tag.

## Still to wind down

Left in place deliberately, because Booking Koala may still be running while
the old business closes out. Remove once it is disconnected:

- `api/bk-webhook.js` — Booking Koala booking webhook
- `api/_lib/email-templates/` — several templates (reminder-24h, review
  request, recurring pitch, reactivation, cancellation winback) now have no
  caller except `/api/admin/email-preview`.

The `/promo-signup` popup still captures emails into GHL as a nurture
contact. It is not recorded as a billable lead: an email with no phone number
and no stated job isn't something the buyer can act on.
