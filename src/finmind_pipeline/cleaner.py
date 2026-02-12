import pandas as pd

def clean_finmind_data(df):
    """
    輸入: FinMind 原始 DataFrame
    輸出: 標準格式 (index=datetime, columns=[open, high, low, close, volume])
    """
    if df.empty:
        return pd.DataFrame()
    df = df.copy()
    df['date'] = pd.to_datetime(df['date'])
    df = df.set_index('date')
    # FinMind 特有的欄位更名
    df = df.rename(columns={'TradingVolume': 'volume'})
    # 確保欄位都是小寫
    df.columns = [c.lower() for c in df.columns]

    # 加入異常值濾除：剔除價格為 NaN 或成交量為 0 的資料
    df = df.dropna(subset=['close'])
    df = df[df['volume'] > 0]

    return df[['open', 'high', 'low', 'close', 'volume']]
