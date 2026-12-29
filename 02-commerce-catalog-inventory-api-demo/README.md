# Commerce Catalog & Inventory API Demo

An offline demonstration of a commerce integration pattern: paginated catalog retrieval, inventory enrichment, validation of pagination cursors, and normalized export.

## Run
```bash
python main.py
```

## Output
`output/catalog_inventory.csv`

## Safety and scope
The included client reads local synthetic fixtures only. It contains no merchant URL, API key, access token, customer data, or live API call. Connectors for real platforms should only be added using an independently authorized account and current public API documentation.
