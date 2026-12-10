# Phoenix 1 Anti-Fraud — Hit List: Social Sweep (Messenger + Facebook)

**Sweep date:** 2026-12-10
**Charge:** Sam's order, 2026-12-10 — "Login all and feast." Legal doors only, connected accounts only, read-only. No messages sent, nothing clicked, blocked, or reported.
**Cross-check board:** `~/workspace/anti-fraud/TARGET_BOARD.md` (14 schemes)

---

## Coverage — read this first

- **Messenger: NOT SWEPT — connector not connected.** `hatch_messenger_cli check` answered, but `sync both --since-days 365` failed with `connection_required` / "Messenger not connected yet… messenger_companion connector is not connected; reconnect required." Because Messenger carries both private threads **and Facebook Marketplace conversation threads**, neither could be searched. No Messenger specimens below are real — that surface is simply dark until Sam reconnects Messenger.
- **Facebook: connected** (account: Sam Weiss). Surfaces checked read-only:
  - Sam's own timeline (20 most recent posts) — all his own posts/shares; nothing scammy posted by or to his wall in that window.
  - Comments on his two most recent posts (2026-12-04 shelter post; 2026-11-26 Primus post) — **zero comments on either**; no scam comments directed at him found.
  - Newsfeed (latest page) — 4 posts, all ordinary friend/Page content; no scam specimens.
  - Marketplace: Sam's own listings (his, legitimate) and his saved items (oldest from 2021) — no scam specimens. Marketplace *message threads* live in Messenger and were unreachable (see above).
  - Facebook-wide topic search across the board's patterns (crypto/investment pitches, giveaways, task jobs, verification phishing) — this is where the specimens below came from.

**Honesty note on the specimens:** the entries below are **live public Facebook posts/pages pushing board-matched schemes**, surfaced by Sam's connected Facebook search — they are the scam population his account can see and that recruits through his platform. They are **not** private pitches sent to Sam personally; no such pitch was found on any surface that could be read. Pitch text is summarized from the posts' own content; only payload identifiers (post URLs, one phone number) are quoted verbatim, per evidence rules.

All statuses: **PENDING** — nothing has been filed.

---

## Specimens

