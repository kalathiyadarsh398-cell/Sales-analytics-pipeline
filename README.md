# Sales Analytics Pipeline

End-to-end data analytics pipeline built on Global E-Commerce Sales data (500K+ transactions).

This project covers data extraction, cleaning, transformation, loading into SQLite database, customer segmentation using RFM analysis, and sales forecasting.

## Dataset

- **Source:** [Global E-Commerce Sales (Kaggle)](https://www.kaggle.com/datasets/tyagi586/global-e-commerce-sales)
- **Size:** 500,000 transactions
- **Period:** Jan 2022 - Dec 2023
- **Columns:** Transaction Date, Customer ID, Region, Product, Category, Price, Quantity, Discount, Revenue, Payment Method

## Project Structure

```
Sales-analytics-pipeline/
│
├── data/
│   ├── raw/                    # original dataset
│   ├── processed/              # cleaned csv files
│   └── sales.db                # SQLite database
│
├── src/
│   ├── extract.py              # data extraction
│   ├── transform.py            # data cleaning and feature engineering
│   ├── load.py                 # load data into database
│   ├── pipeline.py             # run full ETL pipeline
│   ├── rfm_segmentation.py     # customer segmentation
│   └── forecasting.py          # revenue forecasting
│
├── notebooks/
│   ├── 01_eda.ipynb            # exploratory data analysis
│   ├── 02_cleaning.ipynb       # data cleaning steps
│   ├── 03_sql_analysis.ipynb   # SQL queries and analysis
│   ├── 04_rfm.ipynb            # RFM customer segmentation
│   └── 05_forecasting.ipynb    # sales forecasting
│
├── dashboard/                  # Power BI dashboard files
├── requirements.txt
└── README.md
```

## ETL Pipeline

The pipeline runs in 5 steps:

1. **Extract** - Read raw CSV data (500K rows)
2. **Transform** - Clean data, remove duplicates, add calculated columns (Year, Month, Quarter, DiscountAmount, NetRevenue, RevenuePerUnit)
3. **Save** - Export cleaned data to CSV
4. **Load** - Create SQLite database with 4 tables:
   - `fact_sales` - all transactions
   - `dim_customers` - customer summary
   - `dim_products` - product summary
   - `agg_monthly_sales` - monthly aggregations

### Run the pipeline

```bash
cd src
python pipeline.py
```

## Analysis

### RFM Customer Segmentation

Customers are scored on Recency, Frequency, and Monetary value (1-5 scale) and grouped into segments:

- Champions Customers
- Loyal Customers
- New Customers
- Emerging Customers
- Losing Customers
- Inactive Customers

### Sales Forecasting

Used Linear Regression to forecast monthly revenue for the next 6 months. The model converts months into numeric values, fits a trend line on 24 months of historical data, and projects it 6 months forward.

## Dashboard

Built 4 interactive pages in Power BI:

**Page 1 — Executive Overview**
![Executive Overview](dashboard/01_executive_overview.png)

**Page 2 — Sales Insights**
![Sales Insights](dashboard/02_sales_insights.png)

**Page 3 — RFM Customer Segmentation**
![RFM Segmentation](dashboard/03_rfm_segmentation.png)

**Page 4 — Sales Forecast**
![Sales Forecast](dashboard/04_sales_forecast.png)

### Features
- KPI cards (Total Revenue, Net Revenue, Orders, Quantity, Discount, AOV)
- Revenue trends by month, region, category and product
- Top customers and products
- Payment method distribution (donut chart)
- World map visual by region
- RFM scatter plot (Recency vs Monetary)
- 6-month revenue forecast with trend line
- Interactive filters (Product, Region, Category, Date, Payment Method)

## Tech Stack

- Python (Pandas, NumPy)
- SQLite / SQLAlchemy
- Matplotlib / Seaborn
- Statsmodels (Exponential Smoothing)
- Scikit-learn (accuracy metrics)
- Power BI (dashboards)
- Jupyter Notebook

## How to Run

1. Clone the repository
```bash
git clone https://github.com/kalathiyadarsh398-cell/Sales-analytics-pipeline.git
cd Sales-analytics-pipeline
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Download dataset from [Kaggle](https://www.kaggle.com/datasets/tyagi586/global-e-commerce-sales) and place it in `data/raw/`

4. Run the ETL pipeline
```bash
cd src
python pipeline.py
```

5. Open notebooks in Jupyter
```bash
jupyter notebook
```
