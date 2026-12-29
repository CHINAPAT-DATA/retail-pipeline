# Retail Data Pipeline

## Tech stack
Python (pandas, SQLAlchemy), pytest, PostgreSQL, SQL, Docker Compose

## Pipeline
```mermaid
flowchart LR
  A[Excel] --> B[Clean with pandas] --> C[(sales table)] --> D[(Star schema)]
```

## Tests
`test_cleaning.py` has 4 tests for the cleaning logic. Run with `pytest`.

## Data
[UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) (CC BY 4.0), a UK online retailer. Currency: GBP.

## How to run
1. Download `online_retail_II.xlsx` into this folder.
2. Create a `.env` file with `DB_USER`, `DB_PASSWORD`, `DB_NAME`, `DB_HOST=localhost`, `DB_PORT=5432`.
3. Run `docker compose up --build --abort-on-container-exit`

## Cleaning rules
- Removed the overlap between the two sheets (22,523 rows).
- Added `Amount`, `RowType` and `ItemType`. Rows are labelled, not deleted.
- Gross = sales only. Net = sales minus cancellations.

## Star schema
`fact_sales` (one item line per invoice), `dim_product`, `dim_customer`, `dim_country`, `dim_date`

## Key findings
- Gross product sales: £19,754,456
- Top product by net sales: REGENCY CAKESTAND 3 TIER (£314,513)
- The UK is the largest market (net £16.2M)

## Limitations
- December 2011 only has data up to the 9th.
- `dim_date` has no days without transactions.
- `fact_sales` keeps the date, not the time.
- Some codes (e.g. DCGS*, PADS) are still counted as products.