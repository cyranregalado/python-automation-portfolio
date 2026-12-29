[README.md](https://github.com/user-attachments/files/36953236/README.md)
# Cyran Regalado — Data Automation Portfolio Starter

This bundle contains six independent, runnable portfolio demonstrations based on broad technical themes from data automation work: ingestion, API-style pagination, asynchronous reporting, inventory validation, supplier data retrieval, and PO/SO coverage analysis.

## Important ownership and confidentiality notice

The original scripts supplied for review were identified by the user as company-owned. **No original company source code, company-specific business logic, production identifiers, credentials, customer/supplier records, internal paths, or live endpoints are included in this bundle.** The examples here are newly written, offline demonstrations using synthetic data. They are not copies or sanitized distributions of the employer's applications.

Do not publish or disclose the original company-owned scripts unless the company gives explicit written authorization. If authorization is later obtained, review the exact scope with the company before publishing any source.

## Projects

1. `01-retailer-data-ingestion-demo` — batch-oriented local product ingestion.
2. `02-commerce-catalog-inventory-api-demo` — offline catalog/inventory pagination.
3. `03-vendor-reporting-pipeline-demo` — simulated asynchronous report lifecycle.
4. `04-marketplace-inventory-safety-demo` — inventory validation and dry-run preview.
5. `05-supplier-graphql-pagination-demo` — GraphQL-style cursor pagination simulation.
6. `06-order-supply-data-quality-demo` — generic SKU-level supply/demand aggregation and data-quality flags.

## Requirements

Python 3.10 or newer. All six demonstrations use only the Python standard library.

## Run a project

Open a terminal in a project folder and run:

```bash
python main.py
```

Each project writes generated files into its own `output/` folder.
