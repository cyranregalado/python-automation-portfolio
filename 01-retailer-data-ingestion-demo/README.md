# Retailer Data Ingestion Demo

A portfolio-safe, offline demonstration of a batch-oriented product data ingestion workflow.

## Capabilities
- Reads a retailer URL queue from CSV.
- Groups URLs into configurable batches.
- Parses JSON Lines product fixtures.
- Separates malformed records into an error report.
- Produces normalized product and batch-summary CSV files.

## Run
```bash
python main.py
```

## Safety and scope
This repository uses fictional retailers, sample URLs, and synthetic product records. It does not scrape websites or call a commercial data provider. It is an independent portfolio demonstration of general data-ingestion patterns, not employer source code.
