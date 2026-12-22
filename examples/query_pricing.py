#!/usr/bin/env python3
"""Zero-dependency example querying Outbound Index's live CC BY 4.0 JSON API."""
import json
import urllib.request

API_BASE = "https://www.theoutboundindex.com/data"


def fetch_json(filename: str):
    req = urllib.request.Request(
        f"{API_BASE}/{filename}",
        headers={"User-Agent": "outbound-pricing-data-example/1.0"},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    pricing = fetch_json("pricing.json")
    rows = pricing.get("vendors") or pricing.get("tools") or pricing.get("records") or (pricing if isinstance(pricing, list) else [])
    print(f"Loaded {len(rows)} outbound sales vendors from {API_BASE}/pricing.json")
    for row in rows[:5]:
        name = row.get("tool") or row.get("name") or row.get("vendor")
        plan = row.get("entry_paid_plan") or ""
        price = row.get("published_monthly_label") or row.get("annual_or_alt_rate") or "Custom quote"
        cat = row.get("category") or ""
        print(f"  - {name} [{plan}] ({cat}): {price}")

    limits = fetch_json("sending-limits.json")
    gw = limits["google_workspace"]
    m365 = limits["microsoft_365_exchange_online"]
    print(f"\nGoogle Workspace paid daily cap: {gw['paid_messages_per_day']} msgs / {gw['unique_external_recipients_per_day']} unique external")
    print(f"Microsoft 365 Exchange Online per-mailbox cap: {m365['recipient_rate_limit_per_mailbox_per_day']} recipients/24h (2,000 ERR status: {m365['merrl_2000_status']})")


if __name__ == "__main__":
    main()
