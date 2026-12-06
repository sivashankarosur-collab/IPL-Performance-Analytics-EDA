"""Reusable helper functions for the IPL Exploratory Data Analysis project."""
import pandas as pd
import numpy as np

def missing_value_report(df):
    """Return missing-value counts and percentages for every column."""
    report = pd.DataFrame({
        "missing_count": df.isna().sum(),
        "missing_percent": (df.isna().mean() * 100).round(2)
    })
    return report.sort_values("missing_percent", ascending=False)

def iqr_outlier_report(series):
    """Return IQR bounds, outlier count and percentage for a numeric Series."""
    x = pd.to_numeric(series, errors="coerce").dropna()
    if x.empty:
        return {"q1": np.nan, "q3": np.nan, "iqr": np.nan,
                "lower_bound": np.nan, "upper_bound": np.nan,
                "outlier_count": 0, "outlier_percent": 0.0}
    q1, q3 = x.quantile([0.25, 0.75])
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    mask = (x < lower) | (x > upper)
    return {"q1": q1, "q3": q3, "iqr": iqr,
            "lower_bound": lower, "upper_bound": upper,
            "outlier_count": int(mask.sum()),
            "outlier_percent": float(mask.mean() * 100)}

def standardise_team_names(series):
    """Apply documented franchise-name harmonisation for common IPL aliases."""
    mapping = {
        "Delhi Daredevils": "Delhi Capitals",
        "Kings XI Punjab": "Punjab Kings",
        "Rising Pune Supergiant": "Rising Pune Supergiants",
        "Pune Warriors": "Pune Warriors India"
    }
    return series.replace(mapping)

def safe_rate(numerator, denominator):
    """Element-wise rate; undefined values remain NaN rather than infinity."""
    return numerator.div(denominator.replace(0, np.nan))
