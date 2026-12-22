# Outbound Sales Software Pricing, Email Authentication & Deliverability Open Dataset (2026)

Machine-readable, vendor-sourced and live-DNS-measured datasets from **Outbound Index** covering:
- **180 B2B sales-tech vendor domains** measured via DNS-over-HTTPS for SPF, DMARC, BIMI, MTA-STS, TLS-RPT, MX, and common-selector DKIM (**December 2026 Edition**, re-run monthly)
- **38 B2B outbound sales platforms** with verified public pricing, billing models, and annual discounts
- **18 dated 2024–2026 SaaS pricing & packaging changes**
- **2026 Google Workspace, Microsoft 365 (TERRL), and bulk-sender authentication rules**
- **26 official Gmail, Microsoft 365, Yahoo Mail, and RFC 3463 SMTP bounce codes**
- **Apollo.io & Clay 2026 credit/action rules**, **warmup ramp presets**, and a **120-phrase Cold Email Spam-Trigger Lexicon**

Every record carries a canonical source URL or DNS-over-HTTPS verification timestamp. Licensed under **CC BY 4.0**.

## Featured Primary Study (December 2026 · N = 180 Vendors)

- **Full Study & Per-Category Breakdown:** https://www.theoutboundindex.com/guides/email-authentication-adoption-2026-12
- **Live JSON (`CORS *`):** https://www.theoutboundindex.com/data/email-auth-adoption.json
- **Raw CSV (180 Vendors):** https://www.theoutboundindex.com/data/email-auth-adoption-2026-12.csv

| Metric (Apex Sending Domain, N = 180) | Count | Share |
| :--- | ---: | ---: |
| SPF record published (`v=spf1`) | 180 / 180 | 100.0% |
| SPF exceeds RFC 7208 10-lookup limit | 4 / 180 | 2.2% |
| DMARC record published (`v=DMARC1`) | 176 / 180 | 97.8% |
| DMARC actively enforced (`p=quarantine` or `p=reject`, `pct > 0`) | 139 / 180 | 77.2% |
| DMARC `p=reject` | 78 / 180 | 43.3% |
| DMARC `p=quarantine` | 62 / 180 | 34.4% |
| DMARC monitor-only (`p=none`) | 36 / 180 | 20.0% |
| Valid SPF (<=10 lookups, single record) + Enforced DMARC | 135 / 180 | 75.0% |
| BIMI record published (VMC certificate present) | 41 / 180 (18) | 22.8% (10.0%) |
| MTA-STS / TLS-RPT published | 17 / 24 | 9.4% / 13.3% |
| DKIM found on 14 common selectors (lower bound; custom selectors not enumerable) | >=174 / 180 | >=96.7% |
| Primary MX on Google Workspace vs. Microsoft 365 | 154 / 9 | 85.6% / 5.0% |

## Live Public JSON API (10 Endpoints · No Auth · CORS `*`)

