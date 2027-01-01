"""Content and configuration for the generated pages of northcolumbuscleaning.com.

Everything a page says about a town, a service, or a price lives here, so the
templates in generate-pages.py stay free of copy. Rules this file follows:

* No fabricated customers, jobs, reviews, offices, staff, or statistics.
* No company prices. Any dollar figure is a published market estimate from a
  source in PRICE_SOURCES, attributed on the page where it appears.
* The business has one location: the Google Business Profile address in
  Sunbury (BUSINESS below). Town pages describe service areas, never offices.
"""

# ============ SITE + BUSINESS ============

# Apex northcolumbuscleaning.com redirects to www on Vercel, so every
# canonical, sitemap, and schema URL uses www.
BASE = "https://www.northcolumbuscleaning.com"

PHONE_E164 = "+16143522588"
PHONE_DISPLAY = "(614) 352-2588"
PHONE_SCHEMA = "+1-614-352-2588"
EMAIL = "admin@northcolumbuscleaning.com"

# Jobber online request form. Flip JOBBER_ENABLED to False and rebuild to
# hide every Book Online link and send /book-now back to /quote. The short
# quote forms, callback popup, and /api/lead path stay in place either way.
JOBBER_ENABLED = True
JOBBER_CLIENTHUB_ID = "d324bd35-b367-47f9-a06f-9bd00f28fb2f"
JOBBER_FORM_ID = "4494560"
JOBBER_EMBED_ID = f"{JOBBER_CLIENTHUB_ID}-{JOBBER_FORM_ID}"
JOBBER_PUBLIC_FORM_URL = (
    f"https://clienthub.getjobber.com/hubs/{JOBBER_CLIENTHUB_ID}"
    f"/public/requests/{JOBBER_FORM_ID}/new"
)
JOBBER_EMBED_FORM_URL = (
    f"https://clienthub.getjobber.com/client_hubs/{JOBBER_CLIENTHUB_ID}"
    f"/public/work_request/embedded_work_request_form?form_id={JOBBER_FORM_ID}"
)
JOBBER_EMBED_CSS = "https://d3ey4dbjkt2f6s.cloudfront.net/assets/external/work_request_embed.css"
JOBBER_EMBED_JS = "https://d3ey4dbjkt2f6s.cloudfront.net/assets/static_link/work_request_embed_snippet.js"

# Must match the Google Business Profile exactly (name, address, phone).
BUSINESS = {
    "name": "North Columbus Cleaning",
    "legal_name": "North Columbus Cleaning Company",
    "street": "832 Callaway Ln",
    "city": "Sunbury",
    "region": "OH",
    "zip": "43074",
    "lat": 40.2453912,
    "lng": -82.8825419,
    # CID from the profile's own embed URL (0x8a98bb9156f9b65a).
    "maps_url": "https://www.google.com/maps?cid=9986460917066233434",
    "map_embed": (
        "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3045.3662451718956!2d-82.8825419!3d40.2453912"
        "!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x26dc59d42367e577%3A0x8a98bb9156f9b65a"
        "!2sNorth%20Columbus%20Cleaning%20%7C%20House%20Cleaning%20Services!5e0!3m2!1sen!2sus!4v1776984116067!5m2!1sen!2sus"
    ),
    "hours_text": "Mon&ndash;Sat, 7am&ndash;7pm",
    "open_days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
    "opens": "07:00",
    "closes": "19:00",
    "founding_date": "2026-04-23",
}

# Owner-verified trust signals (confirmed December 2026). Do not add to this
# list without the owner confirming the claim.
TRUST = {
    "insurance": "$1M general-liability insurance",
    "crews": "Bonded, background-checked crews",
    "guarantee": "24-hour satisfaction guarantee: tell us within 24 hours and we re-clean it free",
}

# Google Analytics 4 measurement ID. Replace with the property's real ID
# (Admin > Data streams). Leave empty to turn the tag off entirely.
GA4_ID = "G-XXXXXXXXXX"

# Alt text for the shared hero photo: describes the photo itself.
HERO_ALT = "Clean kitchen with breakfast bar and stainless appliances"
# What each photo actually shows. One description per photo, used wherever
# it appears; update it here if a photo file is swapped.
IMAGE_ALTS = {
    "/images/clean-kitchen-breakfast-bar.jpg": HERO_ALT,
    "/images/clean-white-kitchen-gray-tile-backsplash.jpg": "Clean kitchen with white cabinets, gray subway tile, and a glass-top stove",
    "/images/clean-tile-walk-in-shower.jpg": "Walk-in shower with white wall tile, a glass door, and a diamond-tile floor",
    "/images/clean-white-shaker-kitchen.jpg": "White shaker-cabinet kitchen with stainless appliances and a sink under the window",
    "/images/clean-bathroom-stone-tile-tub.jpg": "Bathroom with a stone-tile tub, glass doors, and a granite vanity",
    "/images/clean-white-bathtub.jpg": "Spotless white bathtub with a white tile surround",
    "/images/clean-double-sink-bathroom-vanity.jpg": "Double-sink bathroom vanity with a gray countertop and black-framed mirror",
    "/images/clean-living-room-leather-sectional.jpg": "Living room with a dark leather sectional, white coffee tables, and clean tile floor",
    "/images/clean-bathroom-soaking-tub-glass-shower.jpg": "Bathroom with a soaking tub under a glass-block window and a separate glass shower",
    "/images/clean-shower-sliding-glass-door.jpg": "White walk-in shower with a sliding glass door and dark wood floor",
    "/images/clean-bedroom-white-bedding.jpg": "Bedroom with fresh white bedding, a ceiling fan, and dark wood floors",
    "/images/clean-hardwood-floors-empty-room.jpg": "Empty room with polished hardwood floors and white sliding barn doors",
}

# Photos renamed January 2027 to describe what they show: old name -> new name.
# The build forwards the old addresses to the new ones, so keep these entries.
IMAGE_RENAMES = {
    "hero": "clean-kitchen-breakfast-bar",
    "residential": "house-cleaning-columbus-ohio-living-room",
    "recurring": "recurring-house-cleaning-columbus-ohio-living-room",
    "deep-cleaning": "deep-cleaning-columbus-ohio-oven",
    "move-out": "move-out-cleaning-columbus-ohio-empty-bedroom",
    "commercial": "commercial-cleaning-columbus-ohio-salon",
    "short-term": "airbnb-cleaning-columbus-ohio-kitchen",
    "gallery-01": "clean-white-kitchen-gray-tile-backsplash",
    "gallery-02": "clean-tile-walk-in-shower",
    "gallery-03": "clean-white-shaker-kitchen",
    "gallery-04": "clean-bathroom-stone-tile-tub",
    "gallery-05": "clean-white-bathtub",
    "gallery-06": "clean-double-sink-bathroom-vanity",
    "gallery-07": "clean-living-room-leather-sectional",
    "gallery-08": "clean-bathroom-soaking-tub-glass-shower",
    "gallery-09": "clean-shower-sliding-glass-door",
    "gallery-10": "clean-bedroom-white-bedding",
    "gallery-11": "clean-hardwood-floors-empty-room",
}
# Photos in the homepage gallery (two across on phones).
GALLERY_PHOTOS = {f"/images/{new}.jpg" for old, new in IMAGE_RENAMES.items() if old.startswith("gallery-")}

# ============ PRICE SOURCES ============
# Published market estimates, checked December 2026. Only P1 is
# Columbus-specific. Pages must attribute every figure and say it is not a
# North Columbus Cleaning price.
PRICE_SOURCES = {
    "P1": ("HomeAdvisor", "One-time cleaning services in Columbus, OH",
           "https://www.homeadvisor.com/tloc/Columbus-OH/Cleaning-One-Time-Service/"),
    "P2": ("HomeAdvisor", "How much does it cost to hire a housekeeper?",
           "https://www.homeadvisor.com/cost/cleaning-services/housekeeping-services/"),
    "P3": ("Angi", "How much does professional house cleaning cost?",
           "https://www.angi.com/articles/how-much-does-it-cost-hire-house-cleaner.htm"),
    "P4": ("Angi", "How much does deep cleaning a house cost?",
           "https://www.angi.com/articles/deep-cleaning-house-cost.htm"),
    "P5": ("HomeGuide", "How much does deep cleaning a house cost?",
           "https://homeguide.com/costs/deep-cleaning-house-cost"),
    "P7": ("HomeGuide", "How much does move-out cleaning cost?",
           "https://homeguide.com/costs/move-out-cleaning-cost"),
    "P8": ("Angi", "How much does move-out cleaning cost?",
           "https://www.angi.com/articles/how-much-cost-move-out-cleaning.htm"),
    "P9": ("ISSA", "Commercial cleaning rates per square foot",
           "https://www.issa.com/articles/commercial-cleaning-rates-per-square-foot/"),
    "P10": ("HomeAdvisor", "How much does commercial cleaning cost?",
            "https://www.homeadvisor.com/cost/cleaning-services/commercial-cleaning-rates/"),
    "P11": ("HomeGuide", "How much does Airbnb cleaning cost?",
            "https://homeguide.com/costs/airbnb-cleaning-service-cost"),
}

# ============ SERVICES ============
# "form" is the option the lead form preselects; api/_lib/ghl-fields.js maps
# these by keyword (deep / move / office|commercial / recur / house).

