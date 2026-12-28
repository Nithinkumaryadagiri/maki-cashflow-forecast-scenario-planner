# Maki Cashflow Forecast Scenario Planner

Synthetic learning project. This repository uses synthetic demo data only and was built for learning and portfolio practice. It is not production software and contains no real company, customer or employee data.

## Purpose

Weekly cashflow forecasting with base, cautious and delayed payment scenarios for finance planning.

## Features

- Builds weekly cash in and cash out forecasts from invoices, supplier payments and payroll dates
- Models base, cautious and delayed collection scenarios with explicit timing assumptions for review
- Flags weeks where forecast cash falls below a safety buffer chosen by the finance owner
- Ranks payment timing choices by cash impact so supplier runs can be planned with evidence
- Exports a plain text weekly summary that can be pasted into Excel or Google Sheets

## How to run

```bash
python3 main.py
```

## How to test

```bash
python3 -m unittest test_main.py -v
```

## Architecture

```mermaid
flowchart LR
    A[Invoices and payment dates] --> B[Clean and validate rows]
    B[Clean and validate rows] --> C[Weekly cash forecast]
    C[Weekly cash forecast] --> D[Scenario engine]
    D[Scenario engine] --> E[Buffer flags]
    E[Buffer flags] --> F[Finance planning summary]
```

Input records are normalised first, then grouped or scored with deterministic rules. Flags and summaries are produced as separate outputs for human review, so calculations stay auditable.

## Files

- `main.py` contains the deterministic standard library implementation and demo.
- `test_main.py` contains three unit tests for the core logic.
- `ARCHITECTURE.md` explains design choices, data flow and limitations.
- `config.json` holds the small set of review thresholds and settings.

## Limitations

- Demo data is synthetic and small, so results show logic rather than real program performance.
- Excel, Sheets or CRM tools remain the review surface, this code supports clean inputs and checks.
- A real deployment would need access control, audit history, backups and owner approval.
