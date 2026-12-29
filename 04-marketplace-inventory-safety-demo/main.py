from __future__ import annotations
import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
OUT = BASE / "output"
DRY_RUN = True  # Intentionally fixed to safe preview mode.

def load_inventory(path: Path):
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    required = {"sku", "ship_node", "available_qty"}
    if not rows:
        raise ValueError("Inventory input is empty")
    missing = required - set(rows[0])
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    cleaned = []
    for row in rows:
        sku = row["sku"].strip()
        node = row["ship_node"].strip()
        qty = int(row["available_qty"])
        if not sku or not node or qty < 0:
            raise ValueError(f"Invalid inventory row: {row}")
        cleaned.append({"sku": sku, "ship_node": node, "available_qty": qty})
    return cleaned

def main():
    OUT.mkdir(exist_ok=True)
    rows = load_inventory(DATA / "inventory_input.csv")
    with (OUT / "dry_run_preview.csv").open("w", newline="", encoding="utf-8") as f:
        fields = ["sku", "ship_node", "available_qty", "action"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({**row, "action": "PREVIEW_ONLY"})
    print(f"Validated {len(rows)} rows. DRY_RUN={DRY_RUN}. No external system was contacted.")
    print(f"Preview: {OUT / 'dry_run_preview.csv'}")

if __name__ == "__main__":
    main()