SERVICES = [
    {
        "slug": "house-cleaning",
        "img_alt": "Tidy living room with sectional sofa and clean hardwood floors",
        "title_label": "House Cleaning",
        "old_slug": "residential-cleaning",
        "name": "House cleaning",
        "label": "Standard house cleaning",
        "h1": "Standard House Cleaning in Columbus, Ohio",
        "title": "Standard House Cleaning in Columbus, OH | Maid Service",
        "desc": "Standard house cleaning in Columbus, OH: kitchens, bathrooms, dusting, floors and a room-by-room checklist. Insured crews, free quotes. (614) 352-2588.",
        "eyebrow": "Our house cleaning services",
        "short": "Room-by-room cleaning for lived-in homes, one-time or on a schedule.",
        "hero_img": "/images/house-cleaning-columbus-ohio-living-room.jpg",
        "form": "House cleaning",
        "intro": (
            "A standard house cleaning is the visit most homes need most often: kitchens and "
            "bathrooms cleaned properly, every room dusted, floors vacuumed and mopped, and the "
            "house reset so it feels finished. Book it once before guests arrive, or put it on a "
            "schedule and stop thinking about it."
        ),
        "overview": (
            "Standard cleaning is maintenance. It assumes the home is lived in and reasonably kept, "
            "and it focuses on the surfaces you touch and see every day. If the house hasn&rsquo;t "
            "had professional attention in a few months, the first visit is usually a "
            "<a href=\"/services/deep-cleaning\">deep clean</a> so the regular visits after it stay "
            "quick and consistent."
        ),
        "checklist": [
            ("Kitchen", [
                "Countertops, backsplash, and sink scrubbed and dried",
                "Stovetop degreased; appliance fronts and handles wiped",
                "Microwave inside and out",
                "Cabinet fronts spot-cleaned",
                "Floor vacuumed and mopped",
            ]),
            ("Bathrooms", [
                "Toilet cleaned inside, outside, and behind the base",
                "Tub, shower walls, and glass scrubbed",
                "Sink, vanity, faucet, and mirror cleaned",
                "Floor mopped; trash emptied",
            ]),
            ("Bedrooms and living areas", [
                "Dusting of reachable surfaces, shelves, and decor",
                "Beds made (linens changed if fresh sets are left out)",
                "Mirrors and glass tables cleaned",
                "Carpets and rugs vacuumed; hard floors mopped",
            ]),
            ("Whole home", [
                "Light switches, door handles, and other high-touch spots wiped",
                "Baseboards spot-dusted",
                "Trash and recycling emptied, liners replaced",
            ]),
        ],
        "not_included": "Inside the oven and fridge, inside cabinets, interior windows, and wall washing are deep-clean or add-on items.",
        "best_for": [
            "Busy households that want the weekly cleaning off their list",
            "Homes kept in decent shape that need a reliable reset",
            "Getting the house ready for guests, a party, or a holiday",
            "Anyone moving to a recurring plan after a first deep clean",
        ],
        "pricing_rows": [
            ("One-time cleaning, Columbus average", "$164 (typical range $116&ndash;$225)", "P1"),
            ("Housekeeper visit, national range", "$120&ndash;$280 per visit", "P2"),
        ],
        "pricing_factors": [
            "Square footage and the number of bedrooms and bathrooms",
            "The home&rsquo;s current condition and time since the last professional clean",
            "Pets, clutter, and how much needs to be moved to clean properly",
            "Add-ons such as inside the oven, inside the fridge, or interior windows",
            "Frequency: recurring visits usually cost less per visit than one-time cleans",
        ],
        "faqs": [
            ("What is included in a standard house cleaning?",
             "Kitchens, bathrooms, dusting, floors, and a whole-home reset of high-touch surfaces. The full room-by-room checklist is on this page. Inside appliances, inside cabinets, and interior windows are deep-clean or add-on items."),
            ("How long does a standard cleaning take?",
             "It depends on the size and condition of the home and how many cleaners are on the visit. You&rsquo;ll get a time estimate with your quote, before anything is booked."),
            ("Do I need to be home?",
             "No. Many customers leave a door code or lockbox. Tell us what works on the quote call."),
            ("Do you bring cleaning supplies?",
             "Yes. Crews bring their own products and equipment. Eco-friendly products are available on request, and we&rsquo;re happy to use your own products if you prefer."),
            ("Is a standard cleaning enough for my first visit?",
             "If the home has had regular professional cleaning, yes. If it&rsquo;s been a few months or longer, a deep clean first usually gives better results and keeps the regular visits shorter."),
        ],
        "related": ["recurring-house-cleaning", "deep-cleaning", "move-in-move-out-cleaning"],
        "posts": ["house-cleaning-cost-columbus-ohio", "standard-cleaning-vs-deep-cleaning", "how-to-prepare-for-a-house-cleaning-service"],
    },
    {
        "slug": "recurring-house-cleaning",
        "img_alt": "Clean open-plan living room and kitchen",
        "title_label": "Recurring House Cleaning",
        "old_slug": "recurring-service",
        "name": "Recurring house cleaning",
        "label": "Recurring house cleaning",
        "h1": "Recurring House Cleaning in Columbus, Ohio",
        "title": "Weekly & Biweekly House Cleaning in Columbus, OH",
        "desc": "Recurring house cleaning in Columbus, OH: weekly, biweekly, or monthly visits with the same crew where possible. Free quotes. Call (614) 352-2588.",
        "eyebrow": "Our recurring house cleaning services",
        "short": "Weekly, biweekly, or monthly visits on a set schedule.",
        "hero_img": "/images/recurring-house-cleaning-columbus-ohio-living-room.jpg",
        "form": "Recurring house cleaning",
        "intro": (
            "Recurring house cleaning puts your home on a schedule: weekly, every other week, or "
            "monthly. The same crew comes back whenever possible, learns the house and your "
            "preferences, and cleans to the same checklist every visit."
        ),
        "overview": (
            "Recurring service is the standard <a href=\"/services/house-cleaning\">house cleaning</a> "
            "checklist on a repeating schedule. Because the home never gets far behind, each visit "
            "is faster and the per-visit cost is usually lower than booking one-time cleans. Most "
            "new recurring customers start with a <a href=\"/services/deep-cleaning\">deep clean</a>, "
            "then settle into a weekly or biweekly rhythm."
        ),
        "checklist": [
            ("Every visit", [
                "The full standard checklist: kitchen, bathrooms, dusting, floors",
                "High-touch surfaces wiped throughout the home",
                "Beds made and trash emptied",
            ]),
            ("Rotating extras (ask on your quote call)", [
                "Baseboards and door frames on a rotation",
                "Inside the microwave and appliance fronts in detail",
                "Blinds and window sills dusted",
            ]),
            ("How the schedule works", [
                "A set day and time window, agreed up front",
                "The same crew whenever possible",
                "Reschedule with 24 hours&rsquo; notice at no charge",
                "Card on file, charged after each clean",
            ]),
        ],
        "frequency_table": [
            ("Weekly", "Larger households, kids, pets, or anyone who wants the house always guest-ready"),
            ("Biweekly (every 2 weeks)", "Most couples and families; keeps the house in rhythm without overkill"),
            ("Monthly", "Smaller homes or tidy households that want a professional reset once a month"),
        ],
        "not_included": "Deep-clean items such as inside the oven and fridge or inside cabinets are add-ons or part of an occasional deep clean.",
        "best_for": [
            "Dual-income households and busy families",
            "Pet owners dealing with steady hair and dander",
            "Anyone who wants weekends back for good",
            "Homeowners who want consistency: same crew, same standard",
        ],
        "pricing_rows": [
            ("Weekly visit, national range", "$75&ndash;$200 per visit", "P3"),
            ("Biweekly visit, national range", "$100&ndash;$250 per visit", "P3"),
            ("One-time cleaning, Columbus average (for comparison)", "$164 (typical range $116&ndash;$225)", "P1"),
        ],
        "pricing_factors": [
            "Visit frequency: more frequent visits are usually cheaper per visit",
            "Home size, bedrooms, and bathrooms",
            "Pets and household size",
            "Whether a first deep clean is needed to get the home to a maintainable baseline",
            "Rotating extras you add to the schedule",
        ],
        "faqs": [
            ("Weekly or biweekly: which should I choose?",
             "Biweekly suits most homes. Weekly makes sense for larger households, pets that shed, or anyone who wants the house guest-ready at all times. Our guide to weekly vs. biweekly cleaning walks through the trade-offs."),
            ("Will I get the same cleaners every time?",
             "Recurring customers are matched with the same crew whenever possible, so they learn your home and your preferences."),
            ("Do I need a deep clean first?",
             "If the home hasn&rsquo;t been professionally cleaned recently, a first deep clean is usually recommended. It brings everything to a baseline the regular visits can maintain."),
            ("Can I skip or reschedule a visit?",
             "Yes. Give at least 24 hours&rsquo; notice by phone or email and we&rsquo;ll move it at no charge."),
            ("Is there a contract?",
             "Schedules and terms are explained on your quote call before anything is booked, so you know exactly how changes and cancellations work."),
        ],
        "related": ["house-cleaning", "deep-cleaning", "short-term-rental-cleaning"],
        "posts": ["weekly-vs-biweekly-house-cleaning", "recurring-house-cleaning-cost", "how-often-should-you-have-your-house-cleaned"],
    },
    {
        "slug": "deep-cleaning",
        "img_alt": "Spotless oven interior after a deep clean",
        "title_label": "Deep Cleaning",
        "old_slug": None,
        "name": "Deep cleaning",
        "label": "Deep cleaning",
        "h1": "Deep Cleaning Services in Columbus, Ohio",
        "title": "Deep Cleaning Services in Columbus, OH | Free Quote",
        "desc": "Deep cleaning in Columbus, OH: inside appliances, baseboards, grout, vents, and everything a standard clean skips. Insured crews. Call (614) 352-2588.",
        "eyebrow": "Our deep cleaning services",
        "short": "Top-to-bottom detail cleaning for homes that need a reset.",
        "hero_img": "/images/deep-cleaning-columbus-ohio-oven.jpg",
        "form": "Deep cleaning",
        "intro": (
            "A deep clean is for homes that need more than maintenance: a first professional clean, "
            "a spring or holiday reset, or a house that&rsquo;s gotten ahead of you. Crews work "
            "behind, under, and inside the places a standard visit skips."
        ),
        "overview": (
            "Deep cleaning covers everything in a <a href=\"/services/house-cleaning\">standard clean</a> "
            "plus the detail work: built-up grease and soap scum, inside appliances, baseboards and "
            "trim by hand, vents, fixtures, and grout. It takes longer and costs more than a standard "
            "visit, but it resets the home to a baseline that regular cleaning can keep."
        ),
        "checklist": [
            ("Kitchen", [
                "Everything in a standard kitchen clean",
                "Inside the oven and microwave",
                "Inside the refrigerator (emptied or with food moved)",
                "Cabinet fronts degreased; inside cabinets on request",
                "Range hood and backsplash degreased",
            ]),
            ("Bathrooms", [
                "Soap scum and hard-water buildup on tile, glass, and fixtures",
                "Grout lines scrubbed in showers and floors",
                "Exhaust fan covers and light fixtures dusted",
                "Behind and around the toilet base",
            ]),
            ("Whole home", [
                "Baseboards, door frames, and trim hand-wiped",
                "Blinds, window sills, and tracks where reachable",
                "Ceiling fans, light fixtures, and vent covers",
                "Under and behind furniture that can be moved",
                "Light switches, outlets, and doors spot-cleaned",
            ]),
        ],
        "not_included": "Carpet shampooing, exterior windows, wall washing of whole rooms, and biohazard cleanup are separate specialty services.",
        "best_for": [
            "A first visit before recurring service starts",
            "Spring cleaning or pre-holiday resets",
            "Homes after a renovation, an illness, or a busy season",
            "Getting a house photo-ready for a listing",
        ],
        "pricing_rows": [
            ("Deep clean, national average", "$260 (most spend $180&ndash;$375)", "P4"),
            ("Deep clean by size, national", "$0.15&ndash;$0.30 per sq ft; about $300&ndash;$600 for 2,000 sq ft", "P5"),
        ],
        "pricing_factors": [
            "Square footage, bedrooms, and bathrooms",
            "Condition: grease, soap scum, and dust build-up take time",
            "Which appliances and cabinets are cleaned inside",
            "Pets, clutter, and access to areas behind furniture",
            "Whether it&rsquo;s a one-off or the start of recurring service",
        ],
        "faqs": [
            ("What is the difference between a deep clean and a standard clean?",
             "A deep clean includes everything in a standard clean plus detail work: inside appliances, baseboards and trim by hand, vents, fixtures, grout, and built-up grime. It takes longer and costs more."),
            ("How often should I get a deep clean?",
             "Many homes benefit from a deep clean once or twice a year, plus one before starting recurring service. Homes with pets, allergies, or heavy use may want it more often."),
            ("Do I need to empty the fridge?",
             "It helps. If you can&rsquo;t, crews will move items as needed. Mention it on the quote call."),
            ("Does a deep clean include carpet cleaning?",
             "Carpets are vacuumed thoroughly, but shampooing or steam extraction is a separate specialty service."),
            ("How long does a deep clean take?",
             "Longer than a standard visit, often much longer for a first clean. You&rsquo;ll get an estimate for your home with the quote."),
        ],
        "related": ["house-cleaning", "recurring-house-cleaning", "move-in-move-out-cleaning"],
        "posts": ["deep-cleaning-cost-columbus-ohio", "what-is-included-in-deep-cleaning", "standard-cleaning-vs-deep-cleaning"],
    },
    {
        "slug": "move-in-move-out-cleaning",
        "img_alt": "Empty bedroom with clean hardwood floors after a move-out clean",
        "title_label": "Move-Out Cleaning",
        "old_slug": None,
        "name": "Move-in and move-out cleaning",
        "label": "Move-in and move-out cleaning",
        "h1": "Move-In and Move-Out Cleaning in Columbus, Ohio",
        "title": "Move-Out & Move-In Cleaning in Columbus, OH",
        "desc": "Move-out and move-in cleaning in Columbus, OH: inside every cabinet, closet, and appliance in an empty home. For renters, sellers, buyers. (614) 352-2588.",
        "eyebrow": "Our move-out cleaning services",
        "short": "Empty-home cleaning for renters, sellers, buyers, and landlords.",
        "hero_img": "/images/move-out-cleaning-columbus-ohio-empty-bedroom.jpg",
        "form": "Move-in / Move-out",
        "intro": (
            "Move-out and move-in cleaning happens in an empty home, which means everything "
            "is reachable: inside every cabinet, drawer, closet, and appliance. It&rsquo;s the clean "
            "renters book to protect a deposit, sellers book before closing, and buyers book before "
            "the furniture arrives."
        ),
        "overview": (
            "An empty-home clean goes further than a <a href=\"/services/deep-cleaning\">deep clean</a> "
            "of a furnished house because nothing is in the way. Book it after the last box is out "
            "(for a move-out) or before the first box comes in (for a move-in). Our "
            "<a href=\"/blog/move-out-cleaning-checklist-columbus-renters\">move-out checklist for Columbus renters</a> "
            "covers what landlords typically look at."
        ),
        "checklist": [
            ("Kitchen", [
                "Inside every cabinet and drawer, wiped and crumb-free",
                "Inside the oven, microwave, refrigerator, and dishwasher",
                "Range hood, backsplash, and countertops degreased",
                "Sink and faucet descaled and polished",
            ]),
            ("Bathrooms", [
                "Inside vanities, medicine cabinets, and drawers",
                "Toilets, tubs, showers, glass, and grout",
                "Mirrors, fixtures, and exhaust fan covers",
            ]),
            ("Every room", [
                "Inside closets: shelves, rods, and floors",
                "Baseboards, door frames, doors, and trim",
                "Window sills and tracks where reachable",
                "Light fixtures, switch plates, and outlets wiped",
                "Floors vacuumed and mopped throughout",
            ]),
        ],
        "not_included": "Junk or trash haul-away, carpet shampooing, wall painting or patching, and exterior work are separate services.",
        "best_for": [
            "Renters who want their security deposit back",
            "Sellers handing over keys at closing",
            "Buyers who want a truly clean start before moving in",
            "Landlords and property managers between tenants",
        ],
        "pricing_rows": [
            ("Move-out clean, national range", "$150&ndash;$500 ($0.15&ndash;$0.25 per sq ft)", "P7"),
            ("Move-out clean, national typical", "About $360 (range $120&ndash;$420)", "P8"),
        ],
        "pricing_factors": [
            "Square footage and bedroom/bathroom count",
            "Condition after the move: grease, scuffs, and leftover items",
            "Appliances to clean inside (oven, fridge, dishwasher)",
            "Whether the home is fully empty when the crew arrives",
            "Scheduling around closing or lease-end dates",
        ],
        "faqs": [
            ("When should I schedule a move-out cleaning?",
             "After everything is moved out, and ideally a day or two before the final walkthrough or closing so there&rsquo;s time for any touch-ups."),
            ("Will a move-out clean get my deposit back?",
             "A thorough clean removes the most common cleaning deductions, but deposits also depend on damage and your lease terms. Our renter checklist explains what landlords typically inspect."),
            ("Does the home need to be empty?",
             "Yes, for the best result. Furniture and boxes block cabinets, closets, and floors. If a few items remain, mention it on the quote call."),
            ("Do you clean inside appliances?",
             "Yes. Inside the oven, microwave, refrigerator, and dishwasher are part of a move-out or move-in clean."),
            ("Do you work with landlords and property managers?",
             "Yes. Turnover cleans between tenants are the same empty-home checklist. Call to talk through your schedule."),
        ],
        "related": ["deep-cleaning", "house-cleaning", "commercial-cleaning"],
        "posts": ["move-out-cleaning-cost-columbus", "move-out-cleaning-checklist-columbus-renters", "what-is-included-in-deep-cleaning"],
    },
    {
        "slug": "commercial-cleaning",
        "img_alt": "Clean salon station with lighted vanity mirror",
        "title_label": "Commercial Cleaning",
        "old_slug": None,
        "name": "Commercial cleaning",
        "label": "Commercial and office cleaning",
        "h1": "Commercial and Office Cleaning in Columbus, Ohio",
        "title": "Commercial & Office Cleaning in Columbus, OH",
        "desc": "Commercial and office cleaning in Columbus, OH: offices, salons, retail, and medical suites, on evenings or weekends. Insured crews. (614) 352-2588.",
        "eyebrow": "Our commercial cleaning services",
        "short": "Offices, salons, retail, and medical suites on your schedule.",
        "hero_img": "/images/commercial-cleaning-columbus-ohio-salon.jpg",
        "form": "Commercial / office cleaning",
        "intro": (
            "Office and commercial cleaning for small and mid-sized spaces across the Columbus area: "
            "offices, salons, retail shops, studios, and medical suites. Crews work evenings or "
            "weekends so cleaning doesn&rsquo;t interrupt your staff or customers."
        ),
        "overview": (
            "Commercial cleaning is scoped to your space and your schedule: how many restrooms, how "
            "much foot traffic, which areas need disinfection, and how often. Most businesses settle "
            "on a recurring plan, from a few nights a week to a weekly visit, with a clear written "
            "scope so everyone knows what&rsquo;s done each time."
        ),
        "checklist": [
            ("Offices and work areas", [
                "Desks and work surfaces wiped (cleared areas)",
                "Trash and recycling emptied, liners replaced",
                "High-touch disinfection: handles, switches, shared equipment",
                "Vacuuming and hard-floor mopping",
            ]),
            ("Restrooms and breakrooms", [
                "Toilets, sinks, mirrors, and partitions cleaned and sanitized",
                "Paper and soap restocked (customer-supplied or on request)",
                "Breakroom counters, sinks, and appliance fronts",
                "Microwave inside and out",
            ]),
            ("Entrances and common areas", [
                "Glass doors and interior glass",
                "Lobby and reception surfaces",
                "Entry mats and high-traffic floors",
            ]),
        ],
        "not_included": "Floor stripping and waxing, carpet extraction, exterior windows, and post-construction cleanup are quoted separately.",
        "best_for": [
            "Small and mid-sized offices",
            "Salons, studios, and retail shops",
            "Medical and dental suites (scope discussed on the call)",
            "Property managers with common areas",
        ],
        "pricing_rows": [
            ("General office, national", "$0.09&ndash;$0.17 per sq ft", "P9"),
            ("Medical/healthcare space, national", "$0.14&ndash;$0.29 per sq ft", "P9"),
            ("Commercial cleaning, national", "$0.10&ndash;$0.20 per sq ft", "P10"),
        ],
        "pricing_factors": [
            "Square footage and layout",
            "Cleaning frequency (nightly, several times a week, weekly)",
            "Number of restrooms and amount of foot traffic",
            "Disinfection and specialty requirements (for example, medical suites)",
            "After-hours access and security procedures",
        ],
        "faqs": [
            ("Do you clean offices after hours?",
             "Yes. Most commercial cleaning happens evenings or weekends so it doesn&rsquo;t interrupt your business."),
            ("How is commercial cleaning priced?",
             "Usually by scope and frequency, often expressed per square foot or as a flat monthly rate. You&rsquo;ll get a written scope and quote after a short call or walkthrough."),
            ("Do you supply paper goods and soap?",
             "Restocking is included in the scope; supplies can be provided by you or arranged on request."),
            ("Are your crews insured?",
             "Yes. Cleaning crews are covered by $1M general-liability insurance and are bonded and background-checked. A certificate of insurance can be requested for your building."),
            ("Can you clean medical offices?",
             "Medical and dental suites can be quoted, with the disinfection scope agreed in writing. Call to discuss your requirements."),
        ],
        "related": ["move-in-move-out-cleaning", "deep-cleaning", "short-term-rental-cleaning"],
        "posts": ["commercial-cleaning-cost-columbus", "how-to-choose-a-house-cleaner-columbus"],
    },
    {
        "slug": "short-term-rental-cleaning",
        "img_alt": "Guest-ready kitchen with white cabinets and gray tile backsplash",
        "title_label": "Airbnb Cleaning",
        "old_slug": None,
        "name": "Short-term rental cleaning",
        "label": "Airbnb and short-term rental cleaning",
        "h1": "Airbnb and Short-Term Rental Cleaning in Columbus, Ohio",
        "title": "Airbnb Cleaning in Columbus, OH | Short-Term Rentals",
        "desc": "Airbnb and short-term rental turnover cleaning in Columbus, OH: linens, restocking, and guest-ready staging between stays. Call (614) 352-2588.",
        "eyebrow": "Our Airbnb cleaning services",
        "short": "Guest turnovers: clean, linens, restock, and staging.",
        "hero_img": "/images/airbnb-cleaning-columbus-ohio-kitchen.jpg",
        "form": "Airbnb / short-term rental",
        "intro": (
            "Turnover cleaning for Airbnb, VRBO, and furnished short-term rentals. Between check-out "
            "and check-in, crews clean the unit to a guest-ready standard, handle linens, restock "
            "supplies, and reset the staging so the place matches your listing photos."
        ),
        "overview": (
            "Short-term rental cleaning is a standard clean plus hospitality work: linens, towels, "
            "consumables, and presentation, all inside a fixed window. Hosts usually set up a "
            "recurring turnover arrangement tied to their booking calendar, with an occasional "
            "<a href=\"/services/deep-cleaning\">deep clean</a> between busy seasons."
        ),
        "checklist": [
            ("Turnover clean", [
                "Kitchen reset: dishes, counters, appliance fronts, and sink",
                "Bathrooms cleaned and sanitized",
                "Dusting, vacuuming, and mopping throughout",
                "Trash removed",
            ]),
            ("Hospitality", [
                "Linens stripped and beds remade (fresh sets or on-site laundry)",
                "Towels replaced",
                "Toiletries, paper goods, and coffee restocked from your supplies",
                "Staging reset: pillows, throws, and welcome items",
            ]),
            ("Host communication", [
                "Damage or missing-item notes",
                "Low-supply alerts",
                "Photo confirmation on request",
            ]),
        ],
        "not_included": "Laundry off-site, maintenance repairs, and restocking with supplies you haven&rsquo;t provided are arranged separately.",
        "best_for": [
            "Airbnb and VRBO hosts with one unit or several",
            "Furnished corporate and mid-term rentals",
            "Owners who live out of town",
            "Property managers who need consistent turnovers",
        ],
        "pricing_rows": [
            ("Turnover clean, national range", "$75&ndash;$250 per turnover (average around $150)", "P11"),
            ("On-site laundry add-on, national", "$15&ndash;$40", "P11"),
        ],
        "pricing_factors": [
            "Unit size and number of beds and bathrooms",
            "Linen handling: fresh sets swapped vs. on-site laundry",
            "Turnover window and same-day scheduling",
            "Restocking and staging requirements",
            "Number of turnovers per month",
        ],
        "faqs": [
            ("Can you work around my booking calendar?",
             "Yes. Turnovers are scheduled around check-out and check-in times. Talk through your calendar and typical window on the quote call."),
            ("Do you handle linens?",
             "Yes. Crews can swap in fresh sets you keep on-site or run laundry at the unit if it has a washer and dryer."),
            ("Do you restock supplies?",
             "Yes, from the supplies you keep at the property: toiletries, paper goods, coffee, and similar items."),
            ("Will you tell me about damage or missing items?",
             "Yes. Crews note damage, missing items, and low supplies after each turnover, with photos on request."),
            ("Do you clean VRBO and mid-term rentals too?",
             "Yes. The same turnover process works for VRBO, furnished corporate rentals, and other short-term stays."),
        ],
        "related": ["deep-cleaning", "recurring-house-cleaning", "commercial-cleaning"],
        "posts": ["house-cleaning-cost-columbus-ohio", "what-is-included-in-deep-cleaning"],
    },
]

