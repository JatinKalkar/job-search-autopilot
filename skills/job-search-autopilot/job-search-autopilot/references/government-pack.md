# Government pack (optional)

Turn this on in the profile when the candidate wants public-sector jobs and, optionally,
government tenders (bids for their own business or agency). It runs after the commercial sources.

Two kinds of item, never mixed up:

- **Government job:** a real recruitment for a named post with a last date and an application
  route (regular, contractual, consultant or fellowship posts). Category `Government Job`.
- **Government tender:** a call for agencies or firms to bid (tender, RFP, EOI, empanelment).
  Category `Government Tender`. It is never a job, so never label it as one.

Always do jobs first, then tenders.

## Hard rules

- Never submit an application, bid, registration or payment on a government portal, and never
  create an account. Log every item as Not applied with the link, deadline and eligibility, so the
  candidate can act.
- Only log items whose last date is today or later. Read the official notice or PDF to confirm the
  post, location, last date, pay and eligibility. Aggregator pages are leads, not sources.
- For tenders, the Role link must go to the exact notice page (the full URL, including any hash),
  never a portal home page. If you can't get the exact URL, don't log it.
- A listing page dated before today is probably a stale cache. Try another search page or the
  portal's own search, and say so if nothing current turns up.
- Default cap: up to 10 new jobs and 10 new tenders per run.

## Deadlines and reminders

- Write the last date in the Deadline column as `YYYY-MM-DD`, or `Not stated`.
- If the profile asks for reminders and scheduled tasks are available: for each item with a future
  deadline, create a one-shot task at 09:00 in the candidate's time zone, two days before the
  deadline (or the next morning if it is closer than that). Name it
  `Govt job deadline: <organisation> <post>` or `Govt tender deadline: <department> <title>`. Its
  prompt: send the candidate a notification that <title> (<link>) closes on <date>, with
  eligibility and pay in one line, and that they must act themselves; do nothing else.
- List existing scheduled tasks first so you don't create duplicates. If creating them is refused,
  list the deadlines that still need reminders in the summary.

## India

**Jobs, any field.** Start here: National Career Service (ncs.gov.in), UPSC (upsc.gov.in), SSC
(ssc.gov.in), the state public service commission, and PSU careers pages in the candidate's field.

**Jobs in media, creative, communications and digital.** For candidates in those fields, also check:

- dic.gov.in/jobs (Digital India Corporation: MyGov, BHASHINI, IndiaAI, MY Bharat), every listing page
- Prasar Bharati (prasarbharati.gov.in, avedan.prasarbharati.org; Doordarshan, All India Radio)
- Ministry of Information and Broadcasting, PIB, CBC
- NFDC (nfdcindia.com/careers), IIMC, FTII, SRFTI
- State information and publicity departments (e.g. DGIPR Maharashtra), state tourism (e.g. MTDC)
- Health and education missions' media posts (e.g. NHSRC)
- PSU corporate communications and CSR posts; universities' media centres
- Aggregators as leads: freejobalert.com, sarkarijobs.com, mysarkarinaukri.com, rojgarpulse.in,
  govtjobguru.in

**Tenders.** The keyword pages below are for creative and media work; swap in keywords for the
candidate's own trade:

- govttenders.co.in, tenderdetail.com (keyword pages such as `/Indian-tender/video-production-tenders`,
  `/promotional-video-tenders`, `/documentary-film-tenders`, `/social-media-management-tenders`,
  `/creative-agency-tenders`, `/branding-tenders`; exact notice URLs look like
  `/Indian-Tenders/TenderNotice/<id>/<hash>`)
- tender247.com, firsttender.com, nationaltenders.com, tenderdekho.com, bidsfactory.com,
  indiantenders.in
- GeM (gem.gov.in), CPPP (eprocure.gov.in), state portals (e.g. mahatenders.gov.in)

## Other countries (starting points)

| Country | Jobs | Tenders |
|---|---|---|
| United States | USAJOBS (usajobs.gov), state job portals | SAM.gov |
| United Kingdom | Civil Service Jobs, NHS Jobs, council job sites | Find a Tender, Contracts Finder |
| Canada | GC Jobs, provincial portals | CanadaBuys |
| Australia | APSjobs, state portals | AusTender |
| UAE | federal and emirate HR portals | ministry and emirate procurement portals |
| EU | EPSO (EU institutions) | TED (Tenders Electronic Daily) |

Adapt the role keywords to the candidate's field; the structure above stays the same.
