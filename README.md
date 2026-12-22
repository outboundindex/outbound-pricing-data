# Outbound Sales Software Pricing, Email Sending Limits & Deliverability Open Dataset (2026)

Machine-readable, vendor-sourced datasets tracking published pricing across **38 B2B outbound sales platforms**, **18 dated 2024–2026 SaaS pricing & packaging changes**, **2026 Google Workspace, Microsoft 365 (TERRL), and bulk-sender email sending limits**, **Apollo.io 2026 unified credit rules**, **Clay 2026 dual-meter pricing (Actions + Data Credits)**, **cold email domain warmup schedule presets**, **2026 Google, Yahoo & Microsoft bulk-sender authentication rules**, and a **120-phrase Cold Email Spam-Trigger Lexicon**.

Every record is verified directly from official vendor pricing pages and documentation with source URLs and check dates. Licensed under **CC BY 4.0**.

## Live Public JSON API (No Auth · CORS `*`)

| Dataset | Live JSON Endpoint | CSV Download | Documentation & Interactive Reference |
| :--- | :--- | :--- | :--- |
| **API Catalog** | `https://www.theoutboundindex.com/data/index.json` | — | [Outbound Index](https://www.theoutboundindex.com/) |
| **2026 Outbound Tool Pricing Index (38 Vendors)** | `https://www.theoutboundindex.com/data/pricing.json` | [CSV](https://www.theoutboundindex.com/benchmarks/outbound-pricing-index-2026.csv) | [Pricing Statistics & Methodology](https://www.theoutboundindex.com/guides/outbound-tool-pricing-statistics) |
| **Outbound SaaS Pricing Change Log (18 Events)** | `https://www.theoutboundindex.com/data/pricing-changes.json` | [CSV](https://www.theoutboundindex.com/benchmarks/outbound-pricing-changes-2026.csv) | [Pricing Change Tracker](https://www.theoutboundindex.com/guides/outbound-pricing-changes) |
| **2026 Email Sending Limits & Bulk-Sender Rules** | `https://www.theoutboundindex.com/data/sending-limits.json` | — | [Google Workspace & M365 Sending Limits + TERRL Calculator](https://www.theoutboundindex.com/guides/email-sending-limits) |
| **Apollo.io 2026 Credit Limits & Plans** | `https://www.theoutboundindex.com/data/apollo-pricing.json` | — | [Apollo.io Credit Limits & Seat Calculator](https://www.theoutboundindex.com/guides/apollo-credit-limits-and-pricing) |
| **Cold Email Spam-Trigger Lexicon (120 Phrases)** | `https://www.theoutboundindex.com/data/spam-triggers.json` | — | [Free Cold Email Spam-Trigger & Readability Grader](https://www.theoutboundindex.com/guides/cold-email-spam-checker) |
| **Clay 2026 Dual-Meter Pricing (Actions + Data Credits)** | `https://www.theoutboundindex.com/data/clay-pricing.json` | — | [Clay Credit & Action Cost Breakdown](https://www.theoutboundindex.com/guides/clay-pricing-and-credit-costs) |
| **Cold Email Domain Warmup Schedule Presets + 2026 Provider Guardrails** | `https://www.theoutboundindex.com/data/warmup-schedule.json` | — | [Cold Email Domain Warmup & Daily Sending Ramp Generator](https://www.theoutboundindex.com/guides/cold-email-warmup-schedule-generator) |
| **2026 Bulk-Sender Authentication Rules (Google, Yahoo, Microsoft)** | `https://www.theoutboundindex.com/data/bulk-sender-rules.json` | — | [Bulk-Sender Requirements: Google vs. Yahoo vs. Microsoft](https://www.theoutboundindex.com/guides/bulk-email-sender-requirements) |

## Free Browser-Side Utilities (Zero Login · Embeddable via `?embed=1`)

- **SPF, DMARC & DKIM Bulk-Sender Deliverability Checker (Live Browser Cloudflare DoH):** https://www.theoutboundindex.com/guides/email-deliverability-checker
- **Cold Email Spam-Trigger & Readability Grader (100% Client-Side):** https://www.theoutboundindex.com/guides/cold-email-spam-checker
- **Google Workspace & Microsoft 365 TERRL Sending-Limit Calculator:** https://www.theoutboundindex.com/guides/email-sending-limits
- **Apollo.io 2026 Credit & Seat Cost Calculator:** https://www.theoutboundindex.com/guides/apollo-credit-limits-and-pricing
- **Cold Email Domain & Mailbox Calculator:** https://www.theoutboundindex.com/guides/cold-email-domain-calculator
- **Cold Email Sequencer Cost Calculator:** https://www.theoutboundindex.com/guides/cold-email-cost-calculator
- **Clay 2026 Credit & Action Cost Breakdown:** https://www.theoutboundindex.com/guides/clay-pricing-and-credit-costs
- **Cold Email Domain Warmup & Daily Sending Ramp Generator:** https://www.theoutboundindex.com/guides/cold-email-warmup-schedule-generator
- **2026 Bulk-Sender Authentication Rules Lookup (Google vs. Yahoo vs. Microsoft):** https://www.theoutboundindex.com/guides/bulk-email-sender-requirements

## Quick Start

### Python 3 (Zero Dependencies)

```bash
python3 examples/query_pricing.py
```

### Node.js 18+ (Zero Dependencies)

```bash
node examples/query_pricing.mjs
```

### cURL

```bash
curl -s https://www.theoutboundindex.com/data/index.json | jq .
```

## Repository Structure

- `data/` — JSON snapshots (`index.json`, `pricing.json`, `pricing-changes.json`, `sending-limits.json`, `apollo-pricing.json`, `spam-triggers.json`, `clay-pricing.json`, `warmup-schedule.json`, `bulk-sender-rules.json`)
- `csv/` — Flat CSV tables (`outbound-pricing-index-2026.csv`, `outbound-pricing-changes-2026.csv`)
- `examples/` — Zero-dependency Python and JavaScript query scripts using the live CORS JSON API

## Methodology & Data Integrity

- **Vendor-published facts only:** Entry prices, billing models, send caps, credit limits, and official email provider quotas are collected exclusively from live vendor pricing pages and official documentation (Google Workspace Knowledge Hub, Microsoft Learn, Yahoo Sender Hub).
- **Date-stamped verification:** Every row carries its verification date and canonical source URL.
- **No paid rankings or invented benchmarks:** We do not publish estimated or unverified pricing; custom-quote-only tiers are explicitly labeled.

## License & Attribution

Released under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

**Citation:**
> Outbound Index, *Outbound Sales Software Pricing, Email Sending Limits & Deliverability Open Dataset (2026)*, https://www.theoutboundindex.com/guides/outbound-tool-pricing-statistics (CC BY 4.0).
