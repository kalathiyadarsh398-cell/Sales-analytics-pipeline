import pandas as pd
import numpy as np
import sqlite3
import os

from extract import extract_data
from transform import clean_data


def get_monthly_revenue(df):
    """Group sales data by month and sum up the total revenue."""

    monthly = df.groupby(['Year', 'Month'])['Total Revenue'].sum().reset_index()


    monthly['Date'] = pd.to_datetime(               
        monthly['Year'].astype(str) + '-' + monthly['Month'].astype(str) + '-01'
    )

    monthly = monthly.sort_values('Date').reset_index(drop=True)

    return monthly[['Date', 'Total Revenue']]




def forecast_revenue(monthly_df, periods=6):   #Forecast next 6 months using Linear Regression
    """
    Predict future revenue using simple Linear Regression.
    We convert dates into numbers (0, 1, 2 ...) so the model
    can find the trend and extend it forward.
    """

    monthly_df = monthly_df.copy()
    monthly_df['Month_Num'] = range(len(monthly_df))

    X = monthly_df['Month_Num'].values.reshape(-1, 1)
    y = monthly_df['Total Revenue'].values


    from sklearn.linear_model import LinearRegression
    model = LinearRegression()
    model.fit(X, y)

    future_month_nums = np.arange(len(monthly_df), len(monthly_df) + periods).reshape(-1, 1)
    predictions = model.predict(future_month_nums)


    last_date = monthly_df['Date'].iloc[-1]
    future_dates = pd.date_range(start=last_date + pd.DateOffset(months=1), periods=periods, freq='MS')

 
    forecast_df = pd.DataFrame({
        'Date': future_dates,
        'Predicted_Revenue': predictions.round(2)
    })

    return forecast_df



def save_forecast(forecast_df, db_path=os.path.join('data', 'sales.db')):
    """Save the forecast to a CSV file and also into the SQLite database."""

 
    output_path = os.path.join('data', 'processed', 'revenue_forecast.csv')
    forecast_df.to_csv(output_path, index=False)
    print(f"Forecast saved to {output_path}")

   
    conn = sqlite3.connect(db_path)
    forecast_df.to_sql('revenue_forecast', conn, if_exists='replace', index=False)
    conn.close()
    print("Forecast saved to database.")



if __name__ == '__main__':

  
    raw_data = extract_data()
    cleaned_data = clean_data(raw_data)

    monthly_df = get_monthly_revenue(cleaned_data)

    
    avg_revenue = monthly_df['Total Revenue'].mean()
    last_revenue = monthly_df['Total Revenue'].iloc[-1]

    if last_revenue < 0.5 * avg_revenue:
        print(f"Note: Dropping last month ({monthly_df['Date'].iloc[-1].strftime('%Y-%m')}) "
              f"- looks like incomplete data ({last_revenue:,.0f} vs avg {avg_revenue:,.0f})")
        monthly_df = monthly_df.iloc[:-1]

    print(f"\nTraining on {len(monthly_df)} months of data.")

  
    forecast_df = forecast_revenue(monthly_df, periods=6)

    save_forecast(forecast_df)

    print("\nRevenue Forecast (next 6 months):")
    print(forecast_df.to_string(index=False))