| Dataset | Live JSON Endpoint | CSV Download | Documentation & Interactive Reference |
| :--- | :--- | :--- | :--- |
| **API Catalog** | `https://www.theoutboundindex.com/data/index.json` | — | [Outbound Index](https://www.theoutboundindex.com/) |
| **Email Authentication Adoption Study (180 Vendors, Dec 2026)** | `https://www.theoutboundindex.com/data/email-auth-adoption.json` | [CSV](https://www.theoutboundindex.com/data/email-auth-adoption-2026-12.csv) | [Full Study & Methodology](https://www.theoutboundindex.com/guides/email-authentication-adoption-2026-12) |
| **2026 Outbound Tool Pricing Index (38 Vendors)** | `https://www.theoutboundindex.com/data/pricing.json` | [CSV](https://www.theoutboundindex.com/benchmarks/outbound-pricing-index-2026.csv) | [Pricing Statistics & Methodology](https://www.theoutboundindex.com/guides/outbound-tool-pricing-statistics) |
| **Outbound SaaS Pricing Change Log (18 Events)** | `https://www.theoutboundindex.com/data/pricing-changes.json` | [CSV](https://www.theoutboundindex.com/benchmarks/outbound-pricing-changes-2026.csv) | [Pricing Change Tracker](https://www.theoutboundindex.com/guides/outbound-pricing-changes) |
| **2026 Email Sending Limits & Bulk-Sender Rules** | `https://www.theoutboundindex.com/data/sending-limits.json` | — | [Google Workspace & M365 Sending Limits + TERRL Calculator](https://www.theoutboundindex.com/guides/email-sending-limits) |
| **2026 Bulk-Sender Rules Matrix (Google/Yahoo/Microsoft)** | `https://www.theoutboundindex.com/data/bulk-sender-rules.json` | — | [Bulk-Sender Authentication Requirements](https://www.theoutboundindex.com/guides/bulk-email-sender-requirements) |
| **SMTP & NDR Bounce Error Codes (26 Official Codes)** | `https://www.theoutboundindex.com/data/smtp-error-codes.json` | — | [Interactive SMTP Bounce & NDR Decoder](https://www.theoutboundindex.com/guides/email-smtp-error-codes) |
| **Cold Email Spam-Trigger Lexicon (120 Phrases)** | `https://www.theoutboundindex.com/data/spam-triggers.json` | — | [Free Cold Email Spam-Trigger & Readability Grader](https://www.theoutboundindex.com/guides/cold-email-spam-checker) |
| **Warmup Schedule & Daily Ramp Presets (2026)** | `https://www.theoutboundindex.com/data/warmup-schedule.json` | — | [Cold Email Warmup Schedule Generator](https://www.theoutboundindex.com/guides/cold-email-warmup-schedule-generator) |
| **Apollo.io 2026 Credit Limits & Plans** | `https://www.theoutboundindex.com/data/apollo-pricing.json` | — | [Apollo.io Credit Limits & Seat Calculator](https://www.theoutboundindex.com/guides/apollo-credit-limits-and-pricing) |
| **Clay 2026 Credit & Action Costs** | `https://www.theoutboundindex.com/data/clay-pricing.json` | — | [Clay Pricing & Credit Cost Calculator](https://www.theoutboundindex.com/guides/clay-pricing-and-credit-costs) |

## Free Browser-Side Utilities (Zero Login · Embeddable via `?embed=1`)

- **SPF, DMARC & DKIM Bulk-Sender Deliverability Checker (Cloudflare DoH):** https://www.theoutboundindex.com/guides/email-deliverability-checker
- **Cold Email Spam-Trigger & Readability Grader:** https://www.theoutboundindex.com/guides/cold-email-spam-checker
- **Interactive SMTP Bounce & NDR Decoder:** https://www.theoutboundindex.com/guides/email-smtp-error-codes
- **Cold Email Warmup & Daily Ramp Generator:** https://www.theoutboundindex.com/guides/cold-email-warmup-schedule-generator
- **Google Workspace & Microsoft 365 TERRL Sending-Limit Calculator:** https://www.theoutboundindex.com/guides/email-sending-limits
- **2026 Bulk-Sender Authentication Compliance Matrix:** https://www.theoutboundindex.com/guides/bulk-email-sender-requirements
- **Apollo.io 2026 Credit & Seat Cost Calculator:** https://www.theoutboundindex.com/guides/apollo-credit-limits-and-pricing
- **Clay Actions & Data Credit Calculator:** https://www.theoutboundindex.com/guides/clay-pricing-and-credit-costs
- **Cold Email Domain & Mailbox Calculator:** https://www.theoutboundindex.com/guides/cold-email-domain-calculator
- **Cold Email Sequencer Cost Calculator:** https://www.theoutboundindex.com/guides/cold-email-cost-calculator

## Quick Start

```bash
# Query the live JSON catalog
curl -s https://www.theoutboundindex.com/data/index.json | jq .

# Python 3 (zero dependencies)
python3 examples/query_pricing.py

# Node.js 18+ (zero dependencies)
node examples/query_pricing.mjs
```

## Repository Structure

- `data/` — Live JSON snapshots (`index.json`, `email-auth-adoption.json`, `pricing.json`, `pricing-changes.json`, `sending-limits.json`, `bulk-sender-rules.json`, `smtp-error-codes.json`, `spam-triggers.json`, `warmup-schedule.json`, `apollo-pricing.json`, `clay-pricing.json`)
- `csv/` — Flat CSV tables (`email-auth-adoption-2026-12.csv`, `outbound-pricing-index-2026.csv`, `outbound-pricing-changes-2026.csv`)
- `examples/` — Zero-dependency Python and JavaScript query scripts

## License & Attribution

All datasets are published under **Creative Commons Attribution 4.0 International (CC BY 4.0)** by Outbound Index (https://www.theoutboundindex.com). Archival DOI concept: `10.5281/zenodo.25506629`.
