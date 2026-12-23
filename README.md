# Retail Sales Intelligence Dashboard

An interactive business intelligence dashboard for exploring retail revenue, profit, margin, regional performance and product trends.

## Why this project matters
Demonstrates data preparation, KPI design, filtering, aggregation, visualization and communicating business performance.

## Tech stack
Python, pandas, Plotly, Streamlit, NumPy.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python generate_data.py
streamlit run app.py
```

The generator creates a deterministic synthetic dataset at `data/sales.csv`; no external data download is needed.

## Features
- Filter by date, region and product category.
- Track revenue, profit, order count and profit margin.
- Compare monthly and regional performance.
- Identify top products and export filtered data.

## Data dictionary
`order_id`, `order_date`, `region`, `category`, `product`, `units`, `unit_price`, `discount`, `unit_cost`, `revenue`, `profit`.

## Suggested extensions
Add a SQL database, year-over-year comparisons, customer segmentation and automated tests.

## Note
The included data is synthetic and intended for demonstration, not real business reporting.
