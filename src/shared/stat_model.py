import pandas as pd
from sklearn.linear_model import LinearRegression

def simple_linear_regression(X, y):
    """
    實作簡單線性回歸模型
    X: 特徵矩陣
    y: 目標變數
    """
    model = LinearRegression()
    model.fit(X, y)
    return model

def calculate_rolling_vol(returns, window=20):
    """計算滾動波動率 (Standard Deviation)"""
    return returns.rolling(window=window).std()
