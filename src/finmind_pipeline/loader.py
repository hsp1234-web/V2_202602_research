from FinMind.data import DataLoader
import pandas as pd

class FinMindLoader:
    def __init__(self, token=None):
        self.fm = DataLoader()
        if token:
            try:
                self.fm.login_by_token(token)
            except Exception as e:
                print(f"FinMind 登入失敗: {e}")

    def get_60min_data(self, stock_id, start_date):
        """抓取 FinMind 的 60分K 資料"""
        df = self.fm.taiwan_stock_k_bar(
            stock_id=stock_id,
            start_date=start_date,
            k_type='60' # 明確指定為 60 分 K
        )
        return df
