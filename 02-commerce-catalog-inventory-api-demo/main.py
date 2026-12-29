from __future__ import annotations
import csv, json
from pathlib import Path

BASE = Path(__file__).resolve().parent
FIXTURE = BASE / "data" / "catalog_pages.json"
OUT = BASE / "output"

class DemoCommerceClient:
    """Offline stand-in for a commerce platform API."""
    def __init__(self, fixture_path: Path):
        self.pages = json.loads(fixture_path.read_text(encoding="utf-8"))

    def fetch_page(self, cursor: str | None):
        key = cursor or "FIRST"
        if key not in self.pages:
            raise KeyError(f"Unknown demo cursor: {key}")
        return self.pages[key]

def collect_all(client: DemoCommerceClient):
    products, cursor, seen = [], None, set()
    while True:
        page = client.fetch_page(cursor)
        products.extend(page.get("items", []))
        if not page.get("has_next_page"):
            break
        cursor = page.get("end_cursor")
        if not cursor or cursor in seen:
            raise RuntimeError("Pagination cursor missing or repeated")
        seen.add(cursor)
    return products

def main():
    OUT.mkdir(exist_ok=True)
    items = collect_all(DemoCommerceClient(FIXTURE))
    fields = ["product_id", "sku", "title", "price", "currency", "inventory_quantity"]
    with (OUT / "catalog_inventory.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for item in items:
            writer.writerow({field: item.get(field, "") for field in fields})
    print(f"Exported {len(items)} demo catalog records to {OUT}")

if __name__ == "__main__":
    main()
