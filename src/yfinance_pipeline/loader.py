import yfinance as yf

class YFinanceLoader:
    def get_data(self, ticker, period="730d"):
        """抓取 yfinance 資料"""
        return yf.download(ticker, interval="60m", period=period, progress=False)
