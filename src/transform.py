import pandas as pd
import os

from extract import extract_data


def clean_data(df):

    df['Transaction Date'] = pd.to_datetime(
        df['Transaction Date']
    )

    df = df.drop_duplicates()

    df = df[df['Price'] > 0]
    df = df[df['Quantity'] > 0]

    df['Year'] = df['Transaction Date'].dt.year

    df['Month'] = df['Transaction Date'].dt.month

    df['DayOfWeek'] = (
        df['Transaction Date']
        .dt.day_name()
    )

    df['Quarter'] = (
        df['Transaction Date']
        .dt.quarter
    )

    df['DiscountAmount'] = (
        df['Price']
        * df['Quantity']
        * df['Discount (%)'] / 100
    )

    df['NetRevenue'] = (
        df['Total Revenue']
        - df['DiscountAmount']
    )

    df['RevenuePerUnit'] = (
        df['Total Revenue']
        / df['Quantity']
    )

    print(f"Data cleaned. {len(df)} rows remaining.")

    return df


def save_clean_data(
    df,
    output_path=os.path.join(
        'data',
        'processed',
        'clean_sales.csv'
    )
):

    df.to_csv(output_path, index=False)

    print(f"Clean data saved to {output_path}")


if __name__ == '__main__':

    raw_data = extract_data()

    cleaned_data = clean_data(raw_data)

    save_clean_data(cleaned_data)