SERVICE_BY_SLUG = {s["slug"]: s for s in SERVICES}

# The lead form's options, in order. Keyword-compatible with normalizeServiceType().
FORM_OPTIONS = [
    "House cleaning",
    "Recurring house cleaning",
    "Deep cleaning",
    "Move-in / Move-out",
    "Commercial / office cleaning",
    "Airbnb / short-term rental",
    "Not sure yet",
]

# ============ LOCATIONS ============
# kind: "city" | "village" | "neighborhood" (inside Columbus) | "area"
# tier 1 = priority market (homepage + footer), 2 = core, 3 = outer area.

LOCATIONS = [
    {
        "slug": "westerville", "name": "Westerville", "kind": "city", "tier": 1,
        "county": "Franklin and Delaware counties", "zips": ["43081", "43082"],
        "blurb": (
            "Home to Otterbein University and Uptown Westerville&rsquo;s brick sidewalks, Westerville "
            "covers everything from historic Uptown streets to newer subdivisions along Africa Road "
            "and State Route 3, on the northeast edge of Columbus."
        ),
        "homes": (
            "Housing here spans three eras: older frame houses near Uptown and Otterbein, the "
            "1970s&ndash;1990s split-levels and two-stories that fill much of the city, and newer "
            "builds toward the Delaware County line. Older homes tend to need extra attention on "
            "woodwork and window sills; newer open-plan homes are mostly about large kitchens, "
            "lots of hard flooring, and multiple bathrooms."
        ),
        "needs": [
            "Recurring biweekly cleaning for busy families",
            "Deep cleans before holidays and graduation parties",
            "Move-out cleans for rentals near Otterbein",
        ],
        "faqs": [
            ("Do you clean homes on both the Franklin and Delaware County sides of Westerville?",
             "Yes. Westerville straddles both counties, and the whole city is in our service area, including the newer neighborhoods north of the county line."),
        ],
        "nearby": ["lewis-center", "polaris", "gahanna", "new-albany", "worthington", "galena"],
    },
    {
        "slug": "dublin", "name": "Dublin", "kind": "city", "tier": 1,
        "county": "Franklin, Delaware, and Union counties", "zips": ["43016", "43017"],
        "blurb": (
            "Dublin runs from the Scioto River west past Muirfield Village, home of the Memorial "
            "Tournament. Historic Dublin and Bridge Park sit at its center, with offices along "
            "Metro Place and Frantz Road and neighborhoods stretching toward Jerome Township."
        ),
        "homes": (
            "Many Dublin homes were built from the 1980s onward: large two-story houses with "
            "finished basements, three or more bathrooms, and plenty of hardwood, stone, and "
            "stainless. Muirfield Village and Tartan Fields add bigger estate-style homes, while "
            "Bridge Park and Historic Dublin add condos and apartments. Bigger homes mean longer "
            "visits, so clear scope matters on the quote call."
        ),
        "needs": [
            "Recurring cleaning for larger family homes",
            "Move-in and move-out cleans for relocations",
            "Office cleaning around Metro Place and Bridge Park",
        ],
        "faqs": [
            ("Do you clean large homes in Muirfield Village and Tartan Fields?",
             "Yes. Larger homes simply take longer, so we&rsquo;ll ask about square footage, bathrooms, and finished basements on the call to quote the visit accurately."),
        ],
        "nearby": ["hilliard", "powell", "upper-arlington", "worthington", "plain-city"],
    },
    {
        "slug": "powell", "name": "Powell", "kind": "city", "tier": 1,
        "county": "Delaware County", "zips": ["43065"],
        "blurb": (
            "Powell sits in southern Delaware County along Sawmill Parkway and Liberty Road, a "
            "short drive from the Columbus Zoo and the Olentangy River. Its quick growth means "
            "plenty of newer construction around a small historic downtown at Four Corners."
        ),
        "homes": (
            "Most Powell homes are 1990s and newer two-stories in planned neighborhoods: open "
            "kitchens, high ceilings, bonus rooms, and finished basements. High ceilings and tall "
            "windows collect dust where a step stool won&rsquo;t reach, and big open kitchens show "
            "every fingerprint on stainless."
        ),
        "needs": [
            "Biweekly recurring cleaning around school and sports schedules",
            "Seasonal deep cleans",
            "Pre-listing cleans for home sales",
        ],
        "faqs": [
            ("Can you clean high ceilings and tall windows in newer Powell homes?",
             "Crews dust and clean what can be reached safely with standard ladders and extension tools. Mention two-story foyers or tall windows on the call so the visit is planned for them."),
        ],
        "nearby": ["dublin", "lewis-center", "worthington", "delaware", "galena"],
    },
    {
        "slug": "new-albany", "name": "New Albany", "kind": "city", "tier": 1,
        "county": "Franklin and Licking counties", "zips": ["43054"],
        "blurb": (
            "New Albany is known for its Georgian architecture, white horse fences, and a walkable "
            "village center around the Market Square and the New Albany&ndash;Plain schools campus, "
            "with a large business park on its eastern side."
        ),
        "homes": (
            "Homes in New Albany&rsquo;s planned neighborhoods are typically large brick Georgian "
            "and colonial designs with formal rooms, multiple staircases, and high-end finishes like "
            "natural stone, marble, and custom millwork. Those surfaces need the right products "
            "and a careful hand, and large homes need a clear plan for which rooms come first."
        ),
        "needs": [
            "Weekly or biweekly cleaning for larger homes",
            "Deep cleans before entertaining and holidays",
            "Office and business-park cleaning",
        ],
        "faqs": [
            ("Do you clean natural stone and marble surfaces?",
             "Yes. Tell us which counters, floors, and showers are natural stone so crews use stone-safe, pH-neutral products and avoid acidic cleaners."),
        ],
        "nearby": ["gahanna", "blacklick", "westerville", "pataskala", "reynoldsburg"],
    },
    {
        "slug": "upper-arlington", "name": "Upper Arlington", "kind": "city", "tier": 1,
        "county": "Franklin County", "zips": ["43220", "43221"],
        "blurb": (
            "Upper Arlington &mdash; UA to locals &mdash; sits just northwest of the Ohio State campus. "
            "It began as a planned suburb in the 1910s, and its curving streets mix 1920s Tudors and "
            "colonials, mid-century ranches, and new builds that replaced older homes."
        ),
        "homes": (
            "UA&rsquo;s older homes have plaster walls, original hardwood, leaded or divided-light "
            "windows, and vintage tile that shouldn&rsquo;t see harsh cleaners. The new builds that "
            "replaced older houses bring the opposite: large kitchens, many bathrooms, and modern "
            "finishes. One street can hold both, so the quote call asks about yours."
        ),
        "needs": [
            "Careful cleaning for older homes and original finishes",
            "Recurring weekly or biweekly service",
            "Deep cleans after renovations and rebuilds",
        ],
        "faqs": [
            ("Do you clean older homes with original tile and hardwood?",
             "Yes. Let us know about vintage tile, original floors, or delicate finishes, and crews will use gentle, surface-appropriate products."),
        ],
        "nearby": ["grandview-heights", "clintonville", "hilliard", "dublin", "worthington"],
    },
    {
        "slug": "worthington", "name": "Worthington", "kind": "city", "tier": 1,
        "county": "Franklin County", "zips": ["43085", "43235"],
        "blurb": (
            "Worthington sits directly north of Columbus along High Street. Founded in 1803, its "
            "Old Worthington core around the Village Green holds historic storefronts and homes, "
            "with Worthington Hills, Colonial Hills, and Rush Creek Village around it."
        ),
        "homes": (
            "Worthington has one of the area&rsquo;s widest age ranges of housing: early 19th-century "
            "homes near the Village Green, mid-century ranches and Cape Cods, Rush Creek&rsquo;s "
            "modernist homes, and newer construction on the edges. Mid-century and older homes "
            "often have original hardwood and built-ins that collect dust in every groove."
        ),
        "needs": [
            "Recurring cleaning for established neighborhoods",
            "Deep cleans for older homes",
            "Office cleaning along High Street and the Route 161 corridor",
        ],
        "faqs": [
            ("Do you serve both the 43085 and 43235 parts of Worthington?",
             "Yes. All of Worthington is in our service area, including the Linworth and Worthington Hills areas."),
        ],
        "nearby": ["clintonville", "powell", "westerville", "dublin", "upper-arlington"],
    },
    {
        "slug": "lewis-center", "name": "Lewis Center", "kind": "area", "tier": 1,
        "county": "Delaware County", "zips": ["43035"],
        "blurb": (
            "Lewis Center is the unincorporated area of Orange Township between Polaris and the city "
            "of Delaware along US-23, with Highbanks Metro Park on its western edge and the "
            "Olentangy schools throughout."
        ),
        "homes": (
            "Lewis Center grew fast from the late 1990s on, so most homes are newer two-stories in "
            "subdivisions off US-23, Lewis Center Road, and Cheshire Road. Expect open kitchens, "
            "large family rooms, three or more bathrooms, and finished basements &mdash; homes that are "
            "easy to maintain on a schedule once they&rsquo;re brought to a clean baseline."
        ),
        "needs": [
            "Recurring biweekly cleaning for growing families",
            "Deep cleans to start a recurring plan",
            "Move-in cleans for new construction",
        ],
        "faqs": [
            ("Do you clean new-construction homes before move-in?",
             "Yes. New homes often have fine construction dust on every surface. A move-in clean handles cabinets, closets, fixtures, and floors before furniture arrives."),
        ],
        "nearby": ["polaris", "powell", "westerville", "delaware", "galena", "sunbury"],
    },
    {
        "slug": "sunbury", "name": "Sunbury", "kind": "city", "tier": 1,
        "county": "Delaware County", "zips": ["43074"],
        "blurb": (
            "Sunbury is a Delaware County city northeast of Columbus, built around a historic town "
            "square and served by the Big Walnut schools. North Columbus Cleaning&rsquo;s business "
            "address is in Sunbury, and new neighborhoods have filled in around the older village "
            "streets as growth has moved up I-71."
        ),
        "homes": (
            "Sunbury mixes older homes near the town square with newer subdivisions on the edges of "
            "town and larger homes on rural lots. Newer homes bring open floor plans and plenty of "
            "hard flooring; rural properties bring mudrooms, pets, and the dirt that comes with "
            "country driveways."
        ),
        "needs": [
            "Weekly and biweekly recurring house cleaning",
            "Deep cleans for new and growing households",
            "Mudroom and entryway focus for rural properties",
        ],
        "faqs": [
            ("Is North Columbus Cleaning based in Sunbury?",
             "Yes. Our business address is 832 Callaway Ln in Sunbury. It&rsquo;s not a storefront; crews travel to homes and businesses across Sunbury and the surrounding area."),
            ("Do you offer biweekly house cleaning in Sunbury?",
             "Yes. Weekly, biweekly, and monthly recurring cleaning are all available in Sunbury and nearby Galena."),
        ],
        "nearby": ["galena", "lewis-center", "delaware", "westerville", "new-albany"],
    },
    {
        "slug": "delaware", "name": "Delaware", "kind": "city", "tier": 1,
        "county": "Delaware County", "zips": ["43015"],
        "blurb": (
            "The city of Delaware is the Delaware County seat and home to Ohio Wesleyan University. "
            "Its historic downtown along Sandusky Street is surrounded by older neighborhoods, with "
            "newer growth on the city&rsquo;s south and west sides."
        ),
        "homes": (
            "Near downtown and Ohio Wesleyan you&rsquo;ll find older homes, many converted to rentals, "
            "with original woodwork and tight floor plans. The south and west sides add newer "
            "subdivisions with open layouts. Student rentals turn over every year, which makes "
            "move-out timing around lease dates important."
        ),
        "needs": [
            "Move-out cleans for rentals near Ohio Wesleyan",
            "Recurring cleaning for newer subdivisions",
            "Deep cleans for older homes downtown",
        ],
        "faqs": [
            ("Do you clean student rentals near Ohio Wesleyan?",
             "Yes. Move-out and turnover cleans for rentals are available; book early around lease-end dates, when demand is highest."),
        ],
        "nearby": ["powell", "lewis-center", "sunbury", "galena"],
    },
    {
        "slug": "hilliard", "name": "Hilliard", "kind": "city", "tier": 1,
        "county": "Franklin County", "zips": ["43026"],
        "blurb": (
            "Hilliard is a west-side suburb with a revitalized Old Hilliard district, the Heritage "
            "Rail Trail, and neighborhoods spread across three high-school areas: Davidson, Darby, "
            "and Bradley."
        ),
        "homes": (
            "Hilliard&rsquo;s housing runs from older homes near Old Hilliard to 1980s&ndash;2000s "
            "subdivisions and newer developments west toward the Big Darby. Many are two-story "
            "family homes with finished basements, plus a growing number of apartments and "
            "townhomes that turn over regularly."
        ),
        "needs": [
            "Recurring cleaning for family homes",
            "Move-out cleans for apartments and townhomes",
            "Office cleaning along Cemetery Road and the I-270 corridor",
        ],
        "faqs": [
            ("Do you clean apartments and townhomes in Hilliard?",
             "Yes. Apartment and townhome cleaning works the same as a house: standard, deep, or move-out, quoted for the size of the unit."),
        ],
        "nearby": ["dublin", "upper-arlington", "grove-city", "plain-city"],
    },
    {
        "slug": "gahanna", "name": "Gahanna", "kind": "city", "tier": 1,
        "county": "Franklin County", "zips": ["43230"],
        "blurb": (
            "Gahanna sits northeast of downtown along Big Walnut Creek, with the Creekside District "
            "and Olde Gahanna at its center and Easton and the airport just to the west."
        ),
        "homes": (
            "Gahanna&rsquo;s neighborhoods are mostly established: ranches and split-levels from the "
            "1960s&ndash;1980s, two-stories from the &rsquo;90s, and some newer infill. Split-level "
            "layouts mean lots of short staircases and multiple floor types &mdash; carpet, hardwood, "
            "and tile in the same few rooms."
        ),
        "needs": [
            "Biweekly recurring cleaning",
            "Move-out cleans for homes and rentals",
            "Deep cleans for established homes",
        ],
        "faqs": [
            ("Do you serve all of Gahanna, including near Easton?",
             "Yes. All of Gahanna is in our service area, along with Easton, Blacklick, and New Albany next door."),
        ],
        "nearby": ["easton", "blacklick", "new-albany", "westerville", "reynoldsburg"],
    },
    {
        "slug": "clintonville", "name": "Clintonville", "kind": "neighborhood", "tier": 1,
        "county": "Franklin County", "zips": ["43202", "43214"],
        "blurb": (
            "Clintonville is the tree-lined Columbus neighborhood stretching north from the Ohio "
            "State campus area toward Worthington, between the Olentangy River and the railroad, "
            "with Indianola and High Street running through it."
        ),
        "homes": (
            "Clintonville is mostly pre-war and mid-century housing: bungalows, foursquares, "
            "Tudors, and Cape Cods with hardwood floors, built-ins, radiators, and original trim. "
            "Those details collect dust in every groove, and older bathrooms with vintage tile need "
            "gentle products. Doubles and rentals near campus turn over every summer."
        ),
        "needs": [
            "Careful cleaning for older homes and original woodwork",
            "Move-out cleans for rentals near Ohio State",
            "Recurring biweekly cleaning",
        ],
        "faqs": [
            ("Can you clean around radiators and original woodwork?",
             "Yes. Crews dust radiators, built-ins, and trim by hand and use gentle products on original finishes and vintage tile."),
        ],
        "nearby": ["worthington", "upper-arlington", "grandview-heights", "german-village"],
    },
    {
        "slug": "grove-city", "name": "Grove City", "kind": "city", "tier": 1,
        "county": "Franklin County", "zips": ["43123"],
        "blurb": (
            "Grove City sits southwest of downtown Columbus off I-71, with a walkable Town Center "
            "along Broadway and the former Beulah Park racetrack grounds, now a neighborhood of new "
            "homes beside a large central park."
        ),
        "homes": (
            "Grove City&rsquo;s older streets near the Town Center hold mid-century homes, while "
            "neighborhoods off Stringtown and Hoover roads and Beulah Park add newer two-stories "
            "and townhomes. Apartments along the I-71 and Stringtown corridor turn over often, which "
            "makes move-out cleaning a regular need here."
        ),
        "needs": [
            "Move-out cleans for apartments and rentals",
            "Recurring cleaning for family homes",
            "Commercial cleaning along Stringtown Road and Broadway",
        ],
        "faqs": [
            ("Do you have an office in Grove City?",
             "No. Grove City is part of our service area; our business address is in Sunbury and crews travel to homes and businesses here."),
        ],
        "nearby": ["urbancrest", "harrisburg", "hilliard", "commercial-point", "obetz"],
    },
    {
        "slug": "bexley", "name": "Bexley", "kind": "city", "tier": 1,
        "county": "Franklin County", "zips": ["43209"],
        "blurb": (
            "Bexley is a small independent city about four miles east of downtown, surrounded by "
            "Columbus. Capital University, the Ohio Governor&rsquo;s Residence, Jeffrey Mansion, and "
            "the shops on East Main Street sit among some of the area&rsquo;s oldest large homes."
        ),
        "homes": (
            "Bexley is known for early 20th-century homes: brick and stone Tudors, colonials, and "
            "Prairie-style houses on large lots, many with plaster walls, original hardwood, "
            "leaded-glass windows, and several floors of rooms. They reward careful, unhurried "
            "cleaning and the right products for older finishes."
        ),
        "needs": [
            "Deep cleans for large older homes",
            "Recurring weekly or biweekly cleaning",
            "Careful care for original woodwork, plaster, and vintage tile",
        ],
        "faqs": [
            ("Do you clean large historic homes in Bexley?",
             "Yes. Larger, older homes take longer, so the quote call covers the number of floors, bathrooms, and any delicate finishes before anything is booked."),
        ],
        "nearby": ["german-village", "easton", "reynoldsburg", "schumacher-place", "blacklick"],
    },
    {
        "slug": "pickerington", "name": "Pickerington", "kind": "city", "tier": 1,
        "county": "Fairfield and Franklin counties", "zips": ["43147"],
        "blurb": (
            "Pickerington is a southeast suburb, mostly in Fairfield County, known as the &ldquo;Violet "
            "Capital of Ohio.&rdquo; Olde Pickerington Village sits at its center, surrounded by "
            "neighborhoods served by Pickerington Central and North high schools."
        ),
        "homes": (
            "Most Pickerington homes are 1990s and newer two-stories and ranches in planned "
            "subdivisions, many with finished basements and large family rooms. Families with kids "
            "in activities and pets make up much of the area, which is exactly where a recurring "
            "schedule saves the most time."
        ),
        "needs": [
            "Recurring biweekly cleaning",
            "Deep cleans to start a plan or reset before holidays",
            "Move-in cleans for buyers",
        ],
        "faqs": [
            ("Do you serve the Fairfield County side of Pickerington?",
             "Yes. All of Pickerington is in our service area, on both the Fairfield and Franklin County sides, along with nearby Canal Winchester and Reynoldsburg."),
        ],
        "nearby": ["reynoldsburg", "canal-winchester", "blacklick", "lithopolis"],
    },
    {
        "slug": "reynoldsburg", "name": "Reynoldsburg", "kind": "city", "tier": 1,
        "county": "Franklin, Licking, and Fairfield counties", "zips": ["43068"],
        "blurb": (
            "Reynoldsburg sits on the east side of the Columbus area, where Franklin, Licking, and "
            "Fairfield counties meet. Known as the birthplace of the commercial tomato, it centers on "
            "Olde Reynoldsburg along Main Street."
        ),
        "homes": (
            "Reynoldsburg has a broad mix: mid-century ranches near Olde Reynoldsburg, 1970s&ndash;1990s "
            "neighborhoods, newer subdivisions toward the Licking County side, and a large number of "
            "apartments and rentals. That mix makes both recurring house cleaning and move-out "
            "cleaning common requests."
        ),
        "needs": [
            "Move-out cleans for rentals and apartments",
            "Recurring cleaning for family homes",
            "Deep cleans for established homes",
        ],
        "faqs": [
            ("Do you clean on the Licking County side of Reynoldsburg?",
             "Yes. Reynoldsburg spans three counties and the whole city is in our service area."),
        ],
        "nearby": ["pickerington", "blacklick", "bexley", "pataskala", "canal-winchester"],
    },
    {
        "slug": "grandview-heights", "name": "Grandview Heights", "kind": "city", "tier": 1,
        "county": "Franklin County", "zips": ["43212"],
        "blurb": (
            "Grandview Heights is a small walkable city just northwest of downtown Columbus, between "
            "the Olentangy River and Upper Arlington, with shops and restaurants along Grandview "
            "Avenue and the Grandview Yard development on its eastern edge."
        ),
        "homes": (
            "Most of Grandview&rsquo;s houses date to the early 20th century: foursquares, bungalows, "
            "and brick colonials on narrow lots, many with hardwood floors, built-ins, and "
            "renovated kitchens. Grandview Yard adds newer apartments and townhomes, which bring "
            "regular move-in and move-out turnovers."
        ),
        "needs": [
            "Recurring cleaning for older homes",
            "Move-in and move-out cleans for Grandview Yard apartments",
            "Deep cleans after renovations",
        ],
        "faqs": [
            ("Do you clean apartments at Grandview Yard?",
             "Yes. Apartment cleaning, including move-in and move-out cleans, is available throughout Grandview Heights."),
        ],
        "nearby": ["upper-arlington", "clintonville", "hilliard", "german-village"],
    },
    {
        "slug": "polaris", "name": "Polaris", "kind": "area", "tier": 1,
        "county": "Delaware and Franklin counties", "zips": ["43240"],
        "blurb": (
            "The Polaris area surrounds Polaris Parkway and I-71 on the north edge of Columbus, "
            "anchored by Polaris Fashion Place and a dense mix of offices, apartments, and newer "
            "neighborhoods."
        ),
        "homes": (
            "Polaris is mostly newer construction: apartments and townhomes close to the Parkway and "
            "single-family neighborhoods around it, plus office buildings and medical facilities. "
            "Frequent apartment turnover and lots of nearby businesses make move-out and commercial "
            "cleaning especially relevant here."
        ),
        "needs": [
            "Move-out cleans for apartments and townhomes",
            "Office and medical-suite cleaning",
            "Recurring cleaning for nearby neighborhoods",
        ],
        "faqs": [
            ("Do you clean offices in the Polaris area?",
             "Yes. Commercial and office cleaning is available around Polaris Parkway, usually on evenings or weekends."),
        ],
        "nearby": ["lewis-center", "westerville", "worthington", "powell"],
    },
    {
        "slug": "easton", "name": "Easton", "kind": "neighborhood", "tier": 1,
        "county": "Franklin County", "zips": ["43219"],
        "blurb": (
            "Easton is the northeast Columbus district around Easton Town Center, near I-270 and "
            "Morse Road, with office buildings, hotels, apartments, and established neighborhoods "
            "close by."
        ),
        "homes": (
            "Around Easton you&rsquo;ll find newer apartment communities and townhomes alongside "
            "established single-family neighborhoods off Morse, Stelzer, and Sunbury roads. The "
            "district&rsquo;s many offices and medical buildings make commercial cleaning a large "
            "share of the local need."
        ),
        "needs": [
            "Office and commercial cleaning",
            "Move-out cleans for apartments",
            "Recurring house cleaning for nearby neighborhoods",
        ],
        "faqs": [
            ("Do you have an office at Easton?",
             "No. Easton is part of our service area; our business address is in Sunbury and crews travel to homes and businesses around Easton."),
        ],
        "nearby": ["gahanna", "blacklick", "new-albany", "bexley", "westerville"],
    },
    {
        "slug": "galena", "name": "Galena", "kind": "village", "tier": 2,
        "county": "Delaware County", "zips": ["43021"],
        "blurb": (
            "Galena is a small Delaware County village at the north end of Hoover Reservoir, a few "
            "miles west of Sunbury and part of the Big Walnut school district."
        ),
        "homes": (
            "Galena pairs a small historic village core with newer subdivisions and homes on larger "
            "lots around the reservoir. Larger lots and lake access mean muddy boots, pets, and "
            "sandy floors &mdash; entryways and mudrooms get a lot of attention."
        ),
        "needs": [
            "Recurring house cleaning",
            "Deep cleans for larger homes",
            "Entryway and mudroom focus",
        ],
        "faqs": [
            ("Do you serve homes around Hoover Reservoir near Galena?",
             "Yes. Galena and the surrounding area are in our service area, a short drive from our Sunbury base."),
        ],
        "nearby": ["sunbury", "westerville", "lewis-center", "delaware"],
    },
    {
        "slug": "plain-city", "name": "Plain City", "kind": "village", "tier": 2,
        "county": "Madison and Union counties", "zips": ["43064"],
        "blurb": (
            "Plain City is a village northwest of Columbus that straddles Madison and Union counties, "
            "known for the clock tower downtown and the farm community around it, with new "
            "neighborhoods growing in from the Dublin and Jerome Township side."
        ),
        "homes": (
            "Plain City has older homes near the village center, farmhouses on rural lots, and a "
            "growing number of new subdivisions toward Dublin. New homes need construction-dust "
            "move-in cleans; rural homes need extra attention for mud, pets, and entryways."
        ),
        "needs": [
            "Move-in cleans for new construction",
            "Recurring house cleaning",
            "Deep cleans for farmhouses and older homes",
        ],
        "faqs": [
            ("Do you serve both the Madison and Union County sides of Plain City?",
             "Yes. The whole village and the surrounding area are in our service area."),
        ],
        "nearby": ["dublin", "hilliard"],
    },
    {
        "slug": "blacklick", "name": "Blacklick", "kind": "area", "tier": 2,
        "county": "Franklin and Licking counties", "zips": ["43004"],
        "blurb": (
            "Blacklick is the 43004 area east of Gahanna in Jefferson Township, between New Albany "
            "and Reynoldsburg along Reynoldsburg&ndash;New Albany Road, with parts inside Columbus."
        ),
        "homes": (
            "Blacklick mixes established homes on larger lots with newer subdivisions and "
            "townhomes. Bigger lots bring mudrooms and garages that carry dirt inside, while newer "
            "townhomes are compact but full of hard flooring and fixtures."
        ),
        "needs": [
            "Recurring house cleaning",
            "Move-in cleans for newer homes",
            "Deep cleans before holidays",
        ],
        "faqs": [
            ("Is Blacklick part of your service area?",
             "Yes. The whole 43004 area is covered, along with Gahanna, New Albany, and Reynoldsburg nearby."),
        ],
        "nearby": ["gahanna", "new-albany", "reynoldsburg", "easton", "pataskala"],
    },
    {
        "slug": "pataskala", "name": "Pataskala", "kind": "city", "tier": 2,
        "county": "Licking County", "zips": ["43062"],
        "blurb": (
            "Pataskala is a Licking County city east of Columbus along State Routes 16 and 310, "
            "where farmland is giving way to new neighborhoods as western Licking County grows."
        ),
        "homes": (
            "Pataskala has older homes in its original village area, homes on rural lots, and many "
            "new subdivisions. New construction calls for move-in cleans to clear builder dust; "
            "rural properties call for extra attention to entryways, floors, and pet hair."
        ),
        "needs": [
            "Move-in cleans for new construction",
            "Recurring house cleaning",
            "Deep cleans for rural homes",
        ],
        "faqs": [
            ("Do you travel out to Pataskala?",
             "Yes. Pataskala is in our service area; mention your address on the quote call so we can confirm scheduling."),
        ],
        "nearby": ["reynoldsburg", "blacklick", "new-albany"],
    },
    {
        "slug": "german-village", "name": "German Village", "kind": "neighborhood", "tier": 2,
        "county": "Franklin County", "zips": ["43206", "43215"],
        "blurb": (
            "German Village is the brick-street neighborhood immediately south of downtown Columbus, "
            "with Schiller Park, Third Street, and the Book Loft among 19th-century brick cottages."
        ),
        "homes": (
            "German Village homes are mostly 19th-century brick cottages and townhouses with plaster "
            "walls, original woodwork, narrow staircases, and small but busy kitchens. Many are "
            "renovated, and a number operate as short-term rentals for visitors downtown."
        ),
        "needs": [
            "Careful cleaning for historic homes",
            "Airbnb and short-term rental turnovers",
            "Recurring cleaning for full-time residents",
        ],
        "faqs": [
            ("Do you clean short-term rentals in German Village?",
             "Yes. Turnover cleaning for Airbnb and VRBO units is available in German Village and the nearby Brewery District."),
        ],
        "nearby": ["brewery-district", "schumacher-place", "merion-village", "bexley"],
    },
    {
        "slug": "brewery-district", "name": "Brewery District", "kind": "neighborhood", "tier": 2,
        "county": "Franklin County", "zips": ["43215", "43206"],
        "blurb": (
            "The Brewery District runs along South Front Street and South High Street, just south of "
            "downtown and west of German Village, a few blocks from Scioto Audubon Metro Park."
        ),
        "homes": (
            "Converted brewery buildings and brick warehouses now hold lofts, alongside newer condos "
            "and apartments. Loft living means open spaces, exposed brick and ductwork that collect "
            "dust, and plenty of short-term rentals serving downtown visitors."
        ),
        "needs": [
            "Airbnb and short-term rental turnovers",
            "Loft and condo cleaning",
            "Move-out cleans for apartments",
        ],
        "faqs": [
            ("Do you clean lofts with exposed brick and ductwork?",
             "Yes. Crews dust reachable exposed brick, beams, and ductwork and can plan extra time for high surfaces if you mention them."),
        ],
        "nearby": ["german-village", "schumacher-place", "merion-village"],
    },
    {
        "slug": "merion-village", "name": "Merion Village", "kind": "neighborhood", "tier": 2,
        "county": "Franklin County", "zips": ["43206", "43207"],
        "blurb": (
            "Merion Village sits just south of German Village, roughly between Thurman Avenue and the "
            "railroad, with Parsons Avenue as its commercial edge."
        ),
        "homes": (
            "Housing here is mostly cottages, foursquares, and doubles, many renovated as owner "
            "homes or rentals. Older floors, original trim, and compact bathrooms are typical, and "
            "rental turnovers make move-out cleaning a regular need."
        ),
        "needs": [
            "Move-out cleans for doubles and rentals",
            "Recurring cleaning for owner-occupied homes",
            "Deep cleans after renovation",
        ],
        "faqs": [
            ("Do you clean both sides of a double?",
             "Yes. Each unit is quoted on its own, or together if both sides need cleaning the same day."),
        ],
        "nearby": ["german-village", "schumacher-place", "brewery-district", "obetz"],
    },
    {
        "slug": "schumacher-place", "name": "Schumacher Place", "kind": "neighborhood", "tier": 2,
        "county": "Franklin County", "zips": ["43206"],
        "blurb": (
            "Schumacher Place is the smaller historic neighborhood east of German Village and west of "
            "Parsons Avenue, about a mile south of downtown, with brick cottages and renovated doubles "
            "on Whittier, Jaeger, and Reinhard streets."
        ),
        "homes": (
            "Schumacher Place shares German Village&rsquo;s brick-cottage character with a few more "
            "doubles and renovated homes. Expect plaster walls, older hardwood, and tight "
            "staircases &mdash; homes that benefit from careful, detailed cleaning."
        ),
        "needs": [
            "Recurring cleaning for historic homes",
            "Move-out cleans for rentals",
            "Deep cleans after renovation",
        ],
        "faqs": [
            ("Do you serve Schumacher Place and the streets around Parsons Avenue?",
             "Yes. Schumacher Place, German Village, Merion Village, and the Brewery District are all in our service area."),
        ],
        "nearby": ["german-village", "merion-village", "brewery-district", "bexley"],
    },
    {
        "slug": "canal-winchester", "name": "Canal Winchester", "kind": "city", "tier": 2,
        "county": "Franklin and Fairfield counties", "zips": ["43110"],
        "blurb": (
            "Canal Winchester is about 16 miles southeast of downtown, where a historic canal-town "
            "center meets newer subdivisions and retail along Gender Road, reaching into Fairfield "
            "County."
        ),
        "homes": (
            "Brick storefronts and older homes line the historic downtown, while most residents "
            "live in newer subdivisions with larger family homes toward US-33. Newer homes mean "
            "open kitchens, multiple bathrooms, and lots of hard flooring."
        ),
        "needs": [
            "Recurring biweekly cleaning",
            "Deep cleans to start a plan",
            "Move-in cleans for new construction",
        ],
        "faqs": [
            ("Do you serve Canal Winchester and nearby Lithopolis?",
             "Yes. Both are in our service area, along with Pickerington and Groveport."),
        ],
        "nearby": ["pickerington", "groveport", "lithopolis", "reynoldsburg"],
    },
    {
        "slug": "groveport", "name": "Groveport", "kind": "city", "tier": 3,
        "county": "Franklin County", "zips": ["43125"],
        "blurb": (
            "Groveport is a canal-era town about 11 miles southeast of downtown, with a compact Main "
            "Street and neighborhoods spreading toward Hamilton Road."
        ),
        "homes": (
            "Homes run from older village houses near Main Street to newer subdivisions on the "
            "edges of town. The nearby Rickenbacker area&rsquo;s warehouses and logistics businesses "
            "also bring office and breakroom cleaning needs."
        ),
        "needs": [
            "Recurring house cleaning",
            "Deep cleans for older village homes",
            "Small office and breakroom cleaning",
        ],
        "faqs": [
            ("Do you clean small offices near Rickenbacker?",
             "Yes. Office and breakroom cleaning can be quoted for businesses in and around Groveport."),
        ],
        "nearby": ["canal-winchester", "obetz", "lockbourne", "pickerington"],
    },
    {
        "slug": "obetz", "name": "Obetz", "kind": "village", "tier": 3,
        "county": "Franklin County", "zips": ["43207"],
        "blurb": (
            "Obetz is a south-side village inside the I-270 loop, about seven miles from downtown "
            "along Alum Creek Drive, home to Fortress Obetz and Memorial Park."
        ),
        "homes": (
            "Obetz is mostly ranch houses and modest two-stories on established streets, with some "
            "newer construction. Compact homes are quick to keep up with on a recurring schedule."
        ),
        "needs": [
            "Recurring house cleaning",
            "Move-out cleans for rentals",
            "Deep cleans before holidays",
        ],
        "faqs": [
            ("Is Obetz in your service area?",
             "Yes. Obetz and the surrounding 43207 area are covered."),
        ],
        "nearby": ["groveport", "lockbourne", "merion-village", "grove-city"],
    },
    {
        "slug": "lockbourne", "name": "Lockbourne", "kind": "village", "tier": 3,
        "county": "Franklin and Pickaway counties", "zips": ["43137"],
        "blurb": (
            "Lockbourne is a small village about 13 miles south of downtown, just past Rickenbacker, "
            "with residential streets off Lockbourne Road and the old canal corridor."
        ),
        "homes": (
            "Lockbourne is quiet and spread out, with older village homes and houses on larger lots. "
            "Visits here are usually standard or deep house cleaning on a set schedule."
        ),
        "needs": [
            "Recurring house cleaning",
            "Deep cleans",
            "Small business cleaning near Rickenbacker",
        ],
        "faqs": [
            ("Do you travel to Lockbourne?",
             "Yes. Lockbourne is in our service area; recurring visits are scheduled alongside nearby Groveport and Obetz."),
        ],
        "nearby": ["groveport", "obetz", "commercial-point"],
    },
    {
        "slug": "commercial-point", "name": "Commercial Point", "kind": "village", "tier": 3,
        "county": "Pickaway County", "zips": ["43116"],
        "blurb": (
            "Commercial Point is a growing Pickaway County village about 18 miles south of Columbus "
            "along US-23, with an old Main Street core between the Scioto River and the Teays Valley "
            "schools."
        ),
        "homes": (
            "New subdivisions now surround the original village, so most homes are newer family "
            "houses. New construction calls for move-in cleans; established households tend to "
            "want recurring biweekly service."
        ),
        "needs": [
            "Move-in cleans for new construction",
            "Recurring house cleaning",
            "Deep cleans",
        ],
        "faqs": [
            ("Do you clean new-construction homes in Commercial Point?",
             "Yes. Move-in cleans remove builder dust from cabinets, closets, fixtures, and floors before you move in."),
        ],
        "nearby": ["ashville", "harrisburg", "grove-city", "lockbourne"],
    },
    {
        "slug": "ashville", "name": "Ashville", "kind": "village", "tier": 3,
        "county": "Pickaway County", "zips": ["43103"],
        "blurb": (
            "Ashville sits on US-23 in Pickaway County, roughly 20 miles south of downtown Columbus, "
            "with a historic railroad depot and a small walkable downtown."
        ),
        "homes": (
            "Ashville has older village houses near downtown and newer homes going up on the edges "
            "of town, many with Teays Valley families. Older homes need gentle care for original "
            "floors; new ones need move-in cleans."
        ),
        "needs": [
            "Recurring house cleaning",
            "Move-in cleans for new homes",
            "Deep cleans for older homes",
        ],
        "faqs": [
            ("Is Ashville in your service area?",
             "Yes. Ashville and nearby Commercial Point are covered."),
        ],
        "nearby": ["commercial-point", "lithopolis", "lockbourne"],
    },
    {
        "slug": "lithopolis", "name": "Lithopolis", "kind": "village", "tier": 3,
        "county": "Fairfield County", "zips": ["43136"],
        "blurb": (
            "Lithopolis is a small Fairfield County village about 17 miles southeast of Columbus, "
            "just south of Canal Winchester, known for the Wagnalls Memorial library and theater."
        ),
        "homes": (
            "Brick village homes near the Wagnalls Memorial sit alongside newer streets and "
            "subdivisions. Visits are mostly recurring and deep house cleaning."
        ),
        "needs": [
            "Recurring house cleaning",
            "Deep cleans",
            "Move-in cleans for newer homes",
        ],
        "faqs": [
            ("Do you serve Lithopolis?",
             "Yes. Lithopolis is in our service area along with nearby Canal Winchester and Pickerington."),
        ],
        "nearby": ["canal-winchester", "pickerington", "ashville"],
    },
    {
        "slug": "urbancrest", "name": "Urbancrest", "kind": "village", "tier": 3,
        "county": "Franklin County", "zips": ["43123"],
        "blurb": (
            "Urbancrest is a small Franklin County village beside Grove City, about nine miles "
            "southwest of downtown and sharing the 43123 zip, with residential streets off Central "
            "Avenue."
        ),
        "homes": (
            "Urbancrest is a compact residential village of single-family homes. Visits here are "
            "usually scheduled along with nearby Grove City."
        ),
        "needs": [
            "Recurring house cleaning",
            "Deep cleans",
            "Move-out cleans",
        ],
        "faqs": [
            ("Do you serve Urbancrest?",
             "Yes. Urbancrest is covered along with Grove City next door."),
        ],
        "nearby": ["grove-city", "harrisburg"],
    },
    {
        "slug": "harrisburg", "name": "Harrisburg", "kind": "village", "tier": 3,
        "county": "Franklin County", "zips": ["43126"],
        "blurb": (
            "Harrisburg, Ohio &mdash; the village on Harrisburg Pike, not the city in Pennsylvania &mdash; "
            "sits about 15 miles southwest of downtown, where Franklin County meets Pickaway, near "
            "the Big Darby corridor."
        ),
        "homes": (
            "Harrisburg is a small Main Street core with homes on rural edges. Rural properties "
            "bring extra mud, pets, and entryway cleaning."
        ),
        "needs": [
            "Recurring house cleaning",
            "Deep cleans",
            "Entryway and floor focus for rural homes",
        ],
        "faqs": [
            ("Do you serve Harrisburg, Ohio?",
             "Yes. Harrisburg is covered along with Grove City and Commercial Point nearby."),
        ],
        "nearby": ["grove-city", "commercial-point", "urbancrest"],
    },
]

