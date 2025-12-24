from loader import load_data
from transform import resample_monthly, add_technical_indicators
from writer import write_partitioned_csv

DATA_PATH = "data/stock_prices.csv"
OUTPUT_DIR = "output"

def run_pipeline():
    df = load_data(DATA_PATH)

    for ticker, ticker_df in df.groupby('ticker'):
        monthly_df = resample_monthly(ticker_df)
        monthly_df = add_technical_indicators(monthly_df)

        # Ensures exactly 24 rows (2 years)
        monthly_df = monthly_df.tail(24)

        write_partitioned_csv(monthly_df, ticker, OUTPUT_DIR)

if __name__ == "__main__":
    run_pipeline()
