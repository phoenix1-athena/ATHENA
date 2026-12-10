# Phoenix 1 Anti-Fraud Hit List — Sweep #2 (Sam's Gmail)

**Sweep date:** 2026-12-10
**Charge:** Sam's order, 2026-12-10 — "Search all. Shut them down." Legal doors only.
**Scope:** Sam's connected Gmail, read-only. 11 targeted scam-pattern searches over the last ~12 months (after 2025-12-10), ~300 message listings reviewed, 9 messages read in full for payload extraction. Nothing deleted, replied to, clicked, or reported — every entry is PENDING Sam's action.
**Cross-check:** Schemes numbered as in [TARGET_BOARD.md](TARGET_BOARD.md) (Sweep #1).

**Headline:** The live fire is concentrated in the Spam folder (Gmail retains ~30 days of it) plus two investment-promo funnels sitting in regular mail. No Norton/McAfee renewal scams, no IRS-imposter email, no toll email (that scheme is text-only), and no task-job/reshipping email specimens were found in this sweep.

---

## Specimen 1 — Fake iCloud "account blocked / photos will be deleted" phishing campaign

- **Date range seen:** 2026-12-04 – 2026-12-06 (at least 6 copies in this sweep; sender domain rotates per copy)
- **Sender:** Display name "[recipient]" (spoofing Sam's own username), from rotating junk addresses:
  - `nrbelnp@ahtcqgbr.sdf3.morsca.biz.id`
  - `qpqbohg@mgprdbgs.acq.aucunprojetopenstudio.my.id`
  - `vimappx@tvmzdaiv.ff5d.aidegroupglobal.biz.id`
  - `mjszfpk@dmuofxfn.dag6.mexaria.biz`
  - `lnanwch@cdnlnsaf.dag6.mexura.biz`
  - `ggtbivp@opjhwzyz.e7f8.agendatodaybgg.biz`
- **Subject:** "We have blocked your account 🚫 Your photos and videos will be deleted on [date] ⚠️ Renew your free subscription now!" (one variant: "We've blocked your account! 🚫 … Renew your subscription for free now!")
- **Board match:** Unclassified — brand-impersonation credential/payment phishing with an account-closure urgency lure (Apple iCloud). Closest board relatives: the phishing/spoofing category the board's IC3 baseline names as the most-reported crime type, and Scheme #3's impersonation mechanics.
- **Payload (exact):**
  - `https://storage.googleapis.com/uniqueswse/erkermcsdasda.html#4BtqGk6730Qsav21njuvyyoddj1IWGPVNQBXDCRBOO28265254SBPY24598Q4`
  - `https://storage.googleapis.com/uniqueswse/erkermcsdasda.html#4DFpeI6730FuPt21nbydhuzimk1QQVLHKQXPRYWBVD28265254THZM24598B4`
  - Body lure text: "Your payment method has expired. Please update your payment information… Your photos and videos will be deleted!" with a fake "Subscription ID: 69556194" and an "Update my payment information" button pointing at the same Google Cloud Storage page.
- **Confidence: HIGH.** Apple does not send iCloud notices from `.biz`/`.my.id` junk domains; the sender display name spoofs the victim's own address prefix; the landing page is an anonymous Google Cloud Storage bucket (`uniqueswse`), not apple.com; the threat (instant photo deletion) is the classic urgency hook.
- **Shutdown actions available:**
  - Report both URLs to Google Safe Browsing: https://safebrowsing.google.com/safebrowsing/report_phish/
  - Report to APWG: https://apwg.org/report-phishing/ (or forward the email to reportphishing@apwg.org)
  - Report the `uniqueswse` bucket via Google's cloud abuse reporting (the payload lives on Google's own storage.googleapis.com — a Google abuse report can kill the bucket directly)
  - In Gmail: open one copy → ⋮ → "Report phishing" (Sam's one tap)
  - Sender domains (`.biz` / `.id` throwaways): registrar abuse via WHOIS lookup of each sending domain
- **Status:** FILED 2026-12-10 — Google Safe Browsing ✓, Google Cloud abuse ✓, APWG ✓ (verification-link tap on the Cloud confirmation email still Sam's)

## Specimen 2 — IMF / INTERPOL "compensation" advance-fee scam

- **Date seen:** 2026-11-17
- **Sender:** "Christian" `<majormajor@gci.net>` (signs as "Mr. Christian Hansgaard")
- **Subject:** "Compensation"
- **Board match:** Unclassified — advance-fee fraud with government/law-enforcement impersonation (IMF + INTERPOL). Closest board relatives: Scheme #7 (government-imposter) and Scheme #13's confidence mechanics.
- **Payload (exact):** No URL. The hook is a reply: "A verified sum of $2,500,000.00 USD has been earmarked for restitution… A one-time courier and insurance fee of $185.00 USD applies to activate the shipment." It asks the victim to reply within 72 hours with full name, phone, delivery address, and "photo copy of your id" — i.e., the $185 fee plus identity documents. Reply goes to the sender address `majormajor@gci.net`.
- **Confidence: HIGH.** Textbook advance-fee structure: huge promised sum, small upfront "fee," ATM-card delivery story, ID-document harvest, 72-hour pressure window, free-standing Gmail-style cold contact from an unrelated ISP account. Neither the IMF nor INTERPOL pays "restitution" this way.
- **Shutdown actions available:**
  - In Gmail: "Report phishing" (Sam's one tap)
  - Report the sender to the abuse desk of the sending domain's operator, GCI (gci.net, an Alaska ISP)
  - File with FBI IC3 (https://www.ic3.gov) and FTC (https://ReportFraud.ftc.gov) with the full text — advance-fee patterns feed federal pattern cases
- **Status:** FILED 2026-12-10 — FTC ReportFraud #211239755 ✓ (IC3 + Gmail phishing tap still open)

## Specimen 3 — "Mrs. Susanne Klatten" $7.5M grant/giveaway scam

- **Date seen:** 2026-12-08
- **Sender:** "Mrs. Susanne Klatten" `<26021578-071@uog.edu.pk>` (a University of Gujrat, Pakistan student-style address); sent to undisclosed recipients, Sam BCC'd
- **Reply-to (exact):** `susanneklatten.info@europe.com`
- **Subject:** "International Grant Opportunities for Eligible Citizens."
- **Board match:** Unclassified — celebrity-impersonation giveaway / advance-fee on-ramp (the reply harvests identity details first; fees follow in the standard script). Closest board relative: Scheme #13 (confidence scam).
- **Payload (exact):** "I have decided to secretly give $7.5 million dollars to randomly selected individuals worldwide… Your email address was chosen online while searching at random. Kindly get back to me… with your full name." Contact point is the reply-to above; the body also links the real Wikipedia page for Susanne Klatten as credibility dressing.
- **Confidence: HIGH.** A German billionaire does not cold-email giveaways from a Pakistani university account with a free europe.com reply-to; "randomly selected" + BCC blast + reply-to mismatch is the standard advance-fee opener.
- **Shutdown actions available:**
  - In Gmail: "Report phishing" (Sam's one tap)
  - Abuse report to uog.edu.pk (sending institution) and to the europe.com mail operator for the reply-to address
  - FTC (https://ReportFraud.ftc.gov) / IC3 (https://www.ic3.gov) pattern report
- **Status:** FILED 2026-12-10 — FTC ReportFraud #211223062 ✓ (IC3 + Gmail phishing tap still open)

## Specimen 4 — Fake "Medicare Kit" winner lure impersonating MyChart (2 variants)

- **Dates seen:** 2026-12-02 and 2026-12-03
- **Senders:**
  - "MyChart" `<ucqvzce@pkuwmkle.eqnvufwcv.us>` — subject: "** Big Congratulations**You have won A Medicare Kit #2EIO0L8N"
  - "MyChart Survey Team" `<mnfawlb@sqoxxrbd.mhelcttgs.us>` — subject: "[recipient] , Congratulations! You've Been Selected to Receive Your Medicare Kit 🎁."
- **Board match:** Unclassified — fake-prize / health-benefit lure impersonating a medical portal brand (MyChart), driving to a data-harvest page. Closest board relative: Scheme #12's fake-offer mechanics aimed at a health-benefit hook.
- **Payload (exact):**
  - `https://storage.googleapis.com/bobalomaniaz/bazonamolapa.html#4TnZTR23505inNN245kxugciioxf4NJLLXRQMPIOTWWE11722387HAVF108145V9` ("CLAIM YOUR REWARD" button)
  - `https://tinyurl.com/UNSBprokl//?email=[recipient address redacted]` (fake "unsubscribe" link carrying the victim's address as a parameter)
  - Body lure: "You have been selected to get an exclusive reward! Your name came up for a Medicare Kit… Hurry up!" (both copies carry hidden padded filler text — a spam-filter evasion signature)
- **Confidence: HIGH.** MyChart is a patient-portal brand that does not run prize giveaways; senders are random-string `.us` domains; the claim page sits on an anonymous Google Cloud Storage bucket (`bobalomaniaz`); "winner" framing plus Medicare targeting aims squarely at seniors' health data.
- **Shutdown actions available:**
  - Report the claim URL to Google Safe Browsing: https://safebrowsing.google.com/safebrowsing/report_phish/
  - Report the `bobalomaniaz` bucket via Google's cloud abuse reporting; report the TinyURL to TinyURL's abuse channel
  - APWG: https://apwg.org/report-phishing/
  - In Gmail: "Report phishing" on both copies (Sam's one tap)
  - FTC (https://ReportFraud.ftc.gov) — Medicare-themed lures are an FTC-tracked pattern
- **Status:** FILED 2026-12-10 — Google Safe Browsing ✓, Google Cloud abuse ✓ (verification-link tap on the Cloud confirmation email still Sam's); APWG + FTC still open

## Specimen 5 — Adult-video clickbait lure campaign (malware / subscription-trap risk)

- **Date range seen:** 2026-12-02 – 2026-12-09 (at least 4 copies, rotating sender domains)
- **Senders:** "Porn_Star S e c r e t🔞🍆" from `xdpuvdp@puhwwgreoggosrzedovnyjtfut.us`, `jggucd@gtklhlnfzpdhhsblaxgobktuvz.us`, `papexj@hjxljwenqcftiesmrrozazcmyj.us`, `gvgrvlq@twpvwiawruzvknnbifcbhnlrqs.us`
- **Reply-to (exact, one copy):** `Reply@3guz1.dvg3fcw.uic.edu`
- **Subject:** "WATCH THIS FILTHY +18 VIDEO NOW🔞🍑"
- **Board match:** Unclassified — adult-content clickbait lure to an anonymous hosted page; typical payloads for this pattern are malware droppers, push-notification traps, or card-harvesting "age verification." Not a named board scheme.
- **Payload (exact):** `https://storage.googleapis.com/sd6514s6589dsd/ms85585s.html#za92zad8z1adz.html?od=1hac6b00d48e698a6_vl_opnvl_1ik4.gzxin0.hbwO2n9crk4lg335zd0en_x11964qhy.k4lg3MnR6bDN1LTJhNGg3bWE=Bx697l` (all links in the message — "WATCH VIDEO NOW," "Unsubscribe," "Privacy Policy" — point at the same Google Cloud Storage page)
- **Confidence: MEDIUM.** The lure structure (random-string `.us` senders, countdown pressure "VIDEO ACCESS CLOSES IN 10:00," every link funneling to one GCS page) is a known malicious-spam pattern, but the landing page was not visited, so the exact end-payload (malware vs. subscription trap) is unverified.
- **Shutdown actions available:**
  - Report the URL to Google Safe Browsing: https://safebrowsing.google.com/safebrowsing/report_phish/
  - Report the `sd6514s6589dsd` bucket via Google's cloud abuse reporting
  - In Gmail: "Report phishing" (Sam's one tap)
- **Status:** FILED 2026-12-10 — Google Safe Browsing ✓, Google Cloud abuse ✓ (verification-link tap on the Cloud confirmation email still Sam's)

## Specimen 6 — Sponsored penny-stock pump newsletter ("Krypton Street")

- **Date seen:** 2026-08-26 (representative copy; the pattern is a recurring sponsored tout series)
- **Sender:** "Alex - Krypton Street" `<alex@kryptonstreet.ccsend.com>`; reply-to `alex@kryptonstreet.com`
- **Subject:** "We Said to Watch (Nasdaq: SMTK) — It Already Made An Approx. 29% Move After Ferrox Announced Plans To Fast-Track Tivani Into Production This Quarter"
- **Board match:** Unclassified — paid penny-stock promotion (pump pattern). Board-adjacent to Scheme #1 (investment fraud): the board's SEC item is the fake-platform end of the same ecosystem; paid undisclosed-interest touts are the classic front end of pump-and-dump.
- **Payload:** The message is labeled "*Sponsored*" and hypes Smartkem, Inc. (Nasdaq: SMTK) with move-chasing language ("Don't Sleep On (SMTK) This Morning…"), distributed via Constant Contact infrastructure (ccsend.com / rs6.net tracking links).
- **Confidence: MEDIUM.** It carries a "sponsored" label and a research disclaimer, so it is not proven fraud — but paid touting of a thin microcap with urgency framing is the documented pump pattern, and the promoter is not identifiable as a registered adviser from the message.
- **Shutdown actions available:**
  - SEC tip via Investor.gov (https://www.sec.gov/oiea/investor-alerts-and-bulletins/digital-asset-and-crypto-investment-scams-investor-alert) / SEC tips portal — paid-promotion patterns are SEC enforcement feedstock
  - In Gmail: unsubscribe via the message's own link, or "Report spam" (Sam's choice)
  - FTC (https://ReportFraud.ftc.gov) if any copy drops the sponsorship disclosure
- **Status:** FILED 2026-12-10 — SEC tip, submission #17968-891-249-274 ✓ (filed as suspected pump-and-dump / paid touting, SMTK)

## Specimen 7 — "Freedom Coin" crypto-hype sales funnel (Beehiiv newsletters)

- **Date range seen:** 2026-08-14 – 2026-08-18 (at least 5 copies in this sweep)
- **Senders:** "Karl Stevenson" `<greatmoneytips@mail.beehiiv.com>` (subjects incl. "Wall Street is quietly building on a coin under $1," "SCOTUS just gave this altcoin a major catalyst," "Every 2 minutes... Every day... For years") and "Michele Harper" `<stockinvestornews@mail.beehiiv.com>` ("Our next 631% 'Freedom Coin'?")
- **Reply-to (exact):** `info@greatmoneytips.com`
- **Board match:** Board-adjacent to Scheme #1 (crypto investment fraud): not a fake platform itself, but a paid-report funnel ($3 "Freedom Coin report") using guaranteed-return framing ("631%," "17,556%" past-winner bait) to push an unnamed sub-$1 coin — the recruitment layer of the same ecosystem.
- **Payload:** Beehiiv-hosted newsletter links (link.mail.beehiiv.com) selling the coin report; body text name-drops a prior coin that "ran 17556%" as the credibility hook.
- **Confidence: MEDIUM.** A disclosed newsletter selling a $3 report is not per se fraud, but the return figures and unnamed-coin tease are the standard hype-funnel pattern that ends at worthless tokens; no adviser registration or risk disclosure is visible in the copies read.
- **Shutdown actions available:**
  - Report the publication to Beehiiv (platform abuse channel) for guaranteed-return promotion
  - FTC (https://ReportFraud.ftc.gov) and SEC/Investor.gov pattern reports
  - In Gmail: unsubscribe or "Report spam" (Sam's choice)
- **Status: PENDING**

---

## Flagged but not counted as a specimen

- **AF247 "FLEX Loan" prequalified-offer emails** (2 copies, 2026-12-04 and 2026-12-08, from `customer.care@paths.af247.com`, subject "Get cash fast – you're prequalified up to $4,000*!"). High-cost lending marketing that landed in Spam, but the copies carry the standard prescreen/opt-out disclosures (opt-out line 1-888-567-8688; Clarity Services opt-out 1-866-390-3118), so fraud is **not established**. If Sam wants it gone, the action is the printed opt-out numbers, not a takedown. Reclassify only if a copy is found making claims its disclosures contradict.

## Searched, nothing found (this sweep)

- **Toll/E-ZPass email phishing (Board #6):** no specimens — consistent with the board: that scheme runs by text. The 7726 forward action applies to texts on Sam's phone, not this mailbox.
- **Package-delivery-fee phishing:** no specimens (matches were legitimate Uber Eats promotions caught by the word "fees").
- **Fake antivirus renewal (Board #3 email variant):** zero Norton/McAfee/Geek Squad renewal or invoice lures.
- **IRS / jury-duty / customs imposter email (Board #7):** no specimens; the one government-imposter hit is Specimen 2 (IMF/INTERPOL advance-fee).
- **Task-job / reshipping email (Board #4, #5):** no specimens; job matches were legitimate Indeed/Amazon/recruiter mail.
- **Home warranty email (Board #8):** no specimens — that scheme arrives by physical mail; USPIS is its channel, per the board.
- **Password/verification phishing:** matches were all legitimate account mail (IBM, Login.gov, Microsoft, Sony, Nintendo, PyPI) from the real services' domains.

## Sweep notes

- Spam-folder specimens cluster 2026-12-02 – 2026-12-09 — this campaign set is **live right now**, and three of the five high/medium email campaigns (Specimens 1, 4, 5) host their payload pages on Google Cloud Storage buckets, which makes Google's own abuse reporting the single highest-leverage shutdown channel on this list.
- All payload URLs were extracted from message bodies as text. None were visited.
- Sam's one-tap move that covers every email specimen at once: open each in Gmail → ⋮ → **Report phishing**. The external reports (Safe Browsing / APWG / IC3 / FTC) are what actually kill the payload pages and sender infrastructure.
