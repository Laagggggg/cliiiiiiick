# Ranking Plan: Mobile Detailing, Wilmington NC
_Output of `META_PROMPT.md`. Built from the skills in `seo-skills/` (mainly `localseoskills` + `claude-seo`)._

---

## Phase 1: Compliance gate (do this first)

| Profile | Maps link | Status to confirm |
|---|---|---|
| Porters Neck Mobile Car Detailing | [cid 8479489866900708842](https://www.google.com/maps?cid=8479489866900708842) | ⚠️ Name contains a place + keyword |
| Rapid Mobile Car Detailing Castle Hayne | [cid 5623112776189283](https://www.google.com/maps?cid=5623112776189283) | ⚠️ Name contains a place + keyword |
| Airlie Mobile Car Detailing Wilmington | [cid 10958097827348521420](https://www.google.com/maps?cid=10958097827348521420) | ⚠️ Name contains a place + keyword |
| Riverwalk Mobile Car Detailing | [cid 2775037535103726843](https://www.google.com/maps?cid=2775037535103726843) | ⚠️ Name contains a place + keyword |
| Spotless Mobile Car Detailing Wilmington | [cid 10329708027928680720](https://www.google.com/maps?cid=10329708027928680720) | ⚠️ Name contains a place + keyword |
| Urgent Mobile Car Detailing | [cid 3152422115331162884](https://www.google.com/maps?cid=3152422115331162884) | ⚠️ Name contains a keyword |
| Masonboro Mobile Car Detailing Wilmington | [cid 11368041473109598623](https://www.google.com/maps?cid=11368041473109598623) | ⚠️ Name contains a place + keyword |
| Market Mobile Car Detailing Wilmington | [cid 1910417828276802677](https://www.google.com/maps?cid=1910417828276802677) | ⚠️ Name contains a place + keyword |

**The real problem.** The `gbp-optimization` skill puts it plainly: *"Keyword stuffing = #1 spam tactic. Report competitors who do it."* Google allows one profile per real business, and a mobile service business may not create one profile per town it serves. Eight detailing profiles with keyword names in one metro is exactly what competitors report and what Google's spam filters look for. One report can suspend all eight, and suspended profiles drop out of Maps and out of AI answers.

**Fix:**
1. Keep **one profile per real business**: the one with the most reviews and the oldest verification. Rename it to the name on your truck wrap and invoices. If that name is "Spotless Mobile Detailing," that's fine. "Spotless Mobile Car Detailing Wilmington" is not.
2. For every other profile, either (a) remove it, or (b) keep it **only if** it is a separate business with its own staff, vehicles, phone, licence and real name.
3. Don't remove profiles before you check reviews. Reviews don't move between profiles. Merging is possible only through Google support, and only for true duplicates.
4. Read `seo-skills/localseoskills/skills/gbp-suspension-recovery/SKILL.md` before you change anything.

> This plan is honest about the trade-off. Eight keyword-named profiles might grab spots for a while. One clean, strong profile is what Aquamen-type businesses use to hold #1 for years. Everything below assumes you're optimizing the profiles that pass this gate.

---

## Phase 2: Competitor teardown (Aquamen and the 3-pack)

Public info found: Aquamen Mobile Detailing markets itself as *"Ceramic Coating | Auto & Marine Detailing Specialist"* ([BestProsInTown listing](https://www.bestprosintown.com/nc/wilmington/aquamen-mobile-detailing-ceramic-coating-auto-and-marine-detailing-specialist-)). Other active competitors include Gurgainous Mobile Detailing (5.0 from about 99 reviews), Extreme Detail LLC, Blue Surf Detailing (ceramic and paint correction), Easy Done Mobile Detailing, and Spiffy (fleet).

**Why the leaders win (and what to copy):**
- **Specialty positioning.** Ceramic coating plus marine detailing, a high-value niche that fits Wilmington's boat crowd. Add a **boat/marine detailing** service if you can actually do it.
- **Review flow.** Reviews keep coming in every month. Recent reviews count more than the total.
- **Presence on many directories.** Their listings show up across third-party sites, and AI answers pull from those.

**Fill this in for each competitor** (Maps app, then the profile, then "About"):

| Metric | Aquamen | #2 | #3 | Us |
|---|---|---|---|---|
| Primary category | | | | |
| Total reviews / rating | | | | |
| Reviews in last 30 days | | | | |
| % reviews with owner reply | | | | |
| Photos (owner) | | | | |
| Last post date | | | | |
| Services listed | | | | |
| Website service pages | | | | |

---

## Phase 3: GBP build-out (per compliant profile)

**Categories**
- Primary: **Car detailing service** (the biggest ranking lever)
- Secondary: Mobile car wash · Car wash · Boat detailing service (only if you offer it) · Window tinting service (only if you offer it)

**Description (paste-ready, edit the brackets):**
```
[Business Name] is a fully mobile auto detailing company serving Wilmington, Porters Neck, Castle Hayne, Ogden, Masonboro, Leland, and Wrightsville Beach. We bring our own water and power and detail your car, truck, or SUV at your home or office. Services include interior deep cleaning and steam shampoo, exterior hand wash and decontamination, clay bar and wax, paint correction, and ceramic coating with multi-year protection. Coastal salt and sand are hard on vehicles, so we offer maintenance plans that keep your paint and interior protected year-round. Owner-operated, insured, and booked online in under a minute.
```

**Services:** add each one with a 300-character description and a starting price:
Full Detail · Interior Detail · Exterior Detail · Ceramic Coating · Paint Correction · Headlight Restoration · Pet Hair Removal · Odor Removal · Engine Bay Cleaning · Fleet Detailing · Maintenance Plan · (Boat Detailing)

**Service areas:** Wilmington, Porters Neck, Castle Hayne, Ogden, Masonboro, Monkey Junction, Wrightsville Beach, Carolina Beach, Leland, Hampstead (up to 20 allowed; hide your address).

**Attributes:** Online appointments · Onsite services · Veteran-owned/Women-owned (if true) · Accepts credit/Apple Pay.

**Photos:** add 3–5 a week. Before/after shots, the van or trailer with branding, the team at work, and job sites people recognize (a Mayfaire lot, a Porters Neck driveway). Take them on your phone, at the job, unedited.

**Posts:** one a week. Rotate: offer, before/after, tip ("How salt air damages your clear coat"), event or season ("pollen season interior refresh"). Template in `localseoskills/skills/gbp-posts`.

**Booking link:** connect your scheduler (Square, Setmore, Housecall Pro) to "Book online".

---

## Phase 4: Reviews (your part + the system around it)

### 4a. Getting reviews (the #1 ranking signal: steady recent reviews)
Text sent within 2 hours of finishing a job:
```
Hey {{first name}}, thanks for letting us take care of your {{vehicle}} today! If you're happy with it, a quick Google review helps a small local business a ton: {{review link}}. Reply with any pics if you want them added to our gallery 🚗✨
```
- Goal: **8–12 new reviews a month** on each real profile, steady rather than in bursts.
- Put a QR card on the dash after each detail.
- Never offer discounts for reviews, ask only happy customers (that's "review gating"), or write reviews for yourself. Google removes these, and the FTC's 2024 rule fines businesses for fake reviews.

### 4b. Reply templates (rotate and personalize; use **one** service + **one** area per reply, naturally)

**5★ full detail**
```
Thanks so much, {{name}}! That {{vehicle}} cleaned up great. Full details on family SUVs are some of our favorite jobs in Porters Neck. See you at your next maintenance wash!
```
**5★ ceramic coating**
```
Appreciate you trusting us with the ceramic coating, {{name}}! With all the salt air here in Wilmington, that coating will keep your paint protected for years. Shoot us a text if you have any aftercare questions.
```
**5★ interior / pet hair**
```
{{name}}, thank you! Getting all that pet hair out of the back seats took some work, but it was worth it. Glad your interior feels new again. Give the pup a pat for us!
```
**5★ convenience at home/office**
```
Thanks {{name}}! That's exactly why we're mobile: you got a fully detailed car without leaving your office in Mayfaire. Talk soon!
```
**5★ short review with no detail**
```
Thank you {{name}}, we really appreciate it! Hope to see you again soon.
```
(Keep short replies short. Adding keywords to a two-word review looks spammy.)

**4★**
```
Thanks for the feedback, {{name}}! Glad the exterior detail came out well. If there's anything we could have done better, text us at {{phone}}. We want every job to be 5-star.
```
**1–3★**
```
{{name}}, I'm sorry we fell short. That's not the standard we hold ourselves to. Please call me directly at {{phone}} so I can make this right.
```
(No keywords in negative replies. Respond within 24 hours and take the details offline.)

**Reply rules:** reply to 100% of reviews within 48 hours. Keep replies varied, under about 80 words, and never paste the same text twice. Replies help conversion and show the business is active. Keywords in replies have a small ranking effect at best, so write for the next customer reading, not for the algorithm.

---

## Phase 5: Website

**One site per real business.** Site structure:
```
/                         Home: "Mobile Car Detailing in Wilmington, NC"
/services/ceramic-coating
/services/interior-detailing
/services/paint-correction
/services/full-detail
/services/fleet-detailing
/areas/porters-neck
/areas/castle-hayne
/areas/masonboro
/areas/wrightsville-beach
/areas/leland
/faq
/book
```
- Each **area page** needs content specific to that area, such as local landmarks, the kinds of jobs you do there, and a few reviews from customers there. Pages that only swap the town name get treated as doorway spam. See `localseoskills/skills/local-landing-pages`.
- Use the same NAP (name, address, phone) as the profile, in the footer of every page.
- Embed your Google Map on the contact page.
- Put an answer of 40–60 words at the top of every service page, phrased the way people ask AI (see Phase 7).

**JSON-LD schema (homepage):**
```json
{
  "@context": "https://schema.org",
  "@type": "AutoWash",
  "name": "{{Real Business Name}}",
  "url": "{{https://yoursite.com}}",
  "telephone": "{{+1-910-XXX-XXXX}}",
  "image": "{{https://yoursite.com/logo.png}}",
  "priceRange": "$$",
  "areaServed": ["Wilmington NC","Porters Neck NC","Castle Hayne NC","Ogden NC","Masonboro NC","Wrightsville Beach NC","Leland NC","Carolina Beach NC","Hampstead NC"],
  "address": {"@type":"PostalAddress","addressLocality":"Wilmington","addressRegion":"NC","postalCode":"{{284xx}}","addressCountry":"US"},
  "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"08:00","closes":"18:00"}],
  "sameAs": ["{{Google Maps URL}}","{{Facebook}}","{{Instagram}}","{{Yelp}}"],
  "hasOfferCatalog": {"@type":"OfferCatalog","name":"Detailing Services","itemListElement":[
    {"@type":"Offer","itemOffered":{"@type":"Service","name":"Ceramic Coating"}},
    {"@type":"Offer","itemOffered":{"@type":"Service","name":"Interior Detailing"}},
    {"@type":"Offer","itemOffered":{"@type":"Service","name":"Paint Correction"}}
  ]}
}
```
Add `FAQPage` schema on `/faq`. Test both at search.google.com/test/rich-results.

---

## Phase 6: Citations and entity consistency

Claim the business on these sites with the **same** name, phone, website and hours:

| Priority | Platform |
|---|---|
| 1 | Apple Business Connect (Apple Maps + Siri) |
| 1 | Bing Places (ChatGPT search draws on Bing data) |
| 1 | Yelp · Facebook · Instagram |
| 2 | BBB · Nextdoor · Angi · Thumbtack · Yellow Pages |
| 2 | Wilmington Chamber of Commerce · local Facebook groups (Porters Neck, Leland) |
| 3 | Data aggregators: Data Axle, Foursquare, Neustar Localeze |

Details: `localseoskills/skills/local-citations`, `apple-business-connect`, `bing-places`.

---

## Phase 7: AI-answer visibility (GEO/AEO)

AI answers name businesses that (1) are mentioned consistently across many sources, (2) have recent reviews describing specific services, and (3) have web pages that answer the question directly.

**Questions to answer on your site, each with its own H2 and a 40–60 word answer:**
- How much does mobile car detailing cost in Wilmington NC?
- How long does ceramic coating last in a coastal climate?
- Do mobile detailers need my water and power?
- Who does mobile detailing in Porters Neck / Castle Hayne / Leland?
- Is paint correction worth it before ceramic coating?
- How often should I detail my car near the beach?
- Can you remove sand and salt from carpets?

**Extras:**
- Add an `llms.txt` at your site root that lists services, areas and contact info (`claude-seo/skills/seo-geo`).
- Get mentioned on local sites: StarNews Wilmington, local blogs, "best of ILM" lists, and Reddit r/Wilmington (answer questions honestly, don't spam).

**Monthly AI test** (ask ChatGPT, Gemini, Perplexity and Google AI Mode, and log the results):
```
best mobile car detailing in Wilmington NC
who does ceramic coating near Porters Neck
mobile detailer that comes to my house in Castle Hayne
affordable interior car cleaning Wilmington
```
Track whether you're named, your position, and which source it cites. `geo-seo-claude` automates scoring.

---

## Phase 8: 30 / 60 / 90 days

**Days 1–30**
- [ ] Compliance gate: decide which profiles stay, rename to real names
- [ ] Set primary category, services, description, areas, attributes, booking link
- [ ] Upload 20+ real photos
- [ ] Start the review text after every job and reply to every review, past and new
- [ ] Claim Apple Business Connect, Bing Places, Yelp and Facebook

**Days 31–60**
- [ ] Launch service pages + 5 area pages with local content
- [ ] Add AutoWash + FAQPage schema and llms.txt
- [ ] Post on the profile weekly and add 3–5 photos weekly
- [ ] Get to tier-2 citations

**Days 61–90**
- [ ] Track rank on a geogrid (Local Falcon or `seo-skills/localseoskills/skills/geogrid-analysis`)
- [ ] Run the AI test set and fill content gaps
- [ ] Earn 2–3 local mentions (Chamber, a sponsorship, local press)
- [ ] Add marine/boat detailing if you can deliver it

**KPIs:** reviews/month (8+), reply rate (100%), geogrid average rank, profile calls and website clicks, how often AI answers name you.

---

## Downloaded skill library (`seo-skills/`)
| Folder | Source | What it's for |
|---|---|---|
| `localseoskills/` | garrettjsmith/localseoskills (MIT) | 39 local SEO skills: GBP, reviews, citations, schema, geogrid, AI search |
| `claude-seo/` | AgriciDaniel/claude-seo | Full SEO suite: local, maps, schema, GEO |
| `geo-seo-claude/` | zubair-trabzada/geo-seo-claude | AI-search citability scoring |
| `marketingskills/` | coreyhaines31/marketingskills | Copywriting, CRO, content |
| `seo-skills/` | Illyism/seo-skills | 30 technical and content SEO skills |
| `local-seo-agent/` | youtube-jono/local-seo-agent | From GBP to website commands |
| `google-business-profile-ai-automation/` | tanzeeldevAi | 39-rule GBP audit + review replies through the GBP API |

Each folder keeps its original LICENSE. None of these scripts were run here. Review any code before you run it.
