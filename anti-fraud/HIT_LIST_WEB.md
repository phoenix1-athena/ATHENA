# Hit List — Web Feeds (Sweep #4)

**Charge:** Phoenix 1 anti-fraud, Sam's order 2026-12-10 — "Find all — the phishing sites." Legal doors only, public feeds only. No phishing URL was visited; no reports were submitted in this sweep.

**Fetched:** 2026-12-10 ~02:09–02:15 CST (08:09–08:15 UTC)

## Feed sources — reached / not reached

| Feed | Status | Count |
|---|---|---|
| OpenPhish community feed (openphish.com/feed.txt) | ✅ REACHED | 300 URLs |
| URLhaus (urlhaus.abuse.ch) | ❌ NOT REACHED — legacy file exports retired (HTTP 410); since 21 Oct 2026 abuse.ch exports and the API require a free Auth-Key, which needs signup. API returned "Unauthorized" without one. No entries taken. | 0 |
| PhishTank (data.phishtank.com) | ❌ NO DATA — the public JSON endpoint returned a rate-limit notice without an app key. No entries taken. | 0 |
| PhishStats (phishstats.info) | ❌ NO DATA — the CSV feed was retired in 2025 (per the feed file itself); data now sits behind a free-key API. No entries taken. | 0 |

**Honest scope note:** the working dataset is the OpenPhish *community* feed only — a 300-URL live snapshot, far smaller than the full commercial/OpenPhish database or URLhaus's usual volume. "Date listed" below is therefore the feed snapshot date (2026-12-10); the community feed carries no per-entry timestamps. Absence from this list does NOT mean a phish doesn't exist — it means it wasn't in the one reachable feed.

## Sam-relevant entries (filtered)

Filter: brands that have targeted Sam or his lane — Apple/iCloud, Medicare/health, Amazon, USPS/delivery, toll roads, banks, crypto platforms, Tennessee state services. Cap: 50 per group (no group hit the cap).

### Apple / iCloud — 3

| URL | Brand impersonated | Source | Date listed |
|---|---|---|---|
| http://idmsa.appleid-verify.cloud/ | Apple | OpenPhish community | 2026-12-10 (snapshot) |
| http://appleid.appleid-verify.cloud/ | Apple | OpenPhish community | 2026-12-10 (snapshot) |
| http://www.appleid-verify.cloud/ | Apple | OpenPhish community | 2026-12-10 (snapshot) |

### Medicare / health services — 0

_None in the reachable feed._

### Amazon — 4

| URL | Brand impersonated | Source | Date listed |
|---|---|---|---|
| http://www.iniciamazon.com.br/ | Amazon | OpenPhish community | 2026-12-10 (snapshot) |
| http://amazon-section-opal.vercel.app/ | Amazon | OpenPhish community | 2026-12-10 (snapshot) |
| http://theamazon.vercel.app/ | Amazon | OpenPhish community | 2026-12-10 (snapshot) |
| http://www.amazondayzero.ec-dev.co.uk/ | Amazon | OpenPhish community | 2026-12-10 (snapshot) |

### USPS / delivery — 3

| URL | Brand impersonated | Source | Date listed |
|---|---|---|---|
| http://www.viewpackagetracking.com/usps/ | USPS | OpenPhish community | 2026-12-10 (snapshot) |
| http://usps-vmts.azurewebsites.net/ | USPS | OpenPhish community | 2026-12-10 (snapshot) |
| http://dhl-express-dev.firebaseapp.com/ | USPS | OpenPhish community | 2026-12-10 (snapshot) |

### Toll-road payments — 0

_None in the reachable feed._

### Banks / financial — 7

| URL | Brand impersonated | Source | Date listed |
|---|---|---|---|
| https://scotia-csausa-uat.castineapps.com/auth/login/local | Banks | OpenPhish community | 2026-12-10 (snapshot) |
| https://scotia-csausa-uat.castineapps.com/auth/login/?1=%2Fauth%2Flogin | Banks | OpenPhish community | 2026-12-10 (snapshot) |
| http://login-east3.cashappps.com/ca/ | Banks | OpenPhish community | 2026-12-10 (snapshot) |
| http://paypal-password.blogspot.com/ | Banks | OpenPhish community | 2026-12-10 (snapshot) |
| http://paypalcorp.blogspot.com/ | Banks | OpenPhish community | 2026-12-10 (snapshot) |
| http://prestamo-santander-cliente.vercel.app/ | Banks | OpenPhish community | 2026-12-10 (snapshot) |
| http://paypal-verify.vercel.app/auth/signin/ | Banks | OpenPhish community | 2026-12-10 (snapshot) |

