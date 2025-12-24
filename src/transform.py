import pandas as pd

def resample_monthly(df: pd.DataFrame) -> pd.DataFrame:
    monthly = (
        df
        .set_index('date')
        .resample('M')
        .agg(
            open=('open', 'first'),
            high=('high', 'max'),
            low=('low', 'min'),
            close=('close', 'last')
        )
        .reset_index()
    )
    return monthly


def add_technical_indicators(df: pd.DataFrame) -> pd.DataFrame:
    df['SMA_10'] = df['close'].rolling(window=10).mean()
    df['SMA_20'] = df['close'].rolling(window=20).mean()

    df['EMA_10'] = df['close'].ewm(span=10, adjust=False).mean()
    df['EMA_20'] = df['close'].ewm(span=20, adjust=False).mean()

    return df
