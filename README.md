# SwingVol-Predictor

這是一個基於波動率的價格區間預測工具，採用雙軌制架構設計。

## 系統架構

我們不再使用龐大的 DataFactory，而是將流程拆分為兩條獨立的軌道：

- **Pipeline A (FinMind)**: 適合台股交易，資料完整，需要 API Token。
- **Pipeline B (yfinance)**: 適合美股、國際盤或快速測試，免費且不需 Token。

### 檔案結構

```text
SwingVol-Predictor/
├── configs/
│   ├── config_finmind.yaml    # FinMind 專用設定 (Token, 台股代號)
│   └── config_yfinance.yaml   # yfinance 專用設定 (美股代號)
├── src/
│   ├── finmind_pipeline/      # [軌道 A] FinMind 專用區
│   ├── yfinance_pipeline/     # [軌道 B] yfinance 專用區
│   ├── shared/                # [共用邏輯區] 純數學公式與統計模型
│   └── strategy/              # [策略區] 價格區間計算
└── main.ipynb                 # 入口：在此決定呼叫 A 或 B
```

## 使用方式

1.  根據需求在 `configs/` 下設定對應的參數。
2.  開啟 `main.ipynb`。
3.  設定 `PIPELINE` 變數為 `"FINMIND"` 或 `"YFINANCE"`。
4.  執行所有儲存格即可獲得預測結果。

## 開發規範

- **單一職責原則**：每個檔案盡量小於 50 行，專注於單一功能。
- **時間尺度一致性**：若使用小時資料，需先轉換為日波動率後再進行預測（已在 `main.ipynb` 實作）。
- **標準化介面**：所有 Cleaner 均輸出統一格式的欄位，確保後續邏輯通用。
- **共用邏輯**：純數學公式與統計模型應置於 `src/shared/`。

## 主要優化

- **波動率修正**：針對小時資料進行了 `sqrt(trading_hours)` 的縮放，確保 5 日預測範圍的準確性。
- **穩健清洗**：yfinance Cleaner 可自動處理多層索引 (MultiIndex) 結構。
- **視覺化**：整合 Matplotlib 展示收盤價走勢與預測區間。
