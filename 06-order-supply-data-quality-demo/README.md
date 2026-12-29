# Order & Supply Data Quality Demo

A synthetic example that aggregates incoming supply and open demand by SKU and highlights missing-side records.

## Demonstrated patterns
- Validate and aggregate CSV data.
- Compare supply and demand totals by SKU.
- Identify supply-only and demand-only SKUs.
- Export a concise reconciliation summary.

## Run
```bash
python main.py
```

## Scope
This repository deliberately does not implement employer-specific purchase-order allocation, date matching, coverage, or inventory-availability rules. It uses fictional records and generic aggregation only.
