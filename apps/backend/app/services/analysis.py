from typing import Dict, Any, List, Optional
import numpy as np
import pandas as pd


def clean_dataframe(df: pd.DataFrame, handle_missing: str = "ignore", fill_value: Any = None, handle_duplicates: str = "ignore", detect_outliers: bool = False) -> pd.DataFrame:
    cleaned = df.copy()
    if handle_duplicates == "drop":
        cleaned = cleaned.drop_duplicates()
    if handle_missing == "drop":
        cleaned = cleaned.dropna()
    elif handle_missing == "fill":
        cleaned = cleaned.fillna(fill_value)

    if detect_outliers:
        numeric_cols = cleaned.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            col_values = cleaned[col]
            q1 = col_values.quantile(0.25)
            q3 = col_values.quantile(0.75)
            iqr = q3 - q1
            lower = q1 - 1.5 * iqr
            upper = q3 + 1.5 * iqr
            cleaned = cleaned[(col_values >= lower) & (col_values <= upper)]
    return cleaned


def compute_summary(df: pd.DataFrame) -> Dict[str, Dict[str, Any]]:
    numeric = df.select_dtypes(include=[np.number])
    categorical = df.select_dtypes(exclude=[np.number])

    numeric_stats: Dict[str, Dict[str, float]] = {}
    for col in numeric.columns:
        s = numeric[col]
        numeric_stats[col] = {
            "count": float(s.count()),
            "mean": float(s.mean()),
            "std": float(s.std()),
            "min": float(s.min()),
            "25%": float(s.quantile(0.25)),
            "50%": float(s.median()),
            "75%": float(s.quantile(0.75)),
            "max": float(s.max()),
        }

    categorical_stats: Dict[str, Dict[str, Any]] = {}
    for col in categorical.columns:
        s = categorical[col].astype(str)
        categorical_stats[col] = {
            "count": int(s.count()),
            "unique": int(s.nunique()),
            "top": s.mode().iloc[0] if not s.mode().empty else None,
        }

    return {"numeric": numeric_stats, "categorical": categorical_stats}


def compute_correlation(df: pd.DataFrame, columns: Optional[List[str]] = None) -> Dict[str, Dict[str, float]]:
    if columns:
        df = df[columns]
    corr = df.select_dtypes(include=[np.number]).corr(numeric_only=True)
    return corr.fillna(0).to_dict()


def compute_groupby(df: pd.DataFrame, by: List[str], agg: Dict[str, str]) -> List[Dict[str, Any]]:
    grouped = df.groupby(by).agg(agg).reset_index()
    return grouped.to_dict(orient="records")