### S-1. "Make more–Automatic Trading Robot" — tiered crypto plan post
- **Platform / date:** Facebook post, 2026-12-02
- **Sender/page:** Make more-Automatic Trading Robot
- **Scheme match:** Board #1 — Crypto investment fraud ("pig butchering" / fake adviser + fake trading platform)
- **Pattern:** Three "investment plans" promising profit in 24–48 hours — e.g., $100–$500 in, $2,500–$15,000 out; top tier promises multiples of Bitcoin deposited (7 BTC back per 1 BTC). Recruits are told to hand over full name, nationality, email, and a Bitcoin/USDT wallet address; deposits and withdrawals in BTC/Tether only.
- **Payload (verbatim):** Post URL — `https://www.facebook.com/permalink.php?story_fbid=pfbid02ShPxnuSXFNHsse6TyrJwabXDjH2uiCcuMBArS3waj5TuquxqREJxgaqjMtZCVDjyl&id=61596916990617`
- **Confidence: HIGH.** Guaranteed multi-thousand-percent returns on a 24–48h clock plus an identity-and-wallet harvest up front is the board #1 signature verbatim; no legitimate investment asks for a wallet address in a Facebook post.
- **Shutdown action:** Facebook in-app report on the post and the Page — Report → **Fraud or scam**; also FBI IC3 (https://www.ic3.gov) and FTC (https://ReportFraud.ftc.gov) per playbook order. **Status: PENDING**

### S-2. "WALKRYPTO INVESTMENT COMPANY" (Brian O. Jeff) — 2 posts, one campaign
- **Platform / date:** Facebook posts, 2026-12-03 and 2026-12-09
- **Sender/page:** Brian O. Jeff, posting "WALKRYPTO INVESTMENT COMPANY" infographics
- **Scheme match:** Board #1 — Crypto investment fraud
- **Pattern:** Branded "Invest • Trade • Grow" infographic with a six-step registration funnel (get a USDT wallet → pick a plan → deposit → confirm → register → "access portfolio") and the line that returns are "100% guaranteed," crypto-only transactions.
- **Payload (verbatim):** Post URLs —
  `https://www.facebook.com/permalink.php?story_fbid=pfbid0TVNuuLCcF5im9g8VPk44r65UPDj4aud2r2hnvx33tnP6aNGKQWrvwPKL1Mms23UUl&id=61597078714283`
  `https://www.facebook.com/permalink.php?story_fbid=pfbid02WNnzE9qF8BuBwqdEz5yLGRaUugwsAWpV1EFcX4BfmzvkBA11EKVaAfxiQvRZzKZPl&id=61597078714283`
- **Confidence: HIGH.** "100% guaranteed" returns + a deposit-first registration funnel + USDT-only rails = textbook board #1; repeated posting shows an active campaign, not a one-off.
- **Shutdown action:** Facebook in-app report on both posts and the profile — Report → **Fraud or scam**; IC3 + FTC with both URLs. **Status: PENDING**

### S-3. "Crypto-Forex Investment Org" — Telegram-funnel group posts (2 posts, one campaign)
- **Platform / date:** Facebook Group posts, 2026-12-08 and 2026-12-09
- **Sender/page:** Crypto-Forex Investment Org (posting screenshots of a Telegram channel, ~318 subscribers)
- **Scheme match:** Board #1 — Crypto investment fraud (off-platform funnel variant)
- **Pattern:** Screenshots of a "CRYPTO-FOREX INVESTMENT" Telegram channel: pick a package, deposit via provided payment details, then send your USDT wallet/receiving details for "maturity payouts." Facebook is the billboard; the theft happens in the Telegram channel.
- **Payload (verbatim):** Post URLs —
  `https://www.facebook.com/groups/1034272359496081/permalink/1145126535077329/`
  `https://www.facebook.com/groups/1357162723235234/permalink/1469965085288330/`
- **Confidence: HIGH.** Deposit-first packages + payout-details harvest + migration to an unmoderated channel is the board #1 recruitment pattern; two groups hit within a day shows deliberate seeding.
- **Shutdown action:** Facebook in-app report on both group posts — Report → **Fraud or scam** (group admins also get the report); report the Telegram channel in-app (Report → Scam/Fraud) if Sam opens Telegram; IC3 + FTC with both URLs. **Status: PENDING**

### S-4. "Rakesh Gupta MLM" — guaranteed-return crypto ad with WhatsApp number
- **Platform / date:** Facebook Group post, 2026-11-04
- **Sender/page:** Rakesh Gupta MLM (contact name on the ad: Rakesh Gupta)
- **Scheme match:** Board #1 — Crypto investment fraud
- **Pattern:** Ad promises a "5% monthly guaranteed return" on deposits above 100 USDT and claims "85% your fund is cover under bank guarantee" — a fabricated bank backing. Contact is WhatsApp-only, the classic off-platform move.
- **Payload (verbatim):** Post URL — `https://www.facebook.com/groups/234841340302656/permalink/2727153607738071/` · WhatsApp number on the ad — `9870703090` (Indian-format number as printed; no country code shown on the ad)
- **Confidence: HIGH.** Guaranteed monthly returns + invented bank guarantee + WhatsApp-only contact = three board #1 tells in one ad.
- **Shutdown action:** Facebook in-app report on the post — Report → **Fraud or scam**; report the number inside WhatsApp (Report contact → Scam) if encountered there; IC3 + FTC. (7726 does not apply — the number is a WhatsApp contact, not an SMS sender.) **Status: PENDING**

### S-5. "BTC Mining Community" — "FDR Fixed Deposit Return" ad
- **Platform / date:** Facebook Page post, 2026-11-11
- **Sender/page:** BTC Mining Community (~60K followers)
- **Scheme match:** Board #1 — Crypto investment fraud (fake fixed-deposit variant)
- **Pattern:** Polished ad for an "FDR Fixed Deposit Return" plan: lock your Bitcoin 30–365 days at "5%–12% per annum," principal claimed "100% Safe (Guaranteed)." Borrows bank fixed-deposit language to dress up an unregistered crypto scheme.
- **Payload (verbatim):** Post URL — `https://www.facebook.com/btcminingcommunity/posts/pfbid0DUjLnVLDpTSX3a3jYRoAb8JZNjyGaqDj77aeajxPJBR3pdoZ9fFTiFV7Y5V6k6Xdl`
- **Confidence: MEDIUM-HIGH.** "Guaranteed" + "100% safe principal" on a volatile asset is a deceptive-marketing hallmark and matches board #1's fake-platform family; rated below HIGH only because the post is an ad graphic without a visible deposit funnel or wallet ask.
- **Shutdown action:** Facebook in-app report on the post and Page — Report → **Fraud or scam** (ad report flow if it appears as a sponsored post); FTC + SEC tip via Investor.gov given the investment-scheme framing. **Status: PENDING**

### S-6. "SN TRADES PREMIUM INVESTMENT" reel (Shawn Recht)
- **Platform / date:** Facebook Reel, 2026-05-23
- **Sender/page:** Shawn Recht
- **Scheme match:** Board #1 — Crypto investment fraud
- **Pattern:** Static promo graphic listing a 5x payout ladder: invest $1,000 → receive $5,000; $3,000 → $15,000; $5,000 → $25,000; $7,000 → $35,000.
- **Payload (verbatim):** Reel URL — `https://www.facebook.com/reel/1611376129930306/`
- **Confidence: MEDIUM-HIGH.** A flat 5x "investment" ladder is mathematically a payout promise no real trading makes; no funnel details visible in the reel itself, which caps confidence.
- **Shutdown action:** Facebook in-app report on the Reel — Report → **Fraud or scam**; IC3 + FTC. **Status: PENDING**

### S-7. "Bitcoin trending" — "Bitcoin Investment Plan" table post
- **Platform / date:** Facebook post, 2026-12-07
- **Sender/page:** Bitcoin trending
- **Scheme match:** Board #1 — Crypto investment fraud
- **Pattern:** "Bitcoin Investment Plan" table promising rupee deposits of ₹2,000–₹10,000 growing to ₹40,000–₹3,00,000 in profit — a 20–30x return promise.
- **Payload (verbatim):** Post URL — `https://www.facebook.com/permalink.php?story_fbid=pfbid02nWBR8BLRojGZ5SJY6HPWB8mfRjHVZLEGksraLQ1p2VWnH9PGwy5FEEtVYNwzpFi9l&id=61596913379222`
- **Confidence: MEDIUM-HIGH.** Same impossible-multiple table format as S-1, aimed at Indian retail savers; no contact/wallet details visible in the post summary, which caps confidence.
- **Shutdown action:** Facebook in-app report — Report → **Fraud or scam**; FTC (U.S.-platform report) + IC3. **Status: PENDING**

### S-8. Work-from-home Telegram funnel post (Bengali-language group post)
- **Platform / date:** Facebook Group post, 2026-11-23
- **Sender/page:** নিয়ামুল হাসান সিমান্ত (name as shown on the post)
- **Scheme match:** Board #4 — Gamified "task" job scams (recruitment-post variant)
- **Pattern:** Post (in Bengali) advertises earning 2,000–3,000/month working from home, describes the work as easy and "fully trustworthy," and funnels readers to a Telegram channel via a direct join link — the standard task-scam recruiting shape: vague easy-money work, legitimacy asserted in words, all contact moved to Telegram.
- **Payload (verbatim):** Post URL — `https://www.facebook.com/groups/1011967572807546/permalink/2026831871321106/` (the Telegram join link is inside the post; it was not extracted or clicked, per read-only rules)
- **Confidence: MEDIUM.** Easy-money work-from-home + Telegram funnel matches board #4's recruitment pattern, but the post alone doesn't show the deposit-to-withdraw mechanic that confirms a task scam, and the currency/amounts are small.
- **Shutdown action:** Facebook in-app report on the post — Report → **Fraud or scam**; FTC job-scam report (https://ReportFraud.ftc.gov) with the post URL. **Status: PENDING**

---

## Reviewed and cleared (not specimens)

- The remaining ~40 results from the topic search were overwhelmingly **scam-awareness material, not scams**: FBI field-office warnings, bank and exchange safety PSAs (ZebPay, South Indian Bank, Ujjivan, SAB, Scott Credit Union, TruNorth Bank), the Canadian Anti-Fraud Centre, NSE India investor alerts, the UK consumer group Which?, and educational creators explaining that "guaranteed returns" is the scam tell. Not listed — reporting them would be friendly fire.
- A Cash App "$100,000 Bitcoin giveaway" headline (Earn Your Leisure, 2026-07-23) is a media post about a festival promotion, not a claim-your-prize lure; no action.
- Sam's saved Marketplace items and his own listings show no scam involvement.

## Gaps to close next sweep

1. **Reconnect Messenger** — the single biggest hole: private pitches (romance, imposter-friend, task-job recruiters) and all Marketplace buyer/seller threads (fake-overpayment specimen territory, board-adjacent) live there and were unreachable.
2. Comments on Sam's older timeline posts (this sweep read the two newest posts' comments — both empty) and posts in groups Sam belongs to, if he wants the net widened.
