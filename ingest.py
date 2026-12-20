import pandas as pd


def load_revenue_data(path):
    """Read a revenue CSV and return a cleaned DataFrame."""
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"])
    df = df.dropna()
    return df
