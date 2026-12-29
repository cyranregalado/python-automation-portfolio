from __future__ import annotations
import json, time
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUT = BASE / "output"

class DemoReportService:
    """Deterministic local simulator for an asynchronous report service."""
    def __init__(self):
        self.polls = 0

    def submit_report(self, report_type: str, start_date: str, end_date: str):
        return {"report_id": "DEMO-REPORT-001", "status": "IN_QUEUE",
                "report_type": report_type, "start_date": start_date, "end_date": end_date}

    def get_status(self, report_id: str):
        self.polls += 1
        return "IN_PROGRESS" if self.polls < 2 else "DONE"

    def download_report(self, report_id: str):
        return [
            {"date": "2026-01-01", "market": "DEMO", "units": 12, "sales": 240.00},
            {"date": "2026-01-02", "market": "DEMO", "units": 9, "sales": 180.00}
        ]

def run_report(service, report_type, start_date, end_date, max_polls=5):
    job = service.submit_report(report_type, start_date, end_date)
    for attempt in range(1, max_polls + 1):
        status = service.get_status(job["report_id"])
        print(f"Poll {attempt}: {status}")
        if status == "DONE":
            return job, service.download_report(job["report_id"])
        if status in {"FATAL", "CANCELLED"}:
            raise RuntimeError(f"Report ended with status {status}")
        time.sleep(0.1)
    raise TimeoutError("Report did not finish within the polling limit")

def main():
    OUT.mkdir(exist_ok=True)
    service = DemoReportService()
    job, rows = run_report(service, "SALES_SUMMARY", "2026-01-01", "2026-01-31")
    result = {"job": job, "records": rows}
    (OUT / "report_result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"Saved {len(rows)} synthetic report rows to {OUT / 'report_result.json'}")

if __name__ == "__main__":
    main()
