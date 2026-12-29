from __future__ import annotations
import csv, json
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
OUT = BASE / "output"

class DemoGraphQLGateway:
    def __init__(self, fixture_path: Path):
        self.pages = json.loads(fixture_path.read_text(encoding="utf-8"))

    def query_inventory(self, after: str | None):
        key = after or "START"
        if key not in self.pages:
            raise KeyError(f"Unknown cursor: {key}")
        return self.pages[key]

def fetch_all(gateway):
    rows, cursor, seen = [], None, set()
    while True:
        result = gateway.query_inventory(cursor)
        rows.extend(result["edges"])
        info = result["pageInfo"]
        if not info["hasNextPage"]:
            return rows
        cursor = info["endCursor"]
        if not cursor or cursor in seen:
            raise RuntimeError("Invalid or repeated pagination cursor")
        seen.add(cursor)

def main():
    OUT.mkdir(exist_ok=True)
    records = fetch_all(DemoGraphQLGateway(DATA / "inventory_pages.json"))
    with (OUT / "supplier_inventory.csv").open("w", newline="", encoding="utf-8") as f:
        fields = ["part_number", "available_quantity", "warehouse_code"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for record in records:
            writer.writerow({field: record.get(field, "") for field in fields})
    print(f"Exported {len(records)} records.")

if __name__ == "__main__":
    main()
