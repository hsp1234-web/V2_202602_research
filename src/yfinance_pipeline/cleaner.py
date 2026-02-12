import pandas as pd

def clean_yf_data(df):
    """
    輸入: yfinance 原始 DataFrame
    輸出: 標準格式
    """
    if df.empty:
        return pd.DataFrame()
    df = df.copy()
    # 處理 MultiIndex column (如果有)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    # yfinance 欄位是大寫，轉小寫
    df.columns = [c.lower() for c in df.columns]

    # yfinance 可能有多個欄位，只取需要的
    available_cols = ['open', 'high', 'low', 'close', 'volume']
    cols_to_keep = [c for c in available_cols if c in df.columns]

    return df[cols_to_keep]