LOCATION_BY_SLUG = {n["slug"]: n for n in LOCATIONS}


def place_name(n):
    """How a location is named in headings: neighborhoods carry 'Columbus'."""
    if n["kind"] == "neighborhood":
        return f"{n['name']}, Columbus, OH"
    return f"{n['name']}, OH"


# ============ SERVICE + LOCATION PAGES ============
# Only combinations with distinct local intent get a page. Each has its own
# local copy; anything not listed here redirects to the location page.

COMBOS = {
    # ---- Deep cleaning ----
    ("deep-cleaning", "westerville"): {
        "local": (
            "Westerville&rsquo;s mix of older Uptown homes and 1970s&ndash;1990s two-stories means "
            "deep cleans often focus on what decades of normal life leave behind: grease film on "
            "kitchen cabinets, soap scum in original or builder-grade tile, dusty baseboards and "
            "trim, and window sills that haven&rsquo;t been detailed in years."
        ),
        "when": "Common timing: spring cleaning, before graduation parties and holiday hosting, and before starting a recurring plan.",
        "faqs": [("Should I book a deep clean before starting biweekly service in Westerville?",
                  "Usually, yes. A first deep clean brings the home to a baseline, so the biweekly visits after it can stay shorter and more consistent.")],
    },
    ("deep-cleaning", "dublin"): {
        "local": (
            "Dublin homes tend to be large, with finished basements, several bathrooms, and plenty "
            "of stone and stainless. A deep clean here is about scope: every bathroom&rsquo;s grout "
            "and glass, inside large kitchen appliances, basement living areas, and trim across "
            "two or three floors."
        ),
        "when": "Common timing: before hosting during the Memorial Tournament or holidays, after a renovation, or before listing a home.",
        "faqs": [("How long does a deep clean take for a large Dublin home?",
                  "It depends on square footage, bathrooms, and condition. Expect it to take much longer than a standard visit; you&rsquo;ll get an estimate with your quote.")],
    },
    ("deep-cleaning", "powell"): {
        "local": (
            "Powell&rsquo;s newer homes have high ceilings, two-story foyers, large windows, and open "
            "kitchens. Deep cleans focus on high dust (fans, fixtures, ledges reachable with "
            "extension tools), stainless and quartz in big kitchens, and the bonus rooms and "
            "basements that see heavy family use."
        ),
        "when": "Common timing: spring and fall resets, before holidays, and before school starts.",
        "faqs": [("Can you reach ceiling fans and ledges in two-story rooms?",
                  "Crews clean what can be reached safely with ladders and extension tools. Mention tall rooms on the quote call so time is planned for them.")],
    },
    ("deep-cleaning", "upper-arlington"): {
        "local": (
            "In Upper Arlington&rsquo;s 1920s Tudors and colonials, deep cleaning means detail work on "
            "original trim, built-ins, plaster, and vintage tile, using gentle products. In the new "
            "builds that replaced older homes, it&rsquo;s post-renovation dust and the extra "
            "bathrooms and large kitchens that come with modern layouts."
        ),
        "when": "Common timing: after a renovation or addition, before holidays, and when preparing a home for sale.",
        "faqs": [("Is a deep clean safe for original hardwood and vintage tile?",
                  "Yes, with the right products. Tell us about original finishes and crews will use gentle, surface-appropriate cleaners.")],
    },
    ("deep-cleaning", "worthington"): {
        "local": (
            "Worthington&rsquo;s older and mid-century homes have hardwood floors, built-ins, wood "
            "trim, and older bathrooms where buildup settles into grout and fixtures. A deep clean "
            "here spends time on detail: grooves in trim and cabinetry, radiators or baseboard "
            "heaters, and the edges of original floors."
        ),
        "when": "Common timing: spring cleaning, before family visits, and as a starting point for recurring service.",
        "faqs": [("Do you deep clean homes near the Village Green in Old Worthington?",
                  "Yes. All of Worthington is in our service area, including the older homes around the Village Green.")],
    },
    ("deep-cleaning", "new-albany"): {
        "local": (
            "New Albany&rsquo;s larger Georgian and colonial homes have formal rooms, natural stone, "
            "marble baths, and custom millwork. A deep clean here combines scale with care: "
            "stone-safe products, hand-detailing of millwork and trim, and a clear room-by-room "
            "plan for big homes."
        ),
        "when": "Common timing: before entertaining, after the holidays, and seasonally for larger homes.",
        "faqs": [("Do you use stone-safe products on marble and granite?",
                  "Yes. Let us know which surfaces are natural stone and crews will use pH-neutral, stone-safe products.")],
    },
    ("deep-cleaning", "hilliard"): {
        "local": (
            "Many Hilliard homes are two-story family houses with finished basements, which means "
            "two kitchens or wet bars in some cases, more bathrooms, and heavily used basement "
            "living space. Deep cleans cover all levels, with focus on kitchens, bathrooms, and "
            "the baseboards and floors that take the most traffic."
        ),
        "when": "Common timing: spring and fall, before holidays, and before starting a recurring schedule.",
        "faqs": [("Do you include finished basements in a deep clean?",
                  "Yes, if you want them included. Mention finished basements on the quote call so the visit is scoped and timed correctly.")],
    },
    ("deep-cleaning", "clintonville"): {
        "local": (
            "Clintonville&rsquo;s bungalows and foursquares come with radiators, built-in bookcases, "
            "original trim, and vintage bathroom tile. Deep cleaning here is mostly patient detail "
            "work &mdash; dust in the grooves, grime on older fixtures, and gentle treatment of "
            "finishes that harsh cleaners would damage."
        ),
        "when": "Common timing: spring cleaning, before the holidays, and before a home goes on the market.",
        "faqs": [("Can you clean radiators during a deep clean?",
                  "Yes. Crews dust and wipe radiators and the floor around and behind them where they can be reached safely.")],
    },
    ("deep-cleaning", "grove-city"): {
        "local": (
            "Grove City deep cleans range from established mid-century homes near the Town Center "
            "to newer houses in Beulah Park. For older homes the focus is built-up grime in kitchens "
            "and baths; for newer homes it&rsquo;s detail work across open kitchens, multiple "
            "bathrooms, and lots of hard flooring."
        ),
        "when": "Common timing: spring cleaning, before hosting, and before a move.",
        "faqs": [("Do you deep clean townhomes and condos in Grove City?",
                  "Yes. Deep cleans are quoted for the size and condition of the home, whether it&rsquo;s a townhome, condo, or single-family house.")],
    },
    ("deep-cleaning", "bexley"): {
        "local": (
            "Bexley&rsquo;s large early-1900s homes have several floors, plaster walls, leaded glass, "
            "original woodwork, and vintage tile. A deep clean is a careful, top-to-bottom job: "
            "hand-dusting trim and built-ins, gentle products on old finishes, and enough time "
            "planned for every floor."
        ),
        "when": "Common timing: before holidays and entertaining, seasonally, and before starting recurring service.",
        "faqs": [("How do you handle leaded-glass windows and original woodwork?",
                  "Gently. Crews use mild, surface-appropriate cleaners and soft cloths, and avoid anything abrasive on older glass and finishes.")],
    },
    # ---- Recurring house cleaning ----
    ("recurring-house-cleaning", "westerville"): {
        "local": (
            "Westerville families juggling school, sports, and work schedules are the classic fit "
            "for recurring cleaning. A biweekly visit keeps kitchens, bathrooms, and floors under "
            "control in the city&rsquo;s many two-story homes, and the same crew whenever possible "
            "means less explaining every time."
        ),
        "when": "Most common schedule: biweekly. Weekly suits larger households or homes with shedding pets.",
        "faqs": [("Can you clean on the same day every other week in Westerville?",
                  "Yes. Recurring visits are set on a regular day and time window, agreed when you book.")],
    },
    ("recurring-house-cleaning", "dublin"): {
        "local": (
            "Larger Dublin homes take real time to keep up with, which is why recurring service is "
            "popular with busy professionals and families here. Weekly or biweekly visits handle "
            "multiple bathrooms, big kitchens, and high-traffic floors so the house never falls "
            "behind."
        ),
        "when": "Most common schedule: weekly or biweekly, depending on home size and household.",
        "faqs": [("Is weekly cleaning worth it for a large Dublin home?",
                  "For larger homes with kids or pets, weekly visits often keep each clean shorter and the house consistently guest-ready. Biweekly works well for smaller households.")],
    },
    ("recurring-house-cleaning", "powell"): {
        "local": (
            "Powell&rsquo;s newer family homes &mdash; open kitchens, bonus rooms, finished basements &mdash; "
            "fit naturally on a recurring schedule. Visits work around school drop-offs and "
            "activities, with the same crew whenever possible."
        ),
        "when": "Most common schedule: biweekly during the school year; some families switch to weekly in summer.",
        "faqs": [("Can I change frequency later?",
                  "Yes. You can move between weekly, biweekly, and monthly as your household changes; just call to adjust.")],
    },
    ("recurring-house-cleaning", "new-albany"): {
        "local": (
            "New Albany&rsquo;s larger homes, with formal rooms, stone, and custom finishes, benefit "
            "from consistent care. Weekly or biweekly visits keep high-use rooms clean and give "
            "time on rotation for the formal spaces that are used less often."
        ),
        "when": "Most common schedule: weekly for larger homes, biweekly for smaller households.",
        "faqs": [("Can rooms be rotated so each visit focuses on different areas?",
                  "Yes. Rotating extras can be set up on the quote call so less-used rooms get attention on a schedule.")],
    },
    ("recurring-house-cleaning", "upper-arlington"): {
        "local": (
            "In Upper Arlington, recurring cleaning keeps both older homes and new builds in shape. "
            "Regular visits mean original hardwood and vintage tile get consistent, gentle care "
            "instead of occasional heavy scrubbing."
        ),
        "when": "Most common schedule: biweekly.",
        "faqs": [("Will the same crew learn the special care my older home needs?",
                  "That&rsquo;s the idea of recurring service: the same crew whenever possible, with your notes on delicate surfaces kept for every visit.")],
    },
    ("recurring-house-cleaning", "worthington"): {
        "local": (
            "Worthington&rsquo;s established neighborhoods are full of homes that are easier to keep "
            "up on a schedule than to rescue twice a year. Recurring visits handle kitchens, "
            "bathrooms, dusting of built-ins and trim, and floors on a steady rhythm."
        ),
        "when": "Most common schedule: biweekly; monthly for smaller, tidy households.",
        "faqs": [("Is monthly cleaning enough?",
                  "For smaller homes and tidy households it can be. Most families find biweekly keeps kitchens and bathrooms from building up between visits.")],
    },
    ("recurring-house-cleaning", "lewis-center"): {
        "local": (
            "Lewis Center&rsquo;s newer subdivisions are full of busy households and large open-plan "
            "homes &mdash; the setting where recurring cleaning saves the most weekend time. A first "
            "deep clean followed by biweekly visits is the usual pattern."
        ),
        "when": "Most common schedule: biweekly.",
        "faqs": [("Do you serve all of Orange Township?",
                  "Yes. Lewis Center and the rest of Orange Township are in our service area, along with Polaris and Powell nearby.")],
    },
    ("recurring-house-cleaning", "sunbury"): {
        "local": (
            "Sunbury is home base for North Columbus Cleaning, and weekly and biweekly house "
            "cleaning are the most requested services here. Newer subdivisions, homes near the town "
            "square, and rural properties all fit on a recurring schedule, with extra attention to "
            "entryways and mudrooms where country dirt comes in."
        ),
        "when": "Most common schedule: biweekly; weekly for larger households and homes with pets.",
        "faqs": [
            ("Do you offer biweekly house cleaning in Sunbury?",
             "Yes. Biweekly is the most common schedule, and weekly and monthly visits are available too."),
            ("Do you also serve Galena?",
             "Yes. Galena is a few miles from Sunbury and recurring visits are available there as well."),
        ],
    },
    ("recurring-house-cleaning", "delaware"): {
        "local": (
            "In the city of Delaware, recurring cleaning suits the newer neighborhoods on the south "
            "and west sides as well as older homes near downtown. A set schedule keeps busy "
            "households and faculty and staff near Ohio Wesleyan from losing weekends to chores."
        ),
        "when": "Most common schedule: biweekly.",
        "faqs": [("Can recurring service pause over the summer?",
                  "Schedules can be adjusted. Call with at least 24 hours&rsquo; notice to skip or reschedule visits.")],
    },
    ("recurring-house-cleaning", "gahanna"): {
        "local": (
            "Gahanna&rsquo;s split-levels and two-stories have lots of short staircases and mixed "
            "flooring &mdash; carpet, hardwood, and tile in the same few rooms. Recurring visits keep "
            "all of it under control, with kitchens and bathrooms cleaned to the same standard every "
            "time."
        ),
        "when": "Most common schedule: biweekly.",
        "faqs": [("Do you vacuum stairs on every visit?",
                  "Yes. Stairs are part of the standard floor care on recurring visits.")],
    },
    # ---- Move-in / move-out ----
    ("move-in-move-out-cleaning", "dublin"): {
        "local": (
            "Dublin sees steady relocations tied to its large employers and office corridor. "
            "Move-out cleans for sellers and renters, and move-in cleans for buyers, cover every "
            "cabinet, closet, and appliance in what are often large homes with several bathrooms "
            "and finished basements."
        ),
        "when": "Book after the last box is out, ideally a day or two before closing or the final walkthrough.",
        "faqs": [("Can you clean the day before closing?",
                  "Often, yes, if the home is empty. Call as early as you can to reserve the date.")],
    },
    ("move-in-move-out-cleaning", "westerville"): {
        "local": (
            "Westerville&rsquo;s mix of family homes, rentals near Otterbein, and apartments means "
            "move-out cleaning comes up year-round, with a spike around the end of the academic "
            "year. Empty-home cleans cover appliances, cabinets, closets, and floors."
        ),
        "when": "Book early for May and August lease turnovers near Otterbein.",
        "faqs": [("Do you clean rentals near Otterbein University?",
                  "Yes. Rental move-outs are available throughout Westerville; book early near the end of the academic year.")],
    },
    ("move-in-move-out-cleaning", "hilliard"): {
        "local": (
            "Hilliard&rsquo;s apartments, townhomes, and family houses all turn over regularly. "
            "Move-out cleans help renters with deposits and sellers at closing; move-in cleans give "
            "buyers a clean start, including inside every cabinet and appliance."
        ),
        "when": "Book after the home is empty, before the final walkthrough.",
        "faqs": [("Do you clean apartments for move-out in Hilliard?",
                  "Yes. Apartment and townhome move-outs are quoted by size and condition.")],
    },
    ("move-in-move-out-cleaning", "grove-city"): {
        "local": (
            "Grove City&rsquo;s apartments along the Stringtown corridor and its newer neighborhoods "
            "make move-out and move-in cleaning a regular need. Empty-home cleans focus on kitchens, "
            "bathrooms, closets, and floors &mdash; the areas landlords and buyers check first."
        ),
        "when": "Book after the last box is out; leave time before the walkthrough.",
        "faqs": [("Will a move-out clean cover inside the oven and fridge?",
                  "Yes. Inside the oven, fridge, microwave, and dishwasher are part of every move-out clean.")],
    },
    ("move-in-move-out-cleaning", "clintonville"): {
        "local": (
            "Clintonville&rsquo;s doubles and older rentals near Ohio State turn over heavily each "
            "summer. Move-out cleans in older homes take extra care around radiators, original "
            "trim, and vintage bathroom tile, along with every cabinet and appliance."
        ),
        "when": "Book early: late spring and August are the busiest times near campus.",
        "faqs": [("Can you clean both units of a double on the same day?",
                  "Often, yes. Each unit is quoted separately; mention both on the call to schedule them together.")],
    },
    ("move-in-move-out-cleaning", "gahanna"): {
        "local": (
            "In Gahanna, move-out cleaning is common for sellers in established neighborhoods and "
            "for renters near Easton and the Hamilton Road corridor. Split-level layouts mean "
            "several staircases and floor types to finish properly."
        ),
        "when": "Book after the home is empty, ideally a day or two before closing.",
        "faqs": [("Do you clean homes for sellers before closing?",
                  "Yes. Seller move-outs are the same empty-home checklist, timed before the buyer&rsquo;s final walkthrough.")],
    },
    ("move-in-move-out-cleaning", "polaris"): {
        "local": (
            "The Polaris area&rsquo;s apartments and townhomes turn over constantly, and nearby "
            "neighborhoods see regular relocations. Move-out cleans focus on what leasing offices "
            "inspect: kitchens, appliances, bathrooms, closets, and floors."
        ),
        "when": "Book after you&rsquo;ve moved out, before the leasing office inspection.",
        "faqs": [("Do you clean apartments near Polaris Parkway?",
                  "Yes. Apartment move-outs are quoted by size and condition throughout the Polaris area.")],
    },
    # ---- Commercial ----
    ("commercial-cleaning", "dublin"): {
        "local": (
            "Dublin has one of the area&rsquo;s largest office markets, from Metro Place and Frantz "
            "Road to Bridge Park. Commercial cleaning here is mostly small and mid-sized offices "
            "and suites that want evening or weekend service with a clear written scope."
        ),
        "when": "Typical schedules: two to five evenings a week, or weekly for smaller suites.",
        "faqs": [("Can you provide a certificate of insurance for my building?",
                  "Yes. Ask on the quote call and a certificate of insurance can be provided for your property manager.")],
    },
    ("commercial-cleaning", "polaris"): {
        "local": (
            "Around Polaris Parkway, office buildings, medical suites, and retail sit close together. "
            "Cleaning is scheduled after hours, with disinfection scope agreed in writing for medical "
            "and dental offices."
        ),
        "when": "Typical schedules: nightly or several evenings a week for busy offices; weekly for small suites.",
        "faqs": [("Do you clean medical offices near Polaris?",
                  "Medical and dental suites can be quoted, with disinfection requirements agreed in writing before service starts.")],
    },
    ("commercial-cleaning", "easton"): {
        "local": (
            "Easton&rsquo;s office buildings, coworking spaces, and medical offices around Easton "
            "Town Center need cleaning that happens after hours and stays out of the way. Scopes "
            "cover offices, restrooms, breakrooms, and high-touch disinfection."
        ),
        "when": "Typical schedules: evenings, two to five nights a week.",
        "faqs": [("Can you clean coworking or shared office suites?",
                  "Yes. Shared suites are scoped by area and frequency, including common kitchens and restrooms.")],
    },
    ("commercial-cleaning", "new-albany"): {
        "local": (
            "New Albany&rsquo;s business park and village center bring offices, professional suites, "
            "and studios. Cleaning is scheduled around business hours with a written scope and "
            "insured, background-checked crews."
        ),
        "when": "Typical schedules: weekly to several nights a week, depending on traffic.",
        "faqs": [("Do you clean offices in the New Albany village center?",
                  "Yes. Offices, suites, and studios throughout New Albany can be quoted.")],
    },
    ("commercial-cleaning", "westerville"): {
        "local": (
            "Westerville&rsquo;s Uptown storefronts, Polaris-adjacent offices, and professional "
            "suites along the State Route 3 corridor are typical commercial cleaning clients: small "
            "teams that need restrooms, breakrooms, and floors kept consistently clean."
        ),
        "when": "Typical schedules: weekly or a few evenings a week.",
        "faqs": [("Do you clean retail shops in Uptown Westerville?",
                  "Yes. Retail and storefront cleaning is scheduled before opening or after closing.")],
    },
    ("commercial-cleaning", "worthington"): {
        "local": (
            "Worthington&rsquo;s High Street businesses and the offices along the Route 161 and "
            "I-270 corridor are mostly small and mid-sized spaces. Cleaning is after hours, with "
            "restrooms, breakrooms, and high-touch surfaces on every visit."
        ),
        "when": "Typical schedules: weekly to several evenings a week.",
        "faqs": [("Do you clean professional offices in Old Worthington?",
                  "Yes. Offices and storefronts along High Street can be quoted for after-hours service.")],
    },
    ("commercial-cleaning", "grove-city"): {
        "local": (
            "Grove City&rsquo;s businesses along Stringtown Road, Broadway, and the Town Center &mdash; "
            "offices, salons, and retail &mdash; need dependable after-hours cleaning. Scopes cover "
            "customer areas, restrooms, breakrooms, and floors."
        ),
        "when": "Typical schedules: weekly or several evenings a week.",
        "faqs": [("Do you clean salons and retail shops in Grove City?",
                  "Yes. Salons, studios, and retail spaces are scheduled outside business hours.")],
    },
    ("commercial-cleaning", "hilliard"): {
        "local": (
            "Hilliard&rsquo;s office parks along Cemetery Road and the I-270 corridor and its Old "
            "Hilliard storefronts are a good fit for scheduled commercial cleaning with a clear, "
            "written scope."
        ),
        "when": "Typical schedules: weekly to several evenings a week.",
        "faqs": [("Can you clean on weekends only?",
                  "Yes, for many spaces. Weekend schedules are set up on the quote call.")],
    },
    # ---- Short-term rentals ----
    ("short-term-rental-cleaning", "german-village"): {
        "local": (
            "German Village is one of Columbus&rsquo; most popular areas for short-term rentals: "
            "historic brick cottages a short walk from downtown. Turnovers here mean careful work "
            "in older homes &mdash; narrow stairs, original floors, small kitchens &mdash; done inside a "
            "fixed check-out-to-check-in window."
        ),
        "when": "Turnovers are scheduled around your booking calendar, including weekends.",
        "faqs": [("Can you handle same-day turnovers in German Village?",
                  "Same-day turnovers can be arranged when the window allows. Share your typical check-out and check-in times on the quote call.")],
    },
    ("short-term-rental-cleaning", "brewery-district"): {
        "local": (
            "Brewery District lofts and condos near downtown are popular with visitors. Turnovers "
            "cover open loft spaces, exposed brick and ductwork dust, kitchens, bathrooms, linens, "
            "and restocking."
        ),
        "when": "Turnovers are scheduled around your booking calendar.",
        "faqs": [("Do you restock supplies between guests?",
                  "Yes, from the supplies you keep at the property: toiletries, paper goods, coffee, and similar items.")],
    },
    ("short-term-rental-cleaning", "clintonville"): {
        "local": (
            "Clintonville short-term rentals often host visitors for Ohio State events, graduations, "
            "and family stays. Turnovers in older bungalows and doubles cover the full clean, "
            "linens, restocking, and careful treatment of original finishes."
        ),
        "when": "Book ahead for Ohio State football weekends, graduation, and move-in weekends.",
        "faqs": [("Can you handle busy Ohio State weekends?",
                  "Yes, with notice. Share your calendar early for football, graduation, and move-in weekends.")],
    },
}

