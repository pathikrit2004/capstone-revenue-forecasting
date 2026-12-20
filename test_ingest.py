import pandas as pd

from ingest import load_revenue_data


def test_load_revenue_data_drops_missing_rows(tmp_path):
    csv = tmp_path / "data.csv"
    csv.write_text("date,country,revenue\n2024-01-01,US,100\n2024-01-02,US,\n")
    df = load_revenue_data(csv)
    assert len(df) == 1
    assert pd.api.types.is_datetime64_any_dtype(df["date"])
