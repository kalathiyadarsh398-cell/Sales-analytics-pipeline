from extract import extract_data
from transform import clean_data, save_clean_data
from load import create_database
from forecasting import get_monthly_revenue, forecast_revenue, save_forecast


def run_pipeline():

    print("Starting ETL pipeline...")


    raw_data = extract_data()

    cleaned_data = clean_data(raw_data)

    save_clean_data(cleaned_data)

    create_database(cleaned_data)

    print("\nRunning revenue forecast...")
    monthly_df = get_monthly_revenue(cleaned_data)

    
    avg_revenue = monthly_df['Total Revenue'].mean()
    last_revenue = monthly_df['Total Revenue'].iloc[-1]    ## Drop last month if it looks like incomplete data
    if last_revenue < 0.5 * avg_revenue:
        print(f"Note: Dropping last month ({monthly_df['Date'].iloc[-1].strftime('%Y-%m')}) "
              f"- looks like incomplete data.")
        monthly_df = monthly_df.iloc[:-1]

    forecast_df = forecast_revenue(monthly_df, periods=6)
    save_forecast(forecast_df)

    print("\nPipeline completed successfully!")


if __name__ == '__main__':

    run_pipeline()