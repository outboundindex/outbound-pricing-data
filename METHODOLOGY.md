# Methodology & Data Dictionary

## Collection & Verification Standard

Every pricing row and email-provider limit in this repository is collected directly from official, publicly accessible vendor pricing pages, official help centers, and provider developer documentation.

- **No invented or interpolated pricing:** Custom-quote / sales-led tiers are explicitly labeled (`public_pricing = no`) rather than estimated.
- **Date-stamped checks:** Every row records `verified_date` (ISO `YYYY-MM-DD`) and its canonical `pricing_url` / official documentation URL.
- **Archival DOI:** Snapshot releases are archived under CC BY 4.0 on Zenodo (`DOI: 10.5281/zenodo.25506630`).

## Data Dictionary

### 1. `csv/outbound-pricing-index-2026.csv` & `data/pricing.json` (38 Vendors)

| Column | Type | Description |
| :--- | :--- | :--- |
| `vendor` | string | Official product / vendor name |
| `category` | string | Primary category (`Cold Email`, `Data Enrichment`, `Sales Engagement`, `Parallel Dialer`, `Deliverability`) |
| `entry_paid_plan` | string | Name of lowest published paid self-serve tier (or `Custom` for quote-only) |
| `published_monthly_usd` | number/string | Published monthly billing rate in USD (blank if annual-only or quote-only) |
| `published_monthly_label` | string | Human-readable monthly price label |
| `annual_equivalent_usd` | number/string | Published monthly equivalent on annual billing in USD |
| `billing_model` | string | Metering structure (per seat, per workspace, unified credits, dual actions + credits) |
| `public_pricing` | enum (`yes`/`no`) | Whether pricing is publicly published without a sales call |
| `free_tier` | string | Whether a permanent free plan is published |
| `included` | string | Core send, contact, or credit allowance included in the entry tier |
| `key_limit_or_caveat` | string | Notable tier limits, seat minimums, or add-on exclusions |
| `verified_date` | date | ISO date the vendor page was verified |
| `pricing_url` | url | Canonical vendor pricing page URL |

### 2. `csv/outbound-pricing-changes-2026.csv` & `data/pricing-changes.json` (18 Events)

Records dated 2024–2026 SaaS list-price increases, send-cap or credit reductions, billing-model overhauls, new entry tiers, and standalone product sunsets, with `before`, `after`, `delta`, `source_url`, and `checked` date.

### 3. `data/sending-limits.json` (2026 Email Provider Limits & Bulk-Sender Rules)

Structured JSON covering:
- **Google Workspace & Gmail** rolling 24-hour message, recipient, external recipient, trial/upgrade ($100 USD / up to 75 days), SMTP relay, and Gmail API limits (`knowledge.workspace.google.com`).
- **Microsoft 365 Exchange Online** per-mailbox limits (10,000 recipients/24h, 30 msgs/min), the **January 6, 2026 cancellation of the 2,000/mailbox ERR/MERRL (MC787382)**, and the active **Tenant External Recipient Rate Limit (TERRL)** formula `500 * (Licenses^0.7) + 9,500` (`learn.microsoft.com`, Microsoft Exchange Team Blog).
- **2026 Bulk-Sender Enforcement Rules** across Google, Yahoo Mail, and Microsoft Outlook.com (including the May 5, 2025 `550; 5.7.515` rejection rule).

### 4. `csv/email-auth-adoption-2026-12.csv` & `data/email-auth-adoption.json` (180 Vendors, Dec 2026)

Direct public DNS-over-HTTPS (`cloudflare-dns.com/dns-query`) scan of **180 B2B sales-tech vendor apex domains** across 7 product categories, with an ISO UTC `checked_at` timestamp per domain.

- **Measured DNS records:** SPF (`v=spf1`, qualifier `-all`/`~all`/`?all`, recursive lookup count, multiple-record check), DMARC (`_dmarc.<domain>`, `p=`, `sp=`, `pct=`, `rua`, `ruf`), BIMI (`default._bimi.<domain>`, VMC certificate URL), MTA-STS (`_mta-sts.<domain>`), TLS-RPT (`_smtp._tls.<domain>`), and primary MX provider.
- **DKIM scope limitation:** Because DKIM selectors are private and arbitrary, public DNS can only probe a fixed set of 14 common selectors (`google`, `selector1`, `selector2`, `default`, `k1`, `s1`, `s2`, `dkim`, `mail`, `mandrill`, `pm`, `sig1`, `cm`, `zendesk1`). Results are reported strictly as a lower bound ("found on common selectors"); absence of a common selector does **not** prove a domain lacks DKIM.
- **Cadence:** Re-run monthly; December 2026 is the baseline edition (`https://www.theoutboundindex.com/guides/email-authentication-adoption-2026-12`).
