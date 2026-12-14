# Jirani Market | Business Intelligence & Market Intelligence Platform

An end-to-end analytics portfolio project built around the **Brazilian Olist e-commerce public dataset**. The business case is fictional: Jirani Market is a Kenyan e-commerce marketplace. The underlying transactions are Brazilian, so findings must never be presented as Kenyan market facts.

## What this project demonstrates
- Reproducible data ingestion and validation with Python
- Relational data modelling and analytical SQL
- Revenue, order, customer, product and delivery analysis
- Customer cohort retention and repeat-purchase measurement
- Executive dashboard with Streamlit
- Automated tests and documented metric definitions
- Evidence-led recommendations with explicit limitations

## Project status
This repository contains the complete project code, SQL, dashboard, tests and documentation. **The Olist source CSV files are not bundled.** Download the dataset from Kaggle and place the extracted CSV files in `data/raw/`. No results are fabricated: run the pipeline to produce outputs from the actual data.

## Dataset
Search Kaggle for **Brazilian E-Commerce Public Dataset by Olist**:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Required CSV files (use the exact filenames):
- `olist_orders_dataset.csv`
- `olist_order_items_dataset.csv`
- `olist_products_dataset.csv`
- `olist_customers_dataset.csv`
- `olist_order_payments_dataset.csv`
- `olist_order_reviews_dataset.csv`
- `olist_sellers_dataset.csv`
- `product_category_name_translation.csv`

The dataset is licensed by its publisher; review its current terms before reuse. Do not upload raw data to GitHub unless the dataset terms permit it.

## Quick start
```bash
# 1. Create and activate a virtual environment
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Download and extract the Olist CSVs into data/raw/

# 4. Build validated analytics tables
python -m src.pipeline

# 5. Launch the dashboard
streamlit run dashboard/app.py

# 6. Run tests
pytest -q
```

## Key metric definitions
Definitions are in `docs/metric_dictionary.md`. Important conventions:
- Revenue is the sum of item prices; freight is reported separately.
- Order value is item price plus freight, not profit.
- Olist does not provide full product cost, marketing spend or acquisition attribution. Therefore true profit, contribution margin, CAC and marketing ROI **cannot** be calculated from this dataset.
- A repeat customer is a customer with at least two distinct delivered/purchased orders in the observed dataset. Cohort retention is measured by months since first purchase, using order purchase timestamps.
- Delivery on-time rate compares actual delivery timestamp with the estimated delivery timestamp for delivered orders.

## Analytical workflow
1. Ingest source tables and validate required columns.
2. Build a clean order-level fact table and supporting dimensions.
3. Export analytical outputs to `data/processed/`.
4. Query the DuckDB warehouse using SQL in `sql/`.
5. Explore the outputs in the Streamlit dashboard.
6. Write recommendations only after inspecting actual results.

## Repository layout
```text
data/                 # raw and processed data (gitignored)
dashboard/            # Streamlit executive dashboard
docs/                 # business brief, metric dictionary, data dictionary
sql/                  # DuckDB analytical queries
src/                  # ingestion, validation, transformations, pipeline
tests/                # automated tests
reports/              # generated report outputs (gitignored)
```

## Responsible interpretation
This is an educational analytics project, not an audited financial system. Correlation does not establish causation. Olist is a Brazilian marketplace dataset and cannot establish Kenyan consumer behaviour. State data coverage, missingness, exclusions and assumptions in any report.
