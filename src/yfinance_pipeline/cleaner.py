import pandas as pd

def clean_yf_data(df):
    """
    輸入: yfinance 原始 DataFrame
    輸出: 標準格式
    """
    if df.empty:
        return pd.DataFrame()
    df = df.copy()

    # 處理 MultiIndex: 嘗試降維並尋找包含價格資訊的層級
    if isinstance(df.columns, pd.MultiIndex):
        levels = [set(str(c).lower() for c in df.columns.get_level_values(i)) for i in range(df.columns.nlevels)]
        for i, level_items in enumerate(levels):
            if 'close' in level_items:
                df.columns = df.columns.get_level_values(i)
                break

    # yfinance 欄位轉小寫
    df.columns = [c.lower() for c in df.columns]

    # 只取需要的標準欄位
    available_cols = ['open', 'high', 'low', 'close', 'volume']
    cols_to_keep = [c for c in available_cols if c in df.columns]

    df = df[cols_to_keep]

    # 加入異常值濾除：剔除價格為 NaN 或成交量為 0 的資料
    if 'close' in df.columns:
        df = df.dropna(subset=['close'])
    if 'volume' in df.columns:
        df = df[df['volume'] > 0]

    return df
