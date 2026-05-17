import pandas as pd
import sqlite3
import os

from extract import extract_data
from transform import clean_data


def create_rfm_table(df):

    snapshot_date = df[
        'Transaction Date'
    ].max()

    rfm = df.groupby(
        'Customer ID'
    ).agg(

        Recency=(
            'Transaction Date',
            lambda x: (
                snapshot_date - x.max()
            ).days
        ),

        Frequency=(
            'Transaction Date',
            'count'
        ),

        Monetary=(
            'Total Revenue',
            'sum'
        )

    ).reset_index()

    rfm['R_Score'] = pd.qcut(
        rfm['Recency'],
        5,
        labels=[5, 4, 3, 2, 1]
    )

    rfm['F_Score'] = pd.qcut(
        rfm['Frequency'].rank(
            method='first'
        ),
        5,
        labels=[1, 2, 3, 4, 5]
    )

    rfm['M_Score'] = pd.qcut(
        rfm['Monetary'],
        5,
        labels=[1, 2, 3, 4, 5]
    )

    rfm['Segment'] = rfm.apply(
        assign_segment, axis=1
    )

    return rfm


def assign_segment(row):

    r = int(row['R_Score'])    # Recency score (1-5)
    f = int(row['F_Score'])     # Frequency score (1-5)
    m = int(row['M_Score'])     # Monetary score (1-5)

    if r >= 4 and f >= 4 and m >= 4:
        return 'Champions customers'     # Buys often
    elif r >= 3 and f >= 3 and m >= 3:
        return 'Loyal Customers'        # Consistent buyers
    elif r >= 4 and f <= 2:
        return 'New Customers'      # Bought recently but only 1-2 times
    elif r <= 2 and f >= 3:
        return 'Losing Customers'       # Buys often but not recently
    elif r <= 2 and f <= 2:
        return 'Inactive Customers'      # haven't bought in a long time
    else:
        return 'Emerging Customers'      # New Customers


def save_rfm_data(
    rfm,
    db_path=os.path.join(
        'data',
        'sales.db'
    )
):

    conn = sqlite3.connect(db_path)

    rfm.to_sql(
        'rfm_customers',
        conn,
        if_exists='replace',
        index=False
    )

    conn.close()

    print("RFM table created successfully!")


if __name__ == '__main__':

    raw_data = extract_data()

    cleaned_data = clean_data(raw_data)

    rfm_table = create_rfm_table(
        cleaned_data
    )

    save_rfm_data(rfm_table)
