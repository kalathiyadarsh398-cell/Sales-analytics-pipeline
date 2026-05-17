import pandas as pd
import sqlite3
import os

from extract import extract_data
from transform import clean_data


def create_database(
    df,
    db_path=os.path.join('data', 'sales.db')
):

    conn = sqlite3.connect(db_path)

    df.to_sql(
        'fact_sales',
        conn,
        if_exists='replace',
        index=False
    )

    dim_customers = df.groupby('Customer ID').agg(
        region=('Region', 'first'),
        first_purchase=('Transaction Date', 'min'),
        last_purchase=('Transaction Date', 'max'),
        total_orders=('Total Revenue', 'count'),
        total_revenue=('Total Revenue', 'sum')
    ).reset_index()

    dim_customers.to_sql(
        'dim_customers',
        conn,
        if_exists='replace',
        index=False
    )

    dim_products = df.groupby('Product').agg(
        category=('Category', 'first'),
        avg_price=('Price', 'mean'),
        total_qty_sold=('Quantity', 'sum'),
        total_revenue=('Total Revenue', 'sum')
    ).reset_index()

    dim_products.to_sql(
        'dim_products',
        conn,
        if_exists='replace',
        index=False
    )

    agg_monthly_sales = df.groupby(
        ['Year', 'Month']
    ).agg(
        total_revenue=('Total Revenue', 'sum'),
        total_orders=('Total Revenue', 'count'),
        unique_customers=('Customer ID', 'nunique')
    ).reset_index()

    agg_monthly_sales['avg_order_value'] = (
        agg_monthly_sales['total_revenue']
        /
        agg_monthly_sales['total_orders']
    )

    agg_monthly_sales.to_sql(
        'agg_monthly_sales',
        conn,
        if_exists='replace',
        index=False
    )

    conn.close()

    print("Database created with 4 tables.")


if __name__ == '__main__':

    raw_data = extract_data()

    cleaned_data = clean_data(raw_data)

    create_database(cleaned_data)
