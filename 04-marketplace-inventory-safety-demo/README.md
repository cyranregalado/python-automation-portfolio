# Marketplace Inventory Safety Demo

A read-only inventory preparation example that validates a stock file and generates a dry-run preview.

## Run
```bash
python main.py
```

## Safety controls
- `DRY_RUN` is hard-coded to `True`.
- No network client or marketplace endpoint is included.
- Output rows are labelled `PREVIEW_ONLY`.
- Quantities are validated as non-negative integers.

This is a fictional, independent demonstration. It cannot update a live marketplace.
