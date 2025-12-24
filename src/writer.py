import os
import pandas as pd

def write_partitioned_csv(df: pd.DataFrame, ticker: str, output_dir: str):
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, f"result_{ticker}.csv")
    df.to_csv(output_path, index=False)
