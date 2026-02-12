import numpy as np

def calculate_price_range(current_price, volatility, days=5):
    """
    根據當前價格和波動率計算預測區間
    這裡簡單使用 1 倍標準差作為範例
    volatility: 日波動率 (Standard Deviation of daily returns)
    days: 預測天數，預設為 5 天
    """
    # 預期波動範圍 = 當前價格 * 波動率 * sqrt(天數)
    # 此公式為波動率錐 (Volatility Cone) 的基本應用
    range_move = current_price * volatility * np.sqrt(days)

    return {
        'current_price': current_price,
        'upper_bound': float(current_price + range_move),
        'lower_bound': float(current_price - range_move),
        'prediction_days': days
    }
