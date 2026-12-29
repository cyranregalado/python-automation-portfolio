from __future__ import annotations
import csv, json
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
OUT = BASE / "output"
BATCH_SIZE = 3

def load_urls(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        if not row.get("retailer") or not row.get("url"):
            raise ValueError(f"Invalid URL row: {row}")
    return rows

def load_jsonl(path: Path) -> tuple[list[dict], list[dict]]:
    good, errors = [], []
    with path.open(encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
                if not isinstance(record, dict):
                    raise ValueError("Each JSONL record must be an object")
                good.append(record)
            except (json.JSONDecodeError, ValueError) as exc:
                errors.append({"line": line_no, "error": str(exc), "raw": line.rstrip()})
    return good, errors

def batched(items: list[dict], size: int):
    for start in range(0, len(items), size):
        yield items[start:start + size]

def main():
    OUT.mkdir(exist_ok=True)
    urls = load_urls(DATA / "urls.csv")
    records, errors = load_jsonl(DATA / "product_records.jsonl")

    # Batch summary is deliberately local/offline: no retailer is contacted.
    batch_rows = []
    for batch_no, batch in enumerate(batched(urls, BATCH_SIZE), 1):
        batch_rows.append({
            "batch": batch_no,
            "url_count": len(batch),
            "retailers": ", ".join(sorted({r["retailer"] for r in batch}))
        })

    with (OUT / "normalized_products.csv").open("w", newline="", encoding="utf-8") as f:
        fields = ["retailer", "sku", "title", "price", "currency", "url"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for r in records:
            writer.writerow({k: r.get(k, "") for k in fields})

    with (OUT / "batch_summary.csv").open("w", newline="", encoding="utf-8") as f:
        fields = ["batch", "url_count", "retailers"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(batch_rows)

    (OUT / "parse_errors.json").write_text(json.dumps(errors, indent=2), encoding="utf-8")
    print(f"URLs: {len(urls)} | Product records: {len(records)} | Parse errors: {len(errors)}")
    print(f"Outputs written to: {OUT}")

if __name__ == "__main__":
    main()
