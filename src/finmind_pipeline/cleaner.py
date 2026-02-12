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
    return df[['open', 'high', 'low', 'close', 'volume']]