### Crypto exchanges / platforms — 27

| URL | Brand impersonated | Source | Date listed |
|---|---|---|---|
| http://coinbaseplogininin.gitbook.io/us/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://binancewallett.blogspot.com/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| https://metamaskuxlogen.gitbook.io/us | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://metamaskuxlogen.gitbook.io/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://binance-promo-code.vercel.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://metamask-connect.vercel.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://windows-ledger-live.typedream.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://ledger-live-login-web.square.site/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://metamask-web.vercel.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://trustwallet-tokentwtowner.vercel.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://ledger-live-download-sso-conect.typedream.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://boost-coinbase-verify.web.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://dow-nload-ledger-live--doc.typedream.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://send-secure-trustwallet-usdt-bip20.vercel.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://coinbase-supportdesk.vercel.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://metamask-six.vercel.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://binance-referral-code-btcbonus.vercel.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://binancereferralid.github.io/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://metamask-wallet.vercel.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://trustwalletindia-beta.vercel.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://coinbase-connetct.vercel.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://binance-red-packet.vercel.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://my-coinbase.vercel.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| http://metamask-login.vercel.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| https://jup.qhashe.sbs/modal/kosh/MetaMask/recovery.php | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| https://jup.qzone.luxe/modal/kosh/MetaMask/recovery.php | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |
| https://crypto-frontendtwo.vercel.app/ | Crypto exchanges | OpenPhish community | 2026-12-10 (snapshot) |

### Tennessee state services — 0

_None in the reachable feed._

**Total Sam-relevant: 44 of 300 feed URLs.** The rest of the feed is dominated by Facebook (61) and Instagram (36) impersonation, plus Netflix (5) and Microsoft (2) — noted because Sam is active on Facebook; those entries are in the raw feed but outside this sweep's filter.

## storage.googleapis.com-hosted phish

**Found in reachable feeds: 0.**

Cross-check against the three buckets already reported from Sam's own Gmail (Sweeps #2–#3): `uniqueswse`, `bobalomaniaz`, `sd6514s6589dsd` — **none of the three appears in the OpenPhish community feed**, and no new storage.googleapis.com bucket showed up either. Google-hosted phish is underrepresented in this free feed; Sam's inbox remains the better sensor for that pattern. (Other free-hosting abuse IS visible in the feed — vercel.app, blogspot.com, firebaseapp.com, azurewebsites.net, gitbook.io — the same 'borrowed infrastructure' trick on different landlords.)

## Already in the ecosystem vs. where added weight helps

- **Already in the ecosystem:** every URL above is, by virtue of being in the OpenPhish feed, already distributed to the security vendors, mail filters, and browser blocklists that consume OpenPhish. Reporting them again to the same ecosystem adds little.
- **Where a submission still adds weight:** Google Safe Browsing accepts independent phishing submissions, and a URL can sit in OpenPhish while not yet flagged by Google. A Safe Browsing report is the one public channel that can still add signal for these entries — worth doing selectively for the Apple/iCloud and USPS impersonations (Sam's confirmed targeting pattern), not as a bulk dump of all 40.
- **The three GCS specimens from Sam's Gmail are NOT in this feed** — they were caught by inbox sweep, not by the public ecosystem, which is exactly why the direct Google Cloud abuse reports already filed on them carry weight the feed entries don't need.

---
Sweep #4 compiled 2026-12-10. Raw feed snapshot: OpenPhish community feed as fetched. No sites visited, no reports filed in this sweep.


---

## Phoenix-exposed specimens — from Sam's Gmail (NOT in any public feed)

These three were caught in Sam's own inbox (sweep #2), not in OpenPhish or any other feed checked — Phoenix 1 exposed them. Already filed 2026-12-10: Google Safe Browsing, Google Cloud Platform abuse (all three), APWG (iCloud specimen). Re-submitted to Safe Browsing in the 2026-12-10 shutdown wave at Sam's order ("Add ours back. We exposed them.").

| URL | Impersonates | Source |
|---|---|---|
| https://storage.googleapis.com/uniqueswse/erkermcsdasda.html | Apple iCloud ("account blocked") | Sam's Gmail, 6+ copies Dec 4–6 |
| https://storage.googleapis.com/bobalomaniaz/bazonamolapa.html | Medicare Kit / MyChart prize lure | Sam's Gmail, Dec 2–3 |
| https://storage.googleapis.com/sd6514s6589dsd/ms85585s.html | Adult-video clickbait lure (malware/subscription-trap risk) | Sam's Gmail, 4 copies Dec 2–9 |
