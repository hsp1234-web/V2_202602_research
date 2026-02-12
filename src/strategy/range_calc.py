import numpy as np

def calculate_price_range(current_price, volatility, days=5, sigma=1):
    """
    根據當前價格和波動率計算預測區間
    volatility: 日波動率 (Standard Deviation of daily log returns)
    sigma: 標準差倍數 (預設 1 倍，約 68% 信心區間)
    """
    # 預期波動範圍 = 當前價格 * 波動率 * sqrt(天數) * sigma
    range_move = current_price * volatility * np.sqrt(days) * sigma

    return {
        'current_price': float(current_price),
        'upper_bound': float(current_price + range_move),
        'lower_bound': float(current_price - range_move),
        'prediction_days': days,
        'sigma': sigma
    }
