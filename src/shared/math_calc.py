import numpy as np

def calculate_log_return(prices):
    """計算對數報酬率 (Log Return)"""
    return np.log(prices / prices.shift(1))

def calculate_realized_volatility(log_returns):
    """計算已實現波動率 (RV)，即平方和後開根號"""
    return np.sqrt(np.sum(log_returns**2))

def scale_volatility_to_daily(vol, trading_hours=6.5):
    """
    將小時波動率轉換為日波動率
    公式: daily_vol = hourly_vol * sqrt(trading_hours)
    """
    return vol * np.sqrt(trading_hours)
