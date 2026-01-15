# filters.py
import pandas as pd


def filter_by_keyword(df: pd.DataFrame, keyword: str) -> pd.DataFrame:
    mask = df.apply(
        lambda row: row.astype(str).str.contains(keyword, case=False, na=False).any(),
        axis=1
    )
    return df[mask]
