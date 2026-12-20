import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression

from ingest import load_revenue_data


def train_model(path, model_path="model.joblib"):
    """Train a revenue model on the CSV and save it to disk."""
    df = load_revenue_data(path)
    df["day"] = df["date"].map(pd.Timestamp.toordinal)
    X = df[["day"]]
    y = df["revenue"]
    model = LinearRegression().fit(X, y)
    joblib.dump(model, model_path)
    return model