# ============ OLD URLS ============
# Location slugs that had pages under every old service before this rebuild.
OLD_LOCATION_SLUGS = [
    "worthington", "clintonville", "westerville", "dublin", "powell", "upper-arlington",
    "new-albany", "gahanna", "polaris", "lewis-center", "delaware", "hilliard", "grove-city",
    "groveport", "obetz", "canal-winchester", "lockbourne", "commercial-point", "ashville",
    "lithopolis", "urbancrest", "harrisburg", "german-village", "brewery-district",
    "merion-village", "schumacher-place",
]
OLD_SERVICE_SLUGS = [
    "residential-cleaning", "commercial-cleaning", "deep-cleaning", "recurring-service",
    "move-in-move-out-cleaning", "short-term-rental-cleaning",
]


# ============ DECEMBER 2026 CONSOLIDATION ============
# Small or overlapping areas merged into the nearest main town page (owner
# approved 2026-12-03). Their /locations/ URLs 301 to the target; they stay
# in the business's areaServed because they are still served.
MERGED_INTO = {
    "galena": "sunbury",
    "plain-city": "dublin",
    "blacklick": "gahanna",
    "easton": "gahanna",
    "polaris": "lewis-center",
    "pataskala": "reynoldsburg",
    "brewery-district": "german-village",
    "merion-village": "german-village",
    "schumacher-place": "german-village",
    "urbancrest": "grove-city",
    "harrisburg": "grove-city",
    "commercial-point": "grove-city",
    "groveport": "canal-winchester",
    "obetz": "canal-winchester",
    "lockbourne": "canal-winchester",
    "lithopolis": "canal-winchester",
    "ashville": "canal-winchester",
}

# Service-in-town pages are kept only for the six largest priority towns;
# every other combination 301s to the main service page.
COMBO_TOWNS = ["dublin", "delaware", "westerville", "hilliard", "upper-arlington", "gahanna"]
COMBOS = {k: v for k, v in COMBOS.items() if k[1] in COMBO_TOWNS}

# Off-topic posts unpublished and redirected to /blog.
BLOG_UNPUBLISHED = [
    "clean-paver-patio-before-guests",
    "seasonal-deck-cleaning-wood-vs-composite",
    "how-to-clean-vinyl-siding-columbus",
    "pool-season-house-cleaning-guide",
]
# Domains no blog post may link to (the owner's other sites).
BLOCKED_LINK_DOMAINS = ["columbuspaverpatio.com", "columbuswaterfiltration.com", "asphalt-columbus.com",
                        "basementremodelcolumbusohio.com", "kitchendesigncolumbusohio.com"]

IMAGE_ALTS.update({s["hero_img"]: s["img_alt"] for s in SERVICES})
