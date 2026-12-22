// Zero-dependency Node 18+ example querying Outbound Index's live CC BY 4.0 CORS JSON API.
const API_BASE = "https://www.theoutboundindex.com/data";

async function main() {
  const index = await fetch(`${API_BASE}/index.json`).then((r) => r.json());
  console.log(`Catalog updated: ${index.updated_at} (${index.endpoints.length} endpoints)`);

  const changes = await fetch(`${API_BASE}/pricing-changes.json`).then((r) => r.json());
  const events = changes.events || changes.changes || changes.records || (Array.isArray(changes) ? changes : []);
  console.log(`Loaded ${events.length} pricing change events:`);
  for (const ev of events.slice(0, 5)) {
    console.log(`  - [${ev.date_window || ev.date || ""}] ${ev.vendor}: ${ev.delta || ev.change_type || ""}`);
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
