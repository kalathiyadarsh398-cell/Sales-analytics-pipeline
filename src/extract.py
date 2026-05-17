import pandas as pd
import os

def extract_data(
    file_path=os.path.join(
        'data',
        'raw',
        'global_ecommerce_sales.csv'
    )
):

    print("Reading raw sales data...")

    df = pd.read_csv(file_path)

    print(f"Extracted {len(df)} rows.")

    return df


if __name__ == '__main__':

    data = extract_data()

    print(data.head())