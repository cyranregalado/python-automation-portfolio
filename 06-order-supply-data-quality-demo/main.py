from __future__ import annotations
import csv
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
OUT = BASE / "output"

def read_rows(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def summarize(po_rows, so_rows):
    supply, demand = defaultdict(float), defaultdict(float)
    for row in po_rows:
        sku = row["sku"].strip()
        qty = float(row["quantity"])
        if sku and qty >= 0:
            supply[sku] += qty
    for row in so_rows:
        sku = row["sku"].strip()
        qty = float(row["quantity"])
        if sku and qty >= 0:
            demand[sku] += qty

    output = []
    for sku in sorted(set(supply) | set(demand)):
        supply_qty = supply[sku]
        demand_qty = demand[sku]
        output.append({
            "sku": sku,
            "total_incoming_supply": supply_qty,
            "total_open_demand": demand_qty,
            "net_supply_position": supply_qty - demand_qty,
            "data_status": "SUPPLY_AND_DEMAND" if sku in supply and sku in demand
                           else "SUPPLY_ONLY" if sku in supply else "DEMAND_ONLY"
        })
    return output

def main():
    OUT.mkdir(exist_ok=True)
    po_rows = read_rows(DATA / "incoming_supply.csv")
    so_rows = read_rows(DATA / "open_demand.csv")
    summary = summarize(po_rows, so_rows)
    with (OUT / "sku_supply_demand_summary.csv").open("w", newline="", encoding="utf-8") as f:
        fields = ["sku", "total_incoming_supply", "total_open_demand",
                  "net_supply_position", "data_status"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(summary)
    print(f"Summarized {len(summary)} SKUs.")

if __name__ == "__main__":
    main()
