# Retail Data Pipeline

End-to-end pipeline for about 1 million rows of online retail sales: Excel → pandas cleaning → PostgreSQL → star schema, orchestrated with Apache Airflow.

## Tech stack
Python (pandas, SQLAlchemy), pytest, PostgreSQL, SQL, Docker Compose, Apache Airflow

## Pipeline
```mermaid
flowchart LR
  A[Excel] --> B[load_sales<br/>clean and load] --> C[build_star_schema] --> D[check_rows]
```

The Airflow DAG `retail_pipeline` runs these three tasks in order. `check_rows` fails the run if `sales` and `fact_sales` have different row counts.

## Project files
| File | Purpose |
|---|---|
| `explore.ipynb` | Data exploration and quality checks |
| `cleaning.py` | Cleaning and labelling rules |
| `test_cleaning.py` | 4 tests for the cleaning logic |
| `load_to_db.py` | The three pipeline steps |
| `star_schema.sql` | Builds the fact and dimension tables |
| `queries.sql` | Business questions |
| `dags/retail_pipeline.py` | Airflow DAG |
| `compose.yaml`, `Dockerfile`, `Dockerfile.airflow` | Containers |

## Data
[UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) (CC BY 4.0), a UK online retailer. Currency: GBP.

## Setup
1. Download `online_retail_II.xlsx` into the project folder.
2. Create a `.env` file:
```
DB_USER=your_user
DB_PASSWORD=your_password
DB_NAME=retail
DB_HOST=localhost
DB_PORT=5432
```

## Run with Airflow
```bash
docker compose up -d --build airflow
docker compose exec airflow cat /opt/airflow/simple_auth_manager_passwords.json.generated
```
Open http://localhost:8080, sign in, and trigger the `retail_pipeline` DAG.

This uses `airflow standalone`, which is for local development, not production.

## Run without Airflow
```bash
docker compose up --build --abort-on-container-exit
```

## Tests
```bash
pip install -r requirements.txt pytest
python -m pytest
```

## Cleaning rules
- Removed the overlap between the two Excel sheets (22,523 rows).
- Added `Amount`, `RowType` and `ItemType`. Rows are labelled, not deleted.
- Gross = sales only. Net = sales minus cancellations.

## Star schema
`fact_sales` (one item line per invoice), `dim_product`, `dim_customer`, `dim_country`, `dim_date`

## Key findings
- Gross product sales: £19,700,954
- Top product by net sales: REGENCY CAKESTAND 3 TIER (£314,513)
- The UK is the largest market (net £16.2M)

## Limitations
- December 2011 only has data up to the 9th.
- `dim_date` has no days without transactions.
- `fact_sales` keeps the date, not the time.
- Some codes (e.g. DCGS*, PADS) are still counted as products.

## Dashboard
![Sales dashboard](images/dashboard.png)

Power BI file: `dashboard.pbix`