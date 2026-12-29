# Vendor Reporting Pipeline Demo

A local simulation of an asynchronous reporting workflow.

## Demonstrated patterns
- Submit a report request.
- Poll for completion with a bounded number of attempts.
- Handle terminal failure states.
- Download and persist structured report results.

## Run
```bash
python main.py
```

## Safety and scope
This project does not connect to Amazon or any vendor portal. All report IDs and report rows are synthetic. It demonstrates general report-orchestration patterns without reproducing employer code or platform-specific private configuration.
