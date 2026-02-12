import numpy as np

def calculate_log_return(prices):
    """計算對數報酬率 (Log Return)"""
    return np.log(prices / prices.shift(1))

def calculate_realized_volatility(log_returns):
    """計算已實現波動率 (RV)，即平方和後開根號"""
    return np.sqrt(np.sum(log_returns**2))

def scale_volatility_to_daily(hourly_vol, trading_hours):
    """將小時波動率縮放至日波動率"""
    return hourly_vol * (trading_hours ** 0.5